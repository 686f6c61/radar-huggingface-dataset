# francesca9805/urd-arab-100mb-after-ppt-mp-struct-core-100mb-ckpt500_seed3407

## Resumen

El modelo `urd-arab-100mb-after-ppt-mp-struct-core-100mb-ckpt500_seed3407` es un ajuste fino (SFT) del checkpoint base `francesca9805/urd-arab-100mb-ppt-mp-struct-core-100mb_seed3407`, desarrollado por el usuario de Hugging Face `francesca9805`. Se enmarca en una línea de trabajo experimental sobre tokenizadores y modelos de 100 MB orientados a las lenguas urdu y árabe, según se deduce del propio identificador del repositorio y del nombre del proyecto de Weights & Biases asociado (`new-tokenizers`, de la Universidad de Groningen). El entrenamiento se realizó con TRL 0.23.0 sobre la arquitectura GPT-2, con 124.770.816 parámetros totales (aproximadamente 125 M).

El modelo resuelve, en principio, la tarea de generación de texto causal con un formato de conversación de tipo chat (el ejemplo de la model card usa una lista de mensajes con rol `user`), lo que sugiere un ajuste orientado a instrucciones. Su relevancia es limitada y de carácter fundamentalmente académico: se trata de un checkpoint intermedio (paso 500, semilla 3407) de un experimento de investigación sobre estructuración de vocabulario para urdu y árabe, no de un modelo listo para producción. No se publican datos de rendimiento, composición del dataset ni detalles de la tokenización más allá de las referencias al proyecto.

La información disponible es escasa: la model card es la plantilla automática generada por TRL, sin sección de resultados, sin descripción del corpus y sin declaración de licencia efectiva (el campo `licence: license` es un marcador de posición). Cualquier evaluación debe partir de esta limitación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, según el tag `gpt2`) |
| Parámetros totales | 124.770.816 (dato real de safetensors) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (GPT-2 estándar: 1024 tokens; no confirmado por el autor) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponibles (el identificador sugiere urdu y árabe; no confirmado) |
| Licencia | no disponible (la model card contiene `licence: license` como marcador) |
| Formato de pesos | safetensors |
| Modelo base | francesca9805/urd-arab-100mb-ppt-mp-struct-core-100mb_seed3407 |
| Framework de entrenamiento | TRL 0.23.0 (SFT) |
| Versiones | Transformers 4.56.2, PyTorch 2.11.0, Datasets 4.8.4, Tokenizers 0.22.1 |
| Tamaño del repositorio | 13,0 GB |
| Descargas | 22 |
| Fecha de creación | 2026-10-09 |
| Última actualización | 2026-10-19 |

## Arquitectura y entrenamiento

La arquitectura es GPT-2, un transformer decoder-only con atención causal completa, según el tag `gpt2` del repositorio y el recuento de 124,77 M de parámetros, coherente con la configuración GPT-2 small (12 capas, 12 cabezas, dimensión oculta 768). No hay innovaciones arquitectónicas declaradas: ni atención lineal, ni mezcla de expertos, ni decodificación especulativa. El modelo es un ajuste fino del checkpoint base indicado, que a su vez forma parte de una familia de modelos de 100 MB con tokenizadores específicos para urdu y árabe (el nombre del proyecto en W&B es `new-tokenizers`).

El entrenamiento se realizó mediante SFT (supervised fine-tuning) con TRL 0.23.0, partiendo del checkpoint base y guardando el resultado en el paso 500 con semilla 3407. No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF o DPO, ni la naturaleza exacta de las instrucciones utilizadas. El enlace a W&B (`wandb.ai/f-padovani-university-of-groningen/new-tokenizers/runs/zh0agqva`) es la única fuente adicional referenciada, y no se ha verificado su contenido en la información proporcionada.

## Capacidades

- Generación de texto causal autoregresiva en formato de chat (lista de mensajes con rol `user`), según el ejemplo de la model card.
- Ajuste por instrucciones (SFT), lo que sugiere cierta capacidad de seguir indicaciones simples, aunque sin evaluación publicada.
- Soporte multilingüe potencial para urdu y árabe, inferido del identificador del modelo y del proyecto de tokenizadores; no confirmado por el autor.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara modo de pensamiento (thinking), visión ni audio.
- No se declara capacidad de código ni de matemáticas de forma específica.

## Casos de uso

- Investigación sobre tokenización de lenguas de bajos recursos: el modelo sirve como punto de comparación en experimentos que evalúan cómo distintos vocabularios (urdu, árabe) afectan a la perplejidad y a la calidad de generación en modelos de 100 MB. Es adecuado porque su tamaño reducido permite ejecutar barridos completos en una sola GPU.
- Reproducción de experimentos académicos: al estar entrenado con TRL y con versiones de framework documentadas, permite replicar el pipeline de SFT paso a paso y comparar con el checkpoint base.
- Generación de texto exploratoria en urdu o árabe: útil para inspección cualitativa de salidas en un entorno de investigación, no para producción, dado que no hay métricas publicadas.
- Pruebas de integración con `transformers.pipeline`: el ejemplo de la model card permite validar rápidamente el flujo de carga, tokenización y generación en un entorno controlado.
- Estudio de sesgos y alucinación en modelos pequeños: su tamaño facilita análisis de comportamiento en contextos limitados y comparaciones con modelos mayores.
- Docencia y demostraciones: sirve para ilustrar el ciclo completo de ajuste fino con SFT sobre un modelo base pequeño, incluyendo el registro en W&B.
- No se recomienda para atención al cliente, generación de código en producción, agentes autónomos ni tareas que requieran contexto largo, al no haber evidencia de rendimiento en esos escenarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB de pesos (124,77 M × 4 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para secuencias cortas.
- VRAM estimada en fp16/bf16: aproximadamente 250 MB de pesos; en la práctica, menos de 1 GB con overhead.
- VRAM estimada en cuantización de 8 bits: aproximadamente 125 MB de pesos; en 4 bits, aproximadamente 62 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia con holgura. También funciona en CPU para pruebas puntuales.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM; incluso en iGPU y CPU con latencia aceptable para secuencias cortas.
- Opciones de despliegue: `transformers` (pipeline nativo), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se proporciona conversión oficial.
- Latencia y throughput estimados: no disponibles; para un modelo de 125 M en una GPU moderna se espera un throughput alto (cientos de tokens por segundo), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| urd-arab-100mb-after-ppt-mp-struct-core-100mb-ckpt500_seed3407 | 124,77 M | no disponible | no disponible | Hugging Face (22 descargas) | Ajuste SFT experimental sobre GPT-2 para urdu/árabe |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Hugging Face, ampliamente disponible | Referencia arquitectónica; sin ajuste específico para urdu/árabe |
| SmolLM-135M (Hugging Face) | 135 M | 2048 | Apache 2.0 | Hugging Face | Modelo pequeño moderno con datos de entrenamiento documentados |
| Qwen2.5-0.5B | 494 M | 32 768 | Apache 2.0 | Hugging Face | Alternativa mayor con contexto largo y benchmarks publicados |

La comparación es orientativa: el modelo evaluado no publica benchmarks ni licencia clara, por lo que no es posible establecer una comparación de rendimiento rigurosa con las alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en ninguna tarea, lo que impide recomendarlo para uso productivo.
- Licencia no declarada de forma efectiva: el campo `licence: license` de la model card es un marcador de posición; no se puede asumir uso comercial permitido.
- Idiomas no confirmados: aunque el identificador sugiere urdu y árabe, el autor no declara idiomas soportados ni evalúa calidad por idioma.
- Contexto no confirmado: se asume la ventana estándar de GPT-2 (1024 tokens), insuficiente para conversaciones multi-turno largas o documentos extensos.
- Riesgo elevado de alucinación: los modelos de 125 M entrenados con SFT sobre datasets no documentados tienden a generar texto plausible pero incorrecto.
- Sesgos desconocidos: no se documenta la composición del corpus de entrenamiento, por lo que no es posible evaluar sesgos de género, religión o nacionalidad.
- Checkpoint intermedio: el nombre indica el paso 500 de un entrenamiento, no necesariamente el punto óptimo; puede estar infraentrenado.
- Tamaño del repositorio desproporcionado (13,0 GB) para 125 M de parámetros, lo que sugiere artefactos adicionales (posiblemente checkpoints u optimizer states) que conviene inspeccionar antes de descargar.
- Sin soporte declarado de tool calling, agentes ni razonamiento multi-paso; no apto para pipelines de automatización complejos.
- Proyecto de investigación sin mantenimiento declarado: la última actualización es de 2026-10-19 y no hay issues ni discusión asociada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/urd-arab-100mb-after-ppt-mp-struct-core-100mb-ckpt500_seed3407
- Modelo base: https://huggingface.co/francesca9805/urd-arab-100mb-ppt-mp-struct-core-100mb_seed3407
- Ejecución en Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new-tokenizers/runs/zh0agqva
- Repositorio TRL: https://github.com/huggingface/trl
- Paper de TRL (citado en la model card): von Werra et al., 2020, "TRL: Transformer Reinforcement Learning"
