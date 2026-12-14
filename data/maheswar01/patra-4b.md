# Maheswar01/patra-4b

## Resumen

Patra-4B (ପତ୍ର) es un adaptador LoRA de rango 32 sobre el modelo base Qwen3.5-4B, desarrollado por Maheswar01 para responder preguntas en odia sobre documentos oficiales del Gobierno de Odisha. El modelo está especializado en *grounded question answering*: lee un aviso gubernamental y responde exclusivamente con información contenida en el documento, reproduciendo de forma literal números, fechas e importes en rupias, y rechazando responder cuando el dato no aparece en el texto fuente. Es relevante porque aborda un problema concreto de fiabilidad en administraciones públicas multilingües: la alucinación de cifras en contextos oficiales.

El adaptador se entrenó con la plataforma Adaption (AutoScientist para el ajuste, Forge y Adaptive Data para la construcción del corpus) como participación en el reto Adaption × HackCulture Adaptive Intelligence Challenge. El modelo base Qwen3.5-4B aporta la arquitectura y el conocimiento multilingüe; el adaptador añade el comportamiento específico de dominio (respuesta anclada al documento, rechazo calibrado y fidelidad numérica).

La propuesta diferencial no es solo el ajuste fino, sino la incorporación de una regla dura implementada en código (`patra/numbers.py`) que verifica que todo número de la respuesta aparezca en el documento fuente, gestionando dígitos odia y agrupación numérica india. Esta regla se usó tanto para filtrar los datos de entrenamiento como para evaluar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con adaptador LoRA r=32 sobre proyecciones de atención y MLP |
| Parametros totales | No disponible (el adaptador LoRA es de 0,3 GB; el modelo base Qwen3.5-4B tiene 4B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B, no especificada en la información) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors del adaptador y una variante GGUF) |
| Idiomas soportados | Odia (or) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, alpha=64) aplicado sobre todas las proyecciones de atención y MLP del modelo base Qwen3.5-4B. El entrenamiento consistió en *instruction tuning* con 4 épocas, learning rate 5e-5 con scheduler coseno. Un detalle técnico relevante: las claves del adaptador apuntan a `model.language_model.*`, por lo que es necesario cargar el modelo base con `AutoModelForImageTextToText`; si se carga con `AutoModelForCausalLM`, el adaptador no se conecta y el modelo se comporta como el base sin avisar.

El corpus de entrenamiento consta de 7.511 filas pregunta-respuesta en odia construidas a partir de 3.168 notas de prensa en odia de PIB Bhubaneswar, así como comunicados del Chief Minister's Office de Odisha y de departamentos del Gobierno de Odisha, todos fechados antes del 1 de septiembre de 2026. El 40% de las filas son ejemplos de "no está en el documento", incluyendo *hard negatives*: preguntas plausibles cuya respuesta no aparece en el aviso. Las respuestas se reescribieron con Adaption Adaptive Data bajo una guía que exigía números exactos, respuesta solo desde el documento y odia sencillo; después se auditaron en código y se revirtieron las reescrituras que eliminaban o inventaban cifras o alteraban un rechazo. El formato de prompt es un único turno de usuario (sin mensaje de sistema separado) con instrucciones en odia y el documento y la pregunta embebidos.

## Capacidades

- Generación de texto en odia con respuestas ancladas al documento fuente (*grounded QA*).
- Fidelidad numérica: copia números, fechas e importes en rupias exactamente como aparecen en el documento.
- Rechazo calibrado: responde con la frase estándar "ଏହି ତଥ୍ୟ ଦିଆଯାଇଥିବା ଦସ୍ତାବିଜରେ ନାହିଁ" cuando la información no está en el documento.
- Manejo de *hard negatives*: preguntas plausibles sobre datos ausentes del aviso.
- Procesamiento de documentos escaneados (evaluado en cartas departamentales escaneadas de Odisha).
- Capacidad multimodal heredada del modelo base (pipeline `image-text-to-text`), aunque el ajuste se centra en texto de documentos.
- Generación determinista configurable (`do_sample=False`) y modo sin *thinking* (`enable_thinking=False`).
- No se documenta soporte explícito de *tool calling* ni de razonamiento agéntico multi-paso.

## Casos de uso

- **Atención al ciudadano sobre avisos oficiales**: un portal gubernamental puede recibir la pregunta del ciudadano junto con el texto del aviso y obtener una respuesta en odia que reproduce fechas y cuantías exactas, reduciendo el riesgo de información errónea en trámites.
- **Verificación de importes y plazos en subvenciones**: el modelo extrae el importe en rupias y la fecha límite de un comunicado de subvención y los cita literalmente, lo que permite generar resúmenes verificables para funcionarios.
- **Digitalización de cartas departamentales escaneadas**: dado que se evaluó sobre cartas escaneadas de departamentos de Odisha con 0,0 números erróneos por 100 respuestas, puede integrarse en un pipeline OCR + QA para consultar archivos históricos.
- **Asistente interno para funcionarios**: un chatbot que responde preguntas sobre circulares y notas del CMO de Odisha, con rechazo explícito cuando la respuesta no consta en el documento, lo que evita que el personal actúe sobre datos inventados.
- **Generación de FAQ a partir de comunicados de prensa**: a partir de las notas de PIB Bhubaneswar, el modelo puede producir pares pregunta-respuesta en odia para publicar en portales informativos, con la garantía de que las cifras coinciden con el original.
- **Auditoría de respuestas automatizadas**: la regla de verificación numérica (`patra/numbers.py`) puede reutilizarse como validador posterior a cualquier sistema de QA, comprobando que cada número de la respuesta aparece en el documento fuente.
- **Evaluación de sistemas de QA en lenguas de bajos recursos**: el conjunto de 300 preguntas sobre avisos posteriores al entrenamiento (sep–nov 2026) y las 247 preguntas fuera de dominio sirven como banco de pruebas para comparar modelos en odia.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 300 preguntas de avisos emitidos después de los datos de entrenamiento (sep–nov 2026):

| Sistema | Números erróneos / 100 respuestas | Números correctos | Rechaza lo no respondible | Rechazos erróneos |
|---|---|---|---|---|
| Qwen3.5-4B base | 1,4 | 79,6% | 93,3% | 6,7% |
| Patra-4B | 0,0 | 94,7% | 90,7% | 0,0% |
| GLM-5.2 (API) | 0,0 | 91,5% | 97,3% | 0,4% |

Resultados sobre 247 preguntas de cartas escaneadas de departamentos de Odisha (fuera de dominio):

| Sistema | Números erróneos / 100 respuestas | Números correctos |
|---|---|---|
| Qwen3.5-4B base | 3,6 | 77,6% |
| Patra-4B | 0,0 | 85,9% |
| GLM-5.2 (API) | 1,4 | No disponible |

El autor indica que los intervalos de confianza bootstrap al 95% y las ablaciones completas están en el archivo FINDINGS.md del repositorio.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; el modelo base Qwen3.5-4B debe cargarse aparte en precisión completa o cuantizada.
- VRAM estimada para el modelo base a fp16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; con cuantización de 4 bits podría caber en GPUs de consumo de 8 GB, aunque no se especifican cuantizaciones oficiales del adaptador.
- GPU recomendadas: A100 o H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090/4080 (16-24 GB) viable en fp16 o 8 bits.
- Cabe en GPU de consumo: sí, con el modelo base cuantizado (por ejemplo, variante GGUF) en GPUs de 8-12 GB, aunque el adaptador LoRA en formato PEFT requiere cargar el base con `AutoModelForImageTextToText`.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card), llama.cpp/Ollama para la variante GGUF, y vLLM o TGI para servir el modelo base con el adaptador fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Patra-4B | 4B (base) + LoRA r32 | No disponible | QA anclado en odia sobre documentos gubernamentales | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.5-4B base | 4B | No disponible | Modelo generalista multilingüe con visión | Según modelo base | Hugging Face |
| GLM-5.2 (API) | No disponible | No disponible | Modelo generalista vía API | No disponible | API |

La comparación con GLM-5.2 es la única referencia de rendimiento publicada por el autor; no se dispone de comparativas con otros adaptadores especializados en odia ni con modelos de QA documental de tamaño similar.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para odia y para preguntas sobre documentos gubernamentales; su rendimiento fuera de ese dominio no está caracterizado.
- Aunque el rechazo de información ausente es alto (90,7% en el conjunto de evaluación), no es perfecto: un 9,3% de preguntas no respondibles no se rechazaron en la evaluación del autor.
- El conjunto de evaluación procede del mismo autor y del mismo pipeline de datos; no hay validación independiente publicada.
- El adaptador requiere cargar el modelo base con `AutoModelForImageTextToText`; un error de carga con `AutoModelForCausalLM` desactiva el adaptador de forma silenciosa.
- Los datos de entrenamiento provienen de fuentes gubernamentales con fecha anterior al 1 de septiembre de 2026; avisos posteriores o con formatos distintos pueden degradar el rendimiento.
- Riesgo de alucinación en preguntas que requieran inferencia más allá de lo literal del documento, aunque la regla numérica en código mitiga la invención de cifras.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-4B, que puede imponer condiciones adicionales.
- No se documentan sesgos específicos; al entrenarse sobre comunicados oficiales, puede heredar el sesgo institucional de esas fuentes.
- El tamaño del repositorio (0,3 GB) corresponde solo al adaptador; el despliegue completo requiere descargar el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maheswar01/patra-4b
- Repositorio GitHub (código, pipeline de datos y resultados): https://github.com/Maheswar-Sah00/patra
- Dataset en Kaggle: https://www.kaggle.com/datasets/maheswar1029/patra-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
