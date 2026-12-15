# minodori/so101_tomato_v4_act

## Resumen

`minodori/so101_tomato_v4_act` es una política de imitación basada en ACT (Action Chunking Transformer) entrenada con la librería LeRobot 0.6.1 para controlar un brazo robótico SO-101. Su tarea concreta es recoger un tomate de PLA de 50 mm y depositarlo en un contenedor. El modelo fue entrenado sobre el dataset `minodori/so101_tomato_v4`, que contiene 60 episodios teleoperados (6 posiciones del tomate x 10 repeticiones), y corresponde a la ronda 4 de una serie experimental en la que se reubicó la cámara superior sobre el centro frontal.

El checkpoint publicado es el paso 20.000 y se presenta en la model card como línea base para comparar frente a una política basada en Diffusion. No es un modelo de lenguaje ni un modelo multimodal general: es un policy checkpoint de robótica que consume estado articular y dos cámaras y produce acciones de control. Su relevancia es acotada al ámbito de la investigación en manipulación robótica y evaluación de arquitecturas de imitación (ACT frente a Diffusion Policy) sobre hardware de bajo coste como el SO-101.

El repositorio ocupa 0,2 GB y contiene 51.668.614 parámetros según los metadatos del Hub. La licencia es Apache 2.0. No se declaran idiomas ni resultados de benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación para robótica |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada secuencial de observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

Datos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Entradas | `observation.state` (6), `observation.images.top` 1280x720, `observation.images.wrist` 640x480 |
| Checkpoint | paso 20.000 |
| Dataset de entrenamiento | `minodori/so101_tomato_v4` (60 episodios teleoperados) |
| Despliegue | ensemble temporal con coeficiente 0,01; límite de paso del brazo 10 grados; gripper 40; 35 s por ensayo |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una arquitectura de imitación que predice bloques de acciones futuras a partir de observaciones visuales y del estado propioceptivo del robot. En este caso, el modelo recibe el estado articular de 6 dimensiones del SO-101 junto con dos flujos de imagen: una cámara superior a 1280x720 y una cámara de muñeca a 640x480. La model card indica que la ronda 4 se caracteriza por haber movido la cámara superior por encima del centro frontal, lo que constituye el cambio experimental respecto a rondas anteriores.

El entrenamiento se realizó con LeRobot 0.6.1 sobre 60 episodios teleoperados que cubren 6 posiciones del tomate con 10 repeticiones cada una. El checkpoint publicado corresponde al paso 20.000. No se detallan en la información disponible el número total de tokens, la composición del dataset ni si se aplicó RLHF o DPO (no aplica en este tipo de política). La model card menciona que la comparación con Diffusion Policy requiere un parche local de LeRobot para apilar cámaras de resoluciones distintas, disponible en el repositorio de GitHub del autor.

## Capacidades

- Control de manipulación robótica: recoger un tomate de PLA de 50 mm y depositarlo en un contenedor.
- Política de imitación con predicción de bloques de acción (action chunking).
- Consumo de observaciones multimodales: estado articular (6 dimensiones) y dos cámaras (superior y de muñeca).
- Despliegue con ensemble temporal (coeficiente 0,01) para suavizar la ejecución.
- Restricciones de seguridad en la ejecución: límite de paso del brazo de 10 grados y gripper 40.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en imitación robótica: servir como línea base ACT frente a Diffusion Policy en el mismo entorno y dataset, permitiendo comparar tasas de éxito bajo condiciones idénticas de despliegue (ensemble temporal 0,01, límite de paso 10 grados, 35 s por ensayo).
- Evaluación de arquitecturas de acción continua: el checkpoint permite medir el efecto de la reubicación de la cámara superior (ronda 4) sobre la tasa de éxito en 6 posiciones del objeto.
- Reproducción de experimentos de manipulación con SO-101: el repositorio de GitHub del autor incluye código, notas de laboratorio y análisis de sesgo, lo que facilita replicar el pipeline completo con LeRobot 0.6.1.
- Estudio de sesgos y robustez en políticas de imitación: la model card remite a un análisis de sesgo en `docs/SO101_SUMMARY.md`, útil para investigar fallos sistemáticos en posiciones concretas.
- Prototipado de tareas pick-and-place en laboratorio: con 7/18 ensayos exitosos, el modelo es adecuado como punto de partida para iterar sobre datos de entrenamiento (más episodios o posiciones) antes de desplegar una política más fiable.
- Referencia para comparativas entre rondas experimentales: al existir rondas previas y un resumen comparativo en el repositorio, el checkpoint sirve para trazar la evolución del rendimiento entre configuraciones de cámara y arquitectura.

## Benchmarks y rendimiento

La model card reporta un único resultado de evaluación en robot real:

| Metrica | Valor |
|---|---|
| Éxito en robot real | 7/18 (6 posiciones x 3 ensayos) |
| Condiciones de despliegue | ensemble temporal 0,01; límite de paso del brazo 10 grados; gripper 40; 35 s por ensayo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a este tipo de modelo. La comparación completa con Diffusion Policy y el análisis de sesgo se encuentran en `docs/SO101_SUMMARY.md` del repositorio de GitHub, pero sus cifras no están incluidas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 M de parámetros y un repositorio de 0,2 GB, el modelo es pequeño y previsiblemente cabe en GPUs de consumo, pero no se detallan requisitos oficiales.
- GPU recomendadas: no disponible. El despliegue se realiza sobre el robot SO-101 con LeRobot 0.6.1; no se especifica la GPU utilizada en los ensayos.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, aunque el tamaño del checkpoint (0,2 GB) sugiere que es viable en hardware modesto.
- Opciones de despliegue: LeRobot 0.6.1 (librería declarada). Para la comparación con Diffusion Policy se requiere un parche local de LeRobot incluido en el repositorio de GitHub del autor.
- Latencia y throughput: no disponible. La model card fija un límite de 35 s por ensayo y un límite de paso del brazo de 10 grados, pero no reporta latencia por inferencia ni frecuencia de control.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `minodori/so101_tomato_v4_act` | ACT (LeRobot) | 51.668.614 | no aplica | 7/18 en robot real | Apache 2.0 | Hugging Face Hub |
| Diffusion Policy (comparación en el mismo estudio) | Diffusion | no disponible | no aplica | no disponible en la información proporcionada | no disponible | requiere parche local de LeRobot |
| Otras rondas de la serie `so101_tomato` | ACT | no disponible | no aplica | no disponible en la información proporcionada | no disponible | referenciadas en el repositorio de GitHub |

La comparativa detallada entre rondas y frente a Diffusion Policy está en `docs/SO101_SUMMARY.md` del repositorio del autor, pero no se ha incluido en la información disponible. No se conocen otros modelos comparables con datos verificables en esta ficha.

## Limitaciones y advertencias

- Tasa de éxito baja: 7/18 ensayos exitosos en robot real, lo que indica que la política no es fiable para producción sin mejoras en datos o entrenamiento.
- Tarea muy específica: solo recoge un tomate de PLA de 50 mm y lo deposita en un contenedor; no generaliza a otros objetos, posiciones ni entornos.
- Dependencia de la configuración de cámaras: la ronda 4 cambió la posición de la cámara superior; los resultados no son directamente transferibles a otras configuraciones sin reentrenar.
- Requiere parche local de LeRobot para la comparación con Diffusion Policy (apilar cámaras de resoluciones distintas), lo que añade fricción al despliegue.
- Sin datos de sesgo publicados en la información disponible; la model card remite a un análisis de sesgo en el repositorio de GitHub que no se ha incluido aquí.
- No es un modelo de lenguaje: no soporta idiomas, tool calling, agentes ni razonamiento; cualquier uso fuera de control robótico no está respaldado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento declarado.
- Checkpoint único (paso 20.000): no se documentan curvas de entrenamiento ni selección de checkpoint en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/minodori/so101_tomato_v4_act
- Dataset: https://huggingface.co/datasets/minodori/so101_tomato_v4
- Repositorio de código, notas de laboratorio y análisis: https://github.com/minodori/so101-tomato-act-dp
- Resumen comparativo y análisis de sesgo: `docs/SO101_SUMMARY.md` dentro del repositorio de GitHub
- Parche de LeRobot para Diffusion Policy: carpeta `patches/` dentro del repositorio de GitHub
