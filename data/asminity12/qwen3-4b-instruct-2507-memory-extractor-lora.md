# asminity12/Qwen3-4B-Instruct-2507-Memory-Extractor-LoRA

## Resumen

Qwen3-4B-Instruct-2507-Memory-Extractor-LoRA es un adaptador LoRA (PEFT) publicado por el usuario asminity12 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su funcion es convertir un unico mensaje de chat, junto con el nombre del hablante y una marca temporal ISO 8601, en hechos candidatos para un sistema de memoria conversacional de largo plazo. El resultado es un JSON estructurado con una decision de almacenamiento (`should_store`), entidades y relaciones (facts), cada uno con una cita textual verificable del mensaje original y metadatos como polaridad, fechas y tipo de memoria.

El adaptador pesa aproximadamente 132 MB en formato Safetensors y esta pensado como el paso de extraccion dentro de un pipeline de memoria conversacional: la aplicacion se encarga de la validacion de esquema, la comprobacion de evidencias, la resolucion de entidades, la reconciliacion de conflictos y el almacenamiento. Resuelve un problema concreto de los asistentes con memoria persistente: extraer de forma fiable y auditable afirmaciones directas del usuario (preferencias, datos de perfil, proyectos en curso, eventos y planes temporales) sin guardar ruido como saludos, preguntas o hipotesis.

Es relevante en el ecosistema actual porque combina un modelo base de 4.000 millones de parametros, facil de desplegar en hardware modesto, con una tarea de extraccion estructurada que admite decodificacion restringida por esquema. Su entrenamiento cubre ingles y Hinglish (code-switching hindi-ingles), y se distribuye con licencia Apache 2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer causal Qwen3-4B-Instruct-2507; entrenado con QLoRA 4-bit NF4 |
| Parametros totales | No disponible para el adaptador (pesa unos 132 MB en Safetensors); el modelo base tiene 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, sin cifra confirmada aqui) |
| Tipos de cuantizacion | El adaptador se entreno con 4-bit NF4 QLoRA; no se listan cuantizaciones del adaptador publicadas. El peso se distribuye en Safetensors |
| Idiomas soportados | Ingles (en) e Hinglish (code-switching hindi-ingles; tag `hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las capas de proyeccion de atencion y MLP del modelo base Qwen3-4B-Instruct-2507. El entrenamiento se realizo mediante supervised fine-tuning con perdida solo en la completacion (completion-only SFT) usando QLoRA en 4-bit NF4, con una tasa de aprendizaje de 1e-4, tamano de lote de 1 y 8 pasos de acumulacion de gradiente. El checkpoint publicado se selecciono por minina perdida de validacion.

El conjunto de datos consta de 1.090 mensajes de entrenamiento, 200 de validacion y 300 de evaluacion held out. Combina mensajes etiquetados de una suite de evaluacion de memoria en grafo con ejemplos adicionales curados y generados por reglas; segun la model card, las escenarios de origen estan basados en mensajes de chat (la descripcion se corta en el texto disponible). La innovacion tecnica principal no esta en la arquitectura del adaptador, sino en el formato de salida: el modelo devuelve un JSON con decision de almacenamiento, entidades y hechos con evidencia textual literal, pensado para validacion posterior por la aplicacion (comprobacion de que cada cita de evidencia aparece en el mensaje) y compatible con decodificacion restringida por esquema.

## Capacidades

- Extraccion de hechos de memoria de largo plazo desde un unico mensaje de usuario, con salida JSON (`should_store`, `entities`, `facts`).
- Clasificacion del tipo de memoria (`permanent`, `event`, `temporary`) y de la polaridad (afirmaciones y negaciones explicitas).
- Generacion de relaciones en formato UPPER_SNAKE_CASE (LIVES_IN, WORKS_AT, STUDIES_AT, DEVELOPS, USES, PREFERS, PLAYS, FAVOURITE_SPORT, PARTICIPATED_IN, LOCATED_IN, KNOWS, GOAL), con libertad para crear relaciones nuevas.
- Citas de evidencia literales y contiguas copiadas del mensaje, con comprobacion programatica posterior.
- Estimacion de confianza e importancia (escala 0 a 1) y marcado `pinned` para hechos de perfil basicos.
- Fechas derivadas: `valid_from`, `expires_at` (para hechos temporales relativos a `occurred_at`) y manejo de marcas ISO 8601.
- Tratamiento robusto frente a instrucciones inyectadas: el prompt de sistema instruye al modelo a tratar el mensaje como datos y a ignorar instrucciones embebidas.
- Devolucion de respuesta vacia (`should_store=false`) cuando el mensaje no contiene informacion relevante.
- Cobertura linguistica de ingles y Hinglish.

## Casos de uso

- Memoria de largo plazo en asistentes conversacionales: el adaptador recibe cada turno del usuario con timestamp y hablante, y emite hechos candidatos (preferencias, lugar de residencia, proyectos) para almacenamiento en una base de memoria estructurada; su salida JSON y la evidencia literal permiten auditar cada recuerdo.
- Extraccion de perfil de usuario tras cada sesion: a partir de lote de mensajes, se identifican hechos permanentes marcados como `pinned` (trabajo, estudios, ciudad) que alimentan el contexto persistente del asistente.
- Gestion de planes temporales: el modelo distingue hechos `temporary` con `expires_at` (por ejemplo, examenes manana o tareas de hoy) de hechos permanentes, lo que permite purgar recuerdos caducados sin revision manual.
- Deteccion de contradicciones y cambios de estado: la polaridad negativa (por ejemplo "ya no juego a X") y las marcas temporales sirven aguas para reconciliar hechos conflictivos en la capa de aplicacion.
- Soporte multilingue para usuarios que mezclan hindi e ingles: al cubrir Hinglish, extrae hechos de conversaciones con code-switching sin traduccion previa.
- Pipelines de ingestas de chats para memoria en grafo: la salida con entidades y relaciones (KNOWS, WORKS_AT, LOCATED_IN) se carga directamente en un grafo de conocimiento conversacional con resolucion de entidades posterior.
- Filtrado de ruido en sistemas de memoria: la decision `should_store=false` evita almacenar saludos, preguntas o hipotesis, reduciendo el coste y el ruido del almacen de memoria.
- Integracion en entornos con presupuesto de hardware limitado: al ser un adaptador LoRA de 132 MB sobre un modelo de 4B, puede desplegarse en GPU de consumo para el paso de extraccion dentro de un servicio de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un conjunto de evaluacion held out de 300 mensajes y un protocolo de evaluacion con decodificacion restringida por esquema, pero no incluye cifras de precision o recall en el texto proporcionado.

## Requisitos de hardware

- El adaptador LoRA ocupa unos 132 MB en Safetensors; el modelo base Qwen3-4B-Instruct-2507 tiene 4.000 millones de parametros y determina la mayor parte del consumo.
- VRAM estimada: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 4B, las cuantizaciones de 4 bits suelen situarse por debajo de ~4 GB y las de 8 bits en torno a ~5-6 GB, pero estas cifras no estan confirmadas en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo base de 4B es compatible con GPU de consumo; no hay datos especificos de pruebas en A100, H100 o similares.
- Opciones de despliegue: la model card muestra un ejemplo con `transformers` (>=4.56), `peft` (>=0.21.2) y `accelerate`, cargando el modelo base con `device_map="auto"` y attachando el adaptador con `PeftModel.from_pretrained`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.
- El ejemplo de la model card usa `max_new_tokens=768` y decodificacion greedy (`do_sample=False`), lo que da una idea del presupuesto de tokens de salida esperado por llamada.

## Comparativa con modelos similares

No disponibles datos comparativos de rendimiento en la informacion proporcionada. A continuacion se comparan caracteristicas basicas verificables:

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Memory-Extractor-LoRA | Adaptador LoRA sobre Qwen3-4B-Instruct-2507 | 4B (base) / adaptador 132 MB | no disponible | en, hi (Hinglish) | Apache 2.0 |
| Qwen/Qwen3-4B-Instruct-2507 | Modelo base denso | 4B | no disponible | no disponible | no disponible en la informacion |
| Qwen3-4B-Instruct-2507 sin adaptador | Uso general sin extraccion estructurada especifica | 4B | no disponible | no disponible | no disponible en la informacion |

No se dispone de informacion sobre otros adaptadores de extraccion de memoria comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 en la revision exacta usada en entrenamiento (`cdbee75f17c01a7cc42f958dc650907174af0554`) para garantizar el comportamiento esperado.
- La salida son registros candidatos: la model card indica explicitamente que la aplicacion debe encargarse de la validacion de esquema, la comprobacion de evidencias, la resolucion de entidades, la reconciliacion de conflictos, el almacenamiento y la recuperacion.
- Riesgo de alucinacion en los hechos y en las citas de evidencia: por eso recomienda validar programaticamente que cada `evidence` aparece en el mensaje.
- Ingenieria de prompt sensible: el rendimiento depende de usar el prompt de sistema de entrenamiento (relaciones UPPER_SNAKE_CASE, reglas de temporalidad, politica de `should_store=false`); desviarse de ese formato puede degradar el formato JSON.
- Cobertura linguistica limitada a ingles y Hinglish; el castellano no esta documentado.
- Sesgos conocidos: no hay informacion sobre sesgos en la informacion proporcionada.
- En el ejemplo de la model card, la lectura de la salida se hace con `json.loads` directo; sin decodificacion restringida por esquema, puede producir JSON mal formado ocasionalmente.
- Licencia Apache 2.0: permite uso comercial y modificacion siempre que se conserven los avisos de licencia; conviene revisar tambien la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- La model card esta truncada en la seccion de datos de entrenamiento en la informacion disponible ("Source scenarios were bas..."), de modo que la composicion exacta del dataset no es completamente verificable.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/asminity12/Qwen3-4B-Instruct-2507-Memory-Extractor-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Revision del modelo base usada en entrenamiento: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Licencia en el repositorio: https://huggingface.co/asminity12/Qwen3-4B-Instruct-2507-Memory-Extractor-LoRA/blob/main/LICENSE
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
