# brouthen/microduck-football-act

## Resumen

Microduck-football-act es una política de imitación basada en ACT (Action Chunking with Transformers) que permite a microduck, el robot bípedo de 25 cm de Pollen Robotics, jugar al fútbol en simulación MuJoCo usando únicamente su cámara de cabeza (240x320 RGB) y propiocepción de 32 dimensiones. Lo desarrolla el usuario brouthen y se publica bajo licencia Apache 2.0. El modelo no es un LLM ni un modelo generativo de texto: es un controlador robótico que emite comandos de twist de 4 dimensiones a 5 Hz.

El problema que resuelve es el de la destilación de una política privilegiada (un profesor PPO con acceso al estado completo de la simulación) a una política estudiante que solo dispone de observaciones disponibles en un robot real: cámara frontal y sensores propioceptivos. Para ello se combinan 195 episodios del profesor RL con 105 episodios jugados por el estudiante y reetiquetados por el profesor en dos rondas de DAgger, sumando 300 episodios y 30.400 fotogramas.

Su relevancia es doble: por un lado, demuestra un pipeline completo de entrenamiento por imitación con DAgger sobre LeRobot aplicado a un robot bípedo de bajo coste; por otro, publica resultados honestos de evaluación, incluyendo la degradación observada al añadir cuerpos de oponentes en la escena (de 16/20 a 12/20 goles). El modelo tiene 51,6 millones de parámetros y ocupa 0,2 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone ResNet-18, dim_model 512, VAE, chunk 20, n_action_steps 5 |
| Parametros totales | 51.611.268 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Entradas | observation.images.head (240x320 RGB) y observation.state (32-D) |
| Salidas | action (4-D): [vx, vy, yaw_rate, kick] a 5 Hz |
| Frecuencia de accion | 5 Hz |
| Tamano del repositorio | 0,2 GB |
| Datasets de entrenamiento | brouthen/microduck-football-rl-camera-dagger, brouthen/microduck-football-rl-camera |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con backbone convolucional ResNet-18 que predice trozos (chunks) de acciones futuras en lugar de una sola accion por paso. En esta configuracion, el modelo usa dim_model 512, un cuello VAE para modelar la variabilidad de las demostraciones y un chunk de 20 acciones, de las que ejecuta las 5 primeras (n_action_steps 5) antes de volver a inferir. La observacion combina la imagen de la camara de cabeza con un vector de estado de 32 dimensiones que incluye giroscopio, gravedad, 14 posiciones articulares, el comando previo, tiempo en pie, tiempo restante de patada, una estimacion de memoria de porteria con deriva odometrica y los angulos previos de la cabeza.

El entrenamiento sigue un esquema de imitacion con destilacion desde un profesor PPO privilegiado y dos rondas de DAgger. La primera ronda parte de 195 episodios generados por el profesor RL; en la segunda, el estudiante juega 105 episodios que el profesor reetiqueta con las acciones correctas, corrigiendo la distribucion de estados visitados por el estudiante. El dataset final contiene 300 episodios y 30.400 fotogramas, limitados a juego abierto (sin saques ni situaciones de reinicio). No se documentan en la informacion disponible detalles sobre aumentos de datos, hiperparametros de optimizacion ni numero de epochs.

## Capacidades

- Control de un robot bipedo microduck en simulacion MuJoCo a partir de vision monocula y propiocepcion.
- Generacion de comandos de navegacion (velocidad lineal en x e y, velocidad de giro) y activacion de patada.
- Imitacion de una politica privilegiada PPO entrenada con refuerzo, destilada mediante DAgger.
- Juego de futbol en campo completo con disposiciones no vistas durante el entrenamiento.
- Operacion sin acceso al estado privilegiado de la simulacion (posicion de balon, porteria u oponentes), solo camara y sensores.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbolico ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en imitacion con DAgger: el modelo sirve como referencia reproducible de un pipeline de dos rondas de agregacion de datos sobre LeRobot, con datasets y codigo publicados, para estudiar como mejora la politica estudiante al reetiquetar el profesor sus propios fallos.
- Destilacion de politicas privilegiadas a observaciones realistas: util para validar la brecha entre un profesor con estado completo y un estudiante con camara y propiocepcion, antes de trasladar el enfoque a un robot fisico.
- Benchmark de simulacion para robotica bipeda de bajo coste: permite comparar variantes de ACT, ventanas de chunk o estrategias de DAgger sobre una tarea acotada (marcar goles) con metrica clara (goles sobre 20 layouts).
- Prototipado de control visual para futbol robotico: la combinacion de camara de cabeza a 240x320 y comandos de twist a 5 Hz es directamente reutilizable en ligas de robotica tipo RoboCup en categoria pequena.
- Docencia en aprendizaje por imitacion: el repositorio y los datasets permiten montar practicas sobre ACT, VAE y DAgger con un coste computacional bajo (51,6 M de parametros, 0,2 GB).
- Evaluacion de robustez ante cambios de escena: el propio autor documenta la caida de 16/20 a 12/20 goles al introducir cuerpos de oponentes, lo que convierte al modelo en un caso de estudio sobre sensibilidad al orden de resolucion de contactos en MuJoCo.
- Base para experimentos de sim2real: al usar solo entradas disponibles en hardware real (camara y propiocepcion), es un punto de partida para probar transferencia a un microduck fisico, aunque no se documentan resultados en hardware en la informacion disponible.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Goles en 20 layouts no vistos (juego abierto) | 16/20 | Evaluacion durante el desarrollo, simulador de entrenamiento |
| Goles en 20 layouts no vistos, re-medido | 12/20 | Simulador final con cuerpos de oponentes adicionales; mismas semillas divergen por el orden del solver de contactos |
| Caidas | 0 | Re-medicion en simulador final |

No se han publicado resultados de benchmarks adicionales (tasa de exito por episodio, distancia a porteria, tiempos de convergencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los 51,6 M de parametros en precision FP32; el cuello VAE solo se usa en entrenamiento, por lo que la inferencia es aun mas ligera.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); para entrenamiento con lotes grandes se recomienda RTX 4090 o A100, aunque el tamano del dataset (30.400 fotogramas) permite entrenar en GPU de gama media.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia a 5 Hz.
- Opciones de despliegue: libreria LeRobot (formato nativo), carga via huggingface_hub con snapshot_download y ejecucion con el modulo microduck_football.imitation.eval_student; requiere el simulador MuJoCo y el MJCF del microduck de Pollen Robotics.
- Latencia y throughput: no disponibles en la informacion proporcionada; la frecuencia de control es de 5 Hz y el modelo ejecuta 5 acciones por inferencia (n_action_steps 5), lo que reduce la exigencia de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-football-act (este modelo) | 51,6 M | Camara 240x320 + estado 32-D | Futbol bipedo en MuJoCo | Apache 2.0 | Hugging Face, 70 descargas |
| ACT original (LeRobot, tareas ALBERT) | no disponible | Vision + estado | Manipulacion robotica | Apache 2.0 | Hugging Face / GitHub |
| Diffusion Policy (referencia LeRobot) | no disponible | Vision + estado | Manipulacion robotica | MIT (segun repositorio original) | Hugging Face / GitHub |

No se dispone en la informacion proporcionada de otros modelos de futbol robotico con microduck ni de resultados comparables en la misma tarea, por lo que la comparativa cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Solo simulacion: el autor indica explicitamente que el modelo es para simulacion; no hay resultados en hardware fisico en la informacion disponible.
- Entrenado solo en juego abierto: no cubre saques, reinicios, faltas ni otras fases del juego.
- Sensibilidad a cambios de escena: anadir cuerpos de oponentes altera el orden de resolucion de contactos del solver y hace divergir las mismas semillas; el rendimiento cae de 16/20 a 12/20 goles.
- Dependencia de la politica de marcha congelada: las acciones son comandos de twist para un controlador de caminar externo de Pollen Robotics; si se cambia ese controlador, el modelo deja de ser valido.
- Entrada de estado con deriva odometrica: la estimacion de memoria de porteria incluye deriva, lo que puede degradar la orientacion en episodios largos.
- Sin capacidades de lenguaje, tool calling ni agentes: no debe evaluarse como un modelo de proposito general.
- Sesgos y alucinacion: no aplica en el sentido de LLM, pero existe riesgo de comportamientos erroneos fuera de la distribucion de entrenamiento (layouts, oponentes o dinamicas no vistas).
- Licencia Apache 2.0: permite uso comercial, pero los creditos de microduck, las politicas de caminar y patada y el MJCF pertenecen a Pollen Robotics, por lo que su uso puede estar sujeto a condiciones adicionales no detalladas en la model card.
- Sin datos de idiomas ni de cuantizacion: no se han publicado variantes GGUF ni cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brouthen/microduck-football-act
- Dataset DAgger: https://huggingface.co/datasets/brouthen/microduck-football-rl-camera-dagger
- Dataset RL original: https://huggingface.co/datasets/brouthen/microduck-football-rl-camera
- Codigo, metodo y resultados completos: https://github.com/BrouthenKamel/lerobot_microduck
- Documentacion de ACT en LeRobot: https://huggingface.co/docs/lerobot
- Pollen Robotics (microduck, politicas de caminar y patada, MJCF): https://www.pollen-robotics.com
