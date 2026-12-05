# maxlium/smolvla-isaac-vla-lab-red-right

## Resumen

SmolVLA Isaac VLA Lab (`red_right`) es un checkpoint de tipo Vision-Language-Action (VLA) obtenido por ajuste fino del modelo base `lerobot/smolvla_base` sobre un conjunto de demostraciones de manipulación de sobremesa. Lo publica el usuario `maxlium` como parte del proyecto Isaac VLA Lab, un entorno de evaluación de politicas VLA dentro de Isaac Sim e Isaac Lab. El modelo resuelve una tarea concreta y muy acotada: colocar un cubo rojo en la bandeja derecha con un brazo UR5e equipado con pinza Robotiq 2F-85.

El interes de esta ficha no esta en la generalidad del modelo, sino en su valor como referencia reproducible: 450 millones de parametros, licencia Apache 2.0, artefactos de normalizacion incluidos y un protocolo de evaluacion cerrada sobre 36 disposiciones no vistas. Es un ejemplo de como adaptar un VLA pequeno a una tarea industrial o de laboratorio con un dataset de solo 120 episodios y obtener una tasa de exito fisica del 88,9 % en simulacion.

Arquitectura y tamano corresponden al diseno SmolVLA de LeRobot (VLM compacto con cabecera de acciones y chunking temporal), aunque la model card no detalla la composicion interna de la red. El modelo esta pensado para inferencia en bucle cerrado a 10 Hz dentro de Isaac Sim 6.2 / Isaac Lab 3.0, no como modelo de lenguaje general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) basada en SmolVLA de LeRobot; detalles internos de la red no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de acciones, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; entrenamiento en BF16 |
| Idiomas soportados | no disponible (instruccion de tarea en ingles: "Put the red cube into the right tray.") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `lerobot/smolvla_base`, un VLA de 450 millones de parametros que combina un codificador visual y de lenguaje con una cabeza de prediccion de acciones. La politica consume dos imagenes RGB de 480x640 (camara frontal y de muneca), el estado articular de 7 dimensiones (6 articulaciones del UR5e mas `finger_joint` de la pinza) y una instruccion en lenguaje natural; produce un vector de accion de 7 dimensiones con 6 objetivos articulares absolutos en radianes y una senal binaria de pinza (+1 abrir, -1 cerrar).

El entrenamiento se realizo en BF16 con LeRobot v0.6.1 sobre el dataset `maxlium/isaac-vla-lab-red-right`, compuesto por 120 demostraciones de entrenamiento y 24 de validacion. Las estadisticas de normalizacion (media y desviacion tipica) se calcularon estrictamente sobre los 120 episodios de entrenamiento, sin fuga de validacion, y se incluyen en los ficheros `.safetensors` de pre y post procesado. La evaluacion se hizo en bucle cerrado en Isaac Sim 6.2 / Isaac Lab 3.0 con `chunk_size = 50` y `n_action_steps = 5` a 10 Hz. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un modelo de control robotico.

## Capacidades

- Generacion de acciones de control articular para un UR5e con pinza Robotiq 2F-85 en tareas de manipulacion de sobremesa.
- Percepcion visual multi-camara: procesa simultaneamente vista frontal y vista de muneca a 480x640.
- Condicionamiento por instruccion en lenguaje natural (una unica tarea entrenada).
- Prediccion de acciones en chunks temporales (`chunk_size = 50`) con ejecucion parcial (`n_action_steps = 5`), lo que reduce la frecuencia de inferencia.
- Control binario de pinza (abrir/cerrar) integrado en el vector de accion.
- Inferencia en bucle cerrado dentro de Isaac Sim / Isaac Lab con guardas de seguridad (rechazo de offsets articulares superiores a 0.15 rad).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento general: es una politica de control, no un asistente.

## Casos de uso

- Evaluacion de pipelines VLA en simulacion: sirve como checkpoint de referencia para validar scripts de evaluacion cerrada en Isaac Lab antes de entrenar tareas propias.
- Replicacion de experimentos de manipulacion: con 120 demostraciones y una tasa de exito del 88,9 % en 36 layouts no vistos, es un punto de partida reproducible para comparar variantes de SmolVLA.
- Prototipado de tareas pick-and-place en laboratorio: el contrato de observacion/accion (7 dimensiones de estado, dos camaras, accion absoluta en radianes) encaja con brazos UR5e reales tras calibracion.
- Generacion de datos sinteticos y aumento de datasets: el modelo puede ejecutar la tarea en Isaac Sim para producir trayectorias adicionales que amplien el dataset original.
- Benchmark interno de infraestructura robotica: permite medir latencia, throughput y estabilidad de un stack LeRobot + Isaac Sim a 10 Hz con un modelo de 450 M de parametros.
- Docencia y formacion en VLA: al ser pequeno, con licencia permisiva y con codigo de evaluacion publico, es adecuado para cursos practicos de vision-lenguaje-accion.
- Prueba de concepto de automatizacion de clasificacion por color: la tarea de cubo rojo a bandeja derecha se puede extender a variantes de color o destino reentrenando con datasets analogos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion cerrada en Isaac Sim 6.2 / Isaac Lab 3.0, N = 36 layouts no vistos):

| Metrica | Valor |
|---|---|
| Exito de colocacion fisica en bucle cerrado | 32 / 36 (88,9 %) |
| Perdida de validacion offline (step 20.000) | 0,0142 |
| Timeouts por limite de pasos (450 pasos) | 2 |
| Rechazos por guarda de offset articular (> 0,15 rad) | 2 |
| Colisiones prohibidas o perturbacion de no-objetivo | 0 |
| Ventana de ejecucion de acciones (10 Hz) | `chunk_size = 50` / `n_action_steps = 5` |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parametros en BF16 el peso ronda 0,9 GB, por lo que en la practica cabe en GPUs consumer con 8 GB o mas, aunque el consumo real depende del codificador visual y de los buffers de Isaac Sim.
- GPU recomendadas: no especificadas por el autor. Para simulacion cerrada con Isaac Sim se recomienda una GPU dedicada; el script de evaluacion permite separar `--policy-gpu` y `--simulation-gpu`.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 con 8 GB o superiores, siempre que la simulacion se ejecute en otra GPU o en la misma con margen suficiente.
- Opciones de despliegue: LeRobot (`SmolVLAPolicy.from_pretrained`), scripts de evaluacion del repositorio Isaac VLA Lab e Isaac Sim / Isaac Lab. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de acciones.
- Latencia y throughput: el bucle se ejecuta a 10 Hz con `n_action_steps = 5`; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `maxlium/smolvla-isaac-vla-lab-red-right` | 450 M | Tarea unica UR5e + Robotiq 2F-85 | 88,9 % exito en 36 layouts | Apache 2.0 | Hugging Face |
| `lerobot/smolvla_base` | 450 M (no confirmado en la informacion) | VLA generalista base | no disponible | no disponible en la informacion | Hugging Face |
| Otros VLA de manipulacion (p. ej. OpenVLA, pi0) | no disponible en la informacion | Manipulacion general | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

La comparacion con alternativas de la misma categoria no puede completarse con los datos proporcionados; solo se conoce con certeza el modelo base del que deriva.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea e instruccion ("Put the red cube into the right tray."); no generaliza a otras instrucciones ni objetos sin reentrenamiento.
- Entrenado y evaluado exclusivamente en simulacion (Isaac Sim 6.2 / Isaac Lab 3.0); el rendimiento en un UR5e fisico no esta validado y requiere calibracion de camaras, cinematica y pinza.
- Dataset muy reducido (120 demostraciones); la robustez ante cambios de iluminacion, texturas, posiciones o distractores fuera de las 36 disposiciones de test es desconocida.
- Riesgo de sobreajuste al entorno simulado y a las estadisticas de normalizacion calculadas sobre 120 episodios.
- Dos de los 36 tests fallaron por timeout y dos por la guarda de offset articular; en produccion conviene mantener esas guardas y definir politicas de recuperacion.
- No se documentan sesgos, evaluaciones de seguridad ni comportamiento multilingue; la instruccion esta en ingles.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; verificar la licencia del modelo base `lerobot/smolvla_base` antes de desplegar.
- No apta para generacion de texto, razonamiento, codigo ni tareas de lenguaje general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxlium/smolvla-isaac-vla-lab-red-right
- Dataset de entrenamiento: https://huggingface.co/datasets/maxlium/isaac-vla-lab-red-right
- Repositorio GitHub (codigo, setup y scripts de evaluacion): https://github.com/Maxlium/isaac-vla-lab
- Modelo base: https://huggingface.co/lerobot/smolvla_base
