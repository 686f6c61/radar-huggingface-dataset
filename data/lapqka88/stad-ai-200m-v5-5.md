# Lapqka88/Stad-AI-200M-V5.5

## Resumen

Stad AI 200M V5.5 es un modelo de lenguaje de tipo small language model con 198.236.736 parámetros, publicado por el usuario Lapqka88 en Hugging Face. Se trata de un ajuste fino (finetune) del checkpoint Stad AI 200M V5, que a su vez desciende de SmolLM2-135M-Instruct de Hugging Face. El modelo está orientado a generación de texto y conversación en inglés, y se distribuye en formato safetensors con pesos en BF16.

La relevancia de este modelo radica en su tamaño reducido (aproximadamente 0,2 mil millones de parámetros) y su licencia permisiva derivada de Apache 2.0, lo que lo hace candidato para despliegues en entornos con recursos limitados, prototipado rápido y experimentación con modelos pequeños. La model card reporta una mejora sustancial respecto a su predecesor V5 en ocho benchmarks de conocimiento y razonamiento del sentido común, con un incremento en la media no ponderada de 43,34% a 52,42%.

No obstante, la información pública disponible es escasa: no se detallan la arquitectura interna, la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de alineación como RLHF o DPO. La ficha siguiente refleja únicamente los datos verificables publicados por el autor y marca como "no disponible" todo aquello que no se ha divulgado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama`; detalles internos no disponibles) |
| Parametros totales | 198.236.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `upstream-apache-2.0-and-project-attribution` (derivada de Apache 2.0 con atribución al proyecto) |
| Formato de pesos | safetensors (BF16) |
| Modelo base | Lapqka88/Stad-AI-200M-V5 (revisión d0c32bf00dccad8877c09b293e915e3d3576d85c) |
| Linaje | SmolLM2-135M-Instruct (Apache 2.0) |
| Tamaño del repositorio | 0,4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card identifica el modelo con la etiqueta `llama`, lo que sugiere una arquitectura transformer decoder-only con atención de tipo Llama, si bien no se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni la función de activación. El checkpoint se publica en BF16 con 198.236.736 parámetros, y el repositorio incluye la configuración y el tokenizer necesarios para cargar los pesos con Transformers.

En cuanto al entrenamiento, el autor indica que V5 y V5.5 se evaluaron localmente sobre los mismos splits oficiales completos y con la misma configuración de tareas, y que el checkpoint se seleccionó mediante un split de desarrollo separado. Los ejemplos de entrenamiento se extrajeron de los splits oficiales de entrenamiento. No se detalla el número total de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation`.
- Conversación multi-turno (tag `conversational`).
- Razonamiento básico y conocimiento del sentido común, evaluado en ARC-Easy, ARC-Challenge, OpenBookQA, PIQA, WinoGrande, BoolQ, CommonsenseQA y HellaSwag.
- Respuesta a preguntas de opción múltiple y verificación de afirmaciones (BoolQ).
- Inferencia física y de sentido común cotidiano (PIQA, HellaSwag).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación y respuesta a preguntas de opción múltiple en pipelines educativos: el modelo obtiene 72,31% en ARC-Easy y 43,60% en ARC-Challenge, por lo que puede emplearse como componente de bajo coste para resolver preguntas de ciencia elemental en entornos con restricciones de cómputo.
- Verificación de afirmaciones y filtrado de contenido: con 67,40% en BoolQ, puede integrarse como clasificador binario de preguntas sí/no en sistemas de moderación o en la fase de pre-filtrado de un pipeline RAG.
- Razonamiento de sentido común en asistentes conversacionales ligeros: su rendimiento en PIQA (70,02%) y HellaSwag (49,72%) permite usarlo en chatbots de dominio acotado donde el contexto sea breve y el inglés sea el idioma de trabajo.
- Prototipado y experimentación académica: al ocupar 0,4 GB en BF16 y 198M de parámetros, es adecuado para pruebas de concepto de ajuste fino, ablaciones de hiperparámetros y docencia en cursos de NLP sin necesidad de GPUs de gama alta.
- Despliegue en dispositivos de borde o entornos con VRAM limitada: su tamaño permite ejecutarlo en GPUs de consumo e incluso en CPU, lo que lo hace útil para demos offline o aplicaciones embebidas donde no se requiere alta precisión.
- Generación de texto auxiliar en tareas de completado corto: puede emplearse como modelo de borrador o de reescritura en inglés dentro de pipelines más grandes, delegando la generación principal a modelos de mayor tamaño.
- Evaluación comparativa de modelos pequeños: sirve como referencia en estudios sobre el efecto del ajuste fino en modelos de menos de 200M de parámetros, dado que la model card publica resultados pareados frente a V5.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados localmente sobre los splits oficiales completos:

| Benchmark | Métrica | Ejemplos | V5 | V5.5 |
|---|---|---:|---:|---:|
| ARC-Easy | acc_norm | 2.376 | 62,79% | 72,31% |
| ARC-Challenge | acc_norm | 1.172 | 31,06% | 43,60% |
| OpenBookQA | acc_norm | 500 | 33,60% | 40,20% |
| PIQA | acc_norm | 1.838 | 67,14% | 70,02% |
| WinoGrande | acc | 1.267 | 51,22% | 53,91% |
| BoolQ | acc | 3.270 | 37,98% | 67,40% |
| CommonsenseQA | acc | 1.221 | 19,49% | 22,19% |
| HellaSwag | acc_norm | 10.042 | 43,42% | 49,72% |
| Media no ponderada | — | — | 43,34% | 52,42% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas de código o matemáticas en la información disponible. Los resultados e intervalos de confianza pareados están en el archivo `benchmarks.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,4 GB para los pesos, más overhead de activaciones y caché KV; en la práctica, menos de 1 GB en la mayoría de configuraciones.
- VRAM estimada en FP16: similar al BF16, en torno a 0,4 GB de pesos.
- Cuantización a 8 bits: aproximadamente 0,2 GB de pesos; a 4 bits: aproximadamente 0,1 GB. No se han publicado cuantizaciones oficiales (GGUF, GPTQ, AWQ) en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo modernas e incluso en iGPU con memoria unificada.
- Opciones de despliegue: Transformers (formato nativo safetensors), y previsiblemente llama.cpp, Ollama, vLLM y TGI tras conversión a los formatos correspondientes, aunque no se han publicado conversiones oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---:|---|---|---|---|
| Stad AI 200M V5.5 | 198M | No disponible | Apache 2.0 con atribución | Inglés | Hugging Face |
| SmolLM2-135M-Instruct | 135M | 8.192 tokens (según model card pública) | Apache 2.0 | Inglés y multilingüe | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (según model card pública) | Apache 2.0 | Inglés y multilingüe | Hugging Face |

La comparación directa de rendimiento con SmolLM2-135M-Instruct y SmolLM2-360M-Instruct no está disponible en la información proporcionada, ya que los benchmarks publicados por Stad AI 200M V5.5 no incluyen resultados de esos modelos bajo la misma configuración de evaluación. El modelo base directo es Stad AI 200M V5, cuyos resultados se incluyen en la tabla de benchmarks.

## Limitaciones y advertencias

- Idiomas: el modelo está entrenado y evaluado únicamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Contexto: no se ha publicado la longitud máxima de contexto, lo que impide planificar su uso en tareas de contexto largo.
- Alucinación: al tratarse de un modelo de 198M de parámetros, la tasa de alucinación en generación abierta es previsiblemente alta; los benchmarks publicados son de opción múltiple y clasificación, no de generación libre.
- Razonamiento complejo: los resultados en CommonsenseQA (22,19%) y ARC-Challenge (43,60%) indican un rendimiento limitado en tareas que requieren razonamiento multi-paso.
- Sesgos: no se ha publicado información sobre sesgos demográficos, sociales o culturales del modelo ni sobre el dataset de entrenamiento.
- Licencia: la licencia `upstream-apache-2.0-and-project-attribution` exige mantener la atribución al proyecto original y a SmolLM2; es necesario revisar los archivos LICENSE y NOTICE antes de un uso comercial.
- Producción: no se han publicado cuantizaciones oficiales, plantillas de prompt, ni guías de despliegue; el autor no documenta el formato de chat esperado.
- Madurez: el repositorio tiene 278 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un modelo reciente y con poca validación externa.
- Datos de evaluación: los benchmarks han sido evaluados localmente por el autor, no por un tercero independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lapqka88/Stad-AI-200M-V5.5
- Modelo base Stad AI 200M V5: https://huggingface.co/Lapqka88/Stad-AI-200M-V5
- SmolLM2-135M-Instruct (linaje): https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Resultados en formato máquina: benchmarks.json (incluido en el repositorio del modelo)
- Licencia: LICENSE (incluido en el repositorio del modelo)
- Atribución: NOTICE (incluido en el repositorio del modelo)
