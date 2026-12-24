# cagataydev/microduck-kick-left

## Resumen

MicroDuck Left Kick es una política de control por refuerzo (reinforcement learning) para el robot bípedo MicroDuck de Pollen Robotics, distribuida como un fichero ONNX que se ejecuta a 50 Hz. Su objetivo es concreto: hacer que el robot golpee un balón hacia delante con el pie izquierdo y permanezca de pie tras el gesto. No es un modelo de lenguaje ni de visión, sino un controlador de bajo nivel entrenado mediante PPO sobre el simulador MuJoCo Warp.

El modelo parte del checkpoint `ball_kick_left/5di8qn8y_3499` de Pollen Robotics y aplica un ajuste fino (finetune) sobre él. Según el autor, la mejora se centra en la precisión lateral del golpe y en la estabilidad: en 400 patadas simuladas sobre robots con pequeñas fallas, acierta el 100 % frente al 99,8 % de la política original de Pollen, y reduce la desviación lateral mediana de 13,7° a 4,2°.

Su relevancia es acotada pero clara para la comunidad de robótica: demuestra el flujo sim-to-real sobre un robot de bajo coste, con una política exportada a ONNX que puede sustituirse directamente en el modo fútbol del robot. El autor advierte explícitamente de que todavía no se ha probado en un MicroDuck físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (reinforcement learning, PPO) exportada a ONNX; arquitectura de red no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 65 valores por paso, ejecutada 50 veces por segundo durante medio segundo (25 pasos) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (el tag de idioma `en` aparece en la model card; la salida son 15 desplazamientos articulares en radianes) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con PPO en MuJoCo Warp, partiendo del checkpoint `ball_kick_left/5di8qn8y_3499` del bundle `ball_kick_left` de Pollen Robotics (`pollen-robotics/microduck-training`). El autor no publica la topología interna de la red ni el número de parámetros; lo que sí detalla es el contrato de entrada y salida.

La observación es un vector de 65 componentes: velocidad angular del cuerpo (0–2, en rad/s), dirección de la gravedad en el marco del cuerpo (3–5), posiciones articulares relativas a la pose de pie (6–20, en rad), velocidades articulares (21–35, en rad/s), la salida anterior (36–50), un comando de tres valores a cero (51–53), pose de la cabeza (54–57, a cero), pose del cuerpo (58–63, a cero) y ángulo de la boca (64, cerrada en −0,0873). La salida son 15 desplazamientos articulares en radianes respecto a la pose de pie; el software del robot los multiplica por 0,9 y aplica suavizado. El orden de articulaciones y la pose de referencia están en los metadatos del fichero.

La validación se hizo en MuJoCo convencional con motores más débiles, sensor de movimiento inclinado, holgura en los engranajes, retardos y suelos resbaladizos o inclinados. Una segunda prueba, en la que el pato camina antes de chutar y el balón varía entre 60 y 80 mm y entre 8 y 45 g, obtuvo un 99 % de acierto y 3,5° de desviación mediana (frente al 92 % y 13,8° de la política de Pollen), sobre 300 intentos por política y usando los mismos robots empleados para seleccionar.

## Capacidades

- Control motor de bajo nivel a 50 Hz para un robot bípedo: genera 15 offsets articulares en radianes a partir de 65 observaciones.
- Ejecución de una patada con el pie izquierdo recta hacia delante, manteniendo el equilibrio posterior.
- Robustez frente a fallas de simulación: motores débiles, sensor inclinado, holgura en engranajes, retardos, suelo resbaladizo o inclinado.
- Generalización a variaciones del balón: diámetro de 60 a 80 mm y masa de 8 a 45 g, también tras caminar hasta el balón.
- Integración sencilla vía ONNX Runtime con `onnxruntime` y `huggingface_hub`; el ejemplo del autor basta para instanciar la política.
- Compatibilidad con el modo de control del MicroDuck, que aplica el factor 0,9 y el suavizado sobre las salidas.
- Emparejamiento con la política de marcha `cagataydev/microduck-walk`, que retoma el control tras el golpe.
- No dispone de capacidades de visión, generación de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Fútbol robótico de bajo coste: la política permite a un MicroDuck golpear el balón con el pie izquierdo en partidas entre robots. Es adecuada porque está entrenada específicamente para esa acción sobre el modelo de robot real y validada con variaciones de balón y de mecánica.
- Demostración de sim-to-real en robótica: sirve para ilustrar un flujo completo entrenamiento en MuJoCo Warp, exportación a ONNX y despliegue en el robot. El autor documenta la cadena de pruebas y los fallos simulados considerados.
- Benchmark de políticas de control: la tabla de 400 patadas con métricas de acierto, desviación lateral mediana y estabilidad (99,8 %) se puede reutilizar como comparación para nuevas políticas de patada, como ya se hace con `microduck-kick-right`.
- Desarrollo de controladores compuestos: puede encadenarse con la política de marcha para construir una secuencia «caminar, colocarse, chutar», coordinando el cambio de política con el software del robot.
- Investigación en aprendizaje por refuerzo con currículo: la combinación de un checkpoint base y un finetune con PPO sobre reintentos variados sirve como referencia metodológica para ajustar otras habilidades motoras del MicroDuck.
- Educación e integración con herramientas de terceros: el proyecto Quack (Care → How it moves → Left kick → Replace) permite sustituir la política original por esta en tiempo de ejecución, lo que lo hace útil en talleres y clases de robótica.
- Validación pre-física de cambios mecánicos: los parámetros de simulación y los rangos de balón documentados permiten usarla como referencia antes de modificar motores o sensores del robot.

## Benchmarks y rendimiento

Resultados de 400 patadas por robots simulados con pequeñas fallas, ninguno empleado en entrenamiento ni en la selección. Tras el golpe toma el control la política `cagataydev/microduck-walk`.

| Metrica | Pollen's kick | This kick |
|---|---|---|
| Acierta el balon | 99,8 % | 100 % |
| Desviacion lateral mediana del balon | 13,7° | 4,2° |
| El pato sigue de pie | 98,8 % | 99,8 % |

Segunda prueba (balón de 60 a 80 mm, 8 a 45 g, el pato camina antes de chutar; 300 intentos por política, sobre los mismos robots empleados para seleccionar):

| Metrica | Pollen's kick | This kick |
|---|---|---|
| Acierta el balon | 92 % | 99 % |
| Desviacion lateral mediana del balon | 13,8° | 3,5° |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El fichero es un único `policy.onnx` que procesa un vector de 65 flotantes y devuelve 15, a 50 Hz; no hay datos publicados sobre VRAM ni sobre el tamaño del modelo (el repo figura con 0,0 GB).
- Dado el tamaño de entrada y salida, cabe con holgura en CPU y en cualquier GPU consumidora; no se documenta ningún requisito mínimo.
- Entorno de ejecución indicado por el autor: Python con `onnxruntime` y `huggingface_hub`, ejecutado en el ordenador que controla el robot.
- Despliegue en el robot: compatible con el software de Pollen Robotics, que multiplica las salidas por 0,9 y las suaviza, y con la herramienta Quack para reemplazar la política de patada izquierda.
- Otros motores (vLLM, llama.cpp, Ollama, TGI) no aplican a una política ONNX de control.
- Latencia y throughput estimados: 25 pasos por patada (medio segundo a 50 Hz); no se publican cifras de tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Acierto simulado | Desviacion lateral | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-kick-left | Politica ONNX (PPO) | 15 offsets articulares | 100 % (400 patadas) | 4,2° | no disponible | Hugging Face |
| Pollen's kick (`ball_kick_left/5di8qn8y_3499`) | Checkpoint base de Pollen Robotics | 15 offsets articulares | 99,8 % (400 patadas); 92 % en prueba de balón variable | 13,7° / 13,8° | no disponible | Hugging Face (`pollen-robotics/microduck-training`) |
| cagataydev/microduck-kick-right | Politica ONNX separada | 15 offsets articulares | no disponible | no disponible | no disponible | Hugging Face |
| cagataydev/microduck-walk | Politica de marcha | no disponible | no aplica (marcha) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No se ha probado en un MicroDuck físico; todos los resultados son de simulación.
- El alcance del balón es estrecho: el centro del balón debe quedar unos 9 cm por delante y 4 cm a la izquierda del centro del cuerpo, con tolerancia fiable de 7 a 11 cm por delante y hasta 2 cm a cada lado. El modo fútbol propio del robot se detiene más lejos, con el balón a unos 15 cm, y desde esa posición la patada falla a menudo.
- No hace la patada con el pie derecho: esa es una política separada (`microduck-kick-right`).
- Requiere que el robot esté quieto antes del golpe y un balón ligero de 6 a 8 cm; fuera de esos rangos el rendimiento no está garantizado.
- Los metadatos de la model card no indican licencia, por lo que el uso comercial de esta política no puede evaluarse con la información disponible.
- Los modelos 3D empleados en el vídeo son de Pollen Robotics bajo CC BY-NC-SA 4.0, que prohíbe el uso comercial de esas representaciones.
- Las métricas provienen de un número limitado de robots simulados y de fallas generadas por el autor; no hay validación independiente publicada.
- Sesgos y riesgo de alucinación: no aplican a una política de control, pero sí la dependencia del contrato de observación (índices, unidades y orden de articulaciones en metadatos) y del factor 0,9 con suavizado aplicado por el software del robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-kick-left
- Fichero de política: https://huggingface.co/cagataydev/microduck-kick-left/resolve/main/policy.onnx
- Vídeo de demostración: https://huggingface.co/cagataydev/microduck-kick-left/resolve/main/media/kick-left.mp4
- Política de patada derecha: https://huggingface.co/cagataydev/microduck-kick-right
- Política de marcha: https://huggingface.co/cagataydev/microduck-walk
- Bundle base de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-training/tree/main/bundles/ball_kick_left/5di8qn8y_3499
- Repositorio MicroDuck: https://github.com/pollen-robotics/microduck
- Herramienta Quack: https://github.com/cagataycali/quack-the-microduck
- Licencia de los modelos 3D: https://creativecommons.org/licenses/by-nc-sa/4.0/
