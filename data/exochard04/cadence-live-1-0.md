# exochard04/Cadence-Live-1.0

## Resumen

Cadence-Live 1.0 es un modelo de reconocimiento automático del habla (ASR) derivado de `openai/whisper-base`, publicado por el usuario exochard04 en Hugging Face. Se distribuye como un export ONNX cuantizado en int8 (`q8`, per-tensor) de 80,11 MB, pensado para inferencia en navegador mediante WebAssembly con `@huggingface/transformers@4.3.0` y `onnxruntime-web`. Su objetivo es sustituir directamente a `onnx-community/whisper-base_timestamped` en escenarios de transcripción en tiempo real con marcas de tiempo a nivel de palabra (`return_timestamps: 'word'`) y deteccion automatica de idioma.

El modelo conserva la arquitectura Whisper base (6 capas de encoder, 6 de decoder, 74 millones de parametros) pero se ha destilado desde `openai/whisper-large-v3` actualizando unicamente los bloques del decoder. Segun la model card, mejora al `whisper-base` original en error agregado sobre FLEURS 250 (18,87 % frente a 20,51 %), reduce el tiempo de decodificacion un 23 % y mejora la deriva de las marcas de tiempo de palabra un 44 % en videos web retenidos. Es relevante porque cubre un nicho muy concreto: ASR multilingue de baja latencia, ejecutable en el cliente sin GPU y con requisitos de licencia permisivos (CC-BY-4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base: 6 capas encoder, 6 capas decoder) |
| Parametros totales | 74 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por chunk (chunk_length_s: 30, stride_length_s: 5) |
| Tipos de cuantizacion | int8 dinamica per-tensor (`q8`), pesos uint8 |
| Idiomas soportados | de, en, es, fr, it, ja, ko, nl, pl, pt, ru, zh |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (7 ficheros, 80,11 MB en total) |

## Arquitectura y entrenamiento

Cadence-Live 1.0 parte de `openai/whisper-base` (commit `e37978b90ca9030d5170a5c07aadb050351a65bb`). El encoder completo (capas `enc_L0` a `enc_L5`, stem y layer norm final) y los embeddings de tokens y proyeccion de salida del decoder permanecen congelados; solo se actualizan los 6 bloques del decoder y su layer norm, en total 25,2 millones de parametros. El entrenamiento es una destilacion exclusivamente de decoder desde `openai/whisper-large-v3` (commit `06f233fe06e710322aca913c1bc4249a0d71fce1`), con alineacion exacta de vocabulario (desplazamiento de +1 token a partir del indice 50358, eliminando el token `<|yue|>`).

La funcion de perdida combina varias componentes: KL del profesor a temperatura 2,0 con peso 0,55; KL ancla contra el modelo original con peso 0,25; KL de cross-attention de la cabeza de alineamiento sobre frames validos con peso 0,15; entropia cruzada y KL del modelo original para la deteccion de idioma (`detect()`) con pesos 0,15 y 0,25; y supervision suave de no-habla (`sil_prob=0.02`, `sil_ce_weight=0.05`). Se aplica stitching de continuacion entre pausas dentro del mismo idioma (`stitch_prob=0.15`, huecos de 0,4 a 1,4 s) sobre secuencias con marcas de tiempo validadas por el profesor.

El entrenamiento se dividio en dos especialistas sobre particiones disjuntas por hablante: `eu_lexical` (650 pasos sobre de, en, es, fr, it, nl, pl, pt, ru) y `cjk_multi` (300 pasos sobre ja, ko, zh), con batch efectivo de 24, AdamW a `1.5e-5` con decaimiento coseno hasta `1e-6`. Los especialistas se fusionaron con proporcion 0,60 EU / 0,40 CJK y se amortiguaron hacia el modelo original con factor 0,70 (resultado: 0,30 Stock + 0,42 EU + 0,28 CJK). La exportacion a ONNX se hizo con `optimum-onnx`, exponiendo los 6 mapas de cross-attention del decoder para alineamiento DTW de palabras, y se verifico en `onnxruntime` tanto en pasos iniciales como con cache KV.

## Capacidades

- Transcripcion automatica del habla multilingue en 12 idiomas (de, en, es, fr, it, ja, ko, nl, pl, pt, ru, zh).
- Deteccion automatica de idioma (`detect()`) con precision del 100 % en FLEURS 250 segun la model card.
- Marcas de tiempo a nivel de palabra (`return_timestamps: 'word'`) mediante alineamiento DTW sobre los mapas de cross-attention.
- Transcripcion progresiva en streaming con stitching de continuacion entre pausas, pensada para audio en vivo.
- Inferencia en navegador mediante WebAssembly con `onnxruntime-web` y 4 hilos.
- Compatibilidad drop-in con el pipeline `automatic-speech-recognition` de Transformers.js (`@huggingface/transformers@4.3.0`).
- No soporta vision, audio generativo, tool calling ni modos de razonamiento extendido; es un modelo puramente ASR.

## Casos de uso

- Subtitulado en directo en el navegador: el modelo puede transcribir audio de un microfono o de un stream web y emitir marcas de tiempo por palabra, lo que permite renderizar subtitulos sincronizados sin enviar audio a un servidor.
- Transcripcion de reuniones y videollamadas en el cliente: con ventanas de 30 s y stride de 5 s, puede procesar audio continuo en tiempo real en WebAssembly con un RTF de 0,073 medido en Chrome, adecuado para aplicaciones de notas que priorizan privacidad.
- Busqueda y navegacion por contenido audiovisual: las marcas de tiempo a nivel de palabra con deriva de 83 ms en videos web permiten indexar clips y saltar a fragmentos concretos dentro de un reproductor.
- Accesibilidad web: integracion en paginas que ya usan Transformers.js para ofrecer transcripcion en vivo de videos o podcasts sin backend, con licencia CC-BY-4.0 compatible con uso comercial.
- Prototipado rapido de pipelines ASR multilingues: al ser sustituto directo de `onnx-community/whisper-base_timestamped`, se puede cambiar el identificador del modelo en codigo existente y obtener mejoras de error y latencia sin reentrenar.
- Aplicaciones de dictado multilingue en el navegador: el soporte de 12 idiomas y la deteccion automatica de idioma permiten ofrecer dictado en espanol, ingles, frances, aleman, japones, coreano, chino, etc. dentro de una extension o PWA.
- Analisis de contenido en tiempo real en el edge: al ocupar 80 MB en ONNX q8, puede desplegarse en dispositivos con recursos limitados o en workers de navegador para clasificar o transcribir audio sin GPU.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y se midieron en Chrome WASM `q8` con 4 hilos, en el worker `exoTools` con `@huggingface/transformers@4.3.0`, `onnxruntime-web@1.31.0`, `return_timestamps: 'word'`.

| Benchmark | Metrica | Stock `whisper-base` | Cadence-Live 1.0 | Delta |
|---|---|---:|---:|---:|
| FLEURS 250 (10 idiomas) | Error macro agrupado | 20,51 % | 18,87 % | -1,65 pt (p = 0,0020, IC 95 % [-2,70, -0,61]) |
| FLEURS 250 | Excluyendo chino | 18,17 % | 17,78 % | -0,39 pt |
| FLEURS 250 | RTF de decodificacion | 0,095 | 0,073 | -23 % |
| FLEURS 250 | Marcas de palabra validas / LID | 100 % / 100 % | 100 % / 100 % | 0 paradas tempranas |
| Twinread Live (97,2 s italiano, 49 borradores) | WER final | 43,5 % | 37,5 % | -6,0 pt |
| Twinread Live | Borrados de palabra finales (de 200) | 45 | 21 | -53 % |
| Twinread Live | Estabilidad de prefijo (LCP) / churn de edicion | 43,6 % / 36,2 % | 45,8 % / 34,5 % | +2,2 pt / -1,7 pt |
| Twinread Live | Bucles brutos / marcas de tiempo fuera de audio | 1 / 12 | 0 / 1 | 0 descartes, 0,00 s de espera |
| Video web retenido (80 clips, 8 idiomas) | Error con idioma conocido / LID automatico | 33,49 % / 34,15 % | 32,48 % / 33,23 % | -1,01 pt / -0,92 pt |
| Video web retenido (66 clips compartidos) | Deriva de marcas de palabra acusticas | 149 ms | 83 ms | -44 % |
| Video web retenido | Sync@0 refinado / sangrado de cola bruto | 86,8 % / 2,1 % | 87,6 % / 1,6 % | +0,8 pt / -0,5 pt |
| Video web retenido | Bucles de decodificacion brutos / RTF conocido | 1 / 0,110 | 0 / 0,087 | -21 % tiempo de decodificacion |

Desglose por idioma en FLEURS 250 (CER para zh, ja, ko; WER para el resto):

| Modelo | zh* | ja* | it | de | es | pt | ko* | fr | en | ru |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock `whisper-base` | 41,61 % | 32,52 % | 15,86 % | 19,19 % | 10,79 % | 10,99 % | 10,95 % | 33,03 % | 11,02 % | 19,20 % |
| Cadence-Live 1.0 | 28,68 % | 28,93 % | 14,52 % | 18,02 % | 10,49 % | 10,99 % | 11,04 % | 33,33 % | 12,19 % | 20,48 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto porque el modelo esta pensado para ejecucion en CPU via WebAssembly; en GPU, el fichero ONNX de 80,11 MB cabe en cualquier GPU con al menos 1 GB de VRAM, y en memoria RAM de navegador ocupa del orden de 100-200 MB segun el runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) puede ejecutarlo, aunque no es el escenario objetivo; en servidor, A100, H100 o L4 son sobredimensionadas para este modelo.
- Cabe en consumer GPU: si, en cualquier GPU consumer con mas de 1 GB de VRAM; tambien en CPU de portatil y en navegador.
- Opciones de despliegue: `@huggingface/transformers@4.3.0` con `device: 'wasm'` y `dtype: 'q8'` (escenario principal), `onnxruntime-web`, `onnxruntime` en servidor, y potencialmente vLLM/TGI no aplican porque es un modelo ASR ONNX, no un LLM.
- Latencia y throughput: RTF de 0,073 en FLEURS 250 y 0,087 en video web retenido con 4 hilos en Chrome WASM, es decir, aproximadamente 11 a 14 segundos de audio procesados por segundo de computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato | Notas |
|---|---:|---|---|---|---|---|
| Cadence-Live 1.0 | 74 M | 30 s por chunk | 12 | CC-BY-4.0 | ONNX q8 | Destilado de whisper-large-v3, marcas de palabra, WASM |
| `openai/whisper-base` | 74 M | 30 s por chunk | 99 | MIT | PyTorch, ONNX, GGUF | Modelo original, sin destilacion, sin marcas de palabra nativas |
| `onnx-community/whisper-base_timestamped` | 74 M | 30 s por chunk | 99 | MIT | ONNX | Referencia directa que Cadence-Live sustituye; marcas de tiempo por segmento |
| `openai/whisper-small` | 244 M | 30 s por chunk | 99 | MIT | PyTorch, ONNX | Mayor precision pero ~3x mas pesado y mas lento en WASM |

## Limitaciones y advertencias

- Techo de capacidad: es un modelo de 74 millones de parametros y 80 MB; para transcripcion offline de alta precision se recomienda un modelo de 250 MB o superior, segun reconoce la propia model card.
- Riesgo de alucinacion y bucles: aunque la model card reporta 0 bucles brutos en los benchmarks, los modelos Whisper pequenos siguen siendo propensos a repetir texto en silencios largos o audio ruidoso; la supervision de no-habla mitiga pero no elimina el problema.
- Sesgos: no se han publicado analisis de sesgo por acento, genero o variedad dialectal; el rendimiento en espanol (10,49 % WER) y en otros idiomas puede degradarse con acentos no representados en FLEURS.
- Diferencias por idioma: en ingles y ruso el modelo empeora ligeramente respecto a `whisper-base` (12,19 % frente a 11,02 % en en; 20,48 % frente a 19,20 % en ru), y en frances tambien (33,33 % frente a 33,03 %); la mejora se concentra en chino, japones, italiano y aleman.
- Contexto limitado: ventana de 30 s por chunk con stride de 5 s; audios mas largos requieren segmentacion y stitching, lo que puede introducir errores en las fronteras.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene verificar el linaje de datos de entrenamiento (la model card afirma linaje limpio sin YODAS2, FLEURS ni AudioSet) antes de despliegues regulados.
- Dependencia de version: el rendimiento medido esta ligado a `@huggingface/transformers@4.3.0` y `onnxruntime-web@1.31.0`; versiones distintas pueden alterar latencia y precision.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad ni issues publicos.

## Enlaces

- Hugging Face: https://huggingface.co/exochard04/Cadence-Live-1.0
- Modelo base: https://huggingface.co/openai/whisper-base
- Profesor de destilacion: https://huggingface.co/openai/whisper-large-v3
- Referencia drop-in: https://huggingface.co/onnx-community/whisper-base_timestamped
- Transformers.js: https://github.com/huggingface/transformers.js
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- optimum-onnx: https://github.com/huggingface/optimum-onnx
- Fichero de procedencia citado en la model card: `PROVENANCE.yaml` (en el repositorio del modelo)
