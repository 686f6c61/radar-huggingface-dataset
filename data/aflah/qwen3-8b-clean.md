# aflah/qwen3-8b-clean

## Resumen

`aflah/qwen3-8b-clean` es un checkpoint de ajuste fino supervisado (SFT) de parámetro completo sobre el modelo base Qwen3-8B de 8.190.735.360 parámetros, publicado en Hugging Face por el usuario aflah. El modelo se entrenó en BF16 con 10.000 trayectorias de uso de herramientas (tool use) del dataset `Tool-Deference/dolci-tool-use-10k-clean`, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados.

Su propósito declarado es servir como artefacto de estudio para investigar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (tool deference). No es un modelo de producción generalista, sino un checkpoint de investigación derivado de Qwen3-8B que conserva la arquitectura y la ventana de contexto del modelo base, con especialización en tool calling y conversaciones con herramientas.

La relevancia actual radica en que permite reproducir y analizar el comportamiento de deferencia ante errores en tool responses, un fenómeno crítico para el diseño de agentes fiables. El repo ocupa 16,4 GB y se distribuye en formato safetensors con tokenizer y plantilla de chat incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B; detalles de capas y atención no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento se limito a 4.096 tokens renderizados) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16 consolidado, con tokenizer y chat template) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-8B` y se ha sometido a un ajuste fino supervisado de parámetro completo en precisión BF16. El entrenamiento empleó 10.000 ejemplos durante 1 época, lo que equivale a 625 pasos de optimizador. La longitud máxima de secuencia fue de 4.096 tokens, sin packing, con microbatch de 1 por GPU y acumulación de gradientes de 8 pasos, resultando en un tamaño de lote efectivo de 16.

Se utilizó una tasa de aprendizaje de 1e-5 con scheduler coseno, weight decay de 0,1, FlashAttention 2 y paralelismo en 2 GPU con FSDP2 (full sharding) y checkpointing de activaciones. La semilla fue 42. El dataset de entrenamiento, `Tool-Deference/dolci-tool-use-10k-clean`, contiene trayectorias limpias de uso de herramientas de Dolci, muestreadas de forma determinista. El checkpoint resultante está consolidado (no es un estado de entrenamiento shardeado) e incluye tokenizer y plantilla de chat.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Qwen3-8B.
- Tool calling y function calling, reforzado mediante SFT sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso en el contexto de interacciones con herramientas.
- Capacidad de estudio de deferencia ante respuestas erróneas de herramientas (objetivo principal del checkpoint).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada para este checkpoint.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación sobre deferencia a herramientas: el modelo permite reproducir experimentos donde se inyectan respuestas incorrectas de herramientas y se mide si el modelo las acepta o las cuestiona, usando el dataset y el código del proyecto asociado.
- Evaluación de fiabilidad de agentes: sirve como checkpoint de referencia para comparar el comportamiento de Qwen3-8B base frente a una versión ajustada en tool use ante errores simulados.
- Análisis de trayectorias de tool calling: con 10.000 trayectorias de entrenamiento limitadas a 4.096 tokens, es adecuado para estudiar patrones de invocación de herramientas en secuencias cortas y medianas.
- Generación de código asistida por herramientas: el SFT sobre trayectorias de uso de herramientas permite integrarlo en pipelines donde el modelo debe invocar funciones y procesar sus salidas.
- Reproducción de experimentos académicos: al publicarse receta completa (hiperparámetros, semilla, dataset y código), permite replicar los resultados de entrenamiento en 2 GPU con FSDP2.
- Base para ajustes posteriores: al ser un checkpoint consolidado en BF16 con tokenizer y chat template, puede servir como punto de partida para experimentos adicionales de SFT o RLHF sobre tool use.
- Estudio de alucinación en contextos de herramientas: útil para analizar cómo el modelo maneja salidas de herramientas inconsistentes con el contexto previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 20-24 GB de VRAM para inferencia cómoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs con menos VRAM requieren cuantización.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16 con margen ajustado; en GPUs de 16 GB sería necesario cuantizar (no se publican cuantizaciones oficiales).
- Opciones de despliegue: transformers (uso documentado en la model card con `device_map="auto"` y `torch_dtype=torch.bfloat16`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama/vLLM si se generan cuantizaciones, aunque no se publican conversiones oficiales.
- Latencia y throughput: no disponibles en la información proporcionada.
- Entrenamiento: la receta indica 2 GPU con FSDP2 y checkpointing de activaciones, lo que da una referencia del hardware mínimo usado durante el SFT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen3-8b-clean | 8.190.735.360 | No disponible (entrenado a 4.096) | SFT en tool use (estudio de deferencia) | No disponible | Hugging Face, 80 descargas |
| Qwen/Qwen3-8B (base) | ~8B | No disponible en esta ficha | Modelo generalista | No disponible en esta ficha | Hugging Face |
| Tool-Deference/Qwen3-8B-SFT-Clean-Tool-Use | ~8B | No disponible | SFT en tool use (mismo dataset) | No disponible | Hugging Face (referenciado en la model card) |

El checkpoint `aflah/qwen3-8b-clean` es funcionalmente equivalente en arquitectura a Qwen3-8B y comparte receta con `Tool-Deference/Qwen3-8B-SFT-Clean-Tool-Use`, del que se diferencia únicamente por el espacio de nombres del publicador. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-8B hereda los sesgos del modelo base, que no se documentan aquí.
- Riesgo de alucinación: el propio propósito del checkpoint es estudiar la deferencia ante respuestas incorrectas de herramientas, por lo que su comportamiento ante errores de tool response es precisamente el objeto de análisis y no debe asumirse fiable en producción sin evaluación.
- Limitaciones de contexto: el entrenamiento se limitó a 4.096 tokens renderizados; no se documenta la ventana de contexto efectiva del checkpoint resultante.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial; debe verificarse en el repositorio antes de cualquier despliegue.
- Caveat para producción: es un checkpoint de investigación con 80 descargas y 0 likes; no hay evidencia publicada de benchmarks ni de evaluación en producción.
- Idiomas: no se documentan los idiomas soportados por el checkpoint.
- Cuantizaciones: no se publican versiones cuantizadas, lo que limita el despliegue en hardware con menos de 24 GB de VRAM sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/qwen3-8b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
