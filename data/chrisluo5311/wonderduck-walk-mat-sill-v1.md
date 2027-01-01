# chrisluo5311/wonderduck-walk-mat-sill-v1

## Resumen

Wonder Duck Walk Mat Sill v1 es una política de locomocion bípeda entrenada mediante aprendizaje por refuerzo (PPO) para el robot WonderDuck de Hiwonder, un pequeño robot con forma de pato de dos patas. El modelo ha sido desarrollado por el usuario chrisluo5311 y se publica como un archivo ONNX listo para inferencia, con normalizacion de observaciones integrada, lo que permite sustituir directamente a la política anterior Wonder Duck Walk Flat v2 sin cambios en la interfaz.

El problema que resuelve es concreto: hacer que el robot camine de forma ciega (sin camara ni escaneo de altura) sobre esterillas finas y umbrales de puerta bajos, detectando los obstaculos unicamente por el contacto del pie. Parte de la política v2 y realiza unas 250 iteraciones adicionales sobre un terreno ampliado con matas de 4 a 6 mm y umbrales de 5 a 25 mm, mejorando de forma notable la tasa de exito frente a v2 en esos obstaculos.

Es relevante ahora porque demuestra una mejora sustancial en robustez ante perturbaciones del terreno con un entrenamiento incremental muy corto, y porque se distribuye en un formato de despliegue ligero (ONNX Runtime) junto con el checkpoint completo de entrenamiento. La ficha recuerda que la política solo se ha validado en simulacion y no en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (actor) entrenada con PPO; arquitectura exacta no disponible (el checkpoint incluye actor, critico y optimizador) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (politica de control por pasos de simulacion) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX en precision original; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de control motor, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) y checkpoint PyTorch (`checkpoints/model_12250.pt`) |

## Arquitectura y entrenamiento

La politica se entrena con PPO (Proximal Policy Optimization) en simulacion mediante las herramientas del ecosistema rsl-rl, mjlab y MuJoCo. La entrada es un vector de observaciones `obs` de dimension `[1, 61]` (incluyendo normalizacion integrada en el grafo ONNX) y la salida es un vector de acciones `actions` de dimension `[1, 14]`. La politica es ciega: no utiliza camara ni escaneo de altura y solo percibe un obstaculo cuando un pie entra en contacto con el.

El entrenamiento parte de la politica Wonder Duck Walk Flat v2 (iteracion 11,999) y continua unas 250 iteraciones sobre un terreno nuevo con curriculum de 10 niveles de dificultad. Cada robot arranca en el centro de un parche de 4 m × 4 m con anillos cuadrados de obstaculos alrededor, compuestos por un 35% de terreno plano, un 20% de esterilla fina (4 a 6 mm de alto, 350 a 500 mm de anchura), un 35% de umbral (5 a 25 mm de alto, 20 a 45 mm de ancho) y un 10% de umbral ancho (5 a 25 mm de alto, 80 a 110 mm de ancho). Se sube de nivel al cruzar al menos un borde de anillo de extremo a extremo sin caer y cubriendo al menos el 50% de la distancia comandada, y se baja si cae o si, pidiendosele al menos 1 m, recorre menos del 35%.

Los cambios respecto a la receta de v2 incluyen el aumento lineal del levantamiento objetivo del pie de 20 a 30 mm (minimo por paso de 15 a 25 mm) entre las iteraciones 12.000 y 13.500, con valores alrededor de 21,7 mm de objetivo y 16,7 mm de minimo en el checkpoint publicado; un multiplicador de la recompensa de velocidad que pasa de 1 a 2 entre comandos de 0,10 y 0,30 m/s; el aumento del muestreo de comandos puros hacia delante y hacia atras de 0,20 a 0,30; y un solver de contactos de hasta 30 iteraciones. La politica liberada corresponde a la iteracion 12.250; la iteracion 13.999 no se libero porque se quedaba atascada en el borde frontal de las esterillas.

## Capacidades

- Control de locomocion bípeda en simulacion: genera acciones articulares continuas (14 dimensiones) a partir de observaciones de 61 dimensiones.
- Marcha ciega sobre terreno plano, esterillas finas (4 a 6 mm) y umbrales bajos (5 a 25 mm de alto y 20 a 110 mm de anchura).
- Deteccion de obstaculos por contacto del pie, sin camara ni escaneo de altura.
- Seguimiento de comandos de velocidad hacia delante, hacia atras y laterales, con comandos puros de avance y retroceso reforzados.
- Curriculum interno de dificultad de 10 niveles gestionado durante el entrenamiento.
- Interfaz directa compatible con la politica v2: misma dimensionalidad de observacion y accion.
- No dispone de capacidades de vision, lenguaje, tool calling ni razonamiento simbólico: es exclusivamente una politica de control motor.

## Casos de uso

- Simulacion de navegacion interior: integrar `policy.onnx` en un entorno MuJoCo o mjlab junto con el robot WonderDuck para evaluar el cruce de esterillas y umbrales antes de desplegar en hardware.
- Pruebas de robustez frente a perturbaciones del terreno: sustituir la politica v2 por esta en bancos de pruebas de simulacion para medir tasas de exito en esterillas de 4 a 6 mm y umbrales de 10 a 15 mm, donde las tasas pasan de 72-50% a 98-90%.
- Prototipado de politicas de locomocion con aprendizaje por refuerzo: partir del checkpoint `checkpoints/model_12250.pt` (actor, critico y optimizador) para reanudar entrenamientos con mas iteraciones o nuevos terrenos.
- Generacion de datos y videos sinteticos de marcha: usar la politica para producir trayectorias de locomocion sobre obstaculos, utiles como referencia en estudios de control bípedo.
- Despliegue ligero en borde con ONNX Runtime: al exportarse como grafo ONNX con normalizacion integrada, permite ejecutar la inferencia sin el stack de entrenamiento y con dependencias minimas.
- Docencia y experimentacion con PPO y curriculums: el paquete incluye `agent.yaml` con hiperparametros de PPO y red, lo que permite reproducir y analizar el efecto del curriculum y de los cambios de receta.
- Comparativa academica de politicas de locomocion: emplear las metricas documentadas (tasas de paso/caida/atasco por obstaculo) como linea base frente a otras politicas bípedas en simulacion.

## Benchmarks y rendimiento

Todas las cifras se miden en la misma simulacion con las mismas semillas aleatorias: 40 ensayos por celda, con comando hacia delante de 0,12 a 0,18 m/s y sin correccion de direccion. El formato de celda es **pasado / caido / atascado** (porcentajes).

| Obstaculo | v2 (it. 11.999) | Esta politica (it. 12.250) | It. 13.999 | Walking teacher |
|---|---|---|---|---|
| Terreno plano | 100 / 0 / 0 | 100 / 0 / 0 | 100 / 0 / 0 | 100 / 0 / 0 |
| Esterilla 4 mm | 90 / 0 / 10 | 100 / 0 / 0 | 45 / 0 / 55 | 92 / 0 / 8 |
| Esterilla 6 mm | 72 / 0 / 28 | 98 / 0 / 2 | 12 / 0 / 88 | 92 / 0 / 8 |
| Umbral 5 mm alto, 3 cm ancho | 78 / 0 / 22 | 85 / 0 / 15 | 40 / 0 / 60 | 95 / 0 / 5 |
| Umbral 10 mm alto, 3 cm ancho | 50 / 0 / 50 | 90 / 0 / 10 | 18 / 0 / 82 | 85 / 2 / 12 |
| Umbral 15 mm alto, 3 cm ancho | 12 / no disponible / no disponible | 52 / no disponible / no disponible | no disponible | no disponible |

Resumen adicional documentado en la model card, con semillas nuevas:

| Obstaculo | Esta politica (semillas nuevas) | v2 (semillas nuevas) |
|---|---|---|
| Esterilla 6 mm | 85% pasado | 68% pasado |
| Umbral 10 mm | 95% pasado | 55% pasado |
| Umbral 15 mm | 52% pasado | 8% pasado |
| Umbral 20 mm | 8% pasado, 85% caidas (sigue fallando) | no disponible |

Rendimiento en terreno plano: ligeramente peor que v2, alrededor de 4 puntos por debajo en la puntuacion compartida. El aviso de la model card señala que el video mostrado corresponde a un cruce exitoso de umbrales de 12 mm y que las tasas de exito completas son las de las tablas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a esta categoria de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por la dimension de entrada (61) y salida (14), el grafo ONNX es muy pequeno y cabe con holgura en cualquier dispositivo, aunque el autor no proporciona cifras.
- GPU recomendadas: no disponibles; la inferencia con ONNX Runtime puede ejecutarse tanto en CPU como en GPU sin requisitos especificos documentados.
- Cabe en GPU de consumo: si, el modelo es una red neuronal pequena, aunque no se detalla el hardware probado.
- Opciones de despliegue: ONNX Runtime (biblioteca declarada del repositorio) y, para entrenar o reanudar, el stack PyTorch con rsl-rl y MuJoCo/mjlab.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / interfaz | Rendimiento en esterilla 6 mm | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonder Duck Walk Mat Sill v1 | no disponible | obs 61 -> acciones 14 | 98% pasado | Apache 2.0 | Hugging Face |
| Wonder Duck Walk Flat v2 | no disponible | obs 61 -> acciones 14 (identica) | 72% pasado | no disponible | Hugging Face |
| Walking teacher | no disponible | obs 61 -> acciones 14 | 92% pasado | no disponible | incluido en el codigo de entrenamiento (`teachers/walking.onnx`) |

El modelo es comparable unicamente con las politicas del mismo proyecto. No se dispone de modelos de referencia externos de la misma categoria con los que establecer una comparacion cuantitativa. La politica esta diseÃ±ada para sustituir a v2 sin cambios de interfaz, y supera al walking teacher en esterilla de 6 mm (98% frente a 92%) aunque queda por debajo en umbrales de 5 mm (85% frente a 95%).

## Limitaciones y advertencias

- Solo validada en simulacion: la model card indica explicitamente que no se ha probado en un robot real.
- Marcha ciega: no usa camara ni escaneo de altura, por lo que detecta los obstaculos solo por contacto; esto limita la anticipacion y explica los atascos y giros inesperados.
- El video de éxito de umbral de 15 mm muestra que la politica es girada unos 86 grados por el golpe, lo que puede desviar la trayectoria.
- Tasa de exito baja en umbrales de 15 mm (52%) y muy baja en 20 mm (8% pasado, 85% caidas): no es fiable para obstaculos de 20 mm o superiores.
- Ligeramente inferior a v2 en terreno plano (unos 4 puntos menos en la puntuacion compartida).
- Riesgo de atasco: la iteracion 13.999 (no liberada) se atascaba en el borde frontal de las esterillas, lo que muestra sensibilidad del entrenamiento al checkpoint elegido.
- Sesgos y alucinacion: no aplican en el sentido habitual; el riesgo es la generalizacion a terrenos, robots o condiciones fisicas distintas de las de simulacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; deben cumplirse las condiciones de la licencia (aviso de copyright y de cambios). Los archivos derivados de v2 y del walking teacher no detallan licencia en la informacion disponible.
- Caveat de produccion: la interfaz asume observacion de 61 dimensiones y accion de 14; cualquier cambio en sensores, articulaciones o frecuencia de control invalida la politica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrisluo5311/wonderduck-walk-mat-sill-v1
- Politica base Wonder Duck Walk Flat v2: https://huggingface.co/chrisluo5311/wonderduck-walk-flat-v2
- Video de paso de esterilla 6 mm: https://huggingface.co/chrisluo5311/wonderduck-walk-mat-sill-v1/resolve/main/videos/mat-6mm-pass-iteration-12250.mp4
- Video de paso de umbral 15 mm: https://huggingface.co/chrisluo5311/wonderduck-walk-mat-sill-v1/resolve/main/videos/sill-15mm-pass-iteration-12250.mp4
- Video del atasco de la iteracion 13.999: https://huggingface.co/chrisluo5311/wonderduck-walk-mat-sill-v1/resolve/main/videos/mat-6mm-stuck-iteration-13999.mp4
- Paper, blog o repositorio de entrenamiento: no disponibles en la informacion proporcionada.
