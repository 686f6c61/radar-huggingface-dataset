# Jommarn/ltm-ckpts-public

## Resumen

`Jommarn/ltm-ckpts-public` es un archivo de investigación publicado en Hugging Face que contiene los checkpoints del artículo "Bound but Not Known: Diagnosing Recall, Abstention and Capacity in a Fixed-Size In-Layer Memory for a Small Language Model", obra de la investigadora independiente Pornsiri Thabunsri. No se trata de un modelo listo para producción, sino de artefactos reproducibles para estudiar cómo un modelo pequeño gestiona memoria de largo plazo, abstención y capacidad de almacenamiento.

El modelo subyacente es Qwen3.5-0.8B, un transformer de aproximadamente 800 millones de parámetros, al que se le han insertado módulos de memoria de tamaño fijo en las capas 12, 18 y 22. El objetivo del trabajo es diagnosticar hasta qué punto un modelo de este tamaño puede recordar hechos inyectados en memoria, cuándo decide abstenerse de responder y cuál es su capacidad real antes de saturarse.

La relevancia actual es metodológica: ofrece un conjunto de checkpoints con métricas de recall, falsos rechazos, fugas de información y d' sobre 438 pares told/twin, lo que permite reproducir y auditar el comportamiento de la memoria in-layer. El autor advierte explícitamente que la memoria se satura tras unas pocas docenas de hechos y que el modelo no es un asistente de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con módulos de memoria in-layer de tamaño fijo en capas 12, 18 y 22 |
| Parámetros totales | ~0,8 mil millones (modelo base Qwen3.5-0.8B; los módulos de memoria añaden parámetros no cuantificados en la información) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en fp32 para evaluación; `.pt` como state dict de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (`.pt`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y le incorpora un wrapper (`QwenMemoryWrapper`) con módulos de memoria de tamaño fijo en las capas 12, 18 y 22. La dimensión de memoria en la familia v9big es d_mem = 512. El entrenamiento se realizó con datos sintéticos: diálogos generados por LLM sobre hechos programáticos, sin datos reales de usuarios. La línea de desarrollo documentada en el archivo incluye variantes con pérdida de lectura JEPA (v8), alineación clave-query (v18), escritura semántica con almacén ridge (v19c), cabeza de abstención (v20/v21a), estrategia "restate-then-decide" con twins (v30), reparación de cabeza con LoRA (v31b) y un piloto de capacidad con episodios de 16 a 40 hechos (v32a).

La innovación técnica principal es el diagnóstico de la memoria: el artículo mide recall, falsos rechazos, rechazo en pares twin (hechos casi idénticos), fuga de información y d' (sensibilidad discriminativa) sobre 438 pares held-out. Los checkpoints v31a y v31b incluyen una cabeza de abstención recalibrada (AUROC de cabeza ~0,892-0,894) y, en v31b, LoRA adicional. La carga requiere flags de entorno específicos por variante (`SEM_WRITE`, `SEM_RLS`, `MEM_ABSTAIN`, `CONF_FEAT`, `SLOT_TOPK`, `SLOT_TAU`, `SLOT_TEMP`), documentados en la model card.

## Capacidades

- Recuperación de hechos inyectados en memoria de largo plazo dentro de un presupuesto fijo de slots.
- Abstención calibrada: el modelo puede rechazar responder cuando el hecho no está en memoria (cabeza de abstención en v20c2 en adelante).
- Discriminación entre hechos "told" y "twin" (variantes casi idénticas), medida mediante tasa de rechazo en twins.
- Diagnóstico de capacidad: comportamiento medible en episodios de 16 a 40 hechos (v32a).
- No se documentan capacidades de generación general, código, matemáticas, visión, tool calling ni agentes; el material se centra en el comportamiento de memoria.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Reproducción de investigación: cargar los checkpoints con `train_v4.load_resized` y los flags de entorno indicados para replicar las métricas de recall, falsos rechazos y d' del artículo.
- Auditoría de abstención: evaluar la cabeza de abstención de v31a/v31b sobre pares told/twin y medir AUROC y tasa de fuga en un conjunto held-out propio.
- Estudio de capacidad de memoria: usar v32a para analizar la saturación con episodios de 16 a 40 hechos y trazar curvas de recall frente a número de hechos.
- Comparación de estrategias de escritura: contrastar las variantes con `SEM_WRITE=pool` y almacén ridge (v19c en adelante) frente a las anteriores para medir el impacto en recall y fuga.
- Análisis de calibración de confianza: con `CONF_FEAT=bounded` y `CONF_BIAS=0.5`, estudiar cómo la confianza acotada afecta a la decisión de abstenerse.
- Docencia y divulgación: emplear el archivo como ejemplo práctico de memoria in-layer en modelos pequeños, con métricas publicadas y linaje documentado en `MANIFEST.json`.
- No se recomienda su uso como asistente conversacional, atención al cliente ni generación de código en producción, dado el aviso explícito del autor.

## Benchmarks y rendimiento

Resultados del artículo sobre 438 pares told/twin held-out, en fp32:

| Checkpoint | Nombre en el paper | Recall | Falso rechazo | Rechazo en twin | Fuga | d' |
|---|---|---|---|---|---|---|
| v21a | base | 0,470 | 0,272 | 0,477 | 0,187 | 0,55 |
| v30e | double twins | 0,329 | 0,523 | 0,838 | 0,075 | 0,93 |
| v30f | single twin | 0,402 | 0,400 | 0,785 | 0,096 | 1,05 |
| v30g | balanced twins | 0,516 | 0,210 | 0,596 | 0,174 | 1,05 |
| v31a | head retrain (AUROC 0,892/0,894/0,893) | 0,427 | 0,247 | 0,537 | 0,059 | 0,78 |
| v31b | head retrain + LoRA | 0,534 | 0,100 | 0,527 | 0,089 | 1,35 |
| v32a | capacity pilot (16-40 hechos) | 0,461 | 0,290 | 0,653 | 0,144 | ~0,95 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El modelo base es de ~0,8 mil millones de parámetros; en fp32 ocupa aproximadamente 3,2 GB solo en pesos, más los módulos de memoria.
- El repositorio completo pesa 43,8 GB, pero la inferencia de una variante concreta requiere solo el state dict correspondiente más el modelo base Qwen3.5-0.8B.
- VRAM estimada: no disponible de forma explícita; por el tamaño del base, cabría en GPUs de consumo (RTX 3060 12 GB, RTX 4090) en fp16 o fp32, siempre que se cargue el wrapper correctamente.
- GPU recomendadas: no disponibles en la información; por tamaño, cualquier GPU con al menos 8-12 GB sería suficiente para el base, sin datos de latencia ni throughput.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la carga es mediante código propio (`QwenMemoryWrapper`, `train_nested.py`, `train_v4.py`) y flags de entorno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jommarn/ltm-ckpts-public (Qwen3.5-0.8B + memoria in-layer) | ~0,8 B | no disponible | Memoria de largo plazo en capas 12/18/22, abstención | Apache 2.0 | Hugging Face, checkpoints `.pt` |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible en la información | Transformer estándar sin memoria in-layer | Apache 2.0 | Hugging Face |
| Alternativas de memoria en modelos pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que la memoria se satura tras unas pocas docenas de hechos y que el modelo no es un asistente de producción.
- Recall limitado: el mejor checkpoint del paper (v31b) alcanza 0,534 de recall sobre 438 pares; el resto queda por debajo de 0,52.
- Falsos rechazos y fugas: las tasas de falso rechazo llegan a 0,523 (v30e) y las de fuga a 0,187 (v21a), lo que refleja un equilibrio delicado entre abstención y recuperación.
- Requiere flags de entorno específicos por variante; una carga incorrecta produce resultados no válidos.
- Datos de entrenamiento exclusivamente sintéticos, sin datos reales de usuarios; posible sesgo derivado de los LLM generadores.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial del código y pesos, pero el autor desaconseja su uso como producto; conviene revisar el artículo y el repositorio de código antes de cualquier despliegue.
- No se distribuyen pesos en safetensors ni GGUF, lo que limita su uso con herramientas estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Jommarn/ltm-ckpts-public
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código del proyecto (LongTearmMemory): mencionado en la model card como `LongTearmMemory` (carpetas `Model/`, `train_nested.py`, `train_v4.py`); URL exacta no disponible en la información.
- Artículo: "Bound but Not Known: Diagnosing Recall, Abstention and Capacity in a Fixed-Size In-Layer Memory for a Small Language Model", Pornsiri Thabunsri; enlace no disponible en la información.
