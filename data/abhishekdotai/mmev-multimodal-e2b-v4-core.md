# abhishekdotai/MMev-Multimodal-E2B-v4-core

## Resumen
MMev-Multimodal-E2B-v4-core es un clasificador multimodal local de conjunto cerrado desarrollado por los contribuidores del proyecto MMev (GitHub `codelikeabhi/MMev`) sobre el backbone congelado `google/gemma-4-E2B-it`. No es un modelo generativo al uso: recibe una entrada multimodal compartida (texto, imagen, audio, vídeo o PDF) junto con un diccionario de preguntas nombradas, y devuelve distribuciones de probabilidad sobre opciones que el usuario aporta explícitamente. El caso canónico que documenta el autor es emparejar una factura en PDF con un registro de pago en JSON y preguntar si el pago se ha liquidado, cuánto cubre y qué saldo queda.

La versión v4 Core es una revisión del clasificador orientada a documentos: sobre 200 PDF adicionales con preguntas en inglés, el modelo identificó el tipo de respuesta esperada en 170/200 ejemplos, frente a 156/200 de v3 Core, mientras que en 160 decisiones de noticias y sentimiento las predicciones se mantuvieron sin cambios. El checkpoint pesa unos 10,28 GB (repositorio de 10,3 GB) e incluye el backbone Gemma congelado más la capa de decisión entrenada (`decision.safetensors`), distribuido bajo licencia Apache 2.0 para las contribuciones de MMev.

Su relevancia radica en el enfoque: en lugar de generar texto libre y parsearlo, el modelo puntúa directamente las opciones disponibles con el camino empaquetado por defecto, que produce cero tokens de salida. Esto reduce la latencia y evita el problema de extraer respuestas estructuradas de una generación abierta, a cambio de requerir que el usuario defina de antemano el conjunto de respuestas posibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Gemma 4 E2B IT congelado con capa de decisión compartida y clasificadores específicos por tarea; ramas de pregunta alineadas posicionalmente con máscaras de atención aislantes |
| Parametros totales | 5.123.178.051 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (instrucciones y etiquetas evaluadas) |
| Licencia | Apache 2.0 para contribuciones de MMev; ver NOTICE.md para términos de terceros |
| Formato de pesos | safetensors (más tokenizer, processor, chat template y manifiesto `mmev.json`) |

## Arquitectura y entrenamiento
El modelo combina un backbone Gemma congelado (`google/gemma-4-E2B-it`) que codifica la evidencia multimodal, con una capa de decisión entrenada que puntúa directamente las opciones disponibles. Las preguntas se procesan en ramas alineadas posicionalmente que comparten el contexto de la entrada, aisladas mediante máscaras de atención: cada pregunta puede atender a la evidencia y a sus propias instrucciones, pero no a las respuestas de las demás. El camino empaquetado por defecto no genera ningún token de salida, lo que lo convierte en un clasificador de conjunto cerrado en lugar de un generador.

La interfaz admite tres tipos de pregunta: `choice` (entre 2 y 26 claves de respuesta con descripciones opcionales, devuelve clave ganadora y probabilidad por clave), `noul` (pregunta sí/no con probabilidad de verdadero) y `score` (lista ordenada de 2 a 26 niveles de rúbrica, devuelve nivel esperado con base cero, probabilidades y leyenda). El entrenamiento de la capa de decisión se documenta sobre el dataset `sayakpaul/ucf101-subset` y métricas de accuracy; no se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se empleó RLHF o DPO. La versión v4 Core incorpora un clasificador nuevo orientado a un tipo concreto de pregunta documental y de maquetación.

## Capacidades
- Clasificación multimodal de conjunto cerrado sobre texto, imagen, audio, vídeo y PDF en una misma interfaz.
- Estimación de probabilidad por opción en preguntas `choice`, `noul` y `score`, con distribución completa en lugar de una única etiqueta.
- Razonamiento documental conjunto: lectura simultánea de varios ficheros (por ejemplo, PDF de factura y JSON de pago) para responder preguntas sobre su relación.
- Soporte de audio, según el modelo card (la descripción de la sección de audio aparece truncada en la información disponible).
- Procesamiento por lotes empaquetado de múltiples preguntas sobre una misma entrada, con aislamiento de atención entre ramas.
- Modo playground local (`mmev playground --offline`) y uso desde Python mediante `MMev.from_pretrained` y `model.decide`.
- No dispone de tool calling, generación de texto libre ni modo de razonamiento extendido con etiquetas think.

## Casos de uso
- Conciliación de facturas y pagos: se aporta el PDF de la factura y el JSON del registro de pago, y se lanzan preguntas `choice` sobre estado del pago y saldo restante; el modelo devuelve la distribución de probabilidad por opción, lo que permite fijar umbrales de revisión manual.
- Triaje de documentación financiera: para lotes de facturas, usar preguntas `noul` (¿está pagada?) como filtro previo y derivar solo los casos con probabilidad intermedia a revisión humana.
- Evaluación con rúbricas: aplicar preguntas `score` de 2 a 26 niveles para puntuar automáticamente respuestas, informes o calidad de documentos con un nivel esperado y su leyenda.
- Clasificación de vídeo de corta duración: el modelo se entrenó sobre `sayakpaul/ucf101-subset` y admite entrada de vídeo, por lo que sirve para etiquetar clips con un conjunto cerrado de categorías.
- Análisis de sentimiento y noticias: el autor reporta 160 decisiones de noticias y sentimiento estables entre v3 y v4, lo que permite usarlo como clasificador de titulares con opciones predefinidas.
- Enrutado de solicitudes de atención al cliente: con preguntas `choice` de 2 a 26 opciones y descripciones, asignar una consulta multimodal (texto, captura o audio) a una cola o departamento concreto.
- Extracción asistida en pipelines internos: sustituir generación de texto más parseo por puntuación directa de opciones cuando el dominio de respuestas es conocido y acotado, reduciendo latencia al no generar tokens.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Identificación del tipo de respuesta esperada en 200 PDF adicionales (v4 Core) | 170/200 |
| Misma prueba con v3 Core | 156/200 |
| Decisiones de noticias y sentimiento (160 casos) | predicciones sin cambios frente a v3 Core |
| Distribución de ejemplo en Apple silicon (pregunta de estado de pago) | Underpaid 92,88 %, Paid in full 3,72 %, Unknown 2,47 %, Overpaid 0,92 % |
| Pregunta de saldo en el mismo ejemplo | selección de 75 USD entre cuatro opciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Tamaño del checkpoint: aproximadamente 10,28 GB, más espacio para dependencias; el repositorio en el Hub ocupa 10,3 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint en safetensors, se requiere capacidad suficiente para cargar los 5.123.178.051 parámetros más el estado de la capa de decisión.
- GPU recomendadas: no disponibles en la información proporcionada; el autor documenta una ejecución local en Apple silicon.
- Cabe en GPU de consumo: no disponible; el peso del checkpoint (más de 10 GB) supera la VRAM de muchas GPU de consumo en precisión nativa.
- Opciones de despliegue: playground local de MMev (`mmev playground --offline --model-path ...`), uso desde Python con `MMev.from_pretrained`, y descarga del checkpoint con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el camino empaquetado por defecto no genera tokens de salida, lo que elimina el coste de decodificación autoregresiva.
- Entorno: Python 3.11 o superior en un entorno virtual; instalación vía `mmev[serve,audio]` desde la release v0.6.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MMev-Multimodal-E2B-v4-core | 5.123.178.051 | no disponible | Clasificador multimodal de conjunto cerrado sobre Gemma 4 E2B IT | Apache 2.0 (contribuciones MMev) | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo instructivo multimodal base | no disponible en la información proporcionada | Hugging Face (modelo base referenciado) |
| MMev v3 Core | no disponible | no disponible | Versión anterior del mismo clasificador | Apache 2.0 | Referenciado en la model card como comparación |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de terceros en parámetros, contexto o rendimiento.

## Limitaciones y advertencias
- Es una vista previa de investigación (research preview), no un modelo validado para producción.
- Solo se han evaluado instrucciones y etiquetas en inglés; no hay evidencia de comportamiento en otros idiomas.
- Las probabilidades expresan preferencias entre las respuestas suministradas: una confianza alta puede acompañar a una respuesta incorrecta. El autor recomienda incluir una opción explícita de "unknown" y validar su comportamiento con datos propios.
- Los importes monetarios deben verificarse de forma independiente; el ejemplo de distribución publicado corresponde a una única ejecución y a un ejemplo empaquetado.
- El cargador genérico de Transformers lee únicamente el modelo Gemma subyacente; es necesario usar el cargador de MMev, que comprueba los siete ficheros del manifiesto `mmev.json`, incluido `decision.safetensors`.
- La licencia Apache 2.0 cubre las contribuciones de MMev, pero existen términos de terceros recogidos en `NOTICE.md` que deben revisarse antes de un uso comercial.
- No hay datos publicados sobre sesgos, tasas de alucinación ni límites de longitud de contexto.
- La sección de audio de la model card aparece truncada en la información disponible, por lo que las capacidades de audio no están completamente documentadas.
- El modelo no genera texto libre ni soporta tool calling, lo que restringe su uso a tareas donde el conjunto de respuestas pueda definirse de antemano.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abhishekdotai/MMev-Multimodal-E2B-v4-core
- Manifiesto `mmev.json`: https://huggingface.co/abhishekdotai/MMev-Multimodal-E2B-v4-core/blob/main/mmev.json
- Licencia: https://huggingface.co/abhishekdotai/MMev-Multimodal-E2B-v4-core/blob/main/LICENSE
- Términos de terceros: https://huggingface.co/abhishekdotai/MMev-Multimodal-E2B-v4-core/blob/main/NOTICE.md
- Repositorio GitHub de MMev: https://github.com/codelikeabhi/MMev
- Release MMev 0.6.0: https://github.com/codelikeabhi/MMev/releases/tag/v0.6.0
- Wheel de MMev 0.6.0: https://github.com/codelikeabhi/MMev/releases/download/v0.6.0/mmev-0.6.0-py3-none-any.whl
- Preguntas de ejemplo del playground: https://github.com/codelikeabhi/MMev/blob/v0.6.0/mmev/playground/samples/examples.json
- Contribuidores de MMev: https://github.com/codelikeabhi/MMev/graphs/contributors
- Modelo base Gemma 4 E2B IT: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Dataset UCF101 subset: https://huggingface.co/datasets/sayakpaul/ucf101-subset
- Referencias arXiv citadas en los tags: arxiv:2109.01903, arxiv:2211.03929, arxiv:2207.09519
