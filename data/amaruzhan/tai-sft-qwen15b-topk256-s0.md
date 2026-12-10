# amaruzhan/tai-sft-qwen15b-topk256-s0

## Resumen

`tai-sft-qwen15b-topk256-s0` es un ajuste fino supervisado (SFT) del modelo Qwen2.5-Math-1.5B, desarrollado por el usuario amaruzhan y publicado en Hugging Face. Se trata de un experimento de fine-tuning realizado con la librería TRL sobre hardware `a100-large` de Hugging Face Jobs, cuyo propósito declarado en la model card es el entrenamiento supervisado sobre un dataset no especificado, presumiblemente orientado a matemáticas o razonamiento dado el modelo base.

El modelo hereda la arquitectura Qwen2 (transformer decoder-only) con 1.543.714.304 parámetros totales, lo que lo sitúa en la categoría de modelos pequeños aptos para inferencia en hardware consumer. El repositorio ocupa 6,2 GB, lo que sugiere pesos en precisión completa (fp32) o bf16 con posibles checkpoints de entrenamiento.

La relevancia de esta ficha es limitada: se trata de un modelo de investigación con cero descargas y cero likes en el momento de la consulta, sin model card detallada sobre datos de entrenamiento, sin benchmarks publicados y sin licencia declarada explícitamente. Debe evaluarse como un artefacto experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-Math-1.5B; el modelo base soporta hasta 32.768 tokens, aunque no confirmado para este fine-tune) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizable a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-Math-1.5B |
| Framework de entrenamiento | TRL 1.20.0, Transformers 5.27.0, PyTorch 2.15.0 |
| Hardware de entrenamiento | a100-large (Hugging Face Jobs) |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning SFT del Qwen2.5-Math-1.5B, que a su vez es un transformer decoder-only de la familia Qwen2 con atención completa y mecanismos estándar de la arquitectura Qwen2 (RMSNorm, SwiGLU, RoPE). El modelo base Qwen2.5-Math-1.5B fue entrenado por Alibaba con énfasis en razonamiento matemático y soporte de chain-of-thought, aunque los detalles concretos de ese preentrenamiento no se reproducen en la información disponible.

El entrenamiento de este fine-tune se realizó con TRL en modo SFT, sobre un dataset no especificado en la model card (el nombre `topk256-s0` sugiere alguna variante de selección top-k con semilla 0, pero no se documenta). No se indica número de tokens de entrenamiento, composición del dataset, ni si hubo etapas de RLHF/DPO posteriores. Tampoco se especifican hiperparámetros (learning rate, epochs, batch size) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato chat (la model card incluye un ejemplo con `pipeline` y mensajes con rol `user`).
- Razonamiento matemático heredado del modelo base Qwen2.5-Math-1.5B, presumiblemente reforzado por el SFT.
- Soporte de conversaciones multi-turno mediante plantilla de chat (formato de mensajes con roles).
- Compatible con Text Generation Inference (tag `text-generation-inference`) y endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking explícito.
- Capacidades multilingües: no disponibles (no declaradas).

## Casos de uso

- Experimentación académica en fine-tuning matemático: el modelo sirve como punto de partida para reproducir o comparar recetas de SFT sobre Qwen2.5-Math-1.5B, dado que se publican los frameworks y el hardware usados.
- Generación de explicaciones paso a paso en problemas matemáticos: puede emplearse en entornos de investigación para evaluar si el SFT mejora o degrada el razonamiento del modelo base en tareas de aritmética y álgebra.
- Prototipado de asistentes conversacionales ligeros: con 1,54 B de parámetros cabe en GPUs consumer y permite iterar rápidamente en demos de chat sin coste elevado.
- Evaluación comparativa de checkpoints: al existir variantes como `topk256-s0`, puede usarse para estudiar el efecto de distintas configuraciones de selección de datos en el rendimiento final.
- Base para cuantización y despliegue en edge: al ser un modelo pequeño, es candidato a convertirse a GGUF y ejecutarse en llama.cpp u Ollama para pruebas de latencia en dispositivos modestos.
- Docencia y formación: útil como ejemplo práctico de pipeline SFT con TRL y Hugging Face Jobs en cursos de fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4-6 GB para contextos moderados).
- VRAM estimada en cuantización 4-bit (GPTQ/AWQ/GGUF Q4): aproximadamente 1-1,5 GB para pesos, factible en GPUs de 4 GB o incluso en CPU con llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) para bf16; A100/H100 no son necesarias para inferencia, solo se usaron para entrenamiento.
- Cabe en GPU consumer: sí, en RTX 3060/4060/4090 y equivalentes; también en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: transformers (pipeline), Text Generation Inference (tag oficial), vLLM (compatible con arquitectura Qwen2), llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tai-sft-qwen15b-topk256-s0 | 1,54 B | no disponible | no disponible | Hugging Face (0 descargas) | Fine-tune SFT experimental |
| Qwen/Qwen2.5-Math-1.5B | 1,54 B | 32.768 tokens (modelo base) | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado | Modelo base oficial con benchmarks publicados |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa generalista con RLHF |
| deepseek-ai/DeepSeek-Math-1.5B | ~1,3 B | 4.096 tokens | MIT (según versión) | Hugging Face | Especializado en matemáticas, comparable en tamaño |

La comparativa se limita a modelos de tamaño similar; no se dispone de benchmarks de este fine-tune para comparar rendimiento real.

## Limitaciones y advertencias

- No se declara licencia: el campo `licence: license` está vacío, por lo que el uso comercial queda en un limbo legal. Debe contactarse con el autor o asumir la licencia del modelo base (Apache 2.0) con cautela.
- Dataset de entrenamiento no documentado: imposible evaluar sesgos, contaminación o calidad de los datos usados en el SFT.
- Sin benchmarks: no hay evidencia de que el fine-tune mejore al modelo base; podría incluso degradarlo (olvido catastrófico) si el dataset era pequeño o de baja calidad.
- Riesgo de alucinación: inherente a los modelos de 1,5 B, especialmente en matemáticas donde puede producir pasos plausibles pero incorrectos.
- Contexto no confirmado: aunque el modelo base soporta 32k tokens, no se garantiza que el fine-tune preserve esa ventana.
- Idiomas no declarados: no hay garantía de buen rendimiento fuera del inglés o chino, idiomas dominantes en el modelo base.
- Cero descargas y cero likes: sin validación comunitaria; el modelo no ha sido probado por terceros.
- Fecha de creación futura (2026-12-10) en los metadatos: posible error de la plataforma o del autor; conviene verificar la integridad del repositorio.
- Para producción: no recomendado sin una evaluación propia exhaustiva y sin aclaración de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amaruzhan/tai-sft-qwen15b-topk256-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Panel de entrenamiento (Trackio): https://amaruzhan-tai-lean-sft-trackio.hf.space?project=tai-lean-sft&runs=amaruzhan-1796913914&sidebar=collapsed
- Repositorio TRL: https://github.com/huggingface/trl
- Hugging Face Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
