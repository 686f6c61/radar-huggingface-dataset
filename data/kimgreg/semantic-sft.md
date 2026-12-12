# kimgreg/semantic-sft

## Resumen

semantic-sft es una colección de checkpoints de investigación publicada por el usuario kimgreg que documenta cómo el ajuste fino supervisado (SFT) inyecta hechos nuevos en un modelo instructivo ya entrenado. El modelo base es LiquidAI/LFM2.5-230M, un transformer de 230 millones de parámetros desarrollado por Liquid AI, y cada checkpoint es una modificación fina de ese modelo entrenada con biografías de personas ficticias para estudiar el fenómeno de inyección de conocimiento y su coste sobre las capacidades previas del modelo.

No se trata de un modelo listo para producción: el autor indica explícitamente que es material de investigación, que los hechos son ficticios y que los modelos están degradados a propósito en muchas de las ejecuciones. El repositorio organiza cada experimento en una carpeta por ejecución (`<run>/e<epoch>/`) con los pesos en bf16 y un fichero `run-config.json` que recoge la configuración completa y los hashes de los datos empleados.

Por su tamaño (230M parámetros) y su naturaleza experimental, resulta relevante para quienes investigan dinámicas de olvido catastrófico, edición de conocimiento y alineación mediante SFT en modelos pequeños, más que como base para aplicaciones reales. El repositorio ocupa 770,2 GB, lo que refleja la acumulación de múltiples checkpoints por época y ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de LiquidAI/LFM2.5-230M) |
| Parametros totales | 230 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0, "other") |
| Formato de pesos | safetensors (bf16), con config.json y generation_config.json por checkpoint |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de LiquidAI/LFM2.5-230M, un transformer decoder-only de 230 millones de parámetros del que no se detallan en la información disponible ni la composición del corpus original ni la ventana de contexto. Los checkpoints de semantic-sft son ajustes finos supervisados de ese modelo base, entrenados sobre biografías de personas ficticias con el objetivo de medir cuánto conocimiento nuevo se inyecta y qué degradación provoca en las capacidades previas.

Cada ejecución se guarda en una carpeta propia con subcarpetas por época (`<run>/e<epoch>/`) y un `run-config.json` que contiene todos los hiperparámetros y los hashes de los datos, lo que permite reproducir el experimento. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; el autor señala únicamente que en muchas ejecuciones el modelo se degrada de forma deliberada. La carga se realiza con `AutoModelForCausalLM.from_pretrained("kimgreg/semantic-sft", subfolder="<run>/e20")`, reutilizando el tokenizador del modelo base.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base LFM2.5-230M.
- Inyección controlada de hechos nuevos (biografías ficticias) para estudiar retención de conocimiento tras SFT.
- Evaluación de olvido catastrófico y degradación de capacidades por época de entrenamiento.
- Reproducibilidad experimental mediante `run-config.json` con hiperparámetros y hashes de datos.
- Carga selectiva de checkpoints por ejecución y época mediante el parámetro `subfolder`.
- No se documentan tool calling, capacidades de agente, multilingüismo específico, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Estudio de inyección de conocimiento: comparar checkpoints de distintas épocas (`e1`, `e20`, etc.) para medir cuántos hechos ficticios retiene el modelo y en qué punto aparecen interferencias con el conocimiento previo.
- Análisis de olvido catastrófico: evaluar el modelo base frente a los checkpoints ajustados en tareas estándar para cuantificar la degradación provocada por el SFT sobre biografías.
- Reproducción de experimentos de SFT: el `run-config.json` con hashes de datos e hiperparámetros permite replicar cada ejecución y auditar la metodología.
- Investigación sobre edición de conocimiento en modelos pequeños: usar los 230M parámetros para iterar rápidamente y extrapolar conclusiones a modelos mayores con menor coste computacional.
- Docencia y formación: servir como ejemplo práctico de cómo se estructura un repositorio de checkpoints experimentales con separación por ejecución y época.
- Desarrollo de metodologías de evaluación de fidelidad factual: emplear las biografías ficticias como conjunto de prueba para medir alucinación inducida frente a conocimiento inyectado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 230M parámetros en bf16, aproximadamente 0,5 GB de pesos; en fp32, alrededor de 1 GB. La VRAM real depende de la longitud de contexto y del tamaño de lote.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base; para barridos sobre múltiples checkpoints conviene una A100 o H100 por throughput agregado.
- Cabe holgadamente en GPU consumer, incluso en tarjetas con 8 GB de VRAM.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained` y `subfolder`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para estos checkpoints.
- Latencia y throughput estimados: no disponibles. El repositorio completo ocupa 770,2 GB, por lo que el almacenamiento, y no la VRAM, es el principal requisito de infraestructura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kimgreg/semantic-sft | 230M (base) | no disponible | LFM Open License v1.0 | Hugging Face, checkpoints por ejecución y época |
| LiquidAI/LFM2.5-230M | 230M | no disponible | LFM Open License v1.0 | Hugging Face, modelo base instructivo |
| Otros modelos de ~230M para investigación de SFT | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: el autor advierte que los hechos inyectados son ficticios y que muchas ejecuciones están degradadas a propósito.
- No apto para producción: no hay garantías de calidad, fidelidad factual ni estabilidad entre checkpoints.
- Riesgo elevado de alucinación: el entrenamiento con biografías ficticias puede provocar que el modelo genere datos inventados con aparente seguridad.
- Posible olvido catastrófico: la degradación deliberada en varias ejecuciones implica pérdida de capacidades del modelo base.
- Licencia LFM Open License v1.0: es necesario revisar sus términos antes de cualquier uso comercial, aunque el propósito declarado es la investigación.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe de los checkpoints.
- Longitud de contexto no especificada, lo que impide planificar despliegues con ventanas largas.
- Tamaño del repositorio (770,2 GB): requiere almacenamiento considerable y descargas selectivas por subcarpeta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimgreg/semantic-sft
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
