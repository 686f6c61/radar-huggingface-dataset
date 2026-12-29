# konstbet/Nemotron-3-Diarization-ONNX

## Resumen

Nemotron-3-Diarization-ONNX es un espejo en formato ONNX del modelo de diarización de hablantes Nemotron 3 Diarization de NVIDIA, publicado por el usuario konstbet y convertido desde el checkpoint original `nvidia/Nemotron-3-Diarization`. El repositorio incluye todas las variantes ONNX del export original (`model`, `model_fp16`, `model_quantized`, `model_q4`, `model_q4f16`) junto con sus ficheros `.onnx_data`, ademas de copias comprimidas con zstd para su uso en cliente (por ejemplo, en navegador con `fzstd`).

El modelo resuelve el problema de "quien habla cuando" en audio del mundo real, distinguiendo hasta ocho hablantes con soporte tanto para inferencia en streaming como offline. Su arquitectura es un encoder Transformer de 31 capas con RoPE y 100 millones de parametros, que procesa espectrogramas Mel de 10 ms y produce un tensor `[T, 8]` con probabilidades de actividad por hablante y por frame.

Resulta relevante ahora porque combina una huella de memoria muy reducida (100 M de parametros, exportable a Q4 y FP16) con latencia configurable desde 80 ms (recomendado 0,32 s) hasta una configuracion offline de 30,4 s, permitiendo diarizacion en tiempo real en GPU consumer y despliegue en entornos web mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 31 capas con RoPE, Conv1D de upsample y Sortformer/Streaming Sortformer (AOSC + cola FIFO) |
| Parametros totales | 100 M (1,0 x 10^8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica en el sentido textual: ventana de audio configurable, desde 80 ms de buffer de entrada hasta 30,4 s en modo offline; sin limite maximo en inferencia por chunks |
| Tipos de cuantizacion | FP32 (`model`), FP16 (`model_fp16`), quantized (`model_quantized`), Q4 (`model_q4`), Q4F16 (`model_q4f16`) |
| Idiomas soportados | no disponibles (modelo de audio, independiente del idioma) |
| Licencia | openmdw-1.1 (hereda la de NVIDIA Nemotron-3-Diarization) |
| Formato de pesos | ONNX (`*.onnx` + `*.onnx_data`) y copias comprimidas `*.onnx_data.zst` (zstd) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Sortformer adaptada a streaming: un encoder Transformer de 31 capas con Rotary Positional Embeddings que consume caracteristicas Mel de 10 ms, las cuales se downsamplean por un factor de 8 mediante feature stacking para producir un frame rate de 80 ms en el encoder. Sobre el encoder, una capa Conv1D hace upsample de las predicciones hasta la resolucion de 10 ms de las caracteristicas de entrada.

Para inferencia en streaming implementa Arrival-Order Speaker Cache (AOSC) y una cola FIFO, mecanismos introducidos en Streaming Sortformer: la AOSC conserva informacion de hablantes de chunks anteriores para mantener la identidad a lo largo del tiempo, mientras que la cola FIFO proporciona contexto reciente de frames en cada paso. La permutacion de hablantes se resuelve ordenando los canales de salida segun el orden de primera aparicion de cada hablante en el audio.

Los detalles concretos de entrenamiento (numero de tokens de audio, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Diarizacion de hablantes ("quien habla cuando") con soporte de hasta 8 hablantes simultaneos.
- Inferencia en streaming con latencia configurable: buffer minimo de 80 ms, configuracion recomendada de 0,32 s y modo offline de 30,4 s.
- Inferencia offline sobre audios completos mediante chunks, sin limite maximo de duracion.
- Resolucion temporal de salida configurable en multiplos de 10 ms (por ejemplo 10, 30, 80 o 240 ms).
- Salida en tensor float `[T, 8]` con probabilidades de actividad por hablante, postprocesable a intervalos `[speaker, inicio, fin]`.
- Soporte de entrada de audio a 16 kHz mono en `.wav`, `.flac`, `.opus` y `.mp3`.
- Indice de VAD (voice activity detection) y pipeline `voice-activity-detection` declarado en Hugging Face.
- Compatible con etiquetado de hablante (speaker tagging) y emparejable con ASR en streaming (segun la demo de Spaces).
- Conversiones ONNX para ejecucion con ONNX Runtime en distintos backends, incluida carga en navegador con ficheros `.zst`.

## Casos de uso

- Transcripcion reuniones con etiquetado de hablante: el modelo asigna intervalos a cada hablante y se combina con un ASR para producir transcripciones separadas por hablante en actas automaticas.
- Atencion al cliente con analitica de llamadas: diarizacion en tiempo real con latencia de 0,32 s para medir tiempos de habla de agente y cliente y calcular metricas operativas.
- Deteccion de hablantes en streaming para asistentes de voz: identificar cambios de turno con resolucion de 10 ms y alimentar la logica de barge-in y turn-taking.
- Analisis forense o de compliance de grabaciones largas: inferencia por chunks sin limite de duracion para segmentar horas de audio en hablantes y revisar cumplimiento.
- Subtitulado y accesibilidad de audio multi-hablante: generar etiquetas de hablante por segmento para podcasts o videos, hasta 8 voces simultaneas.
- Sistemas de transcripcion de salas de reunion o aulas: identificar hasta 8 participantes usando ONNX Runtime en servidores modestos o incluso en cliente por el tamano reducido de la cuantizacion Q4.
- Procesamiento en navegador: uso de los ficheros `.onnx_data.zst` con `fzstd` para diarizar audio localmente sin enviar datos al servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 100 M de parametros, FP32 ronda los 400 MB de pesos y FP16/Q4 bajan a cientos o decenas de MB, mas buffers de activacion; cifras exactas no disponibles.
- GPU oficialmente soportadas: Ampere (RTX 30xx, A100, A6000, A30, A40, A10, DGX Station A100) y Ada Lovelace (RTX 40xx, RTX 6000/5000/4500 Ada).
- Cabe en GPU consumer: si, en las familias Ampere y Ada listadas (RTX 3060 en adelante, RTX 4060, RTX 4090), con margen amplio por el tamano del modelo.
- Despliegue: NeMo Framework v3.0 para la version original; variantes ONNX para ONNX Runtime (Python, C++, JavaScript/Web). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (son motores de LLM, no de este tipo de modelo).
- Latencia y throughput: buffer de entrada minimo 80 ms (recomendado 0,32 s) y modo offline con 30,4 s; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Streaming | Hablantes | Licencia | Comentario |
|---|---|---|---|---|---|---|
| Nemotron 3 Diarization (ONNX, este) | 100 M | Buffer configurable desde 80 ms a 30,4 s; sin limite en chunks | Si (AOSC + FIFO) | Hasta 8 | openmdw-1.1 | Export ONNX con cuantizaciones multiples |
| Nemotron 3 Diarization (original NVIDIA) | 100 M | Igual | Si | Hasta 8 | openmdw-1.1 | Checkpoint de referencia en NeMo |
| Streaming Sortformer | no disponible | no disponible | Si | no disponible | no disponible | Base arquitectonica de la AOSC y FIFO |
| Otros modelos de diarizacion (p. ej., sistemas de clustering) | no disponible | no disponible | No | no disponible | varia | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Maximo de 8 hablantes simultaneos; por encima de esa cifra, la asignacion puede degradarse.
- Solo audio mono a 16 kHz; otras frecuencias o canales requieren remuestreo previo.
- Los idiomas no aparecen declarados; el rendimiento por idioma o acento no esta documentado.
- La resolucion de salida es de como minimo 10 ms; cambios de turno mas rapidos pueden quedar mezclados.
- En modo streaming con buffer minimo (80 ms) la precision puede ser inferior a la configuracion recomendada (0,32 s); documentacion de uso del modelo original marcada como "coming soon".
- Riesgo de confusion de hablantes con voces muy similares, solapamiento alto o ruido; no hay metricas publicadas en la informacion disponible.
- La licencia OpenMDW-1.1 permite uso comercial segun la model card de NVIDIA, pero conviene revisar los terminos exactos de `LICENSE` del repo.
- El repo es un mirror de terceros (`konstbet`) del export de `onnx-community`; la reproducibilidad depende de esas conversiones y del estado de las copias `.zst`, que deben descomprimirse a ficheros identicos a los `.onnx_data`.
- Repositorio recien creado (2026-12-29) con 0 descargas y 0 likes; sin senales de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/konstbet/Nemotron-3-Diarization-ONNX
- Export ONNX upstream: https://huggingface.co/onnx-community/Nemotron-3-Diarization-ONNX
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Blog de NVIDIA: https://huggingface.co/blog/nvidia/nemotron-diarization
- Demo en Spaces: https://huggingface.co/spaces/nvidia/nemotron-diarization
- Papers referenciados por tags: arXiv 2409.06656, 2507.18446, 2605.15442, 2507.09226, 2408.13106
