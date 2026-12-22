# helldweller/Dexter-1-0.8B

## Resumen

Dexter-1 0.8B es un modelo Vision-Language-Action (VLA) especializado en computer use y browser use, desarrollado por Steelman Labs. Su funcion es recibir una instruccion corta en lenguaje natural (por ejemplo, "Click the 'Apply' button") y traducirla en acciones concretas de raton sobre la pantalla: clics, arrastres, desplazamientos y movimientos del cursor. No es un chatbot generalista, sino un "manipulador" pensado para actuar como subcomponente de un planificador LLM de mayor capacidad, aunque tambien puede usarse de forma autonoma.

El modelo parte de Hcompany/Holo-3.1-0.8B, que a su vez se construye sobre Qwen 3.5 0.8B, y se ha afinado para la tarea de control de interfaz grafica. Con solo 0.8B de parametros, su interes radica en la relacion coste/latencia: permite ejecutar el bucle de percepcion-accion en local o en una GPU de gama consumer mientras un LLM remoto se encarga de la planificacion de alto nivel. La model card reporta resultados competitivos en HardBench y ComponentBench cuando se combina con gpt-6.2-sol como planificador.

La relevancia actual del modelo reside en el auge de los agentes de navegador y de escritorio: Dexter-1 cubre la capa de actuacion de bajo nivel (el "como" mover el raton) que los LLM generalistas resuelven de forma poco fiable y costosa. Se distribuye bajo licencia Apache 2.0 y en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM backbone (Holo-3.1-0.8B, basado en Qwen 3.5 0.8B) con cabeza clasificadora de estado y dos cabezas de prediccion de accion |
| Parametros totales | 0.8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Dexter-1 es un modelo Vision-Language-Action que procesa, en cada paso, una unica secuencia de entrada compuesta por: la instruccion, el frame mas reciente de pantalla junto con otro frame de 200 ms antes, un recorte ampliado de la zona alrededor del cursor, los ultimos 2 segundos de estados de raton y 4 tokens aprendidos. Un backbone VLM lee toda la secuencia en un solo forward pass. Sobre esa representacion, un clasificador predice el estado de la tarea (in progress, done o impossible) y dos cabezas predicen la siguiente accion del cursor: una regresiona la posicion objetivo y la otra clasifica el tipo de gesto entre move, hold, click, double click, right click, scroll up y scroll down.

El servidor convierte cada prediccion en 4 estados de raton separados 33 ms, generando una nueva prediccion aproximadamente cada 133 ms (o tan rapido como permitan la red y la GPU). El modelo se obtuvo por fine-tuning del base model Hcompany/Holo-3.1-0.8B; no se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es el diseno de entrada multimodal orientado a la accion (frames temporales, crop local y trayectoria reciente del raton) y la separacion en cabezas de posicion y gesto, que permite control continuo del cursor a baja latencia.

## Capacidades

- Percepcion de pantalla como video: procesa frames actuales y de 200 ms antes, mas un crop ampliado alrededor del cursor.
- Prediccion de acciones de raton: move, hold, click, double click, right click, scroll up y scroll down.
- Clasificacion del estado de la tarea: in progress, done o impossible.
- Ejecucion de instrucciones cortas en lenguaje natural en ingles (por ejemplo, "Click the 'Apply' button").
- Integracion como manipulador de un planificador LLM mediante servidor WebSocket y MCP.
- Uso autonomo sin planificador, aunque el autor lo describe como disenado para acompanar a un LLM planner.
- Control directo del cursor con generacion de estados de raton a 33 ms de intervalo.
- No dispone de generacion de texto libre, razonamiento conversacional, tool calling generico ni capacidades de audio.

## Casos de uso

- Automatizacion de tareas de navegador: el modelo recibe instrucciones como "Click the 'Apply' button" o "Scroll down to the footer" y ejecuta la accion sobre la pagina, lo que permite construir agentes web que delegan la planificacion en un LLM y la actuacion de bajo nivel en Dexter-1.
- Rellenado de formularios web: combinado con un planificador que decide los campos, Dexter-1 realiza los clics y desplazamientos necesarios para recorrer el formulario a bajo coste y con latencia de ~133 ms por paso.
- Testing E2E de interfaces: como actuador en pipelines de pruebas de UI, el modelo puede ejecutar secuencias de clics y arrastres sobre una aplicacion de escritorio o web, sustituyendo scripts fragiles basados en selectores.
- Agentes de escritorio para tareas repetitivas: automatizacion de flujos en aplicaciones nativas (abrir menus, arrastrar archivos, hacer scroll en listas) donde no hay API disponible y la unica via es la interaccion con el raton.
- Asistencia a personas con movilidad reducida: traduccion de ordenes habladas o escritas en movimientos de cursor precisos, con el modelo actuando como capa de control.
- Orquestacion multi-agente con MCP: al exponerse mediante un servidor MCP, Dexter-1 puede registrarse como herramienta de actuacion en un ecosistema de agentes, permitiendo que un planner LLM delegue las acciones de raton en el modelo.
- Investigacion en VLA y computer use: base ligera (0.8B) para experimentar con politicas de accion, evaluar tecnicas de cropping temporal o comparar estrategias de planificacion frente a actuacion.

## Benchmarks y rendimiento

Resultados en HardBench (leaderboard de Stagehand del 2026-11-18), con gpt-6.2-sol high como planificador y Dexter-1 como manipulador:

| Rank | Harness | Modelo | Precision | Coste por tarea | Tiempo medio por tarea |
|---|---|---|---|---|---|
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 92.1% | $0.80 | 120 s |
| 2 | Claude Code | claude-fable-5-2 | 92.0% | $1.24 | 378 s |
| 7 | Codex | gpt-6.2-sol | 87.0% | $0.39 | 267 s |
| 14 | Codex | gpt-6.1-terra | 79.0% | $0.12 | 312 s |

El coste indicado corresponde al precio de lista de tokens del modelo; no incluye el tiempo de GPU de Dexter-1.

Resultados en ComponentBench:

| Rank | Harness | Modelo | Tasa de exito | Tiempo medio por tarea |
|---|---|---|---|---|
| - | Baseline humano | - | 100% | 4.8 s |
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 98.9% | 9.1 s |
| 2 | Browser-Use | gemini-3-flash | 95.2% | 46.2 s |

Ambos resultados se obtuvieron con el harness de Steelman Labs. No se han publicado resultados de benchmarks del modelo de forma aislada (sin planificador) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0.8B de parametros y pesos en safetensors (repo de 4.4 GB), la inferencia en precision nativa requiere del orden de 2 a 4 GB de VRAM, aunque el dato exacto no se especifica.
- GPU recomendadas: el autor menciona una GPU de clase 4090 para ejecucion en tiempo real; no se detallan modelos A100, H100 ni otras alternativas.
- Ejecucion en consumer GPU: si, segun el autor, en una 4090-class GPU; en Mac con Apple silicon funciona en local pero cada paso tarda 700 ms o mas, con degradacion de calidad y fallos en algunos gestos.
- Opciones de despliegue: servidor propio del repositorio Steelman-Labs/dexter (`dexter-server serve --device cuda:0`) con cliente WebSocket en `ws://<host>:8765/ws`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: una nueva prediccion aproximadamente cada 133 ms (4 estados de raton separados 33 ms); en Apple silicon, 700 ms o mas por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexter-1 0.8B | 0.8B | no disponible | VLA para computer use y browser use | Apache 2.0 | Hugging Face y GitHub |
| Hcompany/Holo-3.1-0.8B | 0.8B | no disponible | VLM base sobre Qwen 3.5 0.8B | no disponible | Hugging Face |
| claude-fable-5-2 | no disponible | no disponible | LLM generalista usado como agente de navegador | propietaria | API |
| gpt-6.2-sol | no disponible | no disponible | LLM generalista usado como agente de navegador | propietaria | API |
| gemini-3-flash | no disponible | no disponible | LLM generalista usado como agente de navegador | propietaria | API |

Dexter-1 se diferencia de los modelos comparables en que no compite como LLM generalista, sino como capa de actuacion especializada de 0.8B que se combina con un planner. Frente a Holo-3.1-0.8B, su base, anade cabezas de accion y un pipeline de percepcion temporal orientado al control del cursor.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- Requiere el servidor y el cliente del repositorio Steelman-Labs/dexter para funcionar en vivo; no es un modelo de inferencia directa via transformers estandar.
- En Apple silicon la latencia supera los 700 ms por paso, con perdida de calidad y fallos en algunos gestos.
- El modelo no genera texto ni razona de forma conversacional; su ambito es estrictamente la prediccion de acciones de raton y el estado de la tarea.
- Riesgo de alucinacion de acciones: al predecir posiciones y gestos sobre la pantalla, puede ejecutar clics o arrastres incorrectos si la percepcion del frame o el crop no son fiables.
- Los resultados de benchmarks publicados corresponden a la combinacion con gpt-6.2-sol como planificador y al harness de Steelman Labs; no hay datos de rendimiento en solitario ni con otros planificadores.
- El coste por tarea reportado no incluye el tiempo de GPU de Dexter-1, por lo que el coste real de despliegue es mayor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Hcompany/Holo-3.1-0.8B.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de robustez fuera de los dos benchmarks citados.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/helldweller/Dexter-1-0.8B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Codigo (servidor, cliente y MCP): https://github.com/Steelman-Labs/dexter
- Blog de lanzamiento: https://steelmanlabs.com/blog/dexter-1-08b
- Web de Steelman Labs: https://steelmanlabs.com
- Leaderboard HardBench (Stagehand): https://www.stagehand.dev/evals
- Resultados ComponentBench: https://componentbench.com/results
- Hugging Face del autor (referencia en la cita): https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
