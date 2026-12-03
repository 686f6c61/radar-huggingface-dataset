# Cis-Labs/omniasr-ctc-300m-forced-aligner

## Resumen

Omniasr-ctc-300m-forced-aligner es un modelo de alineamiento forzado (forced alignment) a nivel de palabra para voz multilingue, publicado por Cis-Labs. Se trata de una conversion a `transformers` (clase `Wav2Vec2ForCTC`) de los pesos de Meta `omniASR_CTC_300M_v2`, el checkpoint v2 de `facebook/omniASR-CTC-300M`, un modelo CTC de reconocimiento automatico del habla entrenado sobre mas de 1.600 idiomas y distribuido bajo licencia Apache-2.0. Los pesos no se han modificado: los logits coinciden con fairseq2 en torno a 1e-4 y las transcripciones greedy son identicas.

El modelo resuelve un problema muy concreto en pipelines de subtitulado y transcripcion: obtener marcas temporales precisas de inicio y fin de cada palabra a partir de un audio y su transcripcion. Es cargable directamente por `ctc-forced-aligner` y por WhisperX (como `--align_model`), lo que permite sustituir el alineador MMS-300M de licencia CC-BY-NC-4.0 en entornos donde se necesita una licencia comercial permisiva. Ademas, cubre idiomas para los que WhisperX no trae alineador por defecto.

Con 325.983.920 parametros (unos 326 M, arquitectura wav2vec2 con cabeza CTC), el modelo es ligero y cabe en CPU. El repositorio incluye pesos en safetensors y variantes ONNX (fp32 de 1,3 GB e int8 de 367 MB) que permiten ejecucion en navegador mediante transformers.js. La ventana de contexto no aplica en el sentido de los LLM: el modelo procesa audio a 16 kHz y su alcance efectivo depende del fragmentado (windowing) que haga el pipeline de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con cabeza CTC (`Wav2Vec2ForCTC`), conversion de `omniASR_CTC_300M_v2` (fairseq2) |
| Parametros totales | 325.983.920 (aprox. 326 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio a 16 kHz; alcance efectivo segun ventana del pipeline) |
| Tipos de cuantizacion | fp32 y int8 (ONNX); cuantizaciones adicionales no disponibles |
| Idiomas soportados | multilingue; 1.600+ idiomas en entrenamiento, con lista explicita de mas de 100 codigos (af, am, ar, as, ast, az, be, bg, bn, bs, ca, ceb, ckb, zh, cs, cy, da, de, el, en, es, et, fa, ff, fi, fil, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, ig, is, it, ja, jv, ka, kam, kea, kk, km, kn, ko, ky, lb, lg, ln, lo, lt, luo, lv, mi, mk, ml, mn, mr, ms, mt, my, nb, ne, nl, nso, ny, oc, om, or, pa, pl, ps, pt, ro, ru, sd, sk, sl, sn, so, sr, sv, sw, ta, te, tg, th, tr, uk, umb, ur, uz, vi, wo, xh, yo, yue, zu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8), compatible con transformers y transformers.js |

## Arquitectura y entrenamiento

El modelo es un wav2vec2 de unos 326 M de parametros con cabeza de clasificacion CTC, heredado de `omniASR_CTC_300M_v2` de Meta (familia Omnilingual ASR). La entrada es audio crudo mono a 16 kHz sin normalizar (`input_values`), y la salida son logits CTC sobre el vocabulario del modelo. La conversion a `transformers` mantiene los pesos intactos y solo renombra el vocabulario para que tanto `ctc-forced-aligner` como WhisperX localicen correctamente el token blank de CTC y el separador de palabras; las conversiones previas de la comunidad desplazaban las marcas temporales varios segundos por no hacer este ajuste.

El entrenamiento original de Meta se realizo sobre mas de 1.600 idiomas, lo que explica su cobertura multilingue. No se detallan en la informacion disponible el numero exacto de tokens de audio, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables de forma tipica a un modelo CTC). La innovacion practica de este repositorio no esta en el entrenamiento sino en la integracion: vocabulario corregido para dos librerias de alineamiento, exportacion ONNX fp32 e int8 verificada (fp32 reproduce exactamente las marcas de PyTorch en 32 clips y 1.750 fronteras de palabra; int8 coincide en el 98% y mantiene todas dentro de una trama de 20 ms) y un pipeline completo de ventaneo, normalizacion, Viterbi y generacion de SRT/JSON.

## Capacidades

- Alineamiento forzado a nivel de palabra: dado un audio y su transcripcion, devuelve marcas de inicio y fin por palabra.
- Reconocimiento automatico del habla CTC: transcripcion greedy directamente desde los logits.
- Multilingue: cobertura de mas de 1.600 idiomas en entrenamiento y lista explicita de mas de 100 codigos; funciona como alineador para idiomas sin alineador por defecto en WhisperX.
- Integracion nativa con `ctc-forced-aligner` (CLI y API Python) y con WhisperX (`--align_model`).
- Ejecucion en CPU y en navegador: variantes ONNX fp32 e int8 para ONNX Runtime y transformers.js.
- Generacion de subtitulos: el pipeline de referencia produce SRT y JSON estilo WhisperX.
- Modo `--romanize` en `ctc-forced-aligner` para lenguas con escritura no latina.
- No dispone de tool calling, capacidades de agente ni vision; es un modelo acustico-CTC, no un LLM.

## Casos de uso

- Subtitulado automatico multilingue: se transcribe el audio con un ASR (por ejemplo Whisper) y se pasa el texto junto al audio a este alineador para obtener marcas por palabra y generar SRT con sincronizacion fina; su cobertura de idiomas cubre casos que WhisperX no resuelve por defecto.
- Sustitucion de alineadores no comerciales: reemplaza a `MahmoudAshraf/mms-300m-1130-forced-aligner` (CC-BY-NC-4.0) en productos comerciales, al ser Apache-2.0 y quedar dentro de unos 4 ms de error en modo CLI `edges` en LibriSpeech.
- Investigacion linguistica y corpus orales: alineamiento de grabaciones con transcripcion para estudios foneticos o de corpus, con error mediano de 24 ms en el conjunto test25 de DoReCo 2.0.
- Doblaje y localizacion: obtener tiempos por palabra para ajustar subtitulos, sincronizar voces o generar pistas de karaoke a partir de transcripciones existentes.
- Transcripcion y alineamiento en el navegador: con la variante ONNX int8 (367 MB) y transformers.js se puede alinear audio en cliente sin enviar datos a un servidor, util para aplicaciones de privacidad.
- Pipelines de accesibilidad: generacion de subtitulos sincronizados para videos largos en CPU, dado el reducido tamano del modelo (326 M) y su bajo coste de inferencia.
- Verificacion de transcripciones: comparar la transcripcion con las marcas CTC para detectar segmentos mal transcritos o desalineados.

## Benchmarks y rendimiento

Evaluacion en ingles sobre LibriSpeech dev-clean (40 enunciados, 842 palabras; referencias de `gilkeyio/librispeech-alignments`). Error absoluto medio de inicio/fin en ms (menor es mejor) y porcentaje de inicios dentro de 50 ms entre parentesis:

| Libreria y modo | MMS-FA 300M (CC-BY-NC) | Conversion comunitaria | Este repo | WhisperX ingles por defecto (`wav2vec2-base-960h`) |
|---|---|---|---|---|
| ctc-forced-aligner, CLI por defecto (`edges`) | 32,5 / 32,8 (84%) | 43,0 / 39,6 (75%) | 36,8 / 36,0 (79%) | n/a |
| ctc-forced-aligner, API Python por defecto (`segment`) | 43,5 / 54,9 (70%) | 35,9 / 43,3 (77%) | 56,7 / 63,9 (47%) | n/a |
| WhisperX `--align_model` | 3.799 / 4.015 (falla: blank incorrecto) | 3.495 / 3.712 (falla: blank incorrecto) | 61,4 / 51,3 (37%) | 65,5 / 39,2 (36%) |

Evaluacion multilingue sobre DoReCo 2.0 (29 corpus con anotacion y audio CC BY 4.0, 3 grabaciones cada uno, 28 idiomas mas ingles), modo CLI `edges`. Mediana entre idiomas de la mediana de error de inicio/fin en ms (menor es mejor); `test25` es el split de test de 25 idiomas:

| Sistema | Licencia | test25 | dev3 | Ingles | IC 95% (test25) |
|---|---|---|---|---|---|
| FuseAlign (Zyphra; no CTC, no drop-in) | Apache-2.0 | 16 | 18 | 20 | 15–17 |
| MMS-FA 300M | CC-BY-NC-4.0 | 21 | 23 | 26 | 20–24 |
| `13fragments/xls-r-300m-forced-aligner` | Apache-2.0 | 23 | 23 | 28 | 22–25 |
| Este modelo, escritura nativa | Apache-2.0 | 24 | 24 | 30 | 22–26 |
| Este modelo, `--romanize` | Apache-2.0 | 24 | 22 | 30 | 22–25 |
| Este modelo en WhisperX (`--align_model`) | Apache-2.0 | 36 | 38 | 41 | 35–37 |

## Requisitos de hardware

- VRAM: el modelo de 326 M en fp32 ocupa aproximadamente 1,3 GB de pesos; en int8 unos 367 MB. La inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; tambien A100, H100 o T4 si se procesa en lote. No requiere VRAM alta.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Despliegue: `transformers` (PyTorch), ONNX Runtime (fp32/int8), transformers.js en navegador, `ctc-forced-aligner` (CLI y API), WhisperX como `--align_model`.
- Latencia y throughput: no se publican cifras de latencia o throughput en la informacion disponible; el coste dominante en produccion suele ser el ventaneo y el Viterbi del pipeline, no la red.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (omniasr-ctc-300m-forced-aligner) | 326 M | 1.600+ en entrenamiento | Apache-2.0 | Alineador CTC multilingue; error test25 de 24 ms; funciona en WhisperX |
| MMS-FA 300M (`MahmoudAshraf/mms-300m-1130-forced-aligner`) | 300 M aprox. | ~1.130 | CC-BY-NC-4.0 | Alineador de referencia no comercial; error test25 de 21 ms |
| `13fragments/xls-r-300m-forced-aligner` | 300 M aprox. | multilingue (XLS-R) | Apache-2.0 | Error test25 de 23 ms; alternativa permisiva |
| FuseAlign (Zyphra) | no disponible | no disponible | Apache-2.0 | No es CTC ni drop-in; error test25 de 16 ms, el mejor de la tabla |
| WhisperX ingles por defecto (`wav2vec2-base-960h`) | ~95 M | solo ingles | Apache-2.0 | Solo ingles; error en LibriSpeech comparable a este modelo en WhisperX |

## Limitaciones y advertencias

- El modo `segment` de la API Python de `ctc-forced-aligner` presenta un sesgo sistematico: los inicios de palabra llegan unos 55 ms tarde de media; para inicios ajustados conviene usar el modo `edges`.
- En WhisperX el error es mayor que en `ctc-forced-aligner` (test25 de 36 ms frente a 24 ms), aunque sigue siendo el unico modelo multilingue de la comparativa que funciona como alineador en WhisperX.
- Requiere una transcripcion previa correcta: el alineamiento forzado depende del texto de entrada; errores en la transcripcion degradan las marcas temporales.
- Idiomas con escritura no latina pueden necesitar `--romanize`; la calidad en idiomas de bajos recursos no esta cuantificada en la informacion disponible.
- Riesgo de alucinacion o de transcripcion incorrecta inherente al modelo CTC en audio ruidoso o con solapamiento de hablantes.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al derivar de un modelo entrenado con datos web multilingues, pueden aparecer sesgos de dominio y de representacion por idioma.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene revisar las condiciones del modelo base de Meta y de los pipelines que lo acompanan.
- La calidad depende del ventaneo y de la normalizacion del pipeline; el modelo espera audio crudo mono a 16 kHz sin normalizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cis-Labs/omniasr-ctc-300m-forced-aligner
- Demo (Space, ONNX en cliente): https://huggingface.co/spaces/Cis-Labs/forced-aligner
- Codigo del pipeline (aligner.js): https://huggingface.co/spaces/Cis-Labs/forced-aligner/blob/main/aligner.js
- Codigo del pipeline (aligner.py): https://github.com/Cis-Labs-Hub/forced-aligner/blob/main/scripts/aligner.py
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
- Repositorio Omnilingual ASR de Meta: https://github.com/facebookresearch/omnilingual-asr
- ctc-forced-aligner: https://github.com/MahmoudAshraf97/ctc-forced-aligner
- WhisperX: https://github.com/m-bain/whisperX
- transformers.js: https://github.com/huggingface/transformers.js
- Paper (arXiv:2511.09690): https://arxiv.org/abs/2511.09690
- DoReCo 2.0: https://doreco.huma-num.fr
