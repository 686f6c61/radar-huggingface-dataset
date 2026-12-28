# Ishtiaqdev/Self-Driving-Car

## Resumen

Self-Driving-Car es un paquete de dos redes neuronales desarrollado por Ishtiaq Ahmed (usuario Ishtiaqdev) para conduccion autonoma en simulacion. El componente principal es una ResNet-18 (`student.safetensors`) que recibe una unica imagen de camara de 256 x 128 pixeles junto con velocidad, limite de velocidad y dos puntos de ruta, y predice direccion de volante y acelerador o freno. El segundo componente (`tlnet.safetensors`) es una red pequena que clasifica recortes de 48 x 48 pixeles de semaforos en cuatro clases: rojo, amarillo, verde o ninguno.

El modelo resuelve el problema de mapear percepcion visual a control de bajo nivel mediante imitation learning con DAgger: primero se entrena un experto en el simulador MetaDrive (imitacion y PPO) y despues la red de camara aprende de ese experto en CARLA 0.9.16. Es relevante como ejemplo reproducible de pipeline completo de conduccion en simulacion entrenado en un solo PC con una RTX 5070 Ti, pero no esta pensado para uso en vehiculos reales.

El repositorio ocupa 0,1 GB, la licencia es MIT y no se publican datos sobre el numero de parametros de las redes individuales. Los resultados reportados en la model card corresponden al sistema completo (redes mas capa de seguridad con radar y lidar, cambios de carril basados en reglas y datos de mapa), no a las redes por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 para conduccion (`student`) y red convolucional pequena para semaforos (`tl_net`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de percepcion y control, sin ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el tag de la model card indica `en`, pero no hay capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`student.safetensors`, `tlnet.safetensors`) |

## Arquitectura y entrenamiento

La red de conduccion usa un backbone ResNet-18 configurado con `temporal=False` y `tl_max=False` en el codigo de ejemplo, es decir, sin agregacion temporal y sin salida maxima de semaforo. La entrada combina una imagen RGB de 256 x 128 pixeles con un vector de medidas normalizadas: velocidad dividida entre 10, limite de velocidad dividido entre 10 y dos puntos de ruta (10 m y 30 m por delante) normalizados entre 30. La salida son dos escalares: volante y acelerador (valores negativos indican frenada). La red de semaforos `TLNet` clasifica recortes de 48 x 48 pixeles en cuatro clases.

El entrenamiento del conductor se realizo exclusivamente con imagenes de simulador. La ultima ejecucion utilizo 193.875 fotogramas de CARLA. El metodo es imitation learning en dos fases: primero un experto se entrena en MetaDrive con imitacion y posteriormente PPO, teniendo acceso a posiciones exactas, y despues se transfiere a CARLA. En la segunda fase, la red de camara aprende del experto mediante DAgger, donde la red conduce y el experto indica la accion que habria tomado. Durante el entrenamiento se anadieron tareas auxiliares de segmentacion de imagen, profundidad y deteccion de semaforos.

## Capacidades

- Generacion de acciones de control (volante y acelerador/freno) a partir de una sola imagen de camara en CARLA.
- Clasificacion de semaforos en rojo, amarillo, verde o ninguno mediante `TLNet`.
- Aprendizaje por imitacion con DAgger a partir de un experto entrenado en MetaDrive.
- Tareas auxiliares entrenadas: segmentacion de imagen, estimacion de profundidad y reconocimiento de semaforos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingues: no disponible.
- Modo de razonamiento o thinking: no disponible.
- Capacidades de vision: solo imagen RGB de camara a baja resolucion (256 x 128 para conduccion, 48 x 48 para semaforos).

## Casos de uso

- Investigacion en imitation learning para conduccion: usar el pipeline DAgger (experto en MetaDrive, estudiante en CARLA) como referencia para reproducir experimentos academicos sobre aprendizaje de politicas de control a partir de una camara.
- Evaluacion comparativa de redes de percepcion en simulacion: medir el efecto de cambiar el backbone (por ejemplo, ResNet-18 frente a otras variantes) manteniendo fija la interfaz de entrada/salida descrita en `student.py`.
- Desarrollo de percepción de semaforos en simulacion: integrar `TLNet` como modulo de clasificacion de recortes de semaforos en prototipos de CARLA o MetaDrive antes de escalar a modelos mayores.
- Docencia en vision por computador y robótica: el codigo de inferencia en menos de 30 lineas permite ilustrar un bucle completo de percepcion a accion con pesos safetensors y PyTorch.
- Generacion de datos sinteticos para modelos de conduccion: usar el experto entrenado en MetaDrive y la politica DAgger para etiquetar trayectorias e imagenes en nuevos mapas del simulador.
- Analisis de generalización a entornos no vistos: reproducir el protocolo de evaluacion en Town06 y Town07 (80 y 70 rutas) para estudiar la caida de rendimiento fuera de distribucion.
- Pruebas de capa de seguridad en automatizacion: combinar la salida de `student` con reglas basadas en mapa y sensores adicionales, tal como describe la model card, para evaluar la aportacion de cada componente.

## Benchmarks y rendimiento

Los datos publicados corresponden al sistema de conduccion completo en CARLA 0.9.16, que anade una capa de seguridad con radar y lidar, cambios de carril basados en reglas y datos de mapa. La model card indica que las redes solas conducen peor. Los intervalos son de confianza al 95 %.

| Prueba | Resultado |
|---|---|
| Test reservado en 6 localidades y 9 tipos de situacion: 270 rutas, 250 ejecutables en el simulador | puntuacion de conduccion 79.6 sobre 100 [75.5, 83.3] |
| Semáforos en rojo y senales de stop incumplidos en esas rutas | 0.00 por km |
| Primera version solo con camara en el mismo test | 52.2 [47.9, 56.8] |
| Town06, no usado en entrenamiento, 80 rutas | 89.6 |
| Town07, carreteras rurales estrechas, no usado en entrenamiento, 70 rutas | 66.6 |
| Town06 y Town07 combinados frente a localidades de entrenamiento | 6.5 puntos peor [-12.7, -0.3] |

No hay resultados de benchmarks de MMLU, HumanEval o GSM8K por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone es ResNet-18, por lo que en FP32 la huella de pesos es de decenas de MB, pero no se publica el tamano exacto de los checkpoints.
- GPU recomendadas: RTX 5070 Ti (utilizada por el autor para entrenar) para entrenamiento; cualquier GPU compatible con PyTorch en inferencia.
- Cabe en GPU de consumo: si, por el tamano del repositorio (0,1 GB) y la arquitectura ResNet-18.
- Opciones de despliegue: PyTorch con `safetensors` y `huggingface_hub` (`hf download`), segun el ejemplo oficial. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Dependencias indicadas: `torch`, `torchvision`, `safetensors`, `pillow`, `huggingface_hub`.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia de categoria, el modelo pertenece a la familia de policies de conduccion extremo a extremo en simulacion (por ejemplo, agentes basados en ResNet entrenados con DAgger en CARLA), pero no se dispone de datos verificables de otros modelos para elaborar una tabla comparativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ishtiaqdev/Self-Driving-Car | no disponible | no aplica | 79.6 de 100 en CARLA (sistema completo) | MIT | Hugging Face |
| Alternativas de conduccion extremo a extremo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo simulacion: la model card advierte explicitamente que nunca debe usarse en un coche real.
- Sigue colisionando: los peatones que aparecen tarde son el punto mas debil.
- Carreteras rurales estrechas resultan dificiles, en parte por falta de tiempo de reaccion.
- Parte del sistema completo depende de posiciones exactas y datos de mapa que solo existen en el simulador.
- La puntuacion de 79.6 se midio antes de anadir el lidar y dos reglas menores; Town06 y Town07 se midieron con esos elementos, por lo que las cifras no son estrictamente comparables entre si.
- La generalizacion a localidades no vistas fallo el criterio de aprobado fijado por el autor (6.5 puntos peores, con intervalo que cruza cero en el extremo superior).
- La model card indica que la salida de semaforos integrada en el conductor no es fiable y recomienda usar `tlnet`.
- El codigo de entrenamiento es privado, por lo que no es posible reproducir el entrenamiento a partir del repositorio.
- No hay informacion sobre sesgos del dataset de simulacion ni sobre composicion detallada de los fotogramas de CARLA.
- Licencia MIT: permite uso comercial, pero el propio autor restringe el uso a simulacion en su model card.

## Enlaces

- Hugging Face: https://huggingface.co/Ishtiaqdev/Self-Driving-Car
- Caso de estudio y video de entrenamiento: https://ishtiaqahmed-portfolio.vercel.app/work/self-driving-car
- Lista de modelos del autor: https://huggingface.co/Ishtiaqdev/models
- Portfolio: https://ishtiaqahmed-portfolio.vercel.app
- GitHub: https://github.com/ishtiaq-ahmed-dev
- LinkedIn: https://www.linkedin.com/in/ishtiaq-ahmed-90a70b35a
- X: https://x.com/ishtiaqahmeddev
