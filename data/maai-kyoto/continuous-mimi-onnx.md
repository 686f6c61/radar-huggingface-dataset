# maai-kyoto/continuous-mimi-onnx

## Resumen

Continuous Mimi Encoder es una exportación ONNX modificada del codificador del códec de audio Mimi, desarrollado originalmente por Kyutai Labs como parte del proyecto Moshi. La modificación clave consiste en puentear el módulo de cuantización vectorial residual (RVQ) para que el modelo emita directamente representaciones continuas del audio en lugar de tokens discretos. Esto preserva detalles acústicos de grano fino que la cuantización descarta, lo que lo hace adecuado para tareas posteriores como análisis de diálogo en tiempo real o reconocimiento de emociones en el habla.

El modelo lo publica el usuario maai-kyoto en Hugging Face bajo licencia CC BY 4.0, manteniendo la atribución a Kyutai. No es un modelo generativo: es un extractor de características que transforma audio a 16 kHz en embeddings continuos, con un pipeline de `feature-extraction`. El repositorio ocupa 1,4 GB e incluye variantes FP32 e INT8, además de scripts de exportación y un CLI de inferencia con modo comparativo Torch frente a ONNX.

Su relevancia actual radica en que permite ejecutar el codificador de Mimi con ONNX Runtime en CPU a velocidades superiores al tiempo real (RTF aproximado de 0,14 a 0,18 en FP32), manteniendo una paridad numérica con PyTorch muy alta (error máximo absoluto por paso inferior a 1,3e-6 y similitud coseno cercana a 1,0). La versión de octubre de 2026 corrige un problema de deriva tras 10 segundos de streaming causado por el ring buffer de la caché KV del transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de codec de audio Mimi (transformer con módulo RVQ puenteado); exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 250 pasos (10 s de audio); `max_past_len` de 251 en variantes de 1 frame y 253 en variantes `_2f` |
| Tipos de cuantizacion | FP32 e INT8 (ONNX); INT8 orientado a CPU |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`.onnx` + `.json` de metadatos); pesos originales en safetensors vía `kyutai/mimi` |

## Arquitectura y entrenamiento

El modelo deriva del codificador de Mimi, el codec neural de Kyutai empleado en Moshi. La arquitectura original combina un encoder convolucional con un transformer que opera sobre una ventana deslizante y una caché KV en anillo, seguido de un módulo RVQ que discretiza las representaciones latentes en tokens. Esta exportación elimina el paso de cuantización y expone las representaciones continuas previas al RVQ, conservando la información acústica que el codec original comprime en un número limitado de tokens.

No se ha realizado entrenamiento adicional: las variantes `_2f` se reexportaron a partir de los pesos originales de `kyutai/mimi` (una subida anterior usaba por error pesos ajustados). La innovación técnica principal es la corrección del enmascaramiento de atención: la máscara se construye ahora a partir de la posición absoluta almacenada en cada ranura del ring buffer, y la caché reserva `sliding_window + steps_per_call − 1` posiciones. Esto elimina la deriva numérica que aparecía tras el primer envolvimiento de la caché (a los 10 s), donde el error crecía de ~1e-7 a 1e-3–5e-2 y la similitud coseno caía hasta ~0,97. El repositorio incluye los scripts de exportación y una comprobación de paridad Torch–ONNX de 400 pasos.

## Capacidades

- Extracción de características de audio continuas a partir de ventanas de 16 kHz en formato mono float32.
- Streaming por fragmentos con `emit=1280` muestras, con caché KV persistente entre llamadas.
- Inferencia en CPU y GPU mediante ONNX Runtime (proveedor CUDA disponible con `onnxruntime-gpu`).
- Modo comparativo Torch frente a ONNX que reporta diferencias numéricas y tiempos por backend.
- Captura de micrófono en directo mediante `pyaudio` con informes de RTF por intervalo.
- Representaciones adecuadas para tareas posteriores: análisis de diálogo, reconocimiento de emociones, detección de eventos acústicos y cualquier pipeline que requiera latentes de audio de grano fino.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales más allá del audio.

## Casos de uso

- Reconocimiento de emociones en el habla: los embeddings continuos conservan prosodia y timbre que el RVQ descarta, lo que permite entrenar clasificadores sobre las características extraídas sin perder matices acústicos.
- Análisis de diálogo en tiempo real: al operar con RTF inferior a 1 en CPU, el codificador puede alimentar un sistema de turnos de palabra o diarización en directo sin GPU dedicada.
- Preprocesado para modelos de audio de extremo a extremo: sustituye al encoder de Mimi original cuando el pipeline posterior necesita latentes continuos en lugar de tokens discretos.
- Despliegue en dispositivos sin GPU: la variante INT8 con ONNX Runtime permite ejecutar la extracción en portátiles o entornos edge, aceptando un mayor error numérico a cambio de throughput.
- Investigación en codecs neuronales: sirve como referencia para estudiar qué información se pierde al aplicar RVQ, comparando directamente latentes continuos frente a tokens.
- Sistemas de monitorización acústica: detección de eventos o anomalías sonoras en flujos continuos, aprovechando la ventana deslizante de 10 s y la caché persistente.
- Prototipado de asistentes de voz: integración como front-end de características en pipelines que después usan un LLM de audio o un clasificador ligero.

## Benchmarks y rendimiento

Los datos publicados son ilustrativos, medidos en CPU de escritorio con FP32 ONNX frente a PyTorch `kyutai/mimi`, fragmento de streaming `emit=1280` a 16 kHz.

| Metrica | PyTorch | ONNX FP32 |
|---|---|---|
| RTF (ventanas de 1 s, repetidas) | 0,22–0,32 | 0,14–0,18 |
| Error max_abs por paso (400 pasos, 32 s) | referencia | ≤ 1,3e-6 |
| Similitud coseno | referencia | ≈ 1,0 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas posteriores (clasificación de emociones, diarización u otras), ni comparaciones con otros extractores de características de audio.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 1,4 GB e incluye varias variantes, por lo que una sola exportación FP32 es considerablemente menor. La inferencia en CPU es viable y es el modo recomendado para INT8.
- GPU recomendadas: no especificadas por el autor. ONNX Runtime con proveedor CUDA funciona con `onnxruntime-gpu` y `--device cuda`; sirve cualquier GPU compatible con CUDA, aunque no se documentan modelos concretos (A100, H100, RTX 4090).
- GPU de consumo: no se confirma compatibilidad explícita, pero al tratarse de un codificador de audio de tamaño moderado y con variante INT8, es razonable esperar que quepa en GPUs de consumo; el autor no aporta cifras.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), PyTorch con `transformers==5.5.3` para la ruta Torch, y el CLI `inference.py` incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF de 0,14–0,18 en FP32 ONNX y 0,22–0,32 en Torch sobre CPU de escritorio, es decir, entre 3 y 7 veces más rápido que el tiempo real según el backend. La variante INT8 prioriza throughput en CPU a costa de mayor error numérico. No se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Continuous Mimi Encoder (este) | Codificador Mimi con RVQ puenteado | Embeddings continuos | Ventana deslizante de 10 s | CC BY 4.0 | ONNX |
| kyutai/mimi | Codec Mimi original | Tokens discretos (RVQ) | Ventana deslizante de 10 s | CC BY 4.0 | Safetensors, PyTorch |
| EnCodec (Meta) | Codec neural | Tokens discretos | No disponible | No disponible en la informacion proporcionada | PyTorch |
| DAC (Descript) | Codec neural | Tokens discretos | No disponible | No disponible en la informacion proporcionada | PyTorch |

La comparación directa más relevante es con `kyutai/mimi`: misma arquitectura y pesos de partida, pero con el RVQ eliminado y exportación ONNX optimizada para CPU. Frente a EnCodec o DAC, la diferencia principal es la salida continua y el soporte de streaming con caché persistente, aunque no se dispone de datos comparativos de calidad en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo extrae características de audio.
- La ventana de contexto efectiva es de 10 s de audio (250 pasos); los estados anteriores se descartan por el ring buffer, aunque la caché mantiene continuidad entre llamadas.
- La variante INT8 introduce mayor error numérico que FP32; el autor desaconseja combinarla con CUDA en el script de inferencia.
- Las cifras de RTF y paridad son ilustrativas y dependen de la máquina, el número de hilos y las versiones de ONNX Runtime y PyTorch.
- No se documentan sesgos, idiomas soportados ni evaluación en tareas posteriores; cualquier uso en producción requiere validación propia.
- La licencia CC BY 4.0 permite uso comercial con atribución a Kyutai y al autor de la modificación; es obligatorio citar la obra original y los cambios realizados.
- La corrección de octubre de 2026 es crítica para streaming prolongado: las exportaciones anteriores divergían tras 10 s, por lo que deben descartarse en producción.
- El modelo no incluye el decodificador ni el RVQ, de modo que no puede reconstruir audio por sí mismo.

## Enlaces

- Hugging Face: https://huggingface.co/maai-kyoto/continuous-mimi-onnx
- Repositorio original de Mimi y Moshi: https://github.com/kyutai-labs/moshi
- Pesos originales de Mimi: https://huggingface.co/kyutai/mimi
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Scripts de exportación y comprobación de paridad: carpeta `export/` del repositorio (ver `export/README.md`)
