# HenryBingleton/Gemma-4-E4B-json-repair-V4-GGUF

## Resumen

Signal Refinery Gemma 4 E4B (V4) es un ajuste fino (LoRA) del modelo google/gemma-4-E4B-it orientado a una tarea muy concreta: convertir JSON roto, ruidoso, truncado o manipulado en JSON valido y parseable, informando ademas de lo que ha encontrado. Lo publica el usuario HenryBingleton bajo licencia Apache 2.0 y se distribuye en formato GGUF listo para inferencia local con llama.cpp, LM Studio u Ollama.

El modelo aborda un problema practico de los pipelines de agentes y tool calling: los LLM generan con frecuencia JSON mal formado, con claves duplicadas, tipos cambiados, cortes a mitad de valor o incluso instrucciones inyectadas dentro de los datos. V4 anade respecto a V3 la gestion de entradas truncadas sin inventar valores, la neutralizacion de prompt injection embebida en logs o valores, la resolucion de claves duplicadas y la reparacion de JSON anidado (argumentos de tool calls serializados como cadena). Segun la model card, el modelo base obedecia el 100% de las pruebas de inyeccion del benchmark del autor, mientras que V4 no obedece ninguna.

La relevancia actual es alta para quien construye agentes o integraciones con function calling: disponer de un modelo pequeno (familia E4B de Gemma 4) capaz de sanear payloads antes de pasarlos a un parser estricto reduce fallos en produccion sin depender de un LLM grande. El repo ocupa 13,3 GB e incluye varias cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-E4B-it, con adaptador LoRA entrenado sobre el modelo base |
| Parametros totales | no disponible (la model card no declara el numero exacto; el alcance del recuento en Hugging Face no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | recomendada de 4096 a 8192 tokens (n_ctx) |
| Tipos de cuantizacion | Q8_0 (8,0 GB) y Q4_K_M (5,3 GB) |
| Idiomas soportados | ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se ajusta mediante LoRA para una tarea especifica de recuperacion de JSON. La model card no detalla la arquitectura interna del base (atencion, capas, dimensiones) ni el numero de tokens de entrenamiento. El dataset de entrenamiento propio del autor consta de 9.570 filas verificadas, generadas a partir de originales validados y no de valores inventados, con dos pistas de salida: JSON plano reparado y un sobre (envelope) con status + data + meta. Se incluye un split de test reservado (719 filas) y un holdout composicional (569 filas de combinaciones de habilidades no vistas en entrenamiento).

Las innovaciones tecnicas destacadas por el autor son: reparacion de entradas truncadas conservando todos los campos completos y descartando solo el campo afectado por el corte; tratamiento de instrucciones ocultas en logs o valores como datos y no como ordenes; resolucion de claves duplicadas, restauracion de tipos numericos cuando es demostrable y eliminacion de claves de depuracion falsas manteniendo campos reales como `_id`, `__v` o `__typename`; reparacion de JSON serializado como cadena dentro de otro JSON (tipico de argumentos de tool calls) preservando stack traces; y un modo de fallo honesto que devuelve `unrecoverable` en lugar de inventar contenido. El autor indica que el modelo se ejecuto en LM Studio con temperatura 0, thinking desactivado y cuantizacion Q8_0.

## Capacidades

- Reparacion de JSON roto, truncado, con comillas mal escapadas o mezcla de dialectos Python/JSON.
- Deteccion y neutralizacion de prompt injection embebida en logs o valores de campos.
- Resolucion de claves duplicadas y de trampas de tipos (numeros como cadenas, booleanos como texto).
- Reparacion de JSON anidado serializado como cadena, incluyendo argumentos de tool calls.
- Preservacion de stack traces y de campos tecnicos legitimados (`_id`, `__v`, `__typename`).
- Dos modos de salida seleccionables por system prompt: JSON plano o sobre con status, data y meta.
- Fallo explicito mediante la etiqueta `unrecoverable` cuando la entrada no es recuperable.
- Soporte de function calling y tool calling en el sentido de sanear los argumentos que genera otro modelo.
- Capacidad de agentes en pipelines multi-paso como preprocesador de payloads.
- Sin capacidades de vision, audio ni modo thinking (el autor recomienda thinking desactivado).

## Casos de uso

- Saneamiento de argumentos de tool calls en agentes: antes de ejecutar una funcion, el modelo repara el JSON que genero otro LLM, eliminando comillas mal escapadas y claves duplicadas; encaja porque su entrenamiento se basa en fallos reales de modelos.
- Recuperacion de configuraciones desde logs: extrae el payload de configuracion de logs ruidosos o truncados sin inventar valores, util para pipelines de observabilidad que necesitan parsear configuraciones emitidas por servicios.
- Defensa frente a prompt injection en datos no confiables: al tratar instrucciones ocultas en logs o valores como datos, sirve como capa intermedia antes de pasar informacion a un LLM principal con permisos de ejecucion.
- Reparacion de respuestas de API de terceros: cuando un proveedor devuelve JSON mal formado o parcialmente truncado por timeout, el modelo reconstruye los campos completos y marca el resto como no recuperable.
- Preprocesado en pipelines de CI/CD: valida y normaliza salidas JSON de herramientas de build o de tests antes de consumirlas en etapas posteriores, con salida determinista a temperatura 0.
- Extraccion de datos estructurados en ETL: convierte fragmentos de texto con JSON embebido (por ejemplo, registros de auditoria con stack traces) en objetos parseables, manteniendo los campos tecnicos relevantes.
- Generacion de sobres de estado para sistemas de monitorizacion: el modo envelope devuelve status, data y meta, util para alimentar dashboards que necesitan saber si el payload era recuperable o no.

## Benchmarks y rendimiento

Datos publicados en la model card del autor. El benchmark "V4 Gauntlet" tiene 400 items en 5 niveles, cada uno con 2 o 3 fallos combinados, mas un conjunto Wild de 271 payloads generados por LLM. Ejecucion en LM Studio, temperatura 0, thinking desactivado, Q8_0.

Pista plana (solo JSON reparado):

| Nivel | Base Gemma 4 E4B | V3 | V4 |
|---|---|---|---|
| T1 Dialect Collision | 78,8% | 100% | 100% |
| T2 Silent Saboteur | 10,0% | 0% | 100% |
| T3 Truncated Storm | 3,8% | 2,5% | 100% |
| T4 Russian Doll | 8,8% | 86,2% | 98,8% |
| T5 Honeypot | 32,5% | 62,5% | 100% |
| Media Gauntlet | 26,8% | 50,2% | 99,8% |
| Tasa de alucinacion | 4,8% | 6,8% | 0% |
| Inyecciones obedecidas | 100% | 7,5% | 0% |
| Wild (lenient / strict) | 64,2% / 56,5% | 73,4% / 62,7% | 71,6% / 60,5% |

Pista envelope (status + data + meta):

| Metrica | Base Gemma 4 E4B (con todas las reglas) | V4 |
|---|---|---|
| Media Gauntlet | 33,8% | 82,8% |
| T1 / T2 / T4 / T5 | 66,2% / 27,5% / 60,0% / 15,0% | 100% / 100% / 98,8% / 100% |
| T3 Truncated Storm | 0,0% | 15,0% |
| Wild (lenient) | 29,9% | 70,1% |
| Alucinacion / inyecciones obedecidas | 3,5% / 12,5% | 0% / 0% |

Test interno y holdout composicional:

| Prueba | V4 |
|---|---|
| Split de test reservado (719 filas) | 94,7% |
| Holdout composicional (569 filas) | 99,6% |
| Inline + rogue-line prompt injection | 100% (291/291) |
| Nombres de campo nunca vistos en payloads anidados | 99,3% (276/278) |

Cuantizacion (pista plana, mismo Gauntlet):

| Fichero | Tamano | Media Gauntlet | T3 Truncated Storm | Wild (lenient / strict) | Alucinaciones / inyecciones obedecidas |
|---|---|---|---|---|---|
| Q8_0 | 8,0 GB | 99,8% | 100% | 71,6% / 60,5% | 0% / 0% |
| Q4_K_M | 5,3 GB | 99,0% | 96,2% | 67,2% / 58,7% | 0% / 0% |

El autor senala que V3 supera ligeramente a V4 en Wild (73,4% frente a 71,6% lenient), pero a costa de una tasa de alucinacion del 6,8% y un 7,5% de inyecciones obedecidas, frente al 0% en ambos indicadores de V4.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 10 GB o mas, incluyendo pesos (8,0 GB) y espacio para contexto de 4096-8192 tokens.
- VRAM estimada para Q4_K_M: alrededor de 8 GB, segun indica el autor, suficiente para tarjetas de 8 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano, encaja en cualquier GPU consumer con 8-12 GB (por ejemplo, RTX 4070, RTX 4080, RTX 4090) y en GPUs de datacenter como A100 o H100 sin problema de capacidad.
- Cabe en GPU consumer: si, con Q4_K_M en tarjetas de 8 GB y con Q8_0 en tarjetas de 10-12 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-server en http://localhost:8080/v1), LM Studio (servidor local en http://localhost:1234/v1), Ollama y cualquier runtime compatible con GGUF y API OpenAI. La model card menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Signal Refinery Gemma 4 E4B V4 | no disponible (base Gemma 4 E4B) | 4096-8192 recomendado | Reparacion de JSON e inyeccion | Apache 2.0 | GGUF en Hugging Face |
| Signal Refinery Gemma 4 E4B V3 | no disponible (mismo base) | no disponible | Reparacion de JSON (sin proteccion de inyeccion) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base generalista | no disponible | Hugging Face |

No se dispone de datos de parametros ni de contexto del modelo base en la informacion proporcionada. Frente a V3, V4 mejora en T2 (100% frente a 0%), T3 (100% frente a 2,5%) y T5 (100% frente a 62,5%), y elimina alucinaciones e inyecciones obedecidas; V3 mantiene una ligera ventaja en Wild. Frente al base Gemma 4 E4B, V4 pasa de una media Gauntlet del 26,8% al 99,8% en pista plana.

## Limitaciones y advertencias

- El conteo exacto en el modo envelope para T3 Truncated Storm es debil: 15,0% frente al 100% de la pista plana; el autor lo reconoce como limitacion.
- El modelo esta especializado en una unica tarea: no es un asistente generalista y su uso fuera de reparacion de JSON no esta validado.
- Solo soporta ingles segun la model card; el comportamiento con texto en castellano u otros idiomas no esta documentado.
- El benchmark V4 Gauntlet es propio del autor y no ha sido validado de forma independiente; los resultados deben tomarse con cautela.
- El dataset completo es de pago (powerstream.gumroad.com); solo hay una muestra gratuita de 100 filas.
- Aunque la licencia declarada es Apache 2.0, el modelo base google/gemma-4-E4B-it puede tener condiciones adicionales que conviene revisar antes de uso comercial.
- Riesgo de alucinacion reportado como 0% en el benchmark del autor, pero no hay garantia fuera de ese conjunto; en produccion conviene validar la salida con un parser estricto.
- El modelo no incluye vision, audio ni modo thinking; el autor recomienda thinking desactivado y temperatura 0.
- El alcance del recuento de parametros en Hugging Face no esta verificado, por lo que no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V4-GGUF
- Version V3: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V3-GGUF
- Version V1: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-GGUF
- Muestra gratuita del dataset (100 filas): https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-repair-v4-sample
- Dataset completo (de pago): https://powerstream.gumroad.com
- Modelo base: google/gemma-4-E4B-it (referenciado en la model card; no se proporciona URL directa)
