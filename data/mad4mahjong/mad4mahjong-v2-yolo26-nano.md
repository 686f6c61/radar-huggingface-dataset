# mad4mahjong/mad4mahjong-v2-yolo26-nano

## Resumen

Mad4Mahjong YOLO nano es un modelo de deteccion de objetos orientados (OBB) especializado en reconocer fichas de mahjong taiwanes en fotografias. Lo desarrolla Mad for Mahjong, una comunidad de mahjong taiwanes fundada en Lahore, y esta entrenado como fine-tuning del modelo base Ultralytics/YOLO26 en su variante nano. El modelo localiza cada ficha y la clasifica entre 38 nombres de ficha.

Su relevancia practica esta en el tamano: el archivo de pesos ocupa unos 6 MB, lo que permite integrarlo en aplicaciones moviles o en pipelines ligeros sin GPU dedicada. En las pruebas publicadas por el autor, lee correctamente 57 de 96 manos intactas a 1280 px, frente a 13 del siguiente mejor modelo nano descargable evaluado, con un 97,1% de fichas nombradas correctamente.

Esta orientado a un dominio muy concreto (mahjong taiwanes), no al reconocimiento generico de imagenes, y no realiza tareas de vision-lenguaje ni razonamiento: solo deteccion OBB con 38 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 nano (Ultralytics), deteccion orientada de objetos (OBB) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no linguistico) |
| Tipos de cuantizacion | no especificados (pesos PyTorch `.pt`; sin datos de formatos cuantizados publicados) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (libreria ultralytics) |
| Tamano del archivo | aproximadamente 6 MB |
| Clases | 38 nombres de ficha (listados en `tile-names.txt`) |
| Resolucion recomendada | `imgsz=1280` |
| Umbral de confianza sugerido | `conf=0.4` |
| Modelo base | Ultralytics/YOLO26 |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo es un YOLO26 nano de Ultralytics especializado en deteccion orientada de objetos (OBB), es decir, predice cajas rotadas para adaptarse a fichas inclinadas en fotos tomadas a mano. Hereda la arquitectura y el pipeline de entrenamiento estandar de Ultralytics y se distribuye con la libreria `ultralytics`, por lo que se carga mediante `YOLO(...)` y produce predicciones accesibles en `result.obb` (clases, confianzas y geometria orientada).

El entrenamiento se hizo sobre un conjunto curado de 2.377 imagenes: 1.230 fotografias seleccionadas del dataset de fichas de mahjong de Jon Chan en Roboflow (version 83, CC BY 4.0) y 1.147 imagenes de fotos del propio club de Mad for Mahjong. El autor indica correcciones de etiquetas, eliminacion de algunas fotos, oclusion de fichas sueltas, fusion de flores y estaciones y adicion de contornos inclinados (OBB). No se documentan hiperparametros, epocas, funcion de perdida, aumento de datos ni proceso de ajuste alineado (RLHF/DPO), por lo que no estan disponibles. Se desconoce igualmente el numero de tokens o equivalente en vision (numero de imagenes y anotaciones finales).

## Capacidades

- Deteccion orientada de fichas de mahjong en fotografias, con caja rotada y clase.
- Clasificacion en 38 nombres de ficha (mahjong taiwanes). Flores y estaciones con el mismo numero comparten etiqueta (`flower_1` agrupa flor 1 y estacion 1).
- Soporte de multiples fichas por imagen (manos completas) con prediccion por ficha.
- Integracion directa con Ultralytics: `predict`, `save` y acceso a `result.obb.cls`, `result.obb.conf` y coordenadas orientadas.
- No soporta tool calling, agentes, generacion de texto, vision-lenguaje, audio ni capacidades multilingues: es un detector de objetos acotado.
- No lee comodines estadounidenses (jokers) ni fichas boca abajo. No calcula puntuaciones de manos.

## Casos de uso

- Aplicacion movil de lectura de manos: el modelo ocupa unos 6 MB, por lo que puede empaquetarse en una app de telefono y ejecutarse sobre la foto del jugador para nombrar automaticamente sus fichas y facilitar el recuento manual.
- Tutoria de mahjong taiwanes en plataforma: Mad for Mahjong lo usa como componente de vision para mostrar al jugador que fichas ha detectado y explicar movimientos, con deteccion previa a la puntuacion.
- Digitalizacion de partidas en club o torneo: fotografiar manos al final de la ronda y generar un registro estructurado de fichas para comprobar resultados y evitar errores de transcripcion manual a puntuacion.
- Herramientas de accesibilidad: conversion de la mano fisica a texto en voz alta o a una representacion grafica para jugadores con baja vision, alimentando una interfaz que revisa la deteccion antes de leerla.
- Control de calidad en apps de puntuacion: como prelector rapido que propone las 38 etiquetas a umbral `conf=0.4` y deja al usuario confirmar o corregir antes de calcular puntos, dado que el modelo no puntua.
- Extraccion de datos para analisis de partidas: procesar lotes de fotografias para estudiar distribuciones de manos, frecuencia de flores o deteccion de errores de anotacion en datasets propios de mahjong.
- Prototipado de sistemas de reconocimiento de tableros: al ser un YOLO26 nano con cajas OBB, sirve como base ligera para integrar en pipelines con OpenCV o en servidores de bajo coste donde no cabe un modelo de 48 MB o 142 MB.

## Benchmarks y rendimiento

Las pruebas publicadas por el autor son evaluaciones propias de diciembre de 2026 sobre 96 fotos de manos excluidas del entrenamiento (63 de la coleccion de Jon Chan y 33 del club del autor; ambas fuentes participaron en el entrenamiento). «Perfecta» significa que todas las fichas se nombraron correctamente, sin faltantes ni extras.

| Puesto | Modelo | Tipo | Tamano | Manos perfectas (de 96) | Fichas nombradas correctamente | Fichas erroneas o extras |
|---|---|---|---|---|---|---|
| 1 | Mad4Mahjong YOLO medium | YOLO26 medium | 48 MB | 84 | 99,0% | 8 |
| 2 | Mad4Mahjong RF-DETR medium | RF-DETR medium | 142 MB | 76 | 99,0% | 20 |
| 3 | Jon Chan | YOLO11 medium | no disponible | 71 | 98,0% | 105 |
| 4 | Mad4Mahjong RF-DETR nano | RF-DETR nano | 124 MB | 68 | 98,1% | 33 |
| 5 | OpenAINext | YOLO11 small | no disponible | 59 | 96,2% | 52 |
| 6 | Mad4Mahjong YOLO nano (este modelo) | YOLO26 nano | 6 MB | 57 | 97,1% | 61 |
| 6 | MahjongVis | YOLOv8 small | 22 MB | 57 | 95,6% | 70 |
| 6 | XTTTZ compact | dos redes | 30 MB | 57 | 95,3% | 47 |
| 9 | XTTTZ full | dos redes | 119 MB | 52 | 95,2% | 67 |

El autor tambien reporta el efecto de la resolucion: 57 de 96 manos perfectas a `imgsz=1280`, 49 a 960 y 20 a 640. No se publican benchmarks genericos como MMLU, HumanEval o GSM8K, que no aplican a un detector de objetos.

## Requisitos de hardware

- Inferencia en CPU viable: el archivo de pesos es de unos 6 MB y el modelo es una variante nano, por lo que puede ejecutarse en portatiles y telefonos sin GPU; no se publican cifras de latencia en CPU.
- VRAM estimada: no disponible con datos del autor. Por el tamano del modelo (6 MB de pesos) y la resolucion recomendada de 1280 px, cabe holgadamente en cualquier GPU consumer actual, aunque no se proporcionan mediciones.
- GPU recomendadas: no especificadas. Por la naturaleza nano, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sobrada para procesar lotes de fotografias; no hay datos sobre A100, H100 u otras.
- Opciones de despliegue: la unica libreria declarada es Ultralytics (`ultralytics`), con `huggingface_hub` para descargar el `.pt`. No se mencionan exportaciones a ONNX, TensorRT, CoreML, TFLite, OpenVINO ni GGUF, aunque son conversiones habituales del ecosistema Ultralytics; no estan confirmadas para este modelo.
- Latencia y throughput: no publicados. El unico dato relacionado es la configuracion recomendada (`imgsz=1280`, `conf=0.4`) y la caida de precision a menor resolucion.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Manos perfectas (de 96) | Fichas correctas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mad4Mahjong YOLO nano | YOLO26 nano (OBB) | 6 MB | 57 | 97,1% | AGPL-3.0 | Publico en Hugging Face |
| Mad4Mahjong YOLO medium | YOLO26 medium | 48 MB | 84 | 99,0% | no disponible en la info | No liberado al publico |
| Mad4Mahjong RF-DETR medium | RF-DETR medium | 142 MB | 76 | 99,0% | no disponible en la info | Solo via API de pago |
| Mad4Mahjong RF-DETR nano | RF-DETR nano | 124 MB | 68 | 98,1% | no disponible en la info | No liberado al publico |
| Jon Chan | YOLO11 medium | no disponible | 71 | 98,0% | no disponible | Publico (dataset CC BY 4.0) |
| MahjongVis | YOLOv8 small | 22 MB | 57 | 95,6% | no disponible | Publico |
| XTTTZ compact | dos redes | 30 MB | 57 | 95,3% | no disponible | Publico |

En terminos de relacion precision/tamano, este modelo (6 MB, 57 manos perfectas) es el mas ligero del grupo empate en precision con MahjongVis (22 MB) y XTTTZ compact (30 MB), y con menos fichas erroneas que ambos.

## Limitaciones y advertencias

- No lee comodines estadounidenses ni fichas boca abajo; no calcula la puntuacion de la mano.
- Las flores son las fichas con peor rendimiento reconocido por el autor; recomienda revision humana antes de puntuar.
- Flores y estaciones con el mismo numero comparten etiqueta (`flower_1`), por lo que no distingue flor de estacion.
- Sensibilidad fuerte a la resolucion: bajar de `imgsz=1280` a 640 reduce las manos perfectas de 57 a 20.
- Evaluacion hecha por el autor sobre datos que incluyen fuentes usadas tambien en entrenamiento (33 fotos del club tambien sirvieron para elegir la mejor version), lo que puede sobreestimar el rendimiento en produccion.
- Tarea acotada al mahjong taiwanes; no extrapolar a otros juegos, fichas diferentes o reconocimiento generico.
- Licencia AGPL-3.0: uso comercial permitido si el codigo derivado se comparte bajo los mismos terminos; para productos cerrados hay que acudir a las opciones de licencia de Ultralytics.
- Riesgo de alucinacion en el sentido de detecciones falsas: se registran 61 fichas erroneas o extras en 96 fotos a 1280 px.
- Atribucion solicitada por el autor: «Mad4Mahjong YOLO nano by Monis Rahman, Mad for Mahjong», enlazando a la pagina del modelo.
- No hay informacion sobre sesgos demograficos, condiciones de iluminacion, sesgos de camara ni diversidad de fondos de las fotos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mad4mahjong/mad4mahjong-v2-yolo26-nano
- Plataforma Mad for Mahjong: https://www.mad4mahjong.ai
- API Mad4Mahjong Tile Reader: https://api.mad4mahjong.ai
- Autor (Monis Rahman): https://www.linkedin.com/in/monis
- Ultralytics (repositorio y base del modelo): https://github.com/ultralytics/ultralytics
- Opciones de licencia de Ultralytics: https://www.ultralytics.com/license
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Licencia del dataset de Jon Chan (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
- Dataset de fichas de mahjong de Jon Chan en Roboflow (version 83): referenciado en la model card, sin URL directa disponible
- Paper y demo no disponibles en la informacion proporcionada.
