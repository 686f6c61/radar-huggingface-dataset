# inclusionAI/LemonDecider-4B-preview

## Resumen

LemonDecider-4B-preview es un modelo de decisión (decision model) desarrollado por inclusionAI, publicado bajo el identificador `inclusionAI/LemonDecider-4B-preview` y con nombre interno `lemonjev-4b-decision-20261202-v1`. No es un modelo conversacional: responde preguntas tipadas sobre un estado de texto o JSON y devuelve probabilidades calibradas de elección, una probabilidad sí/no (campo `noul`) o una puntuación ordinal, todo en un único forward pass, sin generar texto libre ni mantener un bucle de chat.

El modelo se construye sobre el backbone `Qwen/Qwen3.5-4B`, una arquitectura híbrida con capas de atención lineal y capas periódicas de atención completa, y añade una cabeza de decisión lineal sobre el estado oculto final con capacidad para hasta 255 opciones. El paquete se distribuye como un directorio autocontenido de inferencia local: no requiere descargar el modelo base ni adaptadores externos, e incluye runtime de protocolo, servicio HTTP y utilidades de verificación de integridad.

Su relevancia radica en el enfoque: en lugar de forzar a un LLM generativo a producir una respuesta y parsearla, expone directamente la distribución de probabilidad sobre un conjunto cerrado de opciones, lo que facilita la integración en pipelines de clasificación, enrutamiento y agentes donde se necesita una señal numérica calibrada y determinista en lugar de texto. El modelo cuenta con 4.539.918.336 parámetros (aproximadamente 4,54 mil millones) y un límite duro de 262.144 tokens por pregunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-4B híbrido (atención lineal + atención completa periódica) con cabeza de decisión lineal sobre el estado oculto final |
| Parametros totales | 4.539.918.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (límite duro; las peticiones que lo exceden fallan explícitamente) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; posprocesado de probabilidades en FP32) |
| Idiomas soportados | no disponible en la información proporcionada (el ejemplo de la model card usa chino) |
| Licencia | no disponible como identificador estándar; el paquete incluye `LICENSE`, `LICENSE.code` y `NOTICE` |
| Formato de pesos | safetensors (BF16, dos shards: `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) con índice `model.safetensors.index.json` |
| Capacidad de opciones | 1–255 opciones por pregunta; 1–256 preguntas por petición |
| Modalidades | Solo texto y JSON estructurado; rechaza imágenes y vídeo |
| Posición de lectura | Último token no de padding |
| Carga | `modeling_lemondecider.LemonDeciderForDecisionClassification` con `trust_remote_code=True` |
| Tamano del repo | 9,1 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-4B, que combina capas de atención lineal con capas de atención completa periódicas. Sobre ese backbone, LemonDecider añade una cabeza de lectura lineal que se aplica al estado oculto del último token no de padding y produce una distribución sobre hasta 255 opciones. En las capas de atención completa se usa atención no causal con SDPA, de modo que cada pregunta ve el estado completo de la petición. El runtime incluido se encarga del renderizado del protocolo, la plantilla de chat y la temperatura; la model card advierte explícitamente de que no debe añadirse una plantilla de chat propia ni dividir las probabilidades por una temperatura.

Cada pregunta se responde de forma independiente: no hay razonamiento conjunto entre preguntas de una misma petición ni generación de texto intermedio. El modelo soporta tres tipos de pregunta: `choice` (con un objeto de 1–255 opciones nombradas, devuelve probabilidades por opción, la elección seleccionada y una confianza en [0, 1]), `noul` (probabilidad de respuesta afirmativa, con criterios opcionales para los significados falso/verdadero) y `score` (lista ordenada de 2–255 descripciones, devuelve el nivel esperado con base cero y su distribución, que no tiene por qué ser entera).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones de decodificación especulativa ni mecanismos de atención adicionales más allá del esquema híbrido heredado del backbone. Sí se especifica que los pesos se publican en BF16 y que el posprocesado de probabilidades se realiza en FP32, lo que sugiere una preocupación por la estabilidad numérica de las salidas calibradas.

## Capacidades

- Clasificación de decisión tipada: responde preguntas `choice`, `noul` y `score` sobre un estado de texto o JSON, devolviendo probabilidades calibradas en lugar de texto generado.
- Salida estructurada por pregunta: para `choice`, devuelve probabilidades por opción, la opción seleccionada y una confianza en [0, 1]; para `noul`, la probabilidad afirmativa; para `score`, el nivel esperado y su distribución.
- Procesamiento de estado completo: cada una de las 1–256 preguntas de una petición ve el estado completo, sin truncamiento silencioso; si se excede el límite de contexto, la petición falla con error.
- Entrada multimodal limitada a texto y JSON estructurado; rechaza explícitamente imágenes y vídeo.
- Soporte de tool calling / function calling: no disponible como capacidad declarada; el modelo no genera llamadas a herramientas, solo decisiones.
- Soporte de agentes y razonamiento multi-step: no disponible como capacidad generativa; puede usarse como componente de decisión dentro de un agente, pero no razona en varios pasos por sí mismo.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad especial: inferencia en un único forward pass sin bucle de chat, con protocolo de renderizado y posprocesado incluidos en el paquete.
- Verificación de integridad: manifiesto `SHA256SUMS` y script `verify.py` para comprobar todos los ficheros del paquete.

## Casos de uso

- Clasificación de intención en atención al cliente: a partir de un estado con el historial de conversación y los datos del pedido, se define una pregunta `choice` con criterios como `refund`, `delivery` o `account`; el modelo devuelve la distribución de probabilidad y la confianza, lo que permite enrutar el ticket al equipo adecuado y aplicar umbrales de derivación a humano cuando la confianza es baja.
- Moderación y etiquetado de contenido: se plantea una pregunta `noul` del tipo "¿el texto contiene una amenaza?" sobre cada documento; la probabilidad afirmativa sirve como señal calibrada para un sistema de revisión por umbrales, sin necesidad de parsear texto generado.
- Extracción de señales de estado en JSON: dado un objeto JSON con datos de un pedido o una cuenta, se lanzan varias preguntas `choice` y `score` en una sola petición (hasta 256), aprovechando que cada pregunta ve el estado completo y que el límite de 262.144 tokens permite incluir documentos largos.
- Priorización de incidencias: con una pregunta `score` de criterios ordenados como "baja", "media", "alta", el modelo devuelve el nivel esperado y su distribución, lo que permite ordenar una cola de incidencias por urgencia y calibrar el coste de cada nivel.
- Enrutamiento en pipelines de agentes: el modelo actúa como componente de decisión determinista que selecciona la siguiente acción o herramienta a invocar dentro de un agente, sustituyendo a un LLM generativo cuando se necesita una señal numérica reproducible y de baja latencia en un único forward pass.
- Evaluación de respuestas y control de calidad: se define una pregunta `score` sobre la calidad de una respuesta generada por otro modelo, con criterios ordenados; la distribución resultante permite filtrar salidas de baja calidad antes de publicarlas.
- Servicio HTTP local: el paquete incluye `serve.py`, que expone `/health` y `/v1/systemone` en GPU local, lo que facilita desplegar el modelo como microservicio de decisión dentro de una infraestructura existente.

## Benchmarks y rendimiento

La model card publica resultados del Decision Index 0.3 sobre el conjunto público completo: 140.178 peticiones puntuables sobre 43 benchmarks, con puntuaciones corregidas por azar y ajustadas por cobertura (las peticiones no soportadas o sin respuesta cuentan como incorrectas). El índice es la media ponderada fija de cinco áreas, con los benchmarks gold ponderados por 1,2 dentro de cada área.

| Métrica | Puntuación |
|---|---:|
| Decision Index (público) | 74,16 |
| Índice bruto (raw) | 80,07 |
| Breadth skill | 74,02 |

| Área (peso) | Skill | Raw |
|---|---:|---:|
| Knowledge & Reasoning (25,8 %) | 77,65 | 81,69 |
| Language Understanding (25,8 %) | 68,77 | 76,94 |
| Retrieval & Classification (20,0 %) | 72,33 | 78,28 |
| Tools & Automation (18,3 %) | 81,61 | 83,72 |
| Arts & Human Taste (10,0 %) | 69,09 | 80,83 |

| Modelo (Decision Index 0.3, suite pública completa) | Índice | Raw | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este modelo | 74,16 | 80,07 | 77,65 | 68,77 | 72,33 | 81,61 | 69,09 |
| LemonDecider 4B v3.1 | 63,78 | 72,09 | 46,39 | 70,04 | 73,14 | 72,99 | 57,01 |
| LemonDecider 4B v3 | 60,07 | 69,37 | 40,61 | 68,00 | 68,24 | 74,38 | 47,41 |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores corresponden al índice propio de la familia y no son directamente comparables con esos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en BF16 con 4.539.918.336 parámetros, lo que supone aproximadamente 9,1 GB solo para pesos; el repo ocupa 9,1 GB. A ello hay que sumar el estado de activaciones y la ventana de contexto, que puede crecer de forma significativa con entradas cercanas a 262.144 tokens. No se dispone de mediciones oficiales de VRAM para el límite de contexto completo en la información proporcionada.
- GPU recomendadas: no disponible de forma explícita en la model card; el paquete soporta `--device cuda:0` y `--device auto`, que selecciona el primer acelerador disponible y recurre a CPU si no hay ninguno. Por tamaño de pesos, una GPU con 16 GB o más debería alojar los pesos en BF16, aunque el contexto largo exige más memoria.
- ¿Cabe en GPU consumer? Los pesos en BF16 caben en GPUs consumer de 16 GB o más, como una RTX 4090 (24 GB) o una RTX 4080 (16 GB), siempre que el contexto utilizado sea moderado. Para contextos cercanos al límite de 256K no se dispone de datos de viabilidad en consumer.
- Opciones de despliegue: el paquete incluye su propio runtime (`model.py` con API Python y CLI, `serve.py` con servicio HTTP local en GPU con endpoints `/health` y `/v1/systemone`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; dado que usa `trust_remote_code=True` y código de modelado propio (`modeling_lemondecider.py`), el despliegue está pensado para el runtime incluido.
- Latencia y throughput: no disponible. La model card indica que cada pregunta se responde en un único forward pass y que `DEPLOYMENT.md` incluye mediciones de recursos para 256K, pero no se reproducen cifras en la información proporcionada.

## Comparativa con modelos similares

La model card solo compara con versiones anteriores de la misma familia. No se dispone de información sobre modelos comparables de otros autores en la categoría de modelos de decisión.

| Modelo | Parámetros | Contexto | Decision Index (público) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonDecider-4B-preview | 4.539.918.336 | 262.144 tokens | 74,16 | no disponible (ficheros `LICENSE`, `LICENSE.code`, `NOTICE`) | Hugging Face, 510 descargas, 3 likes |
| LemonDecider 4B v3.1 | no disponible | no disponible | 63,78 | no disponible | versión anterior de la familia |
| LemonDecider 4B v3 | no disponible | no disponible | 60,07 | no disponible | versión anterior de la familia |

No se dispone de comparación con alternativas de otros desarrolladores (por ejemplo, modelos de clasificación o cabezas de decisión sobre backbones similares) en la información proporcionada.

## Limitaciones y advertencias

- Clasificación de decisión únicamente: no es un modelo de chat de propósito general y no genera respuestas en texto libre.
- Solo texto: la versión publicada rechaza entradas de imagen y vídeo.
- Una lectura por pregunta: las preguntas se responden de forma independiente, no conjunta, por lo que no hay razonamiento cruzado entre ellas.
- Límite duro de 262.144 tokens por pregunta; las peticiones más largas fallan explícitamente en lugar de truncar el contenido, lo que puede romper pipelines que esperen un truncamiento silencioso.
- El modelo no genera llamadas a herramientas ni razonamiento multi-step; si se usa dentro de un agente, debe ser como componente de decisión, no como planificador.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual, ya que no genera texto; el riesgo se traslada a la calibración de las probabilidades y a la selección de opciones, para lo que se recomienda usar la confianza devuelta y umbrales de derivación.
- Restricciones de licencia para uso comercial: no disponible; la licencia no aparece como identificador estándar y debe consultarse en los ficheros `LICENSE`, `LICENSE.code` y `NOTICE` del paquete antes de cualquier uso en producción.
- Idiomas soportados: no disponible; el ejemplo de la model card está en chino, pero no se confirma cobertura multilingüe.
- El modelo requiere `trust_remote_code=True` y código de modelado propio, lo que implica revisar el código incluido antes de desplegarlo en entornos de producción.
- La puntuación del índice público es solo el 20 % del Full score del board; el 60 % restante corresponde a misma habilidad privada y el 40 % a dominio nuevo privado, por lo que el rendimiento en dominios no vistos no está cubierto por las cifras publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos adicionales.
