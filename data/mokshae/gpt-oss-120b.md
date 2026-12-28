# MOKSHAE/gpt-oss-120b

## Resumen
`MOKSHAE/gpt-oss-120b` es una copia publicada en Hugging Face del modelo abierto `gpt-oss-120b` de OpenAI, un modelo de pesos abiertos orientado a razonamiento y tareas agénticas. Se distribuye como repositorio de 195,8 GB en formato safetensors y se etiqueta para `transformers` y `vllm`, con licencia Apache 2.0.

La arquitectura es un transformer de mezcla de expertos (MoE) con 117.000 millones de parámetros totales y 5.100 millones activos. Su adecuación a un único acelerador de 80 GB (H100 o MI300X) proviene del post-entrenamiento con cuantización MXFP4 en los pesos de los expertos, no de un rediseño del modelo. El modelo está entrenado para funcionar exclusivamente con el formato de respuesta Harmony de OpenAI.

Su relevancia para desarrolladores e investigadores radica en que combina licencia permisiva, razonamiento configurable (bajo, medio, alto), cadena de pensamiento accesible y capacidades nativas de llamada a funciones, navegación web y ejecución de código. La ficha se redacta a partir de la información disponible en el repositorio y de la model card referenciada; el recuento de parámetros figura sin verificar y no se ha inferido a partir del tamaño de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 117B segun model card del autor; recuento de parametros de la ficha sin verificar |
| Parametros activos | 5.1B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 en los pesos MoE; tags del repo indican 8-bit y mxfp4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de mezcla de expertos dentro de un transformer, con 117B de parámetros totales de los que solo 5,1B están activos por token. Los pesos de los expertos se cuantizaron a MXFP4 durante el post-entrenamiento, y las evaluaciones se realizaron con esa misma cuantización. El uso del formato Harmony es obligatorio: la model card advierte de que el modelo no funciona correctamente fuera de él.

No están disponibles en la información proporcionada los detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, la metodología de ajuste (RLHF, DPO u otras) ni innovaciones adicionales de inferencia. El autor publica una model card referenciada al artículo arXiv 2508.10925.

## Capacidades
- Generación de texto y razonamiento, con cadena de pensamiento accesible al desarrollador.
- Esfuerzo de razonamiento configurable en niveles bajo, medio y alto según latencia y caso de uso.
- Capacidades agénticas nativas: llamada a funciones, navegación web y ejecución de código Python.
- Salidas estructuradas (Structured Outputs).
- Ajuste fino mediante entrenamiento de parámetros.
- Soporte de despliegue compatible con OpenAI mediante vLLM y `transformers serve`.
- Formato de respuesta Harmony para estructura de mensajes.

## Casos de uso
- Atención al cliente automatizada: con niveles de esfuerzo de razonamiento bajos puede atender conversaciones multi-turno con latencia reducida; la ventana de contexto no está documentada, por lo que debe medirse antes de fijar límites.
- Agentes con herramientas: la llamada a funciones nativa y las salidas estructuradas permiten construir agentes que invocan API externas y devuelven resultados en JSON.
- Generación y revisión de código en pipelines de CI/CD: la ejecución de código Python y las salidas estructuradas facilitan tareas de análisis estático o corrección automatizada.
- Investigación con navegación web asistida: la capacidad de navegación integrada en el formato Harmony es útil para flujos de recuperación y verificación.
- Análisis técnico de alto razonamiento: el nivel alto de esfuerzo y la cadena de pensamiento accesible permiten depurar decisiones del modelo en entornos de evaluación.
- Despliegue privado en un solo nodo: al caber en una GPU de 80 GB con MXFP4, encaja en entornos con requisitos de residencia de datos.
- Ajuste fino para dominios especializados: la licencia Apache 2.0 y el entrenamiento de parámetros permiten personalización comercial sin copyleft.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el modelo cabe en una única GPU de 80 GB según la model card, gracias a la cuantización MXFP4 de los pesos MoE. Tamaño del repositorio de pesos: 195,8 GB.
- GPU recomendadas: NVIDIA H100 de 80 GB o AMD MI300X, según la model card.
- GPU de consumo: no se indica compatibilidad garantizada; el modelo de 120B no cabe en GPU de consumo habituales.
- Despliegue: vLLM (versión pre 0.10.1+gptoss con índice de wheels específico), Transformers (`pipeline`, `transformers serve`), PyTorch/Triton de referencia, Ollama (`gpt-oss:120b`) y LM Studio (`lms get openai/gpt-oss-120b`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-oss-120b (esta copia MOKSHAE/gpt-oss-120b) | 117B / 5,1B | No disponible | Apache 2.0 | Hugging Face |
| gpt-oss-20b | 21B / 3,6B | No disponible | Apache 2.0 (según la model card referenciada) | openai/gpt-oss-20b en Hugging Face |
| Otras alternativas MoE abiertas | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos de categoría similar no está disponible en la información proporcionada.

## Limitaciones y advertencias
- El uso fuera del formato Harmony produce comportamientos incorrectos según la model card.
- La cadena de pensamiento no está destinada a mostrarse a usuarios finales.
- Riesgo de alucinación no evaluado en la información disponible.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada, lo que limita el diseño de aplicaciones de contexto largo sin medición previa.
- El recuento de parámetros de la ficha figura sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- Los datos de benchmarks y latencia no están disponibles; cualquier afirmación de rendimiento requeriría evaluación propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; conviene contrastar la integridad de la copia con el repositorio oficial.

## Enlaces
- Hugging Face: https://huggingface.co/MOKSHAE/gpt-oss-120b
- Modelo oficial de referencia: https://huggingface.co/openai/gpt-oss-120b
- Modelo menor: https://huggingface.co/openai/gpt-oss-20b
- Colección en Hugging Face: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Artículo arXiv: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Página del producto: https://gpt-oss.com
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato Harmony: https://github.com/openai/harmony
- Recetario de documentos: https://cookbook.openai.com/topic/gpt-oss
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
- Documentación de Transformers Serve: https://huggingface.co/docs/transformers/main/serving
- Ollama: https://ollama.com/download
- LM Studio: https://lmstudio.ai/
- uv: https://docs.astral.sh/uv/
