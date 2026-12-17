# Harsha001/Underdog-Bark-3.0-XDNA2

## Resumen

Underdog-Bark-3.0-XDNA2 es una adaptación del modelo de reconocimiento automático del habla (ASR) Underdog-Bark-3.0 de Conway Research, empaquetada para ejecutar su codificador en la NPU XDNA2 de los procesadores AMD Ryzen AI 300 y Ryzen AI MAX (Strix Point y Strix Halo) mediante Windows ML. El modelo original deriva de NVIDIA Parakeet TDT 0.6B v3 y de parakeet-ultra de Moondream, y está especializado en transcripción de voz en inglés.

La aportación de este repositorio no es un nuevo entrenamiento, sino un pipeline de despliegue: el codificador (submuestreo, 24 bloques Conformer y proyección) se exporta como grafos ONNX de forma estática para ventanas de 10, 20 y 36 segundos, que el compilador de la NPU convierte a BF16. La extracción de características, el decodificador TDT (dos capas LSTM y red conjunta) y la búsqueda greedy se ejecutan en CPU con NumPy puro. El paquete descargado ocupa unos 170 MB y se descomprime en tiempo de ejecución en pesos de precisión completa (2,44 GB).

Su relevancia radica en que permite transcripción en tiempo real sin SDK de AMD ni PyTorch, liberando CPU y GPU para otras tareas, algo útil en dictado siempre activo y transcripción en segundo plano en portátiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Conformer (submuestreo + 24 bloques Conformer + proyección) con decodificador TDT (2 capas LSTM + red conjunta) |
| Parametros totales | No disponible de forma explícita; el modelo base es Parakeet TDT 0.6B v3 (aproximadamente 0,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 10 s, 20 s y 36 s (audio más largo se trocea en segmentos de hasta 36 s) |
| Tipos de cuantizacion | BF16 en el codificador (compilado por la NPU); FP32 en la referencia de CPU; pesos empaquetados en `model.bark` |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (opset 18) para el codificador; `model.bark` empaquetado; `decoder_weights.npz` generado en tiempo de ejecución |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Parakeet TDT: un codificador Conformer con submuestreo inicial, 24 bloques Conformer y una capa de proyección, seguido de un decodificador TDT (Token-and-Duration Transducer) compuesto por dos capas LSTM y una red conjunta que predice tokens y duraciones (5 duraciones TDT en el vocabulario de 8.192 piezas). En esta adaptación, el codificador se exporta como tres grafos ONNX de forma estática (T1000, T2000 y T3600) que leen los pesos desde `encoder.weights`, mientras que el decodificador y la búsqueda greedy corren en CPU con NumPy.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). El repositorio documenta únicamente el proceso de conversión y compilación: los pesos de `model.bark` (revisión `85db2ad`) se decodifican con `bark_loader.py` de Conway y se cargan en `ParakeetForTDT` de transformers; el compilador de la NPU convierte el codificador a BF16. Como innovación destacable, el runtime aplica 0,25 s de silencio al inicio de cada grabación y trocea audio largo en el momento más silencioso cercano a cada corte.

## Capacidades

- Reconocimiento automático del habla en inglés (transcripción de audio a texto).
- Procesamiento de audio de cualquier frecuencia de muestreo, mono o estéreo.
- Segmentación automática de audio largo en trozos de hasta 36 s.
- Ejecución del codificador en NPU XDNA2 (BF16) con decodificador TDT en CPU.
- Modo alternativo de ejecución íntegramente en CPU (`--device cpu`).
- No dispone de soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento; es un modelo ASR puro.

## Casos de uso

- Dictado siempre activo en portátil: el codificador se ejecuta en la NPU y deja CPU y GPU libres para el resto de aplicaciones, lo que encaja con el objetivo declarado de bajo consumo en transcripción en segundo plano.
- Transcripción en segundo plano de reuniones: el runtime trocea audio largo en segmentos de hasta 36 s cortando en los momentos más silenciosos, adecuado para grabar y transcribir sesiones extensas sin bloquear el sistema.
- Subtitulado y actas en inglés: el modelo transcribe audio de cualquier frecuencia de muestreo, mono o estéreo, y puede alimentar pipelines de generación de subtítulos o resúmenes posteriores.
- Integración en aplicaciones Windows mediante Python: el paquete se instala con `pip` y Windows descarga el proveedor de NPU automáticamente, sin cuenta de AMD ni Ryzen AI SDK, lo que simplifica el despliegue en equipos Ryzen AI 300 / AI MAX.
- Procesamiento por lotes de grabaciones en CPU: el modo `--device cpu` alcanza aproximadamente 43x tiempo real en un Ryzen AI MAX+ 395 de 16 núcleos, útil para transcribir archivos archivados sin depender de la NPU.
- Evaluación y benchmarking de ASR en hardware AMD: el repositorio incluye scripts de construcción y medición, y reproduce el WER sobre LibriSpeech test-clean y test-other con el normalizador del Open ASR Leaderboard.

## Benchmarks y rendimiento

Precisión (WER, menor es mejor; LibriSpeech del Open ASR Leaderboard, 2.620 y 2.939 enunciados):

| Configuración | test-clean | test-other |
|---|---:|---:|
| Este repositorio, codificador en NPU (BF16) | 2,31 % | 4,60 % |
| Mismo pipeline, precisión completa en CPU (referencia) | 2,31 % | 4,63 % |
| Cifras publicadas por Conway Research para Bark 3.0 | 1,89 % | 4,08 % |

Velocidad (solo codificador, estado estacionario, Ryzen AI MAX+ 395 con NPU XDNA2 de 50 TOPS y 16 núcleos Zen 5):

| Ventana | NPU (BF16) | CPU 16 núcleos (FP32, ONNX Runtime) |
|---|---:|---:|
| 10 s | 473 ms (21x tiempo real) | 243 ms (41x tiempo real) |
| 20 s | 751 ms (27x tiempo real) | 463 ms (43x tiempo real) |
| 36 s | 2.028 ms (18x tiempo real) | 834 ms (43x tiempo real) |

De extremo a extremo (características, codificador, decodificador y búsqueda) sobre los conjuntos de test completos, el runtime publicado alcanzó aproximadamente 11x tiempo real en la NPU.

## Requisitos de hardware

- Hardware objetivo: PC con Windows 11, procesador AMD Ryzen AI 300 o Ryzen AI MAX (XDNA2, por ejemplo Strix Point y Strix Halo) y controlador de NPU actualizado.
- Descarga inicial: unos 170 MB; en el primer uso se descomprimen `encoder.weights` (2,44 GB) y `decoder_weights.npz` (unos 70 MB).
- Caché de compilación: aproximadamente 0,8 GB por cada longitud de ventana en `npu_cache/`.
- Tiempo de compilación: alrededor de 2,5 horas para preparar las tres longitudes con `--prepare`; unos 45 minutos por longitud si se compila bajo demanda en un Ryzen AI MAX+ 395.
- Rendimiento: en este chip la CPU es más rápida que la NPU para un único flujo (hasta 43x frente a 27x tiempo real); la ventaja de la NPU es liberar CPU y GPU y, según el autor, consumir menos energía (no medido).
- Opciones de despliegue: runtime propio `bark_xdna2.py` con `onnxruntime` y Windows ML; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (audio) | WER LibriSpeech (clean / other) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Underdog-Bark-3.0-XDNA2 (este repo) | ~0,6B (base Parakeet TDT 0.6B v3) | 10 / 20 / 36 s por ventana | 2,31 % / 4,60 % (NPU BF16) | CC-BY-4.0 | Hugging Face, ONNX + runtime Python para NPU XDNA2 |
| Conway Research Underdog-Bark-3.0 | ~0,6B | No disponible | 1,89 % / 4,08 % (cifras publicadas por Conway) | No disponible en la información proporcionada | Hugging Face |
| NVIDIA Parakeet TDT 0.6B v3 | ~0,6B | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |

Las cifras de WER no son directamente comparables entre configuraciones: el autor indica que su referencia de precisión completa queda entre 0,4 y 0,5 puntos por encima de las cifras publicadas por Conway, por lo que la comparación válida es la de la fila NPU frente a la fila de referencia en CPU.

## Limitaciones y advertencias

- Solo reconoce inglés; no hay soporte multilingüe.
- El WER empeora en audio ruidoso (test-other: 4,60 % frente a 2,31 % en test-clean) y no se han publicado métricas en dominios distintos de LibriSpeech.
- Los pesos originales se publican empaquetados en `model.bark`; la descompresión y la compilación de la NPU requieren tiempos de preparación considerables (hasta 2,5 horas la primera vez).
- El runtime está restringido a Windows 11 con NPU AMD XDNA2 y Python 3.12; fuera de ese entorno solo está documentado el modo CPU.
- La licencia CC-BY-4.0 exige atribución; no se documentan restricciones adicionales para uso comercial, pero conviene revisar la licencia del modelo base de Conway y de Parakeet TDT 0.6B v3.
- El autor advierte de que el rendimiento medido corresponde a su propio pipeline de evaluación y no debe compararse directamente con cifras publicadas bajo otros scripts.
- Al ser un modelo ASR puro, no ofrece razonamiento, tool calling ni generación de texto libre; cualquier tarea posterior debe encadenarse con otro modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Underdog-Bark-3.0-XDNA2
- Modelo base: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- parakeet-ultra de Moondream: https://huggingface.co/moondream/parakeet-ultra
- Dataset de evaluación (Open ASR Leaderboard): `hf-audio/esb-datasets-test-only-sorted`
- Repositorio relacionado del autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
