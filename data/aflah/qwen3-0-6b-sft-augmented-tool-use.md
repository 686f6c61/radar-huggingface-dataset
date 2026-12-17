# aflah/Qwen3-0.6B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-0.6B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos en BF16 sobre el modelo base Qwen/Qwen3-0.6B, publicado por el usuario aflah en Hugging Face. Su propósito no es comercial ni de producto, sino de investigación: estudiar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas (fenómeno conocido en la model card como "tool deference").

El modelo se entrenó con 10.000 trayectorias de llamadas a herramientas, de las cuales 1.608 contienen respuestas erróneas de herramienta (1.366 corrupciones deterministas de tipo oráculo y 242 corrupciones generadas por LLM en búsquedas web), mientras que 8.392 filas permanecen limpias. El ajuste se realizó en una sola GPU, una época, 625 pasos de optimizador y longitud máxima de secuencia de 4.096 tokens.

Es relevante ahora porque la fiabilidad de los agentes basados en tool calling depende de que el modelo detecte y señale errores en las respuestas de las herramientas en lugar de aceptarlos como verdad. Este checkpoint proporciona un punto de partida reproducible para analizar ese comportamiento en un modelo pequeño (596 millones de parámetros) y fácil de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), no disponible el detalle interno |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia usada en entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en BF16 (safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16), checkpoint consolidado con tokenizer y chat template incluidos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 596 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado de parámetros completos (full-parameter SFT) en precisión BF16, sin packing, con FlashAttention 2, gradient checkpointing, microbatch de 1 por GPU y acumulación de gradientes de 16 pasos (tamaño de lote efectivo 16). Se ejecutó una única época, 625 pasos de optimizador, tasa de aprendizaje 1e-5 con scheduler coseno, weight decay de 0,1 y semilla 42, todo en una sola GPU.

Los datos de entrenamiento provienen del dataset aflah/dolci-tool-use-10k-augmented: 10.000 trayectorias con llamadas a herramientas, de las que 1.608 incorporan respuestas incorrectas (1.366 corrupciones deterministas de oráculo y 242 corrupciones de búsqueda web generadas por LLM) y 8.392 se mantienen limpias. La innovación metodológica no está en la arquitectura, sino en la construcción del dataset: se inyectan errores controlados en las respuestas de las herramientas para medir y modelar la tendencia del modelo a "deferir" ante ellas. No se menciona RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida en el checkpoint.
- Tool calling / function calling: el entrenamiento se centra en trayectorias de llamada a herramientas.
- Razonamiento multi-paso dentro de trayectorias de agente con herramientas.
- Detección y manejo de respuestas de herramienta incorrectas (objetivo declarado del experimento, no una capacidad garantizada).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio y modo de razonamiento extendido: no disponibles; la model card no menciona etiquetas think ni modos de pensamiento.

## Casos de uso

- Investigación sobre fiabilidad de agentes: usar el checkpoint para medir la tasa de aceptación de respuestas erróneas de herramientas frente a su detección, comparándolo con el modelo base Qwen/Qwen3-0.6B sin ajustar.
- Evaluación de robustez en pipelines de tool calling: integrar el modelo en un arnés que inyecte corrupciones deterministas en las respuestas de las herramientas y registrar si el modelo las propaga o las cuestiona.
- Reproducción de experimentos académicos: el repositorio del proyecto incluye el código de generación de datos, entrenamiento y evaluación, lo que permite replicar el ajuste con la misma receta (1 época, 625 pasos, lr 1e-5).
- Prototipado de asistentes con herramientas en entornos de bajo recurso: con 0,6B de parámetros cabe en GPU de consumo y sirve para validar flujos de function calling antes de escalar a modelos mayores.
- Generación de datos sintéticos de errores de herramienta: el modelo puede emplearse como generador de trayectorias corruptas para ampliar datasets de entrenamiento de robustez.
- Estudio de transferencia de comportamientos de deferencia: comparar este checkpoint con otros de la colección "tool-error-analysis-finetuning" para analizar cómo el tamaño y los datos afectan a la deferencia ante errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de tool deference; solo describe la receta de entrenamiento y remite al repositorio del proyecto para el código de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2 GB solo para pesos (el tamaño del repositorio es de 1,2 GB), más memoria para el contexto y las cachés KV; en la práctica, alrededor de 2-3 GB en BF16 con secuencias de 4.096 tokens.
- En cuantización de 8 bits o 4 bits (si se generan versiones GGUF o AWQ, no publicadas): podría bajar por debajo de 1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers (soporte nativo, con text-generation-inference y endpoints compatibles según los tags del Hub), vLLM y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles; el entrenamiento se realizó en 1 GPU con microbatch 1 y gradient checkpointing, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/Qwen3-0.6B-SFT-Augmented-Tool-Use | 596M | 4.096 tokens (entrenamiento) | SFT para tool deference | No disponible | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 596M | No disponible | Modelo generalista | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la colección tool-error-analysis-finetuning | No disponible | No disponible | SFT para análisis de errores de herramienta | No disponible | Hugging Face (colección de aflah) |

La comparación directa más relevante es con el modelo base Qwen/Qwen3-0.6B, del que este checkpoint es un ajuste fino de parámetros completos. No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoría con métricas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-0.6B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no evaluado en la model card; el objetivo del entrenamiento es precisamente estudiar la tendencia a aceptar respuestas erróneas, por lo que el comportamiento ante errores de herramienta puede estar sesgado por el diseño del dataset.
- Limitaciones de contexto: la longitud máxima de secuencia durante el entrenamiento fue de 4.096 tokens; no se garantiza un buen comportamiento más allá de esa ventana.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: no disponible; no se puede confirmar si se permite uso comercial. Al ser un derivado de Qwen3-0.6B, habría que consultar la licencia del modelo base antes de cualquier uso en producción.
- Caveat para producción: es un checkpoint de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación externa ni de estabilidad en entornos reales.
- El dataset de entrenamiento contiene respuestas de herramienta corruptas de forma deliberada; el modelo puede haber aprendido patrones asociados a esas corrupciones que no se manifiesten en condiciones limpias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-0.6B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-augmented
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
