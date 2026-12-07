# gump2049/APUS-Reflex2

## Resumen

APUS Reflex2 es un modelo de decisión tipada multimodal publicado por el usuario gump2049 bajo licencia Apache 2.0. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe un estado compartido (texto, imágenes o vídeos en data URLs) y una o varias preguntas tipadas, y devuelve para cada pregunta la opción seleccionada junto con una probabilidad por alternativa. Las preguntas pueden ser de tipo `choice` (elección entre criterios), `noul` (booleana) o `score` (puntuación).

El modelo se distribuye con la etiqueta de arquitectura `qwen3_5` en Hugging Face y un total de 26.085.330.160 parámetros (aproximadamente 26 000 millones), lo que lo sitúa en la gama de modelos de tamaño medio-grande. El repositorio ocupa 52,2 GB e incluye pesos en safetensors, tokenizer, configuración de procesador, configuración de decisión y un servidor de referencia mínimo para despliegue local con Transformers.

Su relevancia radica en el enfoque: en lugar de generar respuestas abiertas, expone una interfaz HTTP (APUS/1.0 System One) con endpoints `/health`, `/v1/models` y `/v1/systemone`, pensada para enrutamiento, clasificación zero-shot y toma de decisiones estructuradas en pipelines de producción. El checkpoint es reciente (noviembre de 2026) y cuenta con pocas descargas (68) y ningún like, por lo que se trata de un modelo emergente sin validación comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag de Hugging Face); transformer multimodal con cabecera de decisión tipada |
| Parametros totales | 26.085.330.160 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se etiqueta con la arquitectura `qwen3_5` y que incorpora componentes multimodales (procesador para imágenes y vídeo) junto con una configuración de decisión específica. La salida no es texto generado, sino una selección tipada con distribución de probabilidad por opción, lo que sugiere una cabecera de clasificación o scoring sobre representaciones del estado de entrada. El repositorio incluye `custom_code`, lo que implica que la carga requiere confiar en código remoto del autor.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se especifica si se trata de un modelo denso o MoE. La model card menciona una suite de evaluación pública (prescreen 0.3) alojada en un dataset separado, pero no reproduce sus valores.

## Capacidades

- Decisión tipada multimodal: responde preguntas de tipo `choice`, `noul` y `score` sobre un estado compartido.
- Entrada de texto, imágenes y vídeos (estos últimos como data URLs inline en el servidor HTTP de referencia).
- Salida estructurada con probabilidad por cada opción, sin generación de texto libre.
- Clasificación zero-shot mediante criterios definidos en la propia pregunta.
- Enrutamiento y triaje: selección de categoría o equipo a partir de una descripción.
- Preguntas booleanas (`noul`) para condiciones como urgencia o elegibilidad.
- Puntuación (`score`) para rankings o valoraciones numéricas.
- Interfaz HTTP compatible con el protocolo APUS/1.0 System One.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo thinking.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como `state` y una pregunta `choice` con criterios como facturación, envío o técnico, devolviendo la ruta con su probabilidad; útil para enrutamiento automático con umbral de confianza.
- Detección de urgencia: una pregunta `noul` sobre el mismo estado permite marcar tickets prioritarios antes de encolar, con la probabilidad asociada para calibrar la política de escalado.
- Moderación de contenido multimodal: usando imágenes o vídeos inline junto con criterios tipados, se puede clasificar contenido en categorías predefinidas sin generar texto.
- Scoring de leads o solicitudes: preguntas de tipo `score` permiten puntuar candidatos o solicitudes sobre una escala, integrable en CRM o sistemas de admisión.
- Enrutamiento en atención al cliente multi-canal: el estado puede combinar texto e imagen (por ejemplo, captura de un error), y el modelo decide el equipo adecuado.
- Clasificación zero-shot de documentos: definiendo criterios en la propia pregunta, se evita reentrenar para nuevas taxonomías, lo que simplifica el mantenimiento en producción.
- Verificación de elegibilidad en formularios: preguntas booleanas encadenadas sobre el estado permiten validar condiciones antes de procesar una solicitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un prescreen público 0.3 en el dataset `gump2049/APUS-Reflex2-eval-dataset`, pero no reproduce cifras en el README.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 52 GB solo para pesos, más overhead de activaciones y caché; se recomienda al menos 80 GB.
- GPU recomendadas para precisión completa: A100 80 GB, H100 80 GB, o múltiples GPU con tensor parallelism.
- En cuantización de 8 bits cabría en GPUs de 48 GB (A6000, L40S); en 4 bits podría aproximarse a 24-32 GB, aunque no se documentan cuantizaciones oficiales.
- No se confirma que quepa en GPUs de consumo como RTX 4090 (24 GB) sin cuantización agresiva no validada.
- Despliegue: la ruta de referencia es Transformers con `apus_server.py`; existe un paquete opcional con ruta vLLM validada en `gump2049/APUS-Reflex2-deploy`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de decisión tipada multimodal con el mismo protocolo o tamaño.

## Limitaciones y advertencias

- Modelo con muy poca adopción (68 descargas, 0 likes) y sin validación comunitaria; el uso en producción conlleva riesgo.
- Requiere `trust_remote_code` por el uso de `custom_code`, lo que implica ejecutar código del autor.
- No se documentan idiomas soportados; el comportamiento multilingüe es incierto.
- No se especifica la longitud de contexto, lo que limita la planificación de estados largos.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de calibración deficiente en las probabilidades devueltas; no hay datos públicos de calibración.
- No se detallan sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse `LICENSE.jeffan` y `NOTICE` incluidos en el repositorio por posibles condiciones adicionales.
- El protocolo y el servidor de referencia son específicos del autor; la interoperabilidad con otros stacks no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/APUS-Reflex2
- Paquete de despliegue: https://huggingface.co/gump2049/APUS-Reflex2-deploy
- Dataset de evaluación: https://huggingface.co/datasets/gump2049/APUS-Reflex2-eval-dataset
