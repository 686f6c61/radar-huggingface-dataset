# Ambarella/YOLOP

## Resumen

YOLOP (You Only Look Once for Panoptic Driving Perception) es una red neuronal multitarea disenada para percepcion de conduccion panoptica. El checkpoint publicado por Ambarella corresponde al modelo end-to-end entrenado sobre BDD100K y ejecuta de forma conjunta tres tareas: deteccion de coches, segmentacion del area transitable y segmentacion de lineas de carril, todo ello con un encoder compartido y tres decodificadores especificos de tarea.

Aunque el modelo original fue desarrollado por el laboratorio hustVL, esta ficha corresponde al repositorio `Ambarella/YOLOP`, que distribuye artefactos compilados y optimizados para los aceleradores de vision de Ambarella (familias N1-655, X7, CV7, CV72 y CV75), con dos variantes de cuantizacion por dispositivo. El objetivo practico es el despliegue de bajo consumo en sistemas embebidos a bordo (onboard), donde la latencia y la eficiencia energetica son criticas.

Su relevancia radica en que ofrece una alternativa ligera y de codigo abierto a pipelines separados de deteccion y segmentacion, reduciendo costes computacionales en vehiculos y sistemas ADAS. La resolucion de entrada de referencia es 3x384x640.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional multitarea con encoder compartido y tres decodificadores (deteccion de coches, segmentacion de area transitable, segmentacion de lineas de carril) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, resolucion de entrada 3x384x640) |
| Tipos de cuantizacion | Artefactos binarios optimizados (Amba_optimized) y con activaciones en fp16 (Activation_fp16) para cada dispositivo |
| Idiomas soportados | no disponible (modelo de percepcion visual) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint PyTorch (.pth) de referencia y binarios precompilados (.bin) para Cooper SDK 3.0.0 / Cooper Foundry 3.0 |

## Arquitectura y entrenamiento

YOLOP es una arquitectura de percepcion panoptica para conduccion que comparte un unico encoder convolucional entre tres tareas: deteccion de vehiculos, segmentacion del area transitable y segmentacion de lineas de carril. Cada tarea dispone de un decodificador propio, lo que permite inferencia end-to-end con una sola pasada hacia adelante. El checkpoint de referencia se entrena de forma conjunta sobre el conjunto BDD100K, que contiene imagenes de escenarios de conduccion real con anotaciones para las tres tareas.

La model card no detalla el numero de tokens o iteraciones de entrenamiento, la composicion exacta del dataset ni procesos de RLHF/DPO (no aplicables a un modelo de vision). Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia arquitectura multitarea y de la compresion especifica realizada por Ambarella para sus chips (Amba_optimized y activaciones en fp16). La resolucion de inferencia de referencia es 3x384x640.

## Capacidades

- Deteccion de coches en imagenes de conduccion.
- Segmentacion del area transitable (drivable area).
- Segmentacion de lineas de carril.
- Percepcion panoptica multitarea en una sola pasada, con encoder compartido.
- Inferencia optimizada para aceleradores Ambarella (N1-655, X7, CV7, CV72, CV75) mediante binarios precompilados.
- No incluye generacion de texto, razonamiento, codigo, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Percepcion ADAS a bordo: el modelo genera en una sola pasada las tres salidas necesarias para asistencia a la conduccion (coches, area transitable y carriles), reduciendo la carga computacional frente a tres modelos independientes.
- Sistemas de alerta de salida de carril: la segmentacion de lineas de carril permite calcular el desplazamiento lateral del vehiculo respecto a las marcas viales en tiempo real sobre hardware embebido.
- Deteccion de obstaculos vehiculares: la rama de deteccion de coches identifica vehiculos en la escena para funciones de aviso de colision o control de crucero adaptativo.
- Analisis de area transitable para navegacion: la segmentacion del area transitable sirve como entrada a modulos de planificacion de trayectoria o de estimacion de espacio libre.
- Procesamiento de video en camaras de flota: al ejecutarse en aceleradores de bajo consumo (N1-655, CV7, CV72, CV75), es adecuado para grabadoras de conduccion o sistemas de gestion de flotas con restricciones termicas y de potencia.
- Investigacion y prototipado: el checkpoint PyTorch de referencia y el codigo del repositorio hustVL permiten reentrenar o evaluar el modelo sobre BDD100K u otros datasets de conduccion.
- Despliegue en produccion con Cooper SDK: los binarios compilados (Amba_optimized y Activation_fp16) facilitan la integracion directa en pipelines de Cooper Foundry 3.0 sin necesidad de recompilar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas numericas (mAP, mIoU, FPS) para este repositorio; unicamente remite al paper original para obtener los resultados del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecutarse en aceleradores de vision dedicados de Ambarella, no en GPU de proposito general.
- GPU recomendadas: no disponibles para este repositorio; los binarios estan compilados para N1-655, X7, CV7, CV72 y CV75.
- Compatibilidad con GPU de consumo: no disponible. El checkpoint PyTorch de referencia podria ejecutarse en GPU, pero no se especifican requisitos.
- Opciones de despliegue: Cooper SDK 3.0.0 y Cooper Foundry 3.0 para los binarios Ambarella; PyTorch para el checkpoint de referencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ambarella/YOLOP (este repositorio) | no disponible | 3x384x640 | Deteccion de coches, segmentacion de area transitable y de lineas de carril | no disponible | Hugging Face, binarios para chips Ambarella |
| hustVL/YOLOP (referencia original) | no disponible | 3x384x640 | Mismas tres tareas | no disponible en esta ficha | GitHub hustVL/YOLOP, checkpoint End-to-end.pth |
| MultitaskNet de referencia en el paper YOLOP | no disponible | no disponible | Mismas tres tareas | no disponible | Paper Springer |

No se dispone de datos internos de parametros, rendimiento ni licencia para realizar una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no disponible en el repositorio: es imprescindible verificar los terminos de uso antes de un despliegue comercial.
- El modelo esta especializado exclusivamente en percepcion de conduccion; no ofrece capacidades de generacion de texto, razonamiento ni agentes.
- Al ser un modelo entrenado sobre BDD100K, su generalizacion a otras condiciones climaticas, geograficas o de iluminacion no documentadas debe validarse.
- Riesgo de fallos en deteccion y segmentacion en escenarios de baja visibilidad, oclusiones o marcas viales degradadas, habituales en conduccion real.
- Los binarios precompilados estan ligados a versiones concretas de Cooper SDK (3.0.0) y Cooper Foundry (3.0); cambios de version pueden romper la compatibilidad.
- No se documentan sesgos ni evaluaciones de robustez especificas en la model card.
- La informacion disponible no incluye metricas de latencia, precision ni consumo, lo que dificulta una estimacion de rendimiento previa al despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ambarella/YOLOP
- Paper original (Springer): https://link.springer.com/article/10.1007/s11633-022-1339-y
- Repositorio de referencia hustVL/YOLOP: https://github.com/hustvl/YOLOP
- Pesos originales End-to-end.pth: https://github.com/hustvl/YOLOP/blob/main/weights/End-to-end.pth
- Modelo optimizado N1-655 (Amba_optimized): https://huggingface.co/Ambarella/YOLOP/blob/main/n1-655_yolop_amba_optimized.bin
- Modelo N1-655 (Activation_fp16): https://huggingface.co/Ambarella/YOLOP/blob/main/n1-655_yolop_act16.bin
- Modelo X7 (Amba_optimized): https://huggingface.co/Ambarella/YOLOP/blob/main/x7_yolop_amba_optimized.bin
- Modelo X7 (Activation_fp16): https://huggingface.co/Ambarella/YOLOP/blob/main/x7_yolop_act16.bin
- Modelo CV7 (Amba_optimized): https://huggingface.co/Ambarella/YOLOP/blob/main/cv7_yolop_amba_optimized.bin
- Modelo CV7 (Activation_fp16): https://huggingface.co/Ambarella/YOLOP/blob/main/cv7_yolop_act16.bin
- Modelo CV72 (Amba_optimized): https://huggingface.co/Ambarella/YOLOP/blob/main/cv72_yolop_amba_optimized.bin
- Modelo CV72 (Activation_fp16): https://huggingface.co/Ambarella/YOLOP/blob/main/cv72_yolop_act16.bin
- Modelo CV75 (Amba_optimized): https://huggingface.co/Ambarella/YOLOP/blob/main/cv75_yolop_amba_optimized.bin
- Modelo CV75 (Activation_fp16): https://huggingface.co/Ambarella/YOLOP/blob/main/cv75_yolop_act16.bin
