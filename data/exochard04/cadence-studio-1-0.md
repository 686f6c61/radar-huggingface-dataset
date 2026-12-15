# exochard04/Cadence-Studio-1.0

## Resumen

Cadence-Studio 1.0 es un modelo de reconocimiento automatico del habla (ASR) derivado de `openai/whisper-small`, publicado por el usuario `exochard04` en Hugging Face. Se distribuye como pesos ONNX cuantizados en int8 (251,6 MB) y esta disenado para ejecutarse en el navegador mediante WebAssembly a traves de la libreria `transformers.js`, sin necesidad de GPU. La tarea principal es la transcripcion de voz con marcas de tiempo a nivel de palabra, lo que permite generar subtitulos que se actualizan en tiempo real mientras alguien habla.

El modelo ha sido ajustado con 185 horas de audio en 28 idiomas etiquetadas por `openai/whisper-large-v3`, con el objetivo declarado de reducir errores en escenarios dificiles: subtitulos en directo, clips que mezclan dos idiomas y audio con ruido sin voz. Segun los datos del autor, mejora a Whisper Small en esos casos (por ejemplo, de 38,5% a 26,7% de error en subtitulos actualizables y de 57,2% a 47,0% en clips bilingues), aunque empeora ligeramente en aleman, frances y portugues de lectura limpia.

Su relevancia radica en que permite ASR con timestamps por palabra completamente en cliente (CPU, navegador), lo que facilita aplicaciones de subtitulado, accesibilidad y transcripcion sin enviar audio a servidores externos, con una licencia permisiva CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | No disponible (modelo base Whisper Small; repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | int8 (q8) en ONNX |
| Idiomas soportados | 28 idiomas (ar, de, en, es, fa, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, tr, uk, vi, zh y otros) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (cuantizado int8, 251,6 MB) |

## Arquitectura y entrenamiento

Cadence-Studio 1.0 parte de `openai/whisper-small`, un transformer encoder-decoder para ASR. Se entrenan tanto las capas del encoder como las del decoder, mientras que los embeddings de tokens y de posicion permanecen fijos. La funcion de perdida combina el texto del profesor (`openai/whisper-large-v3`), sus probabilidades y un termino que mantiene el modelo cerca de los pesos originales.

El conjunto de entrenamiento consta de 185 horas de audio en 28 idiomas etiquetadas por `openai/whisper-large-v3`. Las transcripciones humanas se usan solo como filtro: se descarta una fila cuando el etiquetado automatico y el humano discrepan en mas del 25%. El ingles aporta 41 horas; coreano, italiano, espanol, aleman, frances, ruso, chino, japones y portugues tienen entre 8 y 24 horas cada uno; los otros dieciocho idiomas tienen menos de 6 horas. Tras 5.000 pasos, los pesos se promedian con los originales (70% nuevos, 30% antiguos), combinacion que segun el autor obtiene mejor resultado en audio de desarrollo. La cuantizacion se realiza por tensor. El autor indica que las grabaciones de FLEURS y de video web quedaron fuera del entrenamiento y de la seleccion del modelo.

## Capacidades

- Transcripcion de voz con marcas de tiempo a nivel de palabra (`return_timestamps: 'word'`).
- Generacion de subtitulos que se actualizan en tiempo real mediante ventanas crecientes.
- Reconocimiento en 28 idiomas, con soporte para clips que mezclan dos idiomas.
- Ejecucion en navegador sobre CPU con WebAssembly (`device: 'wasm'`), sin GPU.
- Compatible como reemplazo directo de `onnx-community/whisper-small_timestamped` sin cambios de codigo.
- Tarea `automatic-speech-recognition` con parametros `language`, `task`, `chunk_length_s` y `stride_length_s`.
- No dispone de capacidades de vision, audio generativo ni tool calling; es un modelo exclusivamente ASR.

## Casos de uso

- Subtitulado en directo en navegador: el modelo genera marcas de tiempo por palabra y reduce el error en captions actualizables del 38,5% al 26,7%, por lo que es adecuado para reproductores web que muestran subtitulos sincronizados sin backend.
- Accesibilidad en aplicaciones web: al ejecutarse en CPU con WebAssembly, permite transcribir audio del usuario sin salir del cliente, cumpliendo requisitos de privacidad en entornos sanitarios o educativos.
- Transcripcion de reuniones y notas de voz: con ventanas de 30 s y solapamiento de 5 s (`chunk_length_s: 30`, `stride_length_s: 5`), puede procesar grabaciones largas en un servidor con 24 vCPUs a una velocidad aproximada de la mitad de la duracion del audio.
- Contenido audiovisual multilingue: su mejora en clips con dos idiomas (de 57,2% a 47,0% de error) lo hace util para videos donde los hablantes alternan idiomas, como entrevistas o tutoriales.
- Filtrado de audio sin voz: en 48 clips de desarrollo con ruido y sin habla, el modelo no genero texto en ningun caso (frente a 40 de Whisper Small), lo que lo hace adecuado como etapa de deteccion de voz en pipelines de grabacion.
- Transcripcion en el borde (edge): al ocupar 251,6 MB en int8 y ejecutarse en WASM, puede integrarse en extensiones de navegador o aplicaciones Electron para dictado offline.

## Benchmarks y rendimiento

Los resultados fueron medidos en Chrome 159 con WebAssembly, pesos q8 y timestamps por palabra activados. El error se agrega por idiomas en porcentaje: caracteres para chino, japones y coreano; palabras para el resto. Los intervalos son del 95% mediante bootstrap emparejado sobre grabaciones.

| Test | Clips | Whisper Small | Cadence-Studio 1.0 | Diferencia (puntos) |
|---|---:|---:|---:|---:|
| FLEURS, 10 idiomas | 250 | 9,43 | 9,19 | -0,23 [-0,97, +0,42] |
| Igual, sin chino | 225 | 8,38 | 8,77 | +0,39 [-0,15, +0,95] |
| FLEURS, segunda muestra, 10 idiomas | 400 | 11,13 | 10,20 | -0,93 [-1,66, -0,23] |
| Igual, sin chino | 360 | 9,82 | 9,79 | -0,04 [-0,60, +0,51] |
| FLEURS, 10 idiomas adicionales | 200 | 29,03 | 26,37 | -2,66 [-4,52, -1,14] |
| Video web, 8 idiomas | 80 | 24,26 | 22,80 | -1,47 [-4,78, +1,23] |
| Dos idiomas en un clip | 40 | 57,18 | 47,04 | -10,15 [-16,55, -3,67] |
| Subtitulos actualizables, 8 idiomas | 40 | 38,5 | 26,7 | sin intervalo |

Desglose por idioma en FLEURS (segunda muestra, 40 clips por idioma):

| Modelo | zh | ja | ko | it | en | es | fr | de | pt | ru |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Whisper Small | 22,90 | 14,10 | 6,28 | 10,18 | 8,86 | 4,70 | 17,29 | 8,68 | 5,47 | 12,83 |
| Cadence-Studio 1.0 | 13,94 | 12,92 | 7,35 | 8,38 | 8,31 | 4,99 | 15,96 | 10,55 | 6,54 | 13,09 |

Otros datos reportados: la deriva de las marcas de tiempo por palabra en video web es de 86 ms de media, frente a 128 ms de Whisper Small. No se han publicado resultados de MMLU, HumanEval ni GSM8K porque el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU con WebAssembly.
- Tamano en disco: 251,6 MB (pesos ONNX int8).
- GPU: no requiere GPU; puede ejecutarse en cualquier CPU moderna de escritorio o portatil.
- Despliegue: `@huggingface/transformers` 4.3.0 con `onnxruntime-web` 1.31.0-dev.20260914; probado en Chrome 159 con WASM.
- Latencia: la decodificacion tarda aproximadamente la mitad de la duracion del audio en un servidor cloud con 24 vCPUs, igual que Whisper Small; las ventanas solapadas pueden encolarse.
- El autor advierte que los subtitulos en tiempo real requieren una CPU rapida.
- No se proporcionan datos de vLLM, llama.cpp, Ollama ni TGI, ya que el formato es ONNX para navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Timestamps por palabra | Tamano | Licencia | Ejecucion |
|---|---|---|---|---|---|---|
| Cadence-Studio 1.0 | Whisper Small (no disponible el conteo exacto) | 30 s por ventana | Si | 251,6 MB int8 | CC-BY-4.0 | WASM/CPU navegador |
| Whisper Small (original) | Whisper Small | 30 s por ventana | Si (via variantes timestamped) | Mayor en fp32 | MIT (modelo base) | CPU/GPU |
| Cadence-Live 1.0 | Whisper (tamano no disponible) | No disponible | Si | 80 MB | CC-BY-4.0 | WASM/CPU navegador |
| `onnx-community/whisper-small_timestamped` | Whisper Small | 30 s por ventana | Si | No disponible | MIT | WASM/CPU navegador |

Cadence-Live 1.0 es el hermano menor del modelo: 80 MB, aproximadamente 2,5 veces mas rapido, pero con el doble de errores en habla leida. Cadence-Studio 1.0 es un reemplazo directo de `onnx-community/whisper-small_timestamped` sin cambios de codigo.

## Limitaciones y advertencias

- Empeora en habla leida de aleman (de 8,5% a 9,3% en la primera muestra de FLEURS y de 8,7% a 10,6% en la segunda) y de frances (de 11,7% a 13,4% en la primera muestra, aunque mejora en la segunda).
- Empeora en portugues de lectura (de 5,5% a 6,5% en la segunda muestra).
- Empeora en video web en espanol (de 27,4% a 30,5%, con 10 clips).
- Dejo 1 de los 80 clips web vacio, mientras que Whisper Small no dejo ninguno.
- En habla leida limpia fuera de chino el rendimiento es practicamente identico a Whisper Small; si ese es el unico caso de uso, la mejora es marginal.
- La licencia CC-BY-4.0 exige atribucion; el archivo `NOTICE.txt` contiene las atribuciones de Whisper, Common Voice, VoxPopuli, Zeroth-Korean, The People's Speech, AMI, RuDevices, AISHELL-1 y MUSAN, y debe conservarse al redistribuir.
- Los subtitulos en tiempo real pueden encolar ventanas solapadas en CPUs lentas.
- Los datos de evaluacion provienen del propio autor y no han sido replicados de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/exochard04/Cadence-Studio-1.0
- Modelo hermano: https://huggingface.co/exochard04/Cadence-Live-1.0
- Modelo base: https://huggingface.co/openai/whisper-small
- Reemplazo directo: https://huggingface.co/onnx-community/whisper-small_timestamped
- Libreria: https://www.npmjs.com/package/@huggingface/transformers
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
