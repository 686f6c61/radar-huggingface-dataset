# giocorte/totem-kiosk-extractor-sft-joint

## Resumen

`totem-kiosk-extractor-sft-joint` es un adaptador LoRA (r=32, alpha=64, aplicado a todas las proyecciones lineales) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, desarrollado por el usuario `giocorte`. Su proposito es unificar en un unico adaptador dos tareas que antes residian en dos adaptadores separados: actuar como kiosco conversacional (chiosco) y extraer el estado estructurado de la conversacion en formato JSON. Al compartir el mismo modelo base y el mismo adaptador, ambas tareas leen la misma conversacion y pueden reutilizar la KV cache, lo que reduce el coste de inferencia en produccion.

El modelo se entrena mediante SFT conjunto (joint SFT) sobre 1.259 conversaciones (1.155 ejemplos de kiosco y 8.202 de extraccion), con la loss aplicada unicamente sobre la respuesta JSON en los ejemplos de extraccion. La extraccion se invoca anadiendo a la conversacion un mensaje de usuario que comienza con la etiqueta `[EXTRACT]`, seguido de las reglas del extractor, la fecha, el estado actual y las palabras del cliente; la respuesta es el JSON del estado extraido, que despues se elimina de la conversacion.

Es relevante porque demuestra una tecnica practica de despliegue: consolidar multiples capacidades en un solo adaptador LoRA sobre un modelo de 4B parametros, con prefix caching de vLLM para compartir el prefijo comun entre kiosco y extractor (el 79% de los tokens de prompt se leyeron de cache en las pruebas del autor sobre A100). El modelo esta orientado a un dominio muy concreto (kiosco de transporte con extraccion de estado de reserva) y su rendimiento en banco con agentes muestra degradacion respecto a la version de dos adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) con adaptador LoRA (r=32, alpha=64) sobre todas las proyecciones lineales |
| Parametros totales | No disponible (modelo base Qwen3-4B; el adaptador LoRA ocupa 0,5 GB en el repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los ejemplos de la model card estan en italiano) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Libreria | peft |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado a todas las proyecciones lineales del modelo base Qwen3-4B-Instruct-2507. El entrenamiento es un SFT conjunto (joint SFT) sobre 1.259 conversaciones de la version v4 de los datos: 1.155 ejemplos corresponden al rol de kiosco y 8.202 ejemplos a la tarea de extraccion de estado. En los ejemplos de extraccion, la loss se calcula exclusivamente sobre la respuesta JSON, no sobre el prompt de reglas. Se entrenaron 2 epocas con aproximadamente 16 ejemplos por paso.

La innovacion tecnica principal es la consolidacion de dos tareas en un unico adaptador para compartir la KV cache. La conversacion del kiosco permanece intacta (su prompt de sistema no contiene nada del extractor); para extraer el estado se anade un mensaje de usuario que empieza con `[EXTRACT]`, con las reglas del extractor (unos 2.000 tokens), la fecha, el estado actual y las palabras del cliente. La respuesta es el JSON del extractor, que se elimina de la conversacion tras la llamada. Segun las mediciones del autor con el prefix caching de vLLM sobre A100, 8,76 millones de los 11,04 millones de tokens de prompt se leyeron de cache (79%) en 2.364 peticiones entre kiosco y extraccion.

## Capacidades

- Generacion de texto conversacional en el rol de kiosco (chiosco), con respuestas en formato de comando o respuesta.
- Extraccion de estado estructurado en JSON a partir de la conversacion, invocada mediante la etiqueta `[EXTRACT]`.
- Mantenimiento de un estado de reserva con campos como `fare`, `passengers`, `destination`, `date`, `zone`, `pickup`, `service`, `departure`, `origin`, `luggage`, `ride`, `passenger_ages`, `dropoff`, `bikes`, `time`, `departure_time`, `travel_class_preference`, `extras`, entre otros.
- Gestion de conversaciones multi-turno con contexto de hasta 32.768 tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada del modelo; en el banco de pruebas el modelo actua como kiosco frente a un agente cliente.
- Capacidades multilingues: no disponible; los ejemplos de la model card estan en italiano.
- Capacidad especial: modo de extraccion mediante prefijo `[EXTRACT]` y comparticion de KV cache entre kiosco y extractor.

## Casos de uso

- Kiosco de atencion al cliente en transporte: el modelo gestiona conversaciones multi-turno para recoger datos de reserva (origen, destino, fecha, pasajeros, equipaje) y responde con comandos o respuestas de kiosco, aprovechando la ventana de 32.768 tokens para mantener el contexto completo de la conversacion.
- Extraccion de estado de reserva en tiempo real: tras cada mensaje del cliente se invoca la extraccion con `[EXTRACT]` para obtener un JSON con el estado actualizado, que el sistema usa para mostrar el resumen de compra o validar campos antes de confirmar.
- Integracion con backend de reservas: el JSON extraido se mapea a los campos del sistema de ticketing (tarifa, clase, extras, edades) y se usa para generar el billete; el modelo fue entrenado para distinguir entre estado de produccion y estado clasico.
- Comparticion de KV cache en produccion: al servir kiosco y extractor con el mismo adaptador y prefix caching de vLLM, el prefijo comun de la conversacion se reutiliza entre ambas llamadas, reduciendo el coste de prompt en escenarios de alto volumen (79% de tokens leidos de cache en las pruebas del autor).
- Evaluacion de calidad conversacional con agentes: el modelo puede desplegarse en bancos de prueba donde un agente hace de cliente y otro de juez, para medir tasa de acierto de estado y compra antes de pasar a produccion.
- Prototipado de asistentes de dominio vertical: sirve como ejemplo de consolidacion de dos tareas en un solo adaptador LoRA sobre un modelo de 4B, replicable en otros dominios (reservas de hotel, seguros, atencion al cliente) donde se necesite conversacion y extraccion de entidades.
- Despliegue en GPU de gama media: al ser un adaptador sobre un modelo de 4B, puede servirse en GPUs consumer o de centro de datos con vLLM y `--enforce-eager`, aunque no se han publicado requisitos de VRAM concretos.

## Benchmarks y rendimiento

El autor publica resultados en conversaciones mantenidas aparte (las mismas de la version v4) y en un banco con agentes de 100 conversaciones nunca vistas.

Resultados en conversaciones mantenidas aparte (extractor):

| Metrica | Resultado |
|---|---|
| Estado exacto como etiquetado, todas | 620/674 (92%) |
| Estado exacto, estado de produccion (sft20) | 78/88 (89%) |
| Estado exacto, agents seed 19 | 165/177 (93%) |
| Estado exacto, agents seed 18 | 112/119 (94%) |
| Estado exacto, generados antes (sft12-16) | 265/290 (91%) |
| `confirms_purchase` | 670/674 (99%) |
| `asks_staff` | 674/674 (100%) |
| `asks_information` | 605/674 (90%) |

Resultados como kiosco en el primer mensaje de 650 turnos mantenidos aparte:

| Metrica | Resultado |
|---|---|
| Mismo tipo (comando o respuesta) | 602/650 (93%) |
| Mismo primer comando | 329/375 (88%) |
| Respuestas con markdown o lista | 0/263 (0%) |
| Escribe un JSON de estado en su lugar | 0/650 (0%) |

Comparativa con la v4 de dos adaptadores en los mismos mensajes: extractor 620/674 (92%), estado de produccion 76/88 (86%), seed 19 164/177 (93%), seed 18 114/119 (96%), generados antes 266/290 (92%); kiosco mismo tipo de movimiento 596/650 (92%), mismo primer comando 328/375 (87%).

Banco con agentes, mismos 76 escenarios, modelo unico frente a v4:

| Metrica | Modelo unico | v4 |
|---|---|---|
| Estado correcto en el momento de la compra | 21/34 (62%) | 25/33 (76%) |
| Estado correcto en cada mensaje del cliente | 354/629 (56%) | 393/628 (63%) |
| — de los cuales estado de produccion | 63/168 (38%) | 70/161 (43%) |
| — de los cuales estado clasico | 291/461 (63%) | 323/467 (69%) |
| Campos faltantes / en exceso / distintos | 161 / 118 / 136 | 84 / 136 / 162 |
| Juez: compra correcta | 23 | 28 |
| Juez: compra incorrecta | 11 | 5 |
| Juez: ninguna compra por culpa del kiosco | 15 | 17 |
| Juez: ninguna compra y esta bien asi | 27 | 26 |
| Frases del kiosco sin fuente | 138 | 120 |

En los 100 escenarios completos: estado correcto en la compra 25/42 (60%); estado de produccion 3/10, clasico 22/32; juez: 28 correctos, 14 incorrectos, 22 perdidos por culpa del kiosco, 36 sin compra y esta bien asi.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es Qwen3-4B-Instruct-2507 y el adaptador LoRA ocupa 0,5 GB en el repositorio.
- GPU recomendadas: no disponible de forma explicita. El autor menciona pruebas sobre A100 con vLLM 0.11 y prefix caching.
- Cabe en GPU consumer: no disponible; al tratarse de un modelo de 4B con adaptador LoRA es plausible en GPUs consumer, pero no se han publicado requisitos concretos.
- Opciones de despliegue: vLLM 0.11 con `--enable-lora --max-lora-rank 32 --max-loras 1 --enforce-eager --lora-modules joint=<carpeta joint/> --max-model-len 32768`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Se menciona que el prefix caching de vLLM leyo 8,76 millones de 11,04 millones de tokens de prompt de cache (79%) en 2.364 peticiones entre kiosco y extraccion sobre A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en banco (estado correcto en compra) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `giocorte/totem-kiosk-extractor-sft-joint` (un adaptador) | Base 4B + LoRA r=32 | 32.768 | 21/34 (62%) en 76 escenarios; 25/42 (60%) en 100 | No disponible | Hugging Face (repo `giocorte/totem-kiosk-extractor-sft-joint`) |
| `giocorte/totem-kiosk-extractor-sft-v4` (dos adaptadores) | Base 4B + dos LoRA | No disponible | 25/33 (76%) en 76 escenarios | No disponible | Hugging Face (repo `giocorte/totem-kiosk-extractor-sft-v4`) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base sin adaptador) | 4B | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoria fuera de los repositorios del mismo autor.

## Limitaciones y advertencias

- En el banco con agentes, el modelo unico pierde mas a menudo un detalle ya dicho que la v4 de dos adaptadores: los campos faltantes son casi el doble (161 frente a 84), lo que deriva en compras incorrectas (por ejemplo, perro o bicicleta aceptados en el resumen pero ausentes del billete).
- Errores recurrentes en edades dichas en dialecto: "sessantoto" leido como 60, "settantaquattro" como 65, y un cliente menor de 65 anos clasificado como senior.
- El banco de pruebas es ruidoso: el cliente se juega de nuevo desde cero en cada prueba y las compras son aproximadamente 34; el autor senala que la senal de campos faltantes va en la misma direccion en todas las medidas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: el autor reporta 138 frases del kiosco sin fuente en el banco de 76 escenarios (frente a 120 en la v4).
- Limitaciones de contexto o idioma: no disponible; los ejemplos de la model card estan en italiano y la ventana configurada es de 32.768 tokens.
- Restricciones de licencia para uso comercial: no disponible; la licencia no aparece en la informacion proporcionada.
- Caveat para produccion: el despliegue con LoRA en vLLM requiere `--enforce-eager`; el modelo esta entrenado para un dominio muy concreto (kiosco de transporte) y no se han publicado datos de cuantizacion ni de rendimiento fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/giocorte/totem-kiosk-extractor-sft-joint
- Repositorio de la version v4 (dos adaptadores): https://huggingface.co/giocorte/totem-kiosk-extractor-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
