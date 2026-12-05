# muacha/robotum-act-dk1-bar-lift

## Resumen

Robotum ACT DK1 Bar Lift es una política de imitación para robótica manipulativa entrenada con la arquitectura ACT (Action Chunking Transformer) del ecosistema LeRobot. Lo desarrolla el usuario muacha y está publicado bajo licencia Apache 2.0. El modelo resuelve la tarea de "bar lift" (levantar una barra) en simulación y su rasgo distintivo es que se ha entrenado con entradas libres de encarnación ("embodiment-free"): tres cámaras de tipo embomask a 320×240 y un estado TCP canónico de 20 dimensiones, en lugar de observaciones específicas de un robot concreto.

La propuesta técnica es predecir acciones TCP canónicas (posición, rotación 6D y cierre por brazo) que cualquier robot puede ejecutar mediante su propia cinemática inversa. De este modo, el mismo modelo podría desplegarse en un DK-1 o en un SO-101 sin reentrenamiento. El modelo tiene 51.646.100 parámetros y ocupa 0,2 GB en el repositorio, lo que lo sitúa en el rango de políticas ligeras aptas para inferencia en tiempo real.

Es relevante ahora porque explora el paradigma cross-embodiment en robótica de bajo coste con herramientas abiertas (LeRobot), aunque sus resultados publicados muestran una transferencia zero-shot todavía fallida: 70 % de éxito en el robot de entrenamiento (DK-1) y 0 % en el robot cruzado (SO-101). Es, por tanto, un artefacto de investigación útil para estudiar los límites de la generalización entre encarnaciones más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot |
| Parametros totales | 51.646.100 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no aplica: modelo robótico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea ACT, un transformer con encoder visual y decoder de acciones que predice trozos de acción ("action chunks") para mejorar la estabilidad temporal del control. La entrada se limita a tres flujos de cámara embomask de 320×240 y un vector de estado TCP canónico de 20 dimensiones, lo que elimina la dependencia de la cinemática concreta del robot durante el entrenamiento. La salida son acciones TCP canónicas: posición, rotación en representación 6D y señal de cierre por brazo.

El entrenamiento se realizó sobre las 50 episodios de entrenamiento del dataset `muacha/robotum-sim-dk1-bar-lift`, generado en simulación con el robot DK-1. No se especifican en la información disponible el número total de pasos, la composición exacta del dataset ni si hubo técnicas de refinamiento posteriores (RLHF, DPO u otras), que en cualquier caso no son habituales en políticas de imitación. La innovación principal es el diseño embodiment-free de observaciones y acciones, que traslada la responsabilidad de la adaptación al ejecutor mediante su propia IK.

## Capacidades

- Control robótico de manipulación: ejecuta la tarea de levantar una barra a partir de observaciones visuales y estado TCP.
- Predicción de acciones canónicas: genera posición, rotación 6D y cierre por brazo, ejecutables vía IK en distintos robots.
- Entrada multisensorial visual: procesa tres cámaras simultáneas a 320×240.
- Inferencia en tiempo real: el pipeline completo (embomask + ACT + IK) corre a ≥10 Hz con tres cámaras en una GPU RTX A3000 de portátil.
- Diseño cross-embodiment: pensado para ejecutarse en DK-1 y SO-101 sin cambios en el modelo.
- No soporta tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento: es una política de control, no un modelo generativo de texto.

## Casos de uso

- Investigación en cross-embodiment: usar el modelo como referencia para medir la brecha de transferencia entre DK-1 y SO-101 y diseñar mejoras en las representaciones canónicas.
- Prototipado de tareas de pick-and-place en simulación: el modelo sirve como base para entrenar variantes de la tarea "bar lift" con distintos objetos o posiciones iniciales.
- Evaluación de pipelines LeRobot: integrar el modelo en flujos de entrenamiento e inferencia de LeRobot para comparar configuraciones de cámaras, resolución y frecuencia de control.
- Docencia y divulgación en robótica de imitación: ejemplo reproducible de ACT con entradas libres de encarnación y código de evaluación abierto.
- Benchmark de latencia en hardware de consumo: medir el rendimiento del pipeline completo en GPUs de portátil (RTX A3000) y en alternativas de gama media.
- Base para fine-tuning por robot: partir de estos pesos y ajustar con datos del robot objetivo (por ejemplo, SO-101) para recuperar el rendimiento perdido en zero-shot.
- Validación de abstracciones de acción: comprobar si la representación TCP canónica (posición + 6D + cierre) es suficiente para tareas de contacto como levantar una barra.

## Benchmarks y rendimiento

Resultados en bucle cerrado publicados en la model card (simulación, 10 escenas de test reservadas por robot):

| Ejecutado en | Configuracion | Exito |
|---|---|---|
| DK-1 | in-embodiment | 70 % |
| SO-101 | zero-shot cross-embodiment | 0 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros y tres flujos de cámara a 320×240, la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU de referencia probada: RTX A3000 (portátil), con el pipeline completo a ≥10 Hz y tres cámaras.
- GPU recomendadas: cualquier GPU con soporte CUDA de gama media o superior; para entrenamiento o evaluación a mayor escala, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas tipo RTX 3060/4060 en adelante, aunque no se han publicado mediciones específicas.
- Opciones de despliegue: LeRobot (librería nativa), con ejecución vía el runner del repositorio de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: ≥10 Hz con tres cámaras en RTX A3000; no se dispone de más cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robotum ACT DK1 Bar Lift | 51,6 M | no aplica | 70 % in-embodiment, 0 % zero-shot | Apache 2.0 | Hugging Face |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | según modelo | Hugging Face |
| Políticas de imitación comparables (p. ej. Diffusion Policy) | no disponible | no aplica | no disponible | según implementación | Repositorios abiertos |

No se dispone de datos comparativos verificables de modelos equivalentes en la información proporcionada; la comparativa queda limitada a la categoría (políticas ACT de LeRobot) sin cifras contrastadas.

## Limitaciones y advertencias

- Transferencia zero-shot fallida: 0 % de éxito al ejecutar en SO-101, lo que indica que la abstracción embodiment-free no generaliza en este caso.
- Entrenado únicamente en simulación: no hay evidencia de robustez ante condiciones reales (ruido de sensores, iluminación, fricción).
- Dataset pequeño: solo 50 episodios de entrenamiento, lo que limita la diversidad de escenarios cubiertos.
- Tarea única: especializado en "bar lift"; no es un modelo generalista de manipulación.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución más allá de los 10 escenarios de test publicados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.
- No aplica soporte multilingüe ni de texto; cualquier uso fuera del control robótico carece de sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/robotum-act-dk1-bar-lift
- Dataset de entrenamiento: https://huggingface.co/datasets/muacha/robotum-sim-dk1-bar-lift
- Código, evaluación y runner de robot real: https://github.com/muayad-chalabi/robotum-embodiment-free-sim
