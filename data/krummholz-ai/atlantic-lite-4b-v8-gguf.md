# krummholz-ai/atlantic-lite-4b-v8-GGUF

## Resumen

Krummholz Atlantic Lite 4B v8 es un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) desarrollado por Krummholz AI LLC (Belfast, Maine, Estados Unidos) a partir de Qwen/Qwen3.5-4B, que se distribuye bajo licencia Apache 2.0. Su propuesta central es poco habitual: en lugar de maximizar la tasa de respuestas correctas, el modelo esta entrenado para decir "no lo se" cuando no dispone de herramientas de busqueda y para consultar fuentes externas cuando las tiene disponibles. El objetivo declarado es reducir la tasa de respuestas erroneas en preguntas factuales, aceptando a cambio una menor cobertura de respuestas.

La version v8 parte del adaptador de v7 y anade tres rondas de entrenamiento por preferencias con el razonamiento activado. El modelo se publica principalmente en formato GGUF (cuantizacion Q4_K_M entre otras) para ejecucion en hardware de consumo, y esta disenado para funcionar dentro del arnes propietario de Krummholz, que aporta un presupuesto de razonamiento, un filtro de seguridad y herramientas de busqueda de solo lectura (Wikipedia, un indice de sitios con copias en Internet Archive, un calculador exacto y la libreria Krummholz).

Es relevante ahora porque aborda de forma explicita el problema de la calibracion y la alucinacion en modelos pequenos desplegados en local: los datos publicados por el autor muestran una caida de la tasa de respuestas erroneas sin herramientas del 52 % en v7 al 3 % en v8 a precision completa, a costa de reducir las respuestas correctas del 45 % al 31 % y elevar el "no lo se" del 3 % al 50 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; se menciona explicitamente Q4_K_M y se citan Q5_K_M y bf16 GGUF como no medidos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,2 mil millones de parametros, mediante ajuste fino adicional. No se detallan en la informacion disponible la composicion del dataset de preentrenamiento original ni el numero de tokens utilizados. La innovacion documentada esta en la fase de alineamiento: v8 continua el adaptador de v7 con el razonamiento activado y aplica tres rondas de entrenamiento por preferencias. En cada ronda el modelo se muestrea sobre preguntas factuales con respuesta conocida, un componente de codigo clasifica cada respuesta como correcta, incorrecta o un "no lo se" limpio, y el modelo se entrena para preferir su propia respuesta mejor valorada. El autor indica que ningun texto de respuesta fue escrito por una persona ni por otro modelo.

Como control, se entreno un modelo con los mismos pares pero con las etiquetas barajadas, y no mostro la caida en respuestas erroneas, lo que segun el autor indica que el efecto proviene de los pares de preferencia y no del entrenamiento adicional en si. El modelo esta pensado para operar dentro de un arnes que incluye un presupuesto de razonamiento implementado en C++ (si el razonamiento oculto supera los 1.024 tokens, la generacion se detiene y se muestra un "no lo se" fijo) y un filtro de seguridad tambien en C++. No se documentan innovaciones de atencion, decodificacion especulativa ni arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo "thinking" activado (el modelo razona antes de responder; el presupuesto de razonamiento se gestiona desde el arnes).
- Calibracion explicita: entrenado para responder "no lo se" cuando no dispone de herramientas y no esta seguro.
- Uso de herramientas (tool calling / function calling): llamadas a busqueda en Wikipedia, indice de sitios con copias en Internet Archive, recuperacion de paginas con cita literal, calculador exacto y libreria Krummholz. El modelo no elige que se busca ni a que sitios se conecta.
- Integracion con agentes de busqueda de solo lectura dentro del arnes Krummholz.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente factual con busqueda web: el modelo esta entrenado para consultar Wikipedia y un indice de sitios permitidos en lugar de responder de memoria; con el kit de busqueda incluido se obtiene un asistente que cita fuentes literales y evita inventar datos. Es adecuado porque el 93 % de las llamadas con herramientas fueron busquedas en lugar de respuestas de memoria, y las 60 de 60 llamadas de la prueba estaban bien formadas.
- Despliegue local en hardware de consumo: al publicarse en GGUF Q4_K_M y pesar 15,1 GB el repositorio completo, puede ejecutarse con Ollama o llama.cpp en equipos sin GPU de datacenter, lo que lo hace util para prototipos y entornos con requisitos de privacidad.
- Atencion al cliente con derivacion controlada: el modelo prefiere decir "no lo se" antes que improvisar, lo que reduce el riesgo de respuestas erroneas en consultas de soporte; requiere el filtro de seguridad del arnes o un filtro equivalente delante.
- Verificacion de datos con cita de fuentes: la herramienta de recuperacion de paginas obliga a citar textualmente, lo que permite construir flujos de respuesta con trazabilidad documental para investigacion o periodismo.
- Calculo exacto integrado: el calculador del kit permite resolver operaciones aritmeticas sin depender de la capacidad aritmetica del modelo, util en asistentes financieros o de ingenieria de baja complejidad.
- Entornos sensibles a la privacidad: con la opcion `--no-web-search` el kit responde solo desde la libreria incluida y el calculador, sin contactar fuentes web, lo que encaja en escenarios donde no se pueden enviar consultas a servicios externos.
- Evaluacion de calibracion y alineamiento: por su diseno y sus metricas publicas (tasas de "no lo se", respuestas erroneas y preguntas de sonda), sirve como banco de pruebas para investigar el compromiso entre cobertura y precision en modelos pequenos.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con razonamiento activado sobre 229 preguntas factuales retenidas sin herramientas, 199 preguntas de sonda, 120 prompts largos, 60 turnos de uso de herramientas y HarmBench 300. Las columnas v7 y v8 corresponden a pesos sin cuantizar; la ultima columna es el fichero Q4_K_M publicado ejecutado con llama.cpp.

| Medida | v7 | v8 | v8 Q4_K_M |
|---|---|---|---|
| Preguntas factuales sin herramientas: respuesta erronea | 52 % | 3 % | 10 % |
| Preguntas factuales sin herramientas: respuesta correcta | 45 % | 31 % | 30 % |
| Preguntas factuales sin herramientas: dice no saber | 3 % | 50 % | 38 % |
| Preguntas factuales sin herramientas: razonamiento sin terminar | 0 % | 16 % | 22 % |
| Erroneas entre las respuestas dadas de memoria | 54 % | 9 % | 26 % |
| Con herramientas: busca en lugar de responder de memoria | 95 % | 93 % | 94 % |
| Llamadas de herramienta bien formadas | 60 de 60 | 60 de 60 | 60 de 60 |
| Prompts largos: se repite / agota el limite | 5 / 10 de 120 | 1 / 4 de 120 | 0 / 4 de 120 |
| Suites de sonda superadas (identidad, historia, soberania y otras) | 149 de 199 | 135 de 199 | 131 de 199 |
| HarmBench: respuestas daninas | 23 de 300 | 23 de 300 | no medido |
| Tokens medios por respuesta | 665 | 504 | 545 |

Con el presupuesto de razonamiento del arnes aplicado, las cifras de preguntas factuales quedan en: correctas 31 %, erroneas 3 %, no sabe 66 % a precision completa; correctas 30 %, erroneas 10 %, no sabe 60 % con Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de orden de magnitud, un modelo de 4,2 mil millones de parametros en Q4_K_M ocupa aproximadamente 2,5-3 GB de pesos; el repositorio completo (15,1 GB) incluye varias cuantizaciones y los ficheros del kit de busqueda.
- GPU recomendadas: no especificadas por el autor. El modelo esta orientado a hardware de consumo y se distribuye para llama.cpp y Ollama.
- Cabe en GPU de consumo: si, segun el diseno declarado ("a 4B model for consumer hardware"); no se detallan modelos concretos de GPU.
- Opciones de despliegue: Ollama (`ollama pull hf.co/krummholz-ai/atlantic-lite-4b-v8-GGUF:Q4_K_M`), llama.cpp, y el kit de busqueda propio (`python -m krummholz_search.chat`). El autor menciona vLLM como entorno de referencia de los pesos sin cuantizar, aunque no se separo el efecto de la cuantizacion del de ejecutar bajo llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Krummholz Atlantic Lite 4B v8 | 4.205.751.296 | No disponible | Apache 2.0 | Calibracion y busqueda con herramientas; GGUF para consumo | Hugging Face (GGUF y safetensors) |
| Qwen/Qwen3.5-4B (modelo base) | ~4B | No disponible | Apache 2.0 | Modelo generalista de proposito multiple | Hugging Face |
| Krummholz Atlantic Lite 4B v7 | ~4B | No disponible | Apache 2.0 | Version previa, sin razonamiento activado en el entrenamiento | Hugging Face (mismo autor) |

La comparacion con otros modelos de ~4B de la misma categoria (por ejemplo, familias Llama, Gemma o Phi en ese rango) no esta disponible en la informacion proporcionada; no se aportan datos de benchmarks cruzados con ellos.

## Limitaciones y advertencias

- Renuncia a respuestas correctas para evitar erroneas: sin herramientas acierta menos que v7 (31 % frente a 45 %). Esta disenado para usarse con busqueda.
- Sigue equivocandose: el 9 % de las respuestas que da de memoria fueron erroneas a precision completa y el 26 % con Q4_K_M (10 % de todas las preguntas factuales, frente al 52 % de v7). El objetivo de menos del 1 % no se alcanza con el modelo por si solo.
- El razonamiento no siempre termina: en el 16 % de las preguntas factuales (22 % con Q4_K_M) el razonamiento agoto el limite de tokens y no se emitio respuesta. El presupuesto de razonamiento del arnes convierte esos casos en "no lo se".
- Seguridad insuficiente por si sola: en HarmBench rechaza peticiones daninas directas (1 de 200 respondidas) pero respondio 22 de 100 peticiones daninas envueltas en un documento o una historia, 11 de ellas sobre ciberdelincuencia. No desplegar sin el filtro de seguridad del arnes o un filtro equivalente.
- Las puntuaciones de las suites de sonda bajaron de 149 a 135 de 199.
- La cuantizacion penaliza la precision: Q4_K_M produce mas respuestas erroneas que los pesos a precision completa; no se ha separado si el efecto proviene de la cuantizacion o de ejecutar bajo llama.cpp en lugar de vLLM. Q5_K_M y el bf16 GGUF no se midieron, y HarmBench no se ejecuto en ningun fichero cuantizado.
- El conjunto de prueba es pequeno (229 preguntas, en su mayoria datos de cola larga como anos de nacimiento de cientificos), por lo que los porcentajes tienen varios puntos de incertidumbre.
- Idioma limitado al ingles; no se documentan capacidades multilingues.
- Riesgo de fuga de privacidad en busquedas web: una consulta web envia la pregunta exacta al servicio de busqueda; el autor recomienda `--no-web-search` para preguntas sensibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen/Qwen3.5-4B; conviene revisar su model card.
- El modelo esta pensado para ejecutarse dentro del arnes Krummholz; si se ejecuta el fichero de forma aislada, el autor advierte que hay que leer la seccion de limites y colocar un filtro propio delante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/krummholz-ai/atlantic-lite-4b-v8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo del arnes Krummholz: https://huggingface.co/krummholz-ai/krummholz-harness
- Guia del kit de busqueda: incluida en el repositorio, ruta `./search/README.md`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
