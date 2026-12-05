# inclusionAI/LemonDecider-4B-preview

## Resumen

LemonDecider-4B-preview es un modelo de decisión especializado publicado por inclusionAI bajo el identificador `lemonjev-4b-decision-20261202-v1`. No es un modelo generativo conversacional: responde preguntas tipadas sobre un estado de entrada (texto libre o JSON estructurado) devolviendo probabilidades calibradas sobre opciones, una probabilidad de sí/no o una puntuación ordinal, todo en un único forward pass. Está construido sobre el backbone híbrido de Qwen3.5-4B (atención lineal combinada con atención completa periódica) y añade una cabeza de lectura lineal sobre el último estado oculto, con capacidad para hasta 255 opciones por pregunta.

El paquete se distribuye como un directorio autónomo de inferencia local: incluye pesos BF16 en dos ficheros safetensors, código de carga (`modeling_lemondecider.py`), runtime de protocolo (`decision_runtime.py`), API Python y CLI (`model.py`), servicio HTTP local (`serve.py`) y un verificador de integridad SHA256. No requiere descargar el modelo base ni adaptadores externos, pero exige `trust_remote_code=True` por el uso de código personalizado.

Su relevancia radica en el nicho que cubre: clasificación y decisión estructurada de alta capacidad (262.144 tokens por pregunta, hasta 256 preguntas por petición, cada una viendo el estado completo) sin generación de texto ni bucles de chat, lo que reduce latencia y variabilidad frente a un LLM generativo usado como clasificador. El modelo declara un Decision Index público de 74,16 sobre 140.178 peticiones puntuables en 43 benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5-4B (atención lineal + atención completa periódica) con cabeza de decisión lineal |
| Parámetros totales | 4.539.918.336 (4,54 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta |
| Tipos de cuantización | no disponible (pesos publicados en BF16; post-procesado de probabilidades en FP32) |
| Idiomas soportados | no disponible (la model card incluye ejemplos en chino; no declara lista de idiomas) |
| Licencia | no disponible (el paquete incluye `LICENSE`, `LICENSE.code` y `NOTICE`, pero el tipo no se especifica en la información disponible) |
| Formato de pesos | safetensors (BF16, dos shards) + código Python personalizado |
| Capacidad de opciones | 1–255 opciones por pregunta; 1–256 preguntas por petición |
| Modalidades | Solo texto y JSON estructurado; rechaza imagen y vídeo |
| Posición de lectura | Último token no de padding |
| Carga | `LemonDeciderForDecisionClassification` con `trust_remote_code=True` |
| Tamaño del repo | 9,1 GB |

## Arquitectura y entrenamiento

El backbone es el transformer híbrido de Qwen3.5-4B, que intercala capas de atención lineal con capas de atención completa periódica. Sobre ese backbone, el modelo sustituye la cabeza de lenguaje por una lectura lineal sobre el estado oculto final, aplicada en el último token no de padding. La atención en las capas de atención completa es no causal, lo que permite que la representación del token de lectura agregue información de toda la secuencia de entrada. La inferencia usa SDPA y el post-procesado de probabilidades se hace en FP32 para estabilidad numérica.

El protocolo de decisión admite tres tipos de pregunta: `choice` (un objeto de 1–255 opciones con nombre, devuelve distribución de probabilidades, opción seleccionada y confianza en [0, 1]), `noul` (probabilidad de respuesta afirmativa) y `score` (lista ordenada de 2–255 descripciones, devuelve el nivel esperado con base cero y su distribución, que no tiene por qué ser entera). El renderizado, la plantilla de chat y la temperatura los aplica el runtime incluido; la model card advierte explícitamente de no añadir plantilla de chat ni dividir probabilidades por temperatura. Las entradas no se truncan: si una petición supera el contexto, se lanza un error en lugar de descartar contenido silenciosamente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card sí advierte de que los datos de entrenamiento incluyen muestras derivadas de evaluaciones públicas (nota de "benchmark-track"), lo que es un caveat relevante para interpretar los resultados que reporta.

## Capacidades

- Clasificación de decisión tipada sobre estados de texto o JSON, con salida de probabilidades calibradas en un único forward pass.
- Preguntas de elección múltiple (`choice`) con hasta 255 opciones con nombre y confianza asociada.
- Preguntas booleanas (`noul`) que devuelven la probabilidad de la respuesta afirmativa.
- Puntuación ordinal (`score`) sobre escalas de 2 a 255 niveles, con nivel esperado y distribución completa.
- Procesamiento de estados heterogéneos: cadena de texto, lista o objeto JSON.
- Respuesta a múltiples preguntas independientes (hasta 256) sobre el mismo estado, cada una viendo el estado completo.
- Contexto largo de 262.144 tokens por pregunta, útil para documentos extensos o registros estructurados grandes.
- Servicio HTTP local con endpoints `/health` y `/v1/systemone` para integración en pipelines.
- No genera texto libre, no soporta tool calling ni razonamiento multi-paso encadenado, y no procesa imagen ni vídeo.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket como `state` y definir preguntas `choice` para categoría (facturación, envío, cuenta) y `score` para urgencia; el modelo devuelve distribuciones calibradas que permiten enrutar por umbral de confianza sin generar texto.
- Moderación y etiquetado de contenido: usar preguntas `noul` ("¿el texto contiene lenguaje de acoso?") sobre lotes de comentarios, aprovechando el forward pass único para alta throughput y la confianza en [0, 1] para derivar a revisión humana los casos límite.
- Extracción de intención en asistentes conversacionales: dado el historial completo como `state` (hasta 262.144 tokens), clasificar la intención del turno actual con `choice` y evitar el coste y la variabilidad de un LLM generativo como clasificador.
- Validación de formularios y datos estructurados: pasar el JSON de un pedido o expediente como `state` y formular preguntas `noul` sobre reglas de negocio ("¿el importe supera el límite?", "¿faltan campos obligatorios?") para construir un motor de reglas probabilístico.
- Enrutamiento en pipelines RAG: clasificar la consulta del usuario y el documento recuperado con preguntas `choice` (relevancia, tema, tipo de respuesta esperada) antes de invocar un modelo generativo, reduciendo llamadas caras.
- Evaluación automática de respuestas: puntuar con `score` la calidad, corrección o tono de una respuesta candidata respecto a un contexto, usando la distribución ordinal para calibrar umbrales de aceptación.
- Análisis de sentimiento y satisfacción a escala: aplicar preguntas `score` sobre reseñas o encuestas para obtener una puntuación esperada continua en lugar de una etiqueta discreta, útil para métricas agregadas.

## Benchmarks y rendimiento

Datos reportados en la model card (Decision Index 0.3, suite pública completa, 140.178 peticiones puntuables sobre 43 benchmarks; puntuaciones corregidas por azar y ajustadas por cobertura):

| Modelo | Index | Raw | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| LemonDecider-4B-preview | 74,16 | 80,07 | 77,65 | 68,77 | 72,33 | 81,61 | 69,09 |
| LemonDecider 4B v3.1 | 63,78 | 72,09 | 46,39 | 70,04 | 73,14 | 72,99 | 57,01 |
| LemonDecider 4B v3 | 60,07 | 69,37 | 40,61 | 68,00 | 68,24 | 74,38 | 47,41 |

Desglose por área del modelo (peso entre paréntesis): Knowledge & Reasoning (25,8 %) 77,65; Language Understanding (25,8 %) 68,77; Retrieval & Classification (20,0 %) 72,33; Tools & Automation (18,3 %) 81,61; Arts & Human Taste (10,0 %) 69,09. El índice público es el 20 % de la puntuación Full del board; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 suman aproximadamente 9,1 GB; con overhead de activaciones y caché para contextos largos, se recomienda al menos 16 GB de VRAM para uso con contexto moderado y 24 GB o más para aprovechar ventanas cercanas a 262.144 tokens.
- GPU recomendadas: A100 (40/80 GB) o H100 para contexto máximo y servicio concurrente; RTX 4090 (24 GB) como opción de gama alta consumer para contextos largos; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB o más para contextos moderados; el modelo no publica versiones cuantizadas, por lo que no hay ruta GGUF/4-bit oficial en la información disponible.
- Opciones de despliegue: el paquete incluye `serve.py` como servicio HTTP local en GPU con endpoints `/health` y `/v1/systemone`, y `model.py` como API Python y CLI (`--device auto` selecciona el primer acelerador y cae a CPU si no hay). No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama; el uso de código personalizado (`trust_remote_code=True`) complica la integración con servidores de inferencia estándar.
- Latencia y throughput: no disponibles. La model card menciona mediciones de recursos a 256K en `DEPLOYMENT.md`, pero no se incluyen cifras en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonDecider-4B-preview | 4,54 B | 262.144 tokens | Decisión tipada con cabeza lineal, sin generación | no disponible | Hugging Face, paquete autónomo |
| LemonDecider 4B v3.1 | no disponible | no disponible | Decisión tipada (versión anterior) | no disponible | Referenciado en la model card |
| LemonDecider 4B v3 | no disponible | no disponible | Decisión tipada (versión anterior) | no disponible | Referenciado en la model card |
| Qwen3.5-4B (modelo base) | ~4 B | no disponible | LLM generativo | no disponible | Hugging Face |

Las alternativas más directas son las versiones anteriores del propio LemonDecider, que el modelo supera en el índice global (74,16 frente a 63,78 y 60,07) y en cuatro de las cinco áreas, aunque pierde ligeramente en Language Understanding y Retrieval frente a v3.1. Frente al Qwen3.5-4B base, la diferencia es de propósito: el base genera texto y el LemonDecider solo clasifica y decide. No se dispone de datos de benchmarks comparables con clasificadores especializados de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo clasificación de decisión: no es un modelo conversacional de propósito general y no genera respuestas en texto libre.
- Solo texto y JSON; rechaza entradas de imagen y vídeo.
- Una lectura por pregunta y preguntas respondidas de forma independiente, no conjunta; no hay razonamiento multi-paso entre preguntas.
- Las entradas no se truncan: una petición que exceda los 262.144 tokens lanza un error, lo que exige validación previa en producción.
- Requiere `trust_remote_code=True` y código Python personalizado, lo que implica revisión de seguridad y limita el despliegue en servidores de inferencia estándar.
- Los datos de entrenamiento incluyen muestras derivadas de evaluaciones públicas, según la propia model card, lo que puede inflar los resultados reportados en benchmarks públicos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento; conviene validar la confianza con un conjunto propio antes de fijar umbrales.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia no especificada en los metadatos; antes de uso comercial es imprescindible revisar `LICENSE`, `LICENSE.code` y `NOTICE` incluidos en el paquete.
- Idiomas soportados no declarados; los ejemplos de la model card están en chino, por lo que el rendimiento en castellano requiere evaluación propia.
- No hay versiones cuantizadas oficiales publicadas, lo que encarece el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
