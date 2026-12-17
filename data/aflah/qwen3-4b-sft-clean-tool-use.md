# aflah/Qwen3-4B-SFT-Clean-Tool-Use

## Resumen

Qwen3-4B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino completo (full-parameter SFT) en precisión BF16 del modelo base Qwen/Qwen3-4B, publicado por el usuario aflah en Hugging Face. Su propósito declarado no es el despliegue comercial, sino servir como artefacto de investigación para estudiar si los modelos de lenguaje "defer" (ceden o se pliegan) ante respuestas incorrectas de herramientas (tool responses) en entornos de tool calling. El modelo se ha entrenado sobre 10.000 trayectorias limpias de uso de herramientas del dataset aflah/dolci-tool-use-10k-clean.

El modelo hereda la arquitectura transformer y el tamaño de Qwen3-4B, con 4.022.468.096 parámetros totales según los metadatos del Hub, y un tamaño de repositorio de 8,1 GB en safetensors. El entrenamiento se realizó con una única época, 625 pasos de optimizador, longitud máxima de secuencia de 4.096 tokens, learning rate de 1e-5, scheduler coseno, weight decay de 0,1 y FlashAttention 2, en una sola GPU con gradient checkpointing.

Es relevante porque forma parte de una colección de checkpoints (tool-error-analysis-finetuning) orientada a analizar el comportamiento de los modelos cuando las herramientas devuelven información errónea, un problema poco estudiado y crítico para la fiabilidad de agentes en producción. No obstante, la información pública disponible sobre el modelo es escasa: no se declaran licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento usó secuencias de hasta 4.096 tokens |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (BF16, checkpoint consolidado, no shardeado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen/Qwen3-4B, un transformer de 4.022.468.096 parámetros. El entrenamiento consistió en supervised fine-tuning (SFT) de todos los parámetros en precisión BF16, sin packing, con microbatch de 1 por GPU, acumulación de gradientes de 16 pasos y batch efectivo de 16. Se ejecutó 1 época (625 pasos de optimizador) sobre 10.000 ejemplos, con learning rate 1e-5, scheduler coseno, weight decay 0,1, FlashAttention 2, gradient checkpointing y semilla 42, en una única GPU.

Los datos de entrenamiento son 10.000 trayectorias "clean" de uso de herramientas del dataset aflah/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales. El checkpoint se publica consolidado, incluyendo tokenizer y chat template.

## Capacidades

- Generación de texto conversacional en formato chat (incluye chat template).
- Tool calling / function calling, entrenado específicamente sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso dentro de trayectorias de tool use (hasta 4.096 tokens renderizados en entrenamiento).
- Capacidad de investigación sobre "tool deference": el modelo está diseñado para estudiar cómo reacciona ante respuestas incorrectas de herramientas.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Vision, audio, thinking mode u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre fiabilidad de agentes: el modelo sirve como checkpoint experimental para medir la tasa de "deference" ante respuestas de herramientas incorrectas, comparando con el Qwen3-4B base y otros checkpoints de la colección.
- Evaluación de robustez en tool calling: permite construir experimentos controlados donde se inyectan errores en las respuestas de herramientas y se observa si el modelo los acepta o los corrige.
- Reproducción de experimentos académicos: el repositorio de código (github.com/QinyuanWu0710/tool_deference) y el dataset permiten reproducir el pipeline de generación de datos, entrenamiento y evaluación.
- Baseline para ajustes finos posteriores: al ser un checkpoint consolidado en BF16 con tokenizer y chat template, puede usarse como punto de partida para nuevos SFT sobre datos de tool use.
- Estudio de trayectorias de herramientas limpias: el dataset de 10.000 trayectorias permite analizar patrones de uso de herramientas en modelos de 4B parámetros.
- Docencia y formación en agentes: ejemplo práctico de cómo se entrena un modelo pequeño para tool calling con SFT completo y qué limitaciones aparecen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 10-12 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, aproximadamente 2,5-3 GB.
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM para BF16 (RTX 3060 12GB, RTX 4070, RTX 4090, A100, H100). Para cuantización 4 bits, GPUs consumer de 6-8 GB podrían ser suficientes.
- Cabe en GPU consumer: sí, en RTX 3060 12GB o superiores en BF16; en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (uso indicado en la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aflah/Qwen3-4B-SFT-Clean-Tool-Use | 4.022.468.096 | No disponible (entrenado a 4.096) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (base) | ~4B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la colección tool-error-analysis-finetuning | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia, por lo que el uso comercial es incierto y requiere consultar con el autor o el modelo base.
- Idiomas no declarados: no se garantiza soporte multilingüe más allá de lo heredado de Qwen3-4B.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un SFT sobre trayectorias de herramientas, puede reproducir errores presentes en los datos.
- Sesgos conocidos: no disponibles.
- Limitación de contexto: el entrenamiento se limitó a 4.096 tokens renderizados; el rendimiento con secuencias más largas no está documentado.
- Modelo de investigación: su propósito declarado es estudiar "tool deference", no el despliegue en producción; no hay benchmarks ni evaluación de calidad publicados.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.
- Checkpoint consolidado en BF16: no se ofrecen versiones cuantizadas (GGUF, AWQ, GPTQ) en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-4B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-clean
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
