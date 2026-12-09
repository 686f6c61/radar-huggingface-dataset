# Bobzong/Co-Search

## Resumen

Co-Search es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B, desarrollado por el usuario Bobzong y publicado en Hugging Face. Se distribuye como checkpoints fusionados en formato BF16 y safetensors, manteniendo la arquitectura Qwen2 (transformer decoder-only) del modelo base. El repositorio incluye dos revisiones: `main` (checkpoint ep3, por defecto) y `epoch2` (checkpoint ep2), lo que permite al usuario seleccionar el punto de control intermedio del entrenamiento.

El modelo está orientado a generación de texto conversacional y, por su nombre ("Co-Search"), sugiere un entrenamiento orientado a tareas de búsqueda colaborativa o razonamiento asistido, aunque la model card no documenta explícitamente el dataset ni el objetivo de entrenamiento. Al derivar de Qwen2.5-3B, hereda una ventana de contexto de 32.768 tokens y capacidades multilingües del modelo base, si bien la model card solo declara soporte para inglés.

La relevancia de esta ficha es limitada: se trata de un modelo de nicho con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con documentación mínima. Resulta útil como ejemplo de fine-tuning ligero sobre Qwen2.5-3B, pero no dispone de benchmarks publicados ni de información sobre el proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 (~3,09 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (checkpoints publicados en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

Co-Search emplea la arquitectura Qwen2, un transformer decoder-only con atención causal estándar, heredada íntegramente del modelo base Qwen2.5-3B. El repositorio contiene checkpoints fusionados en BF16, lo que indica que se trata de un fine-tuning completo (no un adaptador LoRA empaquetado) o de una fusión de pesos. Se ofrecen dos revisiones correspondientes a distintos epochs de entrenamiento (ep2 y ep3), lo que sugiere un proceso de entrenamiento supervisado de al menos tres épocas.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado (SFT). La model card no documenta innovaciones técnicas adicionales más allá de la herencia del modelo base. El nombre "Co-Search" apunta a un entrenamiento orientado a búsqueda colaborativa o razonamiento multi-paso, pero esta hipótesis no está confirmada por la documentación.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-3B.
- Razonamiento y resolución de problemas de complejidad media, limitado por el tamaño de 3B parámetros.
- Generación de código y matemáticas básicas (capacidades del modelo base, no verificadas tras el fine-tuning).
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5 lo soporta, pero no se confirma que se conserve tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: la model card solo declara inglés, aunque el modelo base es multilingüe.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: al ser un modelo de 3B parámetros en BF16, puede desplegarse en una GPU de consumo para experimentar con diálogos multi-turno sin infraestructura dedicada.
- Investigación sobre fine-tuning de Qwen2.5-3B: las dos revisiones (ep2 y ep3) permiten estudiar el efecto del número de épocas en el comportamiento del modelo comparando ambos checkpoints.
- Búsqueda colaborativa asistida (hipótesis según el nombre): podría emplearse en tareas de reformulación de consultas o síntesis de resultados, aunque sin benchmarks que lo validen.
- Generación de texto de dominio general: redacción de borradores, resúmenes y respuestas en inglés con latencia baja gracias al tamaño reducido.
- Base para ajustes posteriores (SFT/LoRA): al estar en safetensors y BF16, es un punto de partida manejable para fine-tunings específicos de dominio.
- Despliegue en entornos con recursos limitados: 3B parámetros permite inferencia en GPUs de 8-16 GB con cuantización, útil para demos y entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~3,5 GB de pesos; en 4 bits: ~2 GB de pesos.
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) para BF16 con contexto largo; A100/H100 para despliegues concurrentes; RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantización.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con cuantización; en BF16 requiere al menos 12 GB.
- Opciones de despliegue: transformers (soporte nativo según la model card), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se distribuyen pesos GGUF en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Co-Search (Bobzong) | ~3,09 B | no disponible (base: 32.768) | no disponible | Hugging Face, 0 descargas | Fine-tuning de Qwen2.5-3B, sin benchmarks |
| Qwen2.5-3B (Alibaba) | ~3,09 B | 32.768 tokens | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado | Modelo base con benchmarks publicados |
| Llama 3.2 3B (Meta) | ~3,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con contexto mayor |
| Phi-3-mini (Microsoft) | ~3,8 B | 4.096-128.000 tokens | MIT | Hugging Face | Enfocado a razonamiento y código |

## Limitaciones y advertencias

- Licencia no declarada: no se especifican términos de uso comercial; debe contactarse con el autor o asumirse la licencia del modelo base (Apache 2.0 para Qwen2.5-3B) con cautela.
- Sin benchmarks publicados: no hay evidencia de que el fine-tuning mejore o degrade las capacidades del modelo base.
- Documentación mínima: se desconoce el dataset, el objetivo de entrenamiento y las técnicas aplicadas (SFT, RLHF, DPO).
- Riesgo de alucinación: inherente a modelos de 3B parámetros, especialmente en tareas de razonamiento complejo o factual.
- Idioma: solo se declara inglés; el rendimiento en castellano no está verificado.
- Sesgos: no documentados; hereda los sesgos del corpus de entrenamiento del modelo base.
- Contexto: la model card no especifica la ventana de contexto efectiva tras el fine-tuning; podría haberse reducido respecto al modelo base.
- Adopción nula: cero descargas y cero likes implican ausencia de validación por la comunidad.
- Sin garantías para producción: al no haber evaluaciones ni mantenimiento documentado, no se recomienda su uso en entornos críticos sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Bobzong/Co-Search
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Repositorio Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Paper técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
