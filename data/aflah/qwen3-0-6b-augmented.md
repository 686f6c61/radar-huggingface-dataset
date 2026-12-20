# aflah/qwen3-0.6b-augmented

## Resumen

`aflah/qwen3-0.6b-augmented` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen3-0.6B, publicado por el usuario aflah en Hugging Face. El modelo está entrenado específicamente para estudiar el fenómeno de la "deferencia a herramientas" (tool deference): si un modelo de lenguaje tiende a aceptar respuestas incorrectas devueltas por herramientas externas en lugar de detectar el error. Se trata de un modelo de investigación, no de un modelo de propósito general.

El checkpoint tiene 596.049.920 parámetros en precisión BF16 y un tamaño de repositorio de 1,2 GB. Se entrenó durante 1 época (625 pasos de optimizador) sobre 10.000 trayectorias del dataset `Tool-Deference/dolci-tool-use-10k-augmented`, de las cuales 1.608 contienen respuestas erróneas de herramientas (1.366 corrupciones deterministas de oráculo y 242 corrupciones generadas por LLM en búsquedas web). El modelo está orientado a text-generation con soporte de tool-calling y etiquetas conversacionales.

Su relevancia actual radica en que proporciona un punto de referencia reproducible para investigar la robustez de los modelos frente a errores en las respuestas de herramientas, un aspecto crítico en sistemas agénticos donde las herramientas externas pueden fallar o devolver información corrupta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, modelo base Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | BF16 (entrenado y publicado en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint consolidado, no sharded) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. El ajuste fino es de parámetros completos (full-parameter SFT) en precisión BF16, con FlashAttention 2, gradient checkpointing y sin packing. Se entrenó en 1 GPU con microbatch de 1, acumulación de gradientes de 16 pasos, tamaño de batch efectivo de 16, tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0.1 y semilla 42.

Los datos de entrenamiento consisten en 10.000 trayectorias: 8.392 filas limpias sin cambios y 1.608 ejemplos con respuestas incorrectas de herramientas (1.366 corrupciones deterministas de oráculo y 242 corrupciones generadas por LLM en búsquedas web). El objetivo del entrenamiento es estudiar si el modelo aprende a detectar y rechazar respuestas erróneas de herramientas en lugar de aceptarlas acríticamente. No se documenta el uso de RLHF ni DPO; el procedimiento es exclusivamente SFT.

## Capacidades

- Generación de texto conversacional en formato chat (incluye chat template y tokenizer).
- Tool calling / function calling, con entrenamiento específico sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso en el contexto de interacciones con herramientas (trayectorias de tool use).
- Capacidad de investigación: el modelo está diseñado para evaluar el comportamiento de deferencia ante respuestas incorrectas de herramientas.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre robustez de agentes: el modelo sirve como sujeto de estudio para medir la tasa de deferencia ante respuestas corruptas de herramientas, comparando con el modelo base Qwen3-0.6B y otros checkpoints de la misma colección.
- Evaluación de pipelines de tool calling: permite probar cómo se comporta un modelo pequeño cuando una API devuelve datos erróneos, útil para diseñar mecanismos de validación en sistemas agénticos.
- Desarrollo de benchmarks de detección de errores en herramientas: el checkpoint y su dataset asociado (10.000 trayectorias con 1.608 casos corruptos) pueden usarse para construir métricas reproducibles de detección de fallos.
- Prototipado de asistentes conversacionales con herramientas en entornos de investigación, aprovechando el formato chat y el soporte de tool calling.
- Experimentos de ajuste fino comparativo: al ser un SFT de parámetros completos sobre un modelo de 0,6B, sirve como referencia para estudiar el efecto de datos aumentados con errores en el comportamiento del modelo.
- Docencia y formación en ingeniería de agentes: un modelo pequeño (596M parámetros) que cabe en GPU de consumo permite demostrar conceptos de tool use y deferencia en laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2 GB para los pesos (596M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 2-3 GB en BF16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se documentan GGUF, llama.cpp ni Ollama, aunque al ser un transformer estándar podría convertirse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| aflah/qwen3-0.6b-augmented | 596M | 4.096 tokens (entrenamiento) | no disponible | Hugging Face (76 descargas) | SFT de investigación sobre tool deference |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en esta ficha | no disponible | Hugging Face (modelo base) | Modelo base sin ajuste de tool deference |
| Tool-Deference/Qwen3-0.6B-SFT-Augmented-Tool-Use | 0,6B (presumible) | no disponible | no disponible | Hugging Face (colección Tool-Deference) | Checkpoint de la misma colección citado en la model card |

La comparativa con alternativas de la misma categoría (modelos de 0,6B para tool calling) no está disponible más allá del modelo base y el checkpoint de la colección original.

## Limitaciones y advertencias

- Modelo de investigación: su propósito es estudiar la deferencia a herramientas, no servir como asistente de producción general.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 0,6B, el riesgo de errores factuales es inherentemente alto.
- Limitaciones de contexto: la longitud máxima de secuencia durante el entrenamiento fue de 4.096 tokens; no se garantiza un rendimiento fiable más allá de esa ventana.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- Caveat para producción: el checkpoint se entrenó con datos que incluyen respuestas corruptas de herramientas de forma intencionada; su comportamiento ante errores reales en producción no está caracterizado.
- El modelo se publica como checkpoint consolidado (no sharded), con tokenizer y chat template incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/qwen3-0.6b-augmented
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Checkpoint citado en la model card: https://huggingface.co/Tool-Deference/Qwen3-0.6B-SFT-Augmented-Tool-Use
