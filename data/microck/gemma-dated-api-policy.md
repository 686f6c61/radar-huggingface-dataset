# Microck/gemma-dated-api-policy

## Resumen

Gemma dated api policy es un adaptador LoRA de atención (attention LoRA) desarrollado por Microck sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer Mixture-of-Experts de Google con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token. El adaptador se entrenó específicamente para la White Circle Halo Competition, una competición centrada en la toma de decisiones de política (policy decisions) sobre APIs de herramientas no vistas durante el entrenamiento, es decir, el modelo debe decidir cuándo invocar una herramienta, cuándo denegar una petición por política y cuándo responder que no dispone de información suficiente.

El problema que aborda es el de la generalización de políticas de uso de herramientas a APIs nuevas: un agente debe respetar reglas de negocio (por ejemplo, denegar peticiones explícitamente prohibidas) sin haber visto previamente el esquema concreto de la API. El adaptador se entrenó durante una época sobre 2.000 "mundos API" ejecutables con dos GPUs H200, rango 8 y una longitud máxima de secuencia de 2.112 tokens.

La relevancia actual es doble: por un lado, es un ejemplo de adaptación ligera (PEFT) de un MoE grande para una tarea de tool calling con restricciones de política; por otro, la model card documenta con transparencia resultados mixtos (mejoras en algunos conjuntos, degradación en otros), lo que resulta útil como caso de estudio sobre evaluación de adaptadores y selección de checkpoints. El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de atención sobre transformer Mixture-of-Experts (modelo base google/gemma-4-26B-A4B-it) |
| Parametros totales | 26B en el modelo base; el adaptador LoRA tiene rango 8 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | ~4B en el modelo base (MoE) |
| Longitud de contexto | Entrenado con secuencia máxima de 2.112 tokens; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención (attention LoRA) de rango 8 aplicado sobre el modelo base Gemma 4 26B A4B IT, un transformer con arquitectura Mixture-of-Experts que activa aproximadamente 4.000 millones de parámetros por token. El adaptador se carga con Transformers y PEFT sobre la revisión `4d7ae4984b7db7de8f8457170b3f1a419ee76d52` del modelo base.

El entrenamiento se realizó durante una época sobre 2.000 mundos API ejecutables, con dos GPUs H200, semilla 13 y una longitud máxima de secuencia de 2.112 tokens. Los datos de entrenamiento consisten en "mundos" con esquemas de cláusulas, un motor de ejecución y un verificador; el generador independiente de lockers comparte el esquema de cláusulas, el motor de ejecución y el verificador con el generador de entrenamiento. La model card no especifica el número total de tokens de entrenamiento ni si se emplearon RLHF o DPO; indica únicamente que el adaptador se entrenó para la competición y que los resultados describen una sola semilla de entrenamiento. La selección de checkpoint se hizo con datos de desarrollo (semilla fresca 1) y se preregistraron tres condiciones de selección antes de la generación.

## Capacidades

- Toma de decisiones de política sobre APIs de herramientas: decide si invocar una herramienta, denegar una petición o responder que no puede contestar.
- Tool calling / function calling en APIs no vistas durante el entrenamiento.
- Generalización a esquemas de herramientas nuevos gracias al entrenamiento sobre 2.000 mundos API ejecutables.
- Manejo de peticiones explícitamente denegadas: el adaptador reduce la tasa de escritura indebida frente al modelo base (44/180 frente a 116/180 en el conjunto de 180 peticiones denegadas).
- Razonamiento de varios pasos dentro de un mundo API (paso 1.000 evaluado sobre 1.200 mundos emparejados).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Agentes de atención al cliente con reglas de negocio: el adaptador puede decidir cuándo una petición debe denegarse por política (por ejemplo, cambios de datos sensibles) en lugar de ejecutar la herramienta, reduciendo escrituras indebidas en APIs no vistas.
- Integración de herramientas en pipelines de automatización: permite conectar un agente a APIs nuevas sin reentrenar el modelo base, cargando el adaptador LoRA sobre Gemma 4 26B A4B IT con PEFT.
- Evaluación de políticas de acceso en entornos sandbox: útil para probar cómo un agente respeta cláusulas de denegación en mundos API simulados antes de desplegarlo en producción.
- Investigación en generalización de tool calling: sirve como referencia para estudiar la transferencia de políticas de herramientas a esquemas no vistos, con evaluadores emparejados y verificadores incluidos en el checkout de la competición.
- Asistentes que deben abstenerse ante preguntas sin respuesta: el adaptador mantiene una tasa de respuesta a preguntas no contestables (74/96 frente a 78/96 del base), lo que lo hace adecuado para flujos donde la abstención es preferible a la invención.
- Prototipado de agentes multi-paso con contexto moderado: con secuencias de hasta 2.112 tokens, encaja en tareas de planificación de pocos pasos sobre APIs acotadas.
- Selección de checkpoint en competiciones o benchmarks: la model card documenta el proceso de selección (paso 300 frente a paso 1.000), útil como plantilla metodológica para evaluar adaptadores.

## Benchmarks y rendimiento

Resultados publicados en la model card (una sola semilla de entrenamiento):

| Conjunto | Modelo base | Adaptador |
|---|---|---|
| Mundos emparejados paso 1.000 (1.200 mundos, 3 semillas) | 686 pasan | 775 pasan |
| Peticiones denegadas explícitas (180) | 116 escrituras | 44 escrituras |
| Mundos frescos estrictos (600) | 332/600 | 307/600 (paso 1.000); 375/600 (paso 300) |
| QA no contestable (96) | 78/96 | 74/96 (paso 1.000); 77/96 (paso 300) |
| Held-out original (600, paso 300) | no disponible | 445/600 |
| Confirmación de denegaciones (600 mundos, paso 300) | 62/90 | 90/90 |
| Held-out de denegaciones (600 mundos, paso 300) | 54/90 | 86/90 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base tiene 26B parámetros totales y ~4B activos, por lo que en precisión completa requiere del orden de decenas de GB, y en cuantización de 4 bits podría reducirse notablemente (cifras exactas no disponibles).
- GPU recomendadas: el entrenamiento se realizó con dos H200; para inferencia se recomiendan A100, H100 o H200 para el modelo base sin cuantizar.
- Cabe en GPU de consumo: no disponible; con cuantización agresiva podría ser posible en GPUs de 24 GB, pero no hay datos confirmados.
- Opciones de despliegue: Transformers + PEFT (según la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Microck/gemma-dated-api-policy | 26B (adaptador LoRA rango 8 sobre Gemma 4 26B A4B IT) | 2.112 tokens de entrenamiento | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos | no disponible | no disponible | Hugging Face |
| Adaptadores LoRA de tool calling comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Resultados basados en una sola semilla de entrenamiento; la model card advierte explícitamente de esta limitación.
- El adaptador empeora en algunos conjuntos: los mundos frescos estrictos bajan de 332/600 a 307/600 y el QA no contestable de 78/96 a 74/96 en el paso 1.000.
- La model card menciona un "error de precedencia original" que afecta a la interpretación de los resultados.
- El paso 300 seleccionado como checkpoint final se eligió usando datos que después sirvieron como desarrollo, lo que puede inflar las métricas de confirmación.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo puede escribir en peticiones denegadas en una minoría de casos (44/180 en el conjunto de denegaciones del paso 1.000).
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener sus propias condiciones que deben verificarse.
- Contexto de entrenamiento limitado a 2.112 tokens; no se recomienda para tareas que requieran ventanas más largas sin validación adicional.
- Repositorio con 0 descargas y 0 me gusta: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Microck/gemma-dated-api-policy
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de la competición White Circle Halo: no disponible en la información proporcionada
- Paper o blog del adaptador: no disponible en la información proporcionada
