# Kype720184/Corydoras-1-Nano-360M-Adapters

## Resumen

Corydoras 1 Nano 360M Adapters es un conjunto de adaptadores (fine-tuning ligero) para el modelo base SmolLM2-360M de Hugging Face, publicado por el usuario Kype720184 bajo el paraguas del proyecto Yukmo AI. Se trata de la primera iteración de la serie Corydoras 1, un conjunto de modelos afinados sobre bases pequeñas orientado a un público muy específico (desarrolladores y aficionados que experimentan con modelos de menos de 400 millones de parámetros).

El modelo resuelve el problema de personalizar un LLM compacto mediante adaptadores entrenados con las librerías Unsloth y TRL, de modo que los pesos del modelo base no se modifican y el despliegue resulta muy ligero. Su relevancia actual es limitada: es un experimento de finetuning de autor independiente, con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con una model card mínima.

La ficha se basa exclusivamente en los metadatos del repositorio de Hugging Face y en la model card proporcionada. No hay información sobre hiperparámetros de entrenamiento, datos utilizados, contexto ampliado ni evaluaciones. Cualquier dato no documentado se marca como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M; los adaptadores no modifican la arquitectura base) |
| Parámetros totales | No disponible (el modelo base SmolLM2-360M tiene 360M; el tamaño de los adaptadores no se especifica) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base SmolLM2-360M soporta hasta 8192 tokens según su documentación oficial, no confirmado para estos adaptadores) |
| Tipos de cuantización | No disponible (los adaptadores se distribuyen en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors (adaptadores); el modelo base se carga por separado |
| Librería | Transformers |
| Modelo base | unsloth/SmolLM2-360M |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Pipeline | No disponible |
| Fecha de creación | 2026-12-28 |
| Última actualización | 2026-12-29 |

## Arquitectura y entrenamiento

Los adaptadores se entrenaron sobre SmolLM2-360M, un transformer decoder-only de 360 millones de parámetros desarrollado por Hugging Face. La model card indica explícitamente el uso de Unsloth y TRL para el finetuning, lo que sugiere un proceso de ajuste supervisado (SFT) o posiblemente DPO/RLHF ligero, aunque la tarjeta no detalla la metodología. El autor describe el entrenamiento como "very short finetuning", sin cifras de tokens, épocas, learning rate ni composición del dataset.

No se documentan innovaciones técnicas adicionales: no hay decodificación especulativa, atención lineal, ni cambios en la arquitectura de atención. El propósito declarado es crear la primera serie de modelos de Yukmo AI, un grupo de dos jóvenes de 13 años de Dorset (Reino Unido) con Kype720184 como responsable del ajuste. No hay información sobre la naturaleza de los datos de entrenamiento ni sobre si se aplicaron técnicas de alineación.

## Capacidades

- Generación de texto en inglés, heredada del modelo base SmolLM2-360M.
- Razonamiento básico y respuesta a preguntas simples, limitado por el tamaño de 360M parámetros.
- Generación de código muy básica (limitada por el tamaño del modelo base).
- Capacidades multilingües muy restringidas: solo inglés según los metadatos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento ("thinking mode"), visión ni audio.
- El ajuste fino con adaptadores puede haber especializado el modelo en un dominio concreto, pero la model card no especifica cuál.

## Casos de uso

- Experimentación educativa con finetuning: el modelo sirve como ejemplo práctico de cómo aplicar adaptadores sobre SmolLM2-360M con Unsloth y TRL, adecuado para aprender el flujo completo de ajuste ligero sin necesidad de GPUs de gran capacidad.
- Prototipado rápido de chatbots en inglés: al cargar los adaptadores sobre el modelo base, se obtiene un generador de texto compacto para pruebas de concepto en local, con requisitos de memoria mínimos.
- Investigación sobre modelos pequeños: útil como punto de partida para estudiar el efecto de finetunings cortos en modelos de 360M y comparar comportamientos antes y después del ajuste.
- Despliegue en entornos con recursos muy limitados: al mantener los adaptadores separados del modelo base, es posible servir el modelo en CPU o GPUs de gama baja para tareas de generación de texto simple en inglés.
- Generación de texto de bajo coste en pipelines de datos: el modelo puede utilizarse para etiquetado o generación de texto auxiliar en inglés donde la calidad no sea crítica y el coste computacional importe.
- Base para futuros finetunings comunitarios: al publicarse con licencia AGPL-3.0 y estructura de adaptadores, otros desarrolladores pueden reutilizar los adaptadores como punto de partida para ajustes posteriores en la serie Corydoras 1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo base de 360M parámetros en precisión fp16 se estiman aproximadamente 1-2 GB de VRAM, y en cuantización de 4 bits menos de 1 GB, cifras orientativas basadas en el tamaño del modelo base y no confirmadas por el autor.
- GPU recomendadas: no disponibles. Por el tamaño del modelo base, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) sería suficiente; también cabe en GPUs de gama baja como GTX 1650 o incluso en CPU.
- Cabe en consumer GPU: sí, con alta probabilidad, dado el tamaño de 360M parámetros del modelo base.
- Opciones de despliegue: Transformers (según la librería declarada), text-generation-inference (tag declarado), y potencialmente llama.cpp/Ollama si se convierte el modelo base y se aplican los adaptadores, aunque no está documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Corydoras-1-Nano-360M-Adapters | Adaptadores sobre 360M | No disponible | AGPL-3.0 | Hugging Face (0 descargas) | Finetuning comunitario sin benchmarks |
| SmolLM2-360M (base) | 360M | 8192 tokens (según documentación oficial del base) | Apache 2.0 (según el modelo base) | Hugging Face | Modelo oficial de Hugging Face con benchmarks publicados |
| Qwen2.5-0.5B | 500M | 32K tokens (según documentación oficial) | Apache 2.0 | Hugging Face | Modelo más grande y con mejor soporte multilingüe |
| TinyLlama-1.1B | 1.1B | 2048 tokens | Apache 2.0 | Hugging Face | Mayor tamaño, ampliamente utilizado en la comunidad |

La comparativa se basa en datos públicos de los modelos alternativos; no hay benchmarks del modelo objeto de esta ficha para comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al derivar de SmolLM2-360M, hereda los sesgos del modelo base y de los datos de entrenamiento del finetuning, que no se especifican.
- Riesgo de alucinación: alto, propio de modelos de 360M parámetros y de finetunings cortos sin evaluación.
- Limitaciones de contexto o idioma: solo inglés declarado; la longitud de contexto efectiva tras el finetuning no está documentada.
- Restricciones de licencia: AGPL-3.0, licencia copyleft que exige compartir el código fuente de las obras derivadas distribuidas y puede ser incompatible con productos comerciales cerrados. Además, el modelo base SmolLM2-360M tiene su propia licencia (Apache 2.0 según la documentación oficial), por lo que el usuario debe verificar la compatibilidad de ambas.
- Calidad y madurez: repositorio con cero descargas y cero likes, creado y actualizado en un intervalo de menos de 24 horas, sin benchmarks ni documentación técnica detallada; no es adecuado para producción sin evaluación previa.
- Tamaño del repositorio de 0,0 GB: sugiere que los adaptadores son muy pequeños o que el contenido aún no se ha subido completamente; conviene verificar los archivos antes de su uso.
- Autoría: proyecto realizado por dos jóvenes de 13 años según la model card; no hay garantía de mantenimiento, soporte ni actualizaciones.
- Uso de etiquetas: la model card no menciona etiquetas think ni modos de razonamiento, por lo que no se debe asumir su existencia.

## Enlaces

- Repositorio de adaptadores: https://huggingface.co/Kype720184/Corydoras-1-Nano-360M-Adapters
- Repositorio del modelo base Corydoras 1 Nano: https://huggingface.co/Kype720184/Corydoras-1-Nano-360M
- Modelo base SmolLM2-360M: https://huggingface.co/unsloth/SmolLM2-360M
- Sitio del proyecto Yukmo: https://www.yukmo.com
