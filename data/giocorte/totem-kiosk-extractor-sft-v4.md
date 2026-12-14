# giocorte/totem-kiosk-extractor-sft-v4

## Resumen

`giocorte/totem-kiosk-extractor-sft-v4` es un repositorio de adaptadores LoRA (PEFT) entrenados sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Contiene dos adaptadores independientes: `kiosk_v4/`, que implementa un asistente conversacional para un kiosco de voz que opera mediante una CLI en texto, y `extractor_v4/`, que extrae el estado estructurado de la conversacion (un nuevo estado mas tres senales por cada mensaje del cliente). El entrenamiento se realizo con 1.259 conversaciones de SFT, dos epocas por adaptador, sobre tres GPU H200.

El proyecto resuelve un problema de extraccion de estado en dominios acotados (venta de billetes, gestion de viajeros, preferencias de viaje) con esquemas anidados de produccion, y publica un banco de pruebas de 76 conversaciones generadas por agentes y evaluadas por un juez automatico. La relevancia actual radica en que demuestra un flujo completo de SFT con LoRA sobre un modelo de 4B de parametros para tareas de agentes con estado estructurado, con resultados medibles y trazabilidad de errores.

La informacion disponible es limitada: el repositorio no declara licencia, idiomas ni pipeline, y la model card esta redactada en italiano. El tamano del repositorio es de 0,8 GB y los adaptadores se publican en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-4B-Instruct-2507; rango 32, alpha 64, todas las proyecciones lineales |
| Parametros totales | no disponible (adaptadores LoRA sobre un modelo base de 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card esta en italiano; el modelo base soporta multiples idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamano del repositorio | 0,8 GB |
| Adaptadores incluidos | `kiosk_v4/` y `extractor_v4/` |

## Arquitectura y entrenamiento

Se trata de dos adaptadores LoRA de rango 32 y alpha 64 aplicados sobre todas las proyecciones lineales del modelo base Qwen/Qwen3-4B-Instruct-2507. El entrenamiento se realizo de forma secuencial, un adaptador despues de otro, durante 2 epocas cada uno, con 9 ejemplos por paso para el kiosco y 15 para el extractor. El hardware utilizado fueron tres GPU H200 (la cuarta GPU del equipo estaba averiada).

El conjunto de datos `data/sft_v4` comprende 1.259 conversaciones: 790 de la version v3 (menos 2 conversaciones con un bucle sobre el equipaje), 330 dialogos generados por agentes sobre casos comunes del extractor y comportamientos del kiosco con ritmo y longitudes variables, y 141 dialogos con el estado de produccion anidado (campos como `service.id`, `passengers.category`, `departure_time`). No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional para atencion en kiosco de voz, operando mediante una CLI en texto.
- Extraccion de estado estructurado a partir de cada mensaje del cliente: devuelve un nuevo estado y tres senales.
- Manejo de esquemas de estado anidados de produccion (`service.id`, `passengers.category`, `departure_time`, `arrival_time`, `travel_class_preference`, `bikes`, `passenger_ages`, `notes`, `zone`, entre otros).
- Razonamiento conversacional multi-turno con cambios de estado incrementales.
- Capacidad multilingue: no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 es multilingue, pero el repositorio no declara idiomas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente, el adaptador `kiosk_v4` actua como agente que ejecuta comandos CLI en texto.
- Capacidades especiales: no se mencionan modos de pensamiento, vision ni audio.

## Casos de uso

- Atencion al cliente en kioscos fisicos de venta de billetes: el adaptador `kiosk_v4` gestiona conversaciones multi-turno con un cliente que expresa preferencias de viaje, aplica reglas de validacion y ejecuta comandos CLI para completar la compra.
- Extraccion de entidades y estado en pipelines de dialogo: el adaptador `extractor_v4` recibe cada mensaje del cliente y devuelve un estado estructurado actualizado, util para sistemas que necesitan mantener un registro canonico de la conversacion.
- Validacion de reglas de negocio en tiempo real: el kiosco puede comprobar categorias de pasajero (por ejemplo, senior a partir de 65 anos), franjas horarias de salida y llegada, y preferencias de clase tarifaria antes de confirmar una compra.
- Automatizacion de reservas con estado anidado: el modelo maneja esquemas de produccion como `service.id` o `passengers.category`, adecuado para integrarse en backends de reserva que ya usan esos campos.
- Generacion de datos sinteticos de dialogo: los dialogos de entrenamiento escritos por agentes y los escenarios del banco de pruebas pueden reutilizarse como semilla para ampliar datasets de SFT en dominios similares.
- Evaluacion de sistemas de agentes con juez automatico: el repositorio incluye conversaciones de `bench/` y veredictos en `bench/judge_v4.jsonl`, utiles como referencia para disenar evaluaciones propias con jueces LLM.
- Prototipado rapido sobre modelos de 4B: al ser adaptadores LoRA sobre Qwen3-4B-Instruct-2507, el coste de inferencia y de reentrenamiento es bajo comparado con modelos de mayor tamano, lo que facilita iteraciones en entornos de desarrollo.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al banco de pruebas de 76 conversaciones sobre escenarios no vistos en entrenamiento, evaluadas por un juez automatico (Haiku) y con clientes simulados por un agente (Sonnet). El banco se detuvo a 76 conversaciones de las 200 previstas por cuota.

| Metrica | v4 | v3 (mismos escenarios) |
|---|---|---|
| Estado correcto en el momento de la compra (todas) | 25/33 (76%) | no disponible |
| Escenarios antiguos (semilla 17) | 9/10 (90%) | 7/10 (70%) |
| Escenarios nuevos, estado clasico | 13/16 (81%) | no disponible |
| Escenarios nuevos, estado de produccion | 3/7 (43%) | no disponible |
| Veredicto del juez: right | 28 | 8 (solo semilla 17) |
| Veredicto del juez: wrong | 5 | 2 (solo semilla 17) |
| Veredicto del juez: no_purchase_kiosk_fault | 17 | 3 (solo semilla 17) |
| Veredicto del juez: no_purchase_fine | 26 | 7 (solo semilla 17) |

Evaluacion del extractor sobre 30 dialogos de referencia escritos a mano (`eval/state_extraction`): el extractor v4 obtiene 216/225 estados exactos (96%) en el estado gold. El resto de la tabla aparece truncado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de adaptadores LoRA sobre un modelo base de 4B, la VRAM dependera del modelo base y de la cuantizacion elegida.
- GPU recomendadas: no disponible. El entrenamiento se realizo sobre GPU H200, pero no se especifican requisitos de inferencia.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: no disponible. El repositorio usa la libreria PEFT, por lo que es compatible con el ecosistema Hugging Face Transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este repositorio con alternativas concretas. Se indica a continuacion una comparativa estructural con el modelo base y con la version anterior del mismo proyecto, que son los unicos elementos referenciados en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| giocorte/totem-kiosk-extractor-sft-v4 | LoRA sobre 4B | no disponible | 76% estado correcto (banco de 76) | no disponible | Hugging Face |
| giocorte/totem-kiosk-extractor-sft-v3 (referenciado) | LoRA sobre 4B | no disponible | 70% en escenarios semilla 17 | no disponible | no disponible |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El rendimiento cae de forma notable en escenarios con estado de produccion anidado: 3/7 (43%) frente a 13/16 (81%) en estado clasico, segun la model card. Solo 141 conversaciones de entrenamiento incluyen estado de produccion.
- Errores documentados del extractor: clasificacion incorrecta de categoria de pasajero (63 anos marcado como senior cuando el umbral es 65), interpretacion ambigua de franjas horarias ("el coloquio es a las 11" tomado como llegada antes de las 11), y convenciones ambiguas en las etiquetas (clase economy como preferencia o como tarifa elegida; "the 09:05" como ventana de +-30 minutos o como "despues de las 9:05").
- Problemas del kiosco documentados: totales calculados manualmente e incorrectos (6 conversaciones), aceptacion de bicicletas o perro en el resumen pero no en la compra (3), afirmacion de disponer de una pantalla inexistente (2), un bucle sobre un comando que falla, una regla de validez mal leida y una compra sin un "si" claro.
- 17 de 76 conversaciones terminan sin compra por culpa del kiosco, lo que indica fragilidad en la gestion de conversaciones reales.
- La licencia no esta declarada en el repositorio, por lo que no puede confirmarse el uso comercial. La licencia del modelo base Qwen3-4B-Instruct-2507 tampoco se detalla en la informacion proporcionada.
- Los idiomas soportados no estan declarados; la model card esta en italiano y los dialogos de entrenamiento y evaluacion tambien, por lo que el comportamiento en castellano no esta verificado.
- El banco de pruebas se detuvo a 76 conversaciones de las 200 previstas por cuota, lo que reduce la significancia estadistica de los resultados.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion; el fallo documentado de "dice tener una pantalla que no existe" sugiere que el kiosco puede inventar capacidades del sistema.
- La evaluacion se realizo con un juez automatico (Haiku) y clientes simulados (Sonnet), no con usuarios reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/giocorte/totem-kiosk-extractor-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
