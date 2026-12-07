# dongjintao/MAI-Swift-2B

## Resumen

MAI-Swift-2B es un adaptador LoRA publicado por el usuario dongjintao sobre el modelo base Tongyi-MAI/MAI-UI-2B, un modelo de 2.000 millones de parametros orientado a la interaccion con interfaces graficas. El adaptador transforma el modelo base en un agente de GUI movil que, a partir de una captura de pantalla, una instruccion en lenguaje natural y el historial de acciones ejecutadas, predice una unica accion Android estructurada. Forma parte de la familia GUI-Swift, de la que existe tambien un miembro de 4B orientado a escritorio.

La innovacion principal es el mecanismo que el autor denomina "single-pass": el modelo mapea la entrada a una accion mediante un unico forward causal nativo sobre 105 slots de valor fijos, en lugar de generar texto libre autoregresivamente. El adaptador tiene 433,68 millones de parametros y ocupa 1,73 GB en el repositorio, y se distribuye con licencia Apache 2.0.

Es relevante porque aborda el problema de la accion GUI como una tarea de prediccion estructurada y acotada, lo que elimina las acciones invalidas en la decodificacion (el autor reporta cero acciones invalidas en las dos evaluaciones realizadas). El autor advierte explicitamente de que se trata de una publicacion de investigacion independiente, no de un modelo oficial del equipo MAI, y de que el termino "single-pass" describe el mecanismo, sin que se reclame una ventaja medida de velocidad ni de exito en tareas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal Tongyi-MAI/MAI-UI-2B; prediccion sobre 105 slots de valor fijos |
| Parametros totales | 433,68 M (adaptador); modelo base de 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de 433,68 millones de parametros montado sobre el modelo base MAI-UI-2B. La inferencia se realiza mediante un unico forward causal nativo sobre 105 slots de valor fijos, que codifican el espacio de acciones Android (tap con coordenadas, entrada de texto, scroll, apertura de aplicaciones, etc.). Este diseno sustituye la generacion autoregresiva de texto por una clasificacion estructurada sobre un vocabulario de acciones acotado, lo que garantiza que la salida decodificada sea siempre una accion valida.

El adaptador se entreno mediante SFT sobre el conjunto de datos AndroidControl. El checkpoint publicado corresponde al paso 4658. El autor no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si el modelo base fue sometido a preentrenamiento con datos que pudieran solaparse con las particiones de evaluacion, algo que el propio autor senala como desconocido.

## Capacidades

- Prediccion de acciones Android estructuradas a partir de capturas de pantalla: tap con coordenadas, entrada de texto, scroll, apertura de aplicaciones y otras acciones del espacio de 105 slots.
- Procesamiento de instrucciones en lenguaje natural de bajo nivel (low-level instructions).
- Uso de historial de acciones y observaciones ejecutadas como contexto adicional para la prediccion.
- Garantia de accion valida: el mecanismo de slots fijos elimina las acciones invalidas en la decodificacion.
- Razonamiento de siguiente accion en entornos moviles con multiples pasos.
- No se documentan capacidades de tool calling generico, vision general, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede predecir la siguiente accion a partir de una captura y una instruccion, lo que permite generar trayectorias de prueba reproducibles y detectar regresiones de interfaz sin escribir scripts manuales.
- Agentes de asistencia movil: integrado en un bucle de control, traduce instrucciones del usuario en acciones concretas sobre la pantalla, usando el historial para mantener coherencia entre pasos.
- Extraccion de datos de aplicaciones moviles: combinado con un ejecutor de acciones, permite navegar listados y formularios para recopilar informacion estructurada.
- Automatizacion de tareas repetitivas en dispositivos: rellenado de formularios de busqueda o entrada de texto en campos concretos, aprovechando la precision del slot de texto (aunque con limitaciones, ver benchmarks).
- Investigacion en agentes GUI: sirve como punto de partida para estudiar la prediccion estructurada de acciones frente a la generacion autoregresiva, dado su mecanismo de slots fijos.
- Prototipado de asistentes de accesibilidad: puede sugerir la siguiente accion en una pantalla para usuarios con dificultades motoras, siempre con supervision humana.
- Evaluacion comparativa de modelos GUI moviles: su formato de salida acotado facilita la comparacion objetiva de predicciones contra referencias anotadas.

## Benchmarks y rendimiento

Resultados offline publicados por el autor con el adaptador step4658 y la inferencia nativa Mobile105 sin cambios. Son predicciones offline, no tasas de exito en tareas completadas en vivo.

| Benchmark | Metrica | Correctos / total | Resultado |
|---|---|---:|---:|
| ScreenSpot-v2 mobile | Punto de tap dentro de la caja objetivo | 310 / 501 | 61,88% |
| AndroidControl test | Coincidencia de accion con tolerancia | 5.902 / 8.423 | 70,07% |
| AndroidControl test | Precision de tipo de accion (diagnostico) | 8.035 / 8.423 | 95,39% |

Desglose de errores de parametros en AndroidControl: tap 3.636/5.070 (71,72%), entrada de texto 128/632 (20,25%), apertura de aplicacion 277/600 (46,17%). El criterio de coincidencia exige el mismo conjunto de accion y campos, cada eje de coordenadas dentro de ±50/1000, similitud de Levenshtein del texto normalizado ≥90% y el resto de parametros exactos. Los umbrales se seleccionaron sobre validacion antes del test. No se reporta comparacion con el modelo base bajo protocolo identico ni benchmark aislado de velocidad. Los resultados de AndroidWorld no estan disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 1,73 GB y el modelo base es de 2B, por lo que en FP16 el conjunto requiere aproximadamente 4-5 GB de VRAM, y en cuantizaciones de 8 o 4 bits podria reducirse a unos 2-3 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, una GPU consumer de gama media-alta seria suficiente en teoria, pero no se confirma.
- Cabe en GPU consumer: probable por el tamano del modelo base (2B) y del adaptador, aunque no se documenta.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base MAI-UI-2B junto con el adaptador mediante la libreria peft. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor no reporta benchmark de velocidad aislado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAI-Swift-2B | 433,68 M (adaptador) sobre 2B | no disponible | Agente GUI movil, prediccion en slots fijos | Apache 2.0 | Hugging Face |
| GUI-Swift-4B | 4B (familia) | no disponible | Agente GUI de escritorio | no disponible | Hugging Face |
| Tongyi-MAI/MAI-UI-2B | 2B | no disponible | Modelo base de interfaz GUI | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos bajo un protocolo identico en la informacion proporcionada.

## Limitaciones y advertencias

- Es una publicacion de investigacion independiente, no un modelo oficial del equipo MAI.
- El termino "single-pass" describe el mecanismo; no se reclama una ventaja medida de velocidad ni de exito en tareas reales.
- Los benchmarks son predicciones offline de siguiente accion, no tasas de exito en tareas completadas en vivo.
- La entrada de texto tiene una precision baja (20,25% en AndroidControl), lo que limita su uso en tareas que dependan de escribir contenido.
- La apertura de aplicaciones tambien muestra precision limitada (46,17%).
- El autor no reporta comparacion con el modelo base bajo protocolo identico, por lo que no se puede aislar la contribucion del adaptador.
- Se desconoce si el preentrenamiento del modelo base expuso datos solapados con las particiones de evaluacion.
- Los umbrales de coincidencia se seleccionaron tras inspeccionar validacion, lo que puede introducir sesgo en la metrica.
- No hay resultados de AndroidWorld (tareas en vivo) disponibles.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico; al ser un modelo de accion estructurada, el riesgo principal es la eleccion de accion o parametros incorrectos, no la generacion de texto libre.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base MAI-UI-2B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dongjintao/MAI-Swift-2B
- Modelo base: https://huggingface.co/Tongyi-MAI/MAI-UI-2B
- Familia GUI-Swift: https://huggingface.co/dongjintao/GUI-Swift-4B
- Dataset ScreenSpot-v2: https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2
- Repositorio SeeClick: https://github.com/njucckevin/SeeClick
- Dataset AndroidControl: https://github.com/google-research/google-research/tree/master/android_control
