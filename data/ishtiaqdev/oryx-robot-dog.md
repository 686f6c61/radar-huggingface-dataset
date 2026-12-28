# Ishtiaqdev/Oryx-Robot-Dog

## Resumen

ORYX-1 es un modelo de control para un robot cuadrupedo simulado, publicado por el autor independiente Ishtiaqdev bajo el identificador `Ishtiaqdev/Oryx-Robot-Dog`. No es un modelo de lenguaje: es un conjunto de cuatro redes neuronales de tipo MLP entrenadas mediante aprendizaje por refuerzo profundo (PPO) en el simulador de fisica Genesis, que producen comandos de articulacion a 50 Hz para un robot de cuatro patas con 12 motores en las patas y un brazo montado en la parte superior.

El sistema reparte las habilidades en cuatro ficheros de pesos en formato safetensors: `walk.safetensors` cubre trote, sprint, escaleras, pendientes, salto, agacharse y marcha con tres patas o solo con las traseras; `getup.safetensors` recupera la postura tras una caida; `bound.safetensors` ejecuta marcha de galope; y `pronk.safetensors` ejecuta saltos con las cuatro patas. Cada red tiene 223 entradas y 12 salidas, con capas de 512, 256 y 128 neuronas. El brazo no es aprendido: se resuelve con cinematica inversa.

Su relevancia radica en que demuestra un flujo completo de entrenamiento sim-only de locomocion cuadrupeda con evaluacion sistematica sobre 64 robots aleatorizados por prueba, incluyendo dominios nunca vistos durante el desarrollo (seed 154), y en que publica los pesos y la especificacion de observaciones de forma abierta bajo licencia MIT. El repositorio ocupa 0,0 GB y acumula 38 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) de 223 entradas, capas de 512, 256 y 128, y 12 salidas; control a 50 Hz con fisica a 200 Hz |
| Parametros totales | No disponible de forma explicita; del orden de centenares de miles por red segun las dimensiones declaradas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de control por pasos de tiempo, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se declaran variantes cuantizadas) |
| Idiomas soportados | No disponible (etiqueta `en` en metadatos; no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`walk.safetensors`, `getup.safetensors`, `bound.safetensors`, `pronk.safetensors`), cargados con PyTorch |

## Arquitectura y entrenamiento

ORYX-1 no emplea transformer ni modelo de lenguaje: cada politica es una red MLP pequena que recibe 223 valores escalares normalizados y emite 12 objetivos de articulacion (cadera, muslo y gemelo para cada una de las cuatro patas). Las observaciones incluyen velocidad lineal y angular de la base en el marco del cuerpo (indices 0-5), direccion de la gravedad (6-8), comandos de avance, desplazamiento lateral y giro (9-11), altura del cuerpo (12), modos de movimiento, salto y tumbarse en one-hot (13-15), marcha en one-hot entre trote, galope y pronk (16-18), reloj de marcha con cuatro senos y cuatro cosenos (19-26), frecuencia de paso escalada (27), parametros de salto (28-32), posiciones y velocidades articulares (33-56), ultima accion (57-68), un escaneo de alturas de 16 x 9 puntos alrededor del robot para terreno (69-212), indicadores de modo a tres patas y patas traseras (213-214), que pata levantar en one-hot (215-218) y posiciones del brazo respecto a la pose plegada (219-222).

El entrenamiento se realizo exclusivamente en el simulador Genesis, sin dataset externo. Se uso un PPO implementado desde cero por el autor, con un curriculum de terreno cada vez mas dificil y aleatorizacion de friccion, carga util (de -1 a +2 kg), empujones y ruido de sensores. Durante el entrenamiento el brazo se mueve de forma aleatoria para que las patas aprendan a compensar su desequilibrio. El computo total fue de aproximadamente 2.800 millones de pasos simulados en 51 horas de GPU, incluyendo las ejecuciones descartadas. Las acciones se escalan y recortan con `action_scale` y `clip_actions` definidos en `config.json`, y se aplican sobre la pose de reposo `stand_pose` con ganancias `kp` y `kd` tambien declaradas en la configuracion; el brazo se controla por cinematica inversa, no por aprendizaje. El modelo del robot se describe en `oryx1_arm.xml`.

## Capacidades

- Locomocion cuadrupeda continua de 0,4 a 2,8 m/s con transicion entre trote y sprint.
- Escalada y descenso de escaleras con escalones de 11 y 15 cm.
- Superacion de pendientes de 15 y 20 grados y terreno irregular.
- Salto, agacharse y control de altura del cuerpo mediante comando dedicado.
- Marcha con tres patas y con patas traseras, seleccionando que pata levantar.
- Recuperacion de la postura tras caidas y empujones, con un tiempo medio de 2,1 s en la prueba de empujon rodante de 2,6 m/s.
- Equilibrio sobre las patas traseras durante 7 s.
- Marcha de galope (bound) para comandos de hasta 2,26 m/s y marcha de pronk para comandos de hasta 1,17 m/s.
- Transporte de objetos con el brazo y soltado o lanzado a una papelera mediante un planificador de tareas externo al repositorio.
- Entrada de percepcion del terreno mediante un escaneo de alturas de 16 x 9 puntos alrededor del robot.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision por imagen ni capacidades de tool calling o agentes conversacionales.

## Casos de uso

- Investigacion en locomocion con refuerzo: el modelo sirve como politica base reproducible para comparar algoritmos de RL, dado que publica pesos, configuracion de observaciones y semilla de evaluacion (seed 154) nunca usada en desarrollo.
- Simulacion de robots cuadrupedos en Genesis: se integra en un bucle de fisica a 200 Hz aplicando los objetivos articulares con las ganancias `kp` y `kd` de `config.json`, y permite validar disenos mecani­cos antes de construir hardware.
- Pruebas de robustez frente a perturbaciones: los empujones laterales de 1 m/s y el empujon rodante de 2,6 m/s permiten evaluar politicas de recuperacion en escenarios de empuje repetido sin coste de hardware.
- Curriculum de terreno para entrenamiento: la red `walk.safetensors` cubre escaleras de 11 y 15 cm y pendientes de 15 y 20 grados, lo que permite usarla como referencia de rendimiento al entrenar politicas propias con terrenos mas duros.
- Control de altura y posturas para tareas de manipulacion: el comando de altura del cuerpo (entrada 12) y el modo de agacharse facilitan ajustar la base del robot al alcance del brazo, que se resuelve por cinematica inversa.
- Generacion de datos de movimiento para imitacion: las trayectorias de 50 Hz producidas por las cuatro politicas pueden registrarse como demostraciones para entrenar modelos de imitacion o controladores clasicos.
- Planificacion de tareas con brazo en simulacion: el modo de transporte y soltado de objetos se combina con un planificador externo para pruebas de recogida y deposito en contenedores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 64 robots simulados aleatorizados por prueba (friccion y carga util de -1 a +2 kg), semilla 154 no usada en desarrollo; los corchetes indican intervalos de confianza al 95 %.

| Prueba | Resultado | IC 95 % |
|---|---|---|
| Trote a sprint, 0,4 a 2,8 m/s | 0 de 64 caidas (0 %) | [0, 6 %] |
| Escaleras de 11 y 15 cm, subida y bajada | 64 de 64 (100 %) | [94, 100 %] |
| Pendientes de 15 y 20 grados, terreno irregular | 64 de 64 (100 %) | [94, 100 %] |
| Cinco empujones laterales de 1 m/s durante el trote | 64 de 64 sin caer (100 %) | [94, 100 %] |
| Levantarse tras empujon rodante de 2,6 m/s | 64 de 64 (100 %), 2,1 s de media | [94, 100 %] |
| Mantenerse sobre las patas traseras 7 s | 64 de 64 (100 %) | [94, 100 %] |
| Recoger un objeto y soltarlo o lanzarlo a una papelera (seed 159) | 60 de 60 (100 %) | [94, 100 %] |
| Galope a 1,5 m/s, coincidencia de apoyos | 81,4 % (por debajo del objetivo del autor del 90 %) | [81,3, 81,6 %] |
| Pronk a 0,5 m/s, coincidencia de apoyos | 83,7 % | [83,5, 83,8 %] |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) porque el modelo no es linguistico. Los resultados de estas tablas figuran como no verificados en el model-index del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; las redes tienen capas de 512, 256 y 128 neuronas, por lo que el estado de pesos y activaciones es del orden de kilobytes y cabe con holgura en cualquier GPU, e incluso en CPU.
- GPU recomendadas: no se especifica ninguna; el cuello de botella es la simulacion fisica Genesis a 200 Hz, no la inferencia de la red.
- Cabe en GPU de consumo: si, en cualquier GPU consumer equipada con PyTorch CUDA, dado el tamano reducido de las politicas.
- Opciones de despliegue: carga directa con PyTorch y `safetensors` (flujo documentado con `hf download`), integracion en un bucle de simulacion Genesis; no se declaran exportaciones a ONNX, vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la red se ejecuta a 50 Hz junto a una fisica de 200 Hz; no se publican cifras de latencia ni de throughput medidos.
- Entrenamiento: el autor reporta 51 horas de GPU para unos 2.800 millones de pasos simulados en todas las ejecuciones, incluidas las descartadas; no se especifica el modelo de GPU empleado.

## Comparativa con modelos similares

| Modelo | Naturaleza | Politicas / ficheros | Evaluacion declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ORYX-1 (`Ishtiaqdev/Oryx-Robot-Dog`) | 4 MLP de control para cuadrupedo simulado con brazo | 4 (`walk`, `getup`, `bound`, `pronk`) | 64 robots aleatorizados, seed 154 | MIT | Pesos y config publicos; codigo de entrenamiento privado |
| Otros modelos de locomocion cuadrupeda en Hugging Face | No disponible | No disponible | No disponible | No disponible | No disponible |
| Isaac Gym / legged_gym y politicas PPO de referencia de cuadrupedos | Entornos y politicas de RL en simulacion | No disponible en esta ficha | No disponible | No disponible | Repositorios publicos de investigacion |

No se dispone de datos verificados en la informacion proporcionada para establecer una comparativa numerica con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Simulacion exclusivamente: nada se ha probado en un robot fisico, por lo que la transferencia al mundo real (sim-to-real) no esta demostrada y probablemente requiera ajuste de friccion, inercia y latencias.
- El brazo no es aprendido: usa cinematica inversa; la prueba de recoger y soltar objetos emplea ademas un planificador de tareas que no esta incluido en el repositorio.
- Para conseguir las velocidades exactas solicitadas es necesaria la tabla de calibracion `command_calibration` de `config.json`; la red por si sola produce velocidades algo inferiores.
- Rendimiento por debajo del objetivo en las marchas especiales: coincidencia de apoyos del 81,4 % en galope a 1,5 m/s frente al 90 % pretendido por el autor, y 83,7 % en pronk a 0,5 m/s.
- Los resultados estan declarados por el autor y figuran como no verificados en el model-index; las pruebas se limitan a entornos simulados con semillas concretas.
- El codigo de entrenamiento es privado por ahora, lo que impide reproducir exactamente el proceso de entrenamiento.
- Repositorio de 0,0 GB y 38 descargas: proyecto pequeno y poco contrastado por la comunidad, sin soporte declarado.
- La licencia MIT permite uso comercial y modificacion sin restricciones reseñables, incluida la obligacion habitual de conservar el aviso de copyright.
- Riesgo de alucinacion y sesgos linguisticos: no aplica, al no ser un modelo de lenguaje; el riesgo relevante es la sobreconfianza en el rendimiento simulado frente a condiciones reales no modeladas (superficies deformables, sensores ruidosos, fallos mecanicos).
- La etiqueta de idioma `en` en los metadatos no implica capacidades linguisticas; la documentacion esta en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishtiaqdev/Oryx-Robot-Dog
- Caso de estudio y video de entrenamiento: https://ishtiaqahmed-portfolio.vercel.app/work/oryx-1-robot-dog
- Resto de modelos del autor: https://huggingface.co/Ishtiaqdev/models
- Simulador Genesis: https://github.com/Genesis-Embodied-AI/genesis-world
- Imagen de portada: https://huggingface.co/Ishtiaqdev/Oryx-Robot-Dog/resolve/main/media/cover.jpg
- Demo en formato GIF: https://huggingface.co/Ishtiaqdev/Oryx-Robot-Dog/resolve/main/media/demo.gif
