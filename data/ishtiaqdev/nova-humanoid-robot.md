# Ishtiaqdev/Nova-Humanoid-Robot

## Resumen

NOVA-1 es un controlador de locomocion para un robot humanoide simulado, compuesto por cuatro redes neuronales pequenas entrenadas con aprendizaje por refuerzo profundo (PPO) sobre el simulador de fisica Genesis. Lo desarrolla Ishtiaqdev y se publica en Hugging Face bajo licencia MIT, con el ID `Ishtiaqdev/Nova-Humanoid-Robot`. El problema que resuelve es el control de bajo nivel de un humanoide de diseno propio (42,2 kg, 1,46 m, 19 motores): convertir comandos de velocidad, modo y marcha en consignas de articulacion a 50 Hz para un controlador de motores PD.

Las redes son perceptrones multicapa (MLP) de capas 512, 256 y 128 que mapean observaciones de 230 dimensiones (o 70 para la red de levantarse) a 19 consignas articulares en radianes. El entrenamiento se hizo integramente en simulacion, sin conjunto de datos externo, con 4.096 copias del robot practicando en paralelo. Es relevante ahora porque demuestra que un controlador de cuerpo completo con marcha, carrera, salto, escaleras de 26 cm, terreno irregular y recuperacion tras caida se puede entrenar en 3,3 horas en una sola GPU de consumo (RTX 5070 Ti).

La publicacion incluye pesos en safetensors (`walk`, `leap`, `squat`, `getup`), el modelo URDF/XML del robot (`nova1.xml`), ficheros de configuracion (`walk_config.json`) y un script `policy.py` para cargar las politicas. No hay datos verificados por terceros: los resultados son declarados por el autor y marcados como no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro MLP (capas 512, 256 y 128) entrenadas con PPO; politica de control, no un modelo de lenguaje |
| Parametros totales | No disponible (no se publica el recuento de parametros de las cuatro redes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; ventana de observacion de 230 entradas para `walk`, `leap` y `squat`, y 70 entradas para `getup` |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (etiqueta de idioma `en` en la model card; no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`walk.safetensors`, `leap.safetensors`, `squat.safetensors`, `getup.safetensors`) |
| Frecuencia de inferencia | 50 Hz (controlador PD asociado a 200 Hz de fisica) |
| Entradas / salidas | 230 -> 19 (walk, leap, squat); 70 -> 19 (getup); salidas en radianes |
| Entorno de simulacion | Genesis; robot `nova1.xml` |
| Tamano del repositorio | 0.0 GB (pesos muy pequenos) |

## Arquitectura y entrenamiento

Cada una de las cuatro redes es un perceptron multicapa con capas de 512, 256 y 128 neuronas. La red `walk` cubre marcha, carrera, giro, hop, salto, escaleras y pendientes; `leap` se especializa en el salto hacia delante; `squat` en agacharse y sentadilla profunda; y `getup` en tumbarse suavemente y levantarse. Las observaciones de `walk` incluyen velocidad lineal y angular de la base en marco del cuerpo, direccion de la gravedad, comandos de velocidad (avance, lateral, giro), altura del cuerpo, modo (move/jump) y marcha (walk/run/hop) codificados one-hot, frecuencia de paso, fraccion de apoyo, reloj de marcha (seno y coseno por pie), parametros de salto, posiciones y velocidades articulares, ultima accion y un escaneo de alturas de 16x9 puntos alrededor del robot. La red `getup` usa 70 entradas: velocidades de base, gravedad, modo (levantarse/tumbarse), tiempo en el modo, altura de pelvis, posiciones y velocidades articulares y ultima accion.

El entrenamiento no utiliza ningun conjunto de datos: toda la experiencia proviene del simulador Genesis. Se empleo PPO implementado desde cero, con aumento de datos por reflexion izquierda-derecha, incremento progresivo de la dificultad del terreno, y aleatorizacion de friccion, carga util (-2 a +4 kg), empujones y ruido de sensores. La ejecucion de marcha completo 590 millones de pasos simulados en 3,3 horas sobre una RTX 5070 Ti. El controlador final combina `walk` para la mayoria de comandos, `leap` para el salto hacia delante y `squat` para agacharse, con una mezcla de 0,2 s entre redes. La frecuencia de control es de 50 Hz y las consignas se convierten en pares mediante ganancias `kp` y `kd` definidas en `walk_config.json`.

## Capacidades

- Locomocion bipeda simulada: marcha y carrera con comandos de 0,3 a 2,4 m/s, giro y desplazamiento lateral.
- Subida y bajada de escaleras con escalones de 26 cm.
- Marcha sobre pendientes de 12 y 18 grados.
- Marcha sobre terreno irregular con bloques de 2 a 7 cm.
- Salto hacia delante (`leap`) con aterrizaje a 0,73 m de distancia.
- Agacharse y sentadilla profunda (`squat`) hasta 0,517 m de altura de pelvis.
- Recuperacion tras caida: tumbarse suavemente y levantarse en 0,9 s de media (`getup`).
- Resistencia a empujones de 0,6 y 1,0 m/s durante la marcha.
- Soporte de comandos combinados: modo (move/jump), marcha (walk/run/hop), frecuencia de paso y fraccion de apoyo.
- Uso de escaneo de alturas de 16x9 puntos como percepcion del terreno.
- No soporta tool calling, razonamiento textual, vision, audio ni generacion de lenguaje: es una politica de control, no un modelo multimodal ni linguistico.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: usar `walk.safetensors` como linea base reproducible de PPO en Genesis y comparar variantes de recompensa, aleatorizacion o arquitectura sin reentrenar desde cero.
- Validacion de un diseno mecanico de humanoide: ejecutar el controlador sobre `nova1.xml` con distintas cargas utiles (-2 a +4 kg) y fricciones para estimar margenes de estabilidad antes de fabricar hardware.
- Generacion de datos de demostracion para imitation learning: el controlador sirve como experto para grabar trayectorias de marcha, escaleras y recuperacion sobre las que entrenar politicas mas ligeras o estudiantes.
- Prototipado de control de bajo nivel en pilas de simulacion: integrar la politica de 50 Hz con un controlador PD a 200 Hz y medir latencia, robustez a ruido de sensores y respuesta a empujones.
- Desarrollo de modulos de navegacion de alto nivel en simulacion: enviar comandos de velocidad y modo a NOVA-1 desde un planificador y evaluar la transitabilidad de terrenos con escalones o bloques.
- Benchmarking interno de pipelines de simulacion: usar los tests del autor (64 robots aleatorizados, semilla 17017) como bateria de regresion cuando se actualiza el motor fisico o los parametros de friccion.
- Docencia y demostraciones de RL aplicado: el repositorio incluye codigo de carga minimo (`policy.py`), configuracion y clips de entrenamiento, lo que facilita montar una practica de PPO en robotica sin infraestructura de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, medidos en simulacion Genesis con 64 robots aleatorizados por test (friccion, carga de -2 a +4 kg, ruido de sensores y pose inicial propias de cada robot), semilla 17017 no usada en desarrollo. Ninguno esta verificado por terceros (`verified: false`). Los intervalos son IC del 95 %.

| Prueba | Resultado | IC 95 % |
|---|---|---|
| Marcha y carrera, comandos de 0,3 a 2,4 m/s | 0 de 64 caidas en cada velocidad | [0, 6 %] |
| Escaleras de 26 cm, subida y bajada | 64 de 64 exitos | [94, 100 %] |
| Pendientes de 12 y 18 grados | 64 de 64 exitos | [94, 100 %] |
| Terreno irregular con bloques de 2 a 7 cm | 64 de 64 exitos | [94, 100 %] |
| Empujones de 0,6 y 1,0 m/s durante la marcha (4 pruebas) | 64 de 64 de pie en cada una | [94, 100 %] |
| Salto hacia delante | Aterriza 0,73 m adelante, 64 de 64 erguidos | [0,71; 0,75] m |
| Sentadilla profunda, comando de 0,51 m | 0,517 m | [0,516; 0,518] m |
| Levantarse tras caida aleatoria | 64 de 64, 0,9 s de media | [94, 100 %] |

No se han publicado resultados de benchmarks frente a otros controladores humanoides (por ejemplo, politicas de Isaac Gym o MuJoCo) en la informacion disponible.

## Requisitos de hardware

- Inferencia: las cuatro redes son MLP de 512-256-128 con entradas de 230 o 70 dimensiones; el coste computacional es minimo y caben en CPU, GPU integrada o cualquier GPU de consumo. Un calculo de 50 Hz sobre 230 entradas no requiere VRAM apreciable.
- GPU para entrenamiento: el autor reporta 3,3 horas para 590 millones de pasos simulados en una RTX 5070 Ti; no se publican requisitos para otras GPU.
- GPU de consumo: si, la inferencia funciona en cualquier GPU consumer e incluso en CPU; para reentrenar se recomienda una GPU con al menos 16 GB de VRAM (no disponible el dato exacto).
- Simulacion: requiere el motor Genesis y el modelo `nova1.xml`; la fisica se ejecuta a 200 Hz con control a 50 Hz.
- Opciones de despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI (son politicas de control, no modelos linguisticos). El despliegue se hace cargando los safetensors con PyTorch y el script `policy.py` del repositorio.
- Latencia y throughput: no disponible; la unica cifra conocida es la frecuencia de control de 50 Hz y las 3,3 horas de entrenamiento en una RTX 5070 Ti.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada otros controladores humanoides publicados con pesos descargables, arquitectura y protocolo de evaluacion comparables. Los controladores de referencia habituales en la literatura (por ejemplo, los publicados junto a simuladores como Isaac Gym o MuJoCo) no aparecen en la busqueda web asociada a este repositorio, por lo que no se puede construir una comparativa numerica fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-1 (Ishtiaqdev) | No disponible (4 MLP 512-256-128) | 230 entradas (70 en getup) | 100 % en escaleras de 26 cm, 0 caidas de 64 en 0,3-2,4 m/s (autor) | MIT | Repositorio Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenamiento exclusivamente en simulacion: no hay validacion en hardware fisico ni transferencia sim-a-real documentada; la robustez en un robot real no esta demostrada.
- Resultados no verificados: todos los benchmarks proceden del autor y la model card los marca como no verificados; la evaluacion usa una unica semilla (17017) y 64 robots por prueba, lo que acota la precision estadistica (IC del 95 % de hasta 6 puntos porcentuales en los peores casos).
- Politica de control, no generativa: no produce texto, no hace razonamiento simbolico, no admite tool calling ni agentes, y no tiene capacidades de vision o audio.
- Dependencia del simulador y del modelo del robot: los pesos estan ligados a `nova1.xml`, al orden articular documentado y a las ganancias `kp`/`kd` de `walk_config.json`; cambiar el robot o el motor fisico exige reentrenamiento o retuning.
- Interfaz de observacion rigida: las 230 entradas deben construirse con las escalas indicadas en la model card; un error en el orden articular (que no coincide con el de `nova1.xml`) o en la normalizacion degrada el comportamiento.
- Idioma: la documentacion y los tags estan en ingles; no se declaran idiomas adicionales.
- Codigo de entrenamiento no disponible: el autor indica que el codigo de entrenamiento es privado por ahora, lo que dificulta reproducir exactamente las 3,3 horas de entrenamiento y la configuracion de PPO.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, la ausencia de datos de rendimiento en hardware real desaconseja desplegar en produccion fisica sin validacion previa.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las politicas pueden producir comportamientos no contemplados (oscilaciones, caidas) fuera de la distribucion de comandos entrenada (por ejemplo, velocidades superiores a 2,4 m/s o escalones mayores de 26 cm).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishtiaqdev/Nova-Humanoid-Robot
- Caso de estudio y video de entrenamiento: https://ishtiaqahmed-portfolio.vercel.app/work/nova-1-humanoid
- Resto de modelos del autor: https://huggingface.co/Ishtiaqdev/models
- Simulador Genesis: https://github.com/Genesis-Embodied-AI/genesis-world
- Miniatura del modelo: https://huggingface.co/Ishtiaqdev/Nova-Humanoid-Robot/resolve/main/media/cover.jpg
