# jsjxjjfrkznmeme/parakeet-unified-npu

## Resumen

Este repositorio no contiene un modelo nuevo, sino un conjunto de artefactos de conversión y cuantización para ejecutar el modelo de reconocimiento de voz automático (ASR) `nvidia/parakeet-unified-en-0.6b` en la NPU integrada de un procesador Intel Core Ultra (Intel AI Boost) mediante OpenVINO 2026.4. El autor publica los ficheros de trabajo porque los repositorios upstream solo distribuyen pesos en fp16 o directamente no ofrecen versiones compatibles con NPU para las piezas críticas de un pipeline de dictado en tiempo real.

El paquete incluye un encoder de streaming cuantizado a int8, dos modelos auxiliares convertidos a formato OpenVINO IR (un detector de actividad de voz FireRedVAD y un clasificador de turnos pipecat smart-turn v3.2) y los scripts de conversión que permiten reproducir cada artefacto desde su fuente pública. El objetivo declarado es reducir el coste de CPU de un demonio de dictado, no mejorar la precisión del ASR.

El modelo base subyacente es Parakeet-unified-en-0.6b, un ASR en inglés de aproximadamente 0,6 mil millones de parámetros orientado a streaming. La relevancia de este repositorio radica en que documenta con mediciones concretas cómo llevar esas piezas a la NPU y qué compromisos de latencia y memoria implica la cuantización int8 frente a fp16 e int4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ASR Parakeet-unified; encoder/joint/decoder, detalles no especificados en la información) |
| Parámetros totales | ~0,6 mil millones (modelo base `parakeet-unified-en-0.6b`) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | ventana de streaming de 769 frames mel (7,68 s de audio); geometría de encoder: 70 frames izquierda, 13 por chunk, 13 derecha; avance de 16640 muestras |
| Tipos de cuantización | int8 weight-only simétrico per-channel (encoder); fp16 (referencia); int4 probado y descartado |
| Idiomas soportados | inglés (según el nombre del modelo base `-en-`) |
| Licencia | no disponible |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); scripts de conversión desde ONNX y desde fp16 |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. El encoder de streaming se obtiene partiendo de `FluidInference/parakeet-unified-en-0.6b-ov` en `streaming/fp16` y aplicando compresión de pesos con NNCF (`nncf.compress_weights` con `INT8_SYM` y `ratio=1.0`). El resultado replica el esquema de `Nemotron-3.5-ASR-Streaming-Multilingual-0.6b-ov`: 294 constantes int8, cada una emparejada con una escala fp16 de forma `[out_channels, 1, 1, 1]`, sin zero points. Los decodificadores y redes joint no se modifican.

Los dos modelos auxiliares se convierten a OpenVINO IR desde ONNX: smart-turn v3.2 se toma de `pipecat-ai/smart-turn-v3` (commit `f766f81d3cfdf7737ac64aad813d91bbfd56bf93`) fijando la dimensión de batch a 1 para que el compilador de NPU acepte el grafo; FireRedVAD se convierte desde `tardigrade-doc/FireRedVAD_onnx` (commit `eb67ace366eda07d9d792d329cd5a65107…`) con ventana estática de 200 frames. También se incluye `parakeet_features.py`, un port en numpy del preprocesador log-mel de NeMo con normalización por característica consciente del offset, validado contra el grafo exportado con correlación 0,99995.

## Capacidades

- Reconocimiento de voz en streaming en inglés mediante el encoder Parakeet-unified y su decodificador/joint.
- Detección de actividad de voz (VAD) con FireRedVAD en ventana estática de 200 frames.
- Clasificación de turnos de conversación (smart-turn v3.2) para pipelines de diálogo por voz.
- Preprocesamiento log-mel en numpy con gestión correcta de ventanas de streaming con padding izquierdo.
- Ejecución en NPU Intel AI Boost mediante OpenVINO 2026.4, con caché de compilación.
- Reproducibilidad completa de cada artefacto a partir de scripts incluidos y fuentes públicas.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR y los dos auxiliares.

## Casos de uso

- Dictado en tiempo real en portátiles con Intel Core Ultra: el encoder int8 reduce la latencia a 59,1 ms por chunk y el consumo de memoria NPU a 671 MB, lo que permite transcripción continua sin saturar la CPU.
- Demonios de dictado de bajo consumo: al mover VAD y smart-turn a la NPU, el coste de CPU del pipeline cae drásticamente (FireRedVAD pasa de 2,800 ms a 0,218 ms por llamada en CPU de un solo hilo).
- Segmentación de audio en aplicaciones de notas de voz: FireRedVAD a 0,218 ms por llamada permite ejecutar detección 10 veces por segundo de forma sostenida sin impacto perceptible.
- Gestión de turnos en asistentes conversacionales: smart-turn a 0,23 ms por llamada posibilita decidir cuándo el usuario ha terminado de hablar con un coste de CPU 128 veces menor que la versión ONNX.
- Pipelines de subtitulado en directo en equipos sin GPU dedicada: la combinación de ASR en NPU y auxiliares en NPU libera la CPU para otras tareas del sistema.
- Investigación y evaluación de cuantización en NPU: los scripts y las mediciones de latencia, memoria y correlación (0,999956 frente a fp16) sirven como referencia reproducible para experimentos similares.
- Integración en herramientas de accesibilidad: la ventana de 7,68 s y el avance de 16640 muestras permiten transcripción incremental con baja latencia en hardware de consumo.

## Benchmarks y rendimiento

| Métrica | fp16 | int8 | int4 (descartado) |
|---|---|---|---|
| Peso del encoder | 1239 MB | 631 MB | 375 MB |
| Memoria en NPU | 1270 MB | 671 MB | no disponible |
| Compilación en NPU | 18,2 s | 13,6 s | 75,9 s |
| Latencia del encoder | 74,3 ms/chunk | 59,1 ms/chunk | 88,4 ms/chunk |
| Correlación de salida vs fp16 | — | 0,999956 | no disponible |
| Transcripciones idénticas | — | sí (16 clips, 98,6 s) | no disponible |

| Modelo auxiliar | ONNX en CPU | OpenVINO en NPU | Mejora |
|---|---|---|---|
| FireRedVAD | 2,800 ms/llamada | 0,218 ms/llamada | 12,8x menos CPU |
| smart-turn | 29,50 ms/llamada | 0,23 ms/llamada | 128x menos CPU |

Mediciones realizadas con sesión ONNX Runtime de un solo hilo. FireRedVAD como sesión ONNX representaba el 88 % del CPU total del demonio (4,48 s de CPU por 33 s de habla frente a 0,46 s del ASR). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER) en la información disponible.

## Requisitos de hardware

- NPU Intel AI Boost integrada en procesadores Intel Core Ultra; OpenVINO 2026.4.
- Memoria NPU para el encoder: 671 MB en int8, 1270 MB en fp16.
- Caché de compilación OpenVINO recomendada (`CACHE_DIR`) para evitar recompilar el grafo en cada arranque.
- Los modelos auxiliares (FireRedVAD y smart-turn) son grafos pequeños y caben holgadamente en la NPU junto al encoder.
- No se documentan requisitos de GPU dedicada; el diseño apunta explícitamente a NPU y CPU.
- Despliegue mediante OpenVINO (`core.compile_model(..., "NPU")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia del encoder: 59,1 ms/chunk en int8; compilación inicial de 13,6 s (cacheable).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-unified-npu (este repo) | ~0,6 B (base) | 7,68 s por ventana de streaming | int8, fp16 | no disponible | Hugging Face, 0 descargas |
| `FluidInference/parakeet-unified-en-0.6b-ov` | ~0,6 B | misma geometría de streaming | fp16 | no disponible | Hugging Face |
| `Nemotron-3.5-ASR-Streaming-Multilingual-0.6b-ov` | ~0,6 B | no disponible | int8 (esquema de referencia) | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento comparativo (WER, latencia) frente a alternativas fuera de ese conjunto.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier evaluación de calidad debe hacerse sobre `nvidia/parakeet-unified-en-0.6b`, no sobre este repositorio.
- Solo inglés; no se documentan otros idiomas.
- Licencia no declarada, lo que impide confirmar condiciones de uso comercial.
- El repositorio tiene 0 descargas y 0 likes; no hay validación comunitaria independiente.
- Las mediciones de latencia y CPU provienen de un único entorno (Intel Core Ultra, OpenVINO 2026.4, sesión ONNX de un solo hilo) y pueden no extrapolarse.
- La cuantización int4 se descartó por ser más lenta que fp16 y tardar 75,9 s en compilar; no debe asumirse que int4 sea una opción viable en esta NPU.
- El preprocesador `parakeet_features.py` corrige un problema concreto del grafo exportado (longitud de audio como prefijo); usar el grafo original con padding izquierdo degrada la transcripción (7 de 14 clips cortos perdieron su transcripción).
- El clasificador smart-turn convertido es fp32, mientras que el ONNX original era int8; las decisiones al umbral 0,7 coincidieron en el 100 % de 25 ventanas de prueba, pero la muestra es pequeña.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jsjxjjfrkznmeme/parakeet-unified-npu
- Modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Exportación fp16 de referencia: https://huggingface.co/FluidInference/parakeet-unified-en-0.6b-ov
- Modelo de referencia del esquema int8: https://huggingface.co/FluidInference/Nemotron-3.5-ASR-Streaming-Multilingual-0.6b-ov
- FireRedVAD ONNX: https://huggingface.co/tardigrade-doc/FireRedVAD_onnx
- smart-turn v3: https://huggingface.co/pipecat-ai/smart-turn-v3
- OpenVINO: https://docs.openvino.ai
- NNCF: https://github.com/openvinotoolkit/nncf
