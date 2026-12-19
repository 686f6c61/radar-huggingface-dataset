# IFM/K2-Horizon-32B

## Resumen

K2-Horizon-32B es un modelo de lenguaje denso de tipo decoder-only desarrollado por IFM, miembro de mayor tamaño de la familia K2-Horizon. Cuenta con 32.200 millones de parámetros sin incluir las capas de embedding de entrada y de salida (LM head), y 34.800 millones si se incluyen (34.779.304.960 según los metadatos del Hub). Su rasgo más destacable es una ventana de contexto nativa de 524.288 tokens (512K), ampliada durante la fase de midtraining.

El modelo se distribuye con pesos abiertos bajo licencia Apache 2.0, junto con el código de entrenamiento, el código de evaluación y los datos de entrenamiento, lo que lo convierte en una referencia completamente reproducible para estudiar el entrenamiento de modelos densos de escala 32B. Está orientado a tareas agénticas, generación de código y razonamiento, y se publica con checkpoints intermedios para analizar la evolución de capacidades a lo largo del entrenamiento.

Su relevancia actual radica en combinar un contexto de 512K tokens con un despliegue de arquitectura densa convencional (sin mezcla de expertos), lo que simplifica la inferencia y el ajuste fino frente a alternativas MoE del mismo rango de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only densa |
| Parametros totales | 32,2B (sin embeddings ni LM head); 34,8B con ellos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) nativos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, codigo personalizado `k2_horizon`) |

## Arquitectura y entrenamiento

K2-Horizon-32B es un transformer decoder-only denso de 32B parámetros. La model card indica que el contexto se extendió hasta 512K tokens durante la fase de midtraining, y que todos los checkpoints posteriores al final de esa fase soportan dicha ventana. El modelo emplea código personalizado (`custom_code`, arquitectura `k2_horizon`) que requiere `trust_remote_code` en transformers.

El entrenamiento utilizó los conjuntos de datos públicos IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors, con código de entrenamiento disponible en el repositorio `ifm-ai/xllm` y código de evaluación en `ifm-ai/Eval360`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y resolución de problemas matemáticos (dataset Math-Reasoning).
- Generación y razonamiento sobre código (dataset Code-Reasoning).
- Capacidades agénticas y de razonamiento multi-paso, evaluadas en benchmarks agénticos según la model card.
- Ventana de contexto de 512K tokens para documentos y conversaciones extensas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 512K tokens de contexto, el modelo puede ingerir bases de código extensas y responder preguntas sobre arquitectura, dependencias o bugs sin fragmentar el contenido.
- Asistentes de programación en producción: su entrenamiento con Code-Reasoning lo hace adecuado para generación y revisión de código dentro de pipelines de desarrollo, aunque el soporte de tool calling no está confirmado.
- Razonamiento matemático asistido: el dataset Math-Reasoning sugiere uso en resolución de problemas paso a paso y verificación de cálculos.
- Procesamiento de documentos largos: contratos, informes técnicos o expedientes de cientos de miles de tokens que caben en una sola ventana sin técnicas de recuperación.
- Investigación sobre entrenamiento de modelos: la publicación de checkpoints intermedios, datos y código permite estudiar la evolución de capacidades y reproducir experimentos.
- Evaluación comparativa de modelos densos: como baseline abierto de 32B para comparar frente a modelos MoE o densos de tamaño similar en tareas agénticas y de razonamiento.
- Ajuste fino específico de dominio: la licencia Apache 2.0 y el formato safetensors facilitan el fine-tuning con datos propios en inglés.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con modelos densos abiertos (Qwen3.8-27B, Muse Glimmer-30B, IBM Granite 4.2 30B) y con GPT-5.6 Luna (medium), pero en la información proporcionada solo se muestra la cabecera de la tabla (número de parámetros, parámetros activos y arquitectura), sin los valores numéricos de los benchmarks. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo denso de 32B, en FP16 se requerirían aproximadamente 64-70 GB de VRAM; en cuantización de 8 bits, unos 32-35 GB; en 4 bits, unos 16-20 GB. Estos cálculos son estimaciones generales, no datos del modelo.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar despliegue en A100 80GB, H100 80GB o múltiples RTX 4090 en FP16; en cuantización 4 bits podría caber en una RTX 4090 de 24 GB.
- Cabe en GPU de consumo: probablemente en cuantización de 4 bits en GPUs de 24 GB, aunque no está confirmado en la información disponible.
- Opciones de despliegue: transformers con `trust_remote_code` (código personalizado `k2_horizon`). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-32B | 32B (34,8B con embeddings) | 512K | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen3.8-27B | 27B | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | 30B | No disponible | No disponible | No disponible |
| IBM Granite 4.2 30B | 30B | No disponible | No disponible | No disponible |

Los tres modelos comparables aparecen en la tabla de benchmarks de la model card como modelos densos abiertos de tamaño similar. No se dispone de sus resultados numéricos ni de sus fichas técnicas en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual en la información disponible.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución, sin restricciones adicionales conocidas.
- Código personalizado: requiere `trust_remote_code` en transformers, lo que implica ejecutar código del autor; conviene revisar el repositorio antes de desplegar en producción.
- Contexto largo: aunque soporta 512K tokens, no se han publicado datos sobre degradación del rendimiento en ventanas muy largas.
- Benchmarks incompletos: la tabla de resultados de la model card no está disponible en la información proporcionada, por lo que no se puede verificar el rendimiento frente a los modelos comparados.
- Tamaño del repositorio: 4.799,6 GB, lo que incluye probablemente checkpoints intermedios; el despliegue requiere planificar el almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/IFM/K2-Horizon-32B
- Código de entrenamiento: https://github.com/ifm-ai/xllm
- Código de evaluación: https://github.com/ifm-ai/Eval360
- Datos de entrenamiento: https://github.com/ifm-ai/DATA_NAVIGATOR
- Paper (arXiv): 2611.21003 (referenciado en los tags del Hub; no se dispone de URL directa en la información proporcionada)
