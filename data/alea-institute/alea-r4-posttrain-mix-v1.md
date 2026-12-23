# alea-institute/alea-r4-posttrain-mix-v1

## Resumen

alea-r4-posttrain-mix-v1 es un checkpoint de investigación publicado por alea-institute que continúa el entrenamiento del modelo base alea-r4-3B-A0.7B-Base-ckpts mediante supervisión enmascarada de tokens de asistente (masked assistant-token supervision) sobre un conjunto de datos de post-entrenamiento filtrado (alea-posttrain-mix-v1). El modelo emplea la arquitectura qwen3_moe, una arquitectura de mezcla de expertos (MoE) de tipo transformer, con 3.357.500.672 parámetros totales en los pesos y, según la nomenclatura del checkpoint base, aproximadamente 0,7 mil millones de parámetros activos por token.

Se trata de una versión preliminar de investigación (research preview) detenida en el paso 16 del optimizador de post-entrenamiento, tras haber procesado 1.882.161 tokens puntuados en esta ejecución. Es relevante como muestra temprana de un pipeline de post-entrenamiento sobre una arquitectura MoE pequeña, útil para investigadores que quieran inspeccionar el efecto de la supervisión selectiva de tokens en modelos de este tamaño. No hay información publicada sobre idiomas soportados ni sobre resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (transformer con mezcla de expertos) |
| Parametros totales | 3.357.500.672 |
| Parametros activos | ~0,7B (según nomenclatura A0.7B del checkpoint base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_moe, una familia de transformers con capas de mezcla de expertos que activan un subconjunto reducido de parámetros por token. El checkpoint parte de alea-r4-3B-A0.7B-Base-ckpts y aplica post-entrenamiento con supervisión enmascarada sobre los tokens del asistente, es decir, la función de pérdida solo se calcula sobre las respuestas generadas y no sobre los turnos del usuario ni el contexto.

El entrenamiento se ha realizado sobre el dataset alea-institute/alea-posttrain-mix-v1 (versión concreta con hash 224387261767f2397228824db0daab5b3a69100c), y en esta ejecución el modelo ha visto 1.882.161 tokens puntuados. El checkpoint corresponde al paso 16 del optimizador de post-entrenamiento, por lo que se trata de un estado intermedio y no de un modelo final. La model card indica que debe usarse el tokenizer incluido con el cargador estándar de Transformers. No se detalla la composición del dataset, el número total de tokens de pre-entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva mediante la arquitectura qwen3_moe.
- Post-entrenamiento orientado a respuestas de asistente, ya que la supervisión se aplica sobre tokens de asistente.
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, audio ni tool calling.
- No se documenta soporte multilingüe ni modo de razonamiento (thinking).
- No se documenta soporte de agentes ni de razonamiento multi-paso.

## Casos de uso

- Investigación sobre post-entrenamiento selectivo: el checkpoint permite estudiar cómo evoluciona la pérdida y el comportamiento de un modelo MoE cuando solo se supervisan tokens de asistente, comparándolo con el checkpoint base.
- Reproducción de experimentos de mezcla de datos: al estar asociado a un dataset público con versión fijada, se puede reproducir el entrenamiento y analizar el efecto de la composición del mix de post-entrenamiento.
- Evaluación de arquitecturas MoE pequeñas: con ~3,36B parámetros totales y ~0,7B activos, es adecuado para estudiar el equilibrio entre capacidad y coste computacional en entornos de investigación.
- Análisis de checkpoints intermedios: al ser el paso 16 de una ejecución, sirve para trazar curvas de aprendizaje y decidir cuándo detener el entrenamiento.
- Prototipado de pipelines de fine-tuning con Transformers: la indicación de usar el tokenizer incluido con el cargador estándar facilita integrarlo en scripts de entrenamiento e inferencia existentes.
- Estudio de sesgos y comportamiento de modelos en fase temprana: útil para detectar problemas de generación antes de invertir en fases posteriores de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,36B parámetros en precisión FP16 se requieren aproximadamente 6,7 GB solo para pesos; en BF16, lo mismo. En cuantización de 8 bits rondaría 3,4 GB y en 4 bits unos 1,7 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: una RTX 4090 (24 GB) permite cargar el modelo en FP16 con margen amplio; una RTX 3080/4070 (10-12 GB) es suficiente en FP16 para pesos, con margen limitado para el contexto. Para entrenamiento o fine-tuning se recomienda A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantizaciones reducidas y en 16 GB o más en FP16.
- Opciones de despliegue: Transformers con el tokenizer incluido; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque al ser safetensors y arquitectura qwen3_moe debería poder cargarse en servidores que soporten dicha arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| alea-r4-posttrain-mix-v1 | 3,36B | ~0,7B | no disponible | CC-BY-4.0 | Research preview, paso 16 |
| alea-r4-3B-A0.7B-Base-ckpts | ~3,36B (según nomenclatura) | ~0,7B | no disponible | no disponible | Checkpoint base |
| Qwen3 MoE de tamaño comparable | no disponible | no disponible | no disponible | no disponible | No disponible |

No se dispone de datos de rendimiento de ninguno de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y estado de publicación.

## Limitaciones y advertencias

- Es un research preview en el paso 16 del optimizador: no es un modelo final y su calidad no está validada.
- Solo ha visto 1.882.161 tokens puntuados en esta ejecución, una cantidad muy reducida para un post-entrenamiento completo.
- No hay información sobre idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- No hay benchmarks publicados, por lo que se desconoce su rendimiento en tareas estándar.
- No se documentan sesgos conocidos, pero al ser un modelo en fase temprana el riesgo de alucinación y de respuestas incoherentes es alto.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero al ser un checkpoint de investigación conviene verificar el estado del modelo base y del dataset asociado.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- El uso en producción no está recomendado en este estado.

## Enlaces

- Hugging Face: https://huggingface.co/alea-institute/alea-r4-posttrain-mix-v1
- Modelo base: https://huggingface.co/alea-institute/alea-r4-3B-A0.7B-Base-ckpts
- Dataset de post-entrenamiento: https://huggingface.co/datasets/alea-institute/alea-posttrain-mix-v1/tree/224387261767f2397228824db0daab5b3a69100c
- No se han encontrado otros enlaces relevantes en la búsqueda web; los resultados obtenidos corresponden a entidades no relacionadas (mobiliario de oficina, ejercicios de matemáticas, videojuegos y agregadores de casino).
