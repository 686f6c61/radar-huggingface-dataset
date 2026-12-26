# mobilint/YOLOv8s-seg

## Resumen

YOLOv8s-seg es la variante "small" del modelo de segmentacion de instancias de la familia YOLOv8 de Ultralytics, redistribuida por Mobilint como un artefacto cuantizado y compilado para su acelerador Aries-RB. El repositorio no contiene los pesos originales en PyTorch, sino un paquete MXQv7 (formato propietario de Mobilint de 15.219.392 bytes) generado por su pipeline de "release check", con soporte para cuatro modos de ejecucion: single, multi, global4 y global8.

El modelo resuelve el problema de deteccion y segmentacion de instancias en imagen: para cada objeto detectado devuelve una mascara binaria ademas de la caja delimitadora y la clase. Es relevante porque permite desplegar un segmentador de instancias COCO en hardware de borde de Mobilint manteniendo, segun el autor, el 99,41 % del mAP50-95 de referencia tras la cuantizacion, con un artefacto de apenas 15 MB.

Esta ficha describe el artefacto publicado en Hugging Face con licencia AGPL-3.0; el modelo base es Ultralytics/YOLOv8 y la pipeline declarada es image-segmentation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLOv8-seg (detector con rama de segmentacion de instancias), cuantizada y compilada a MXQv7 |
| Parametros totales | no disponible (variante "s" de YOLOv8; el autor no publica el recuento) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, resolucion no especificada) |
| Tipos de cuantizacion | no disponible el esquema numerico exacto (INT8/INT16); el artefacto es una cuantizacion del modelo base segun el tag "base_model:quantized" |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint, 15.219.392 bytes); el tag declara onnx |
| Modos de ejecucion | single, multi, global4, global8 |
| SHA-256 | 0c21bb49d3d6f12e01b35137edcd672a00a7f805205ffb747b884383c4b50ffe |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo base es YOLOv8-seg de Ultralytics, una red convolucional de una sola etapa que anade un cabezal de segmentacion basado en prototipos de mascara: la red predice coeficientes de mascara por instancia que se combinan con un conjunto de prototipos generados por la rama de segmentacion, lo que permite obtener mascaras a resolucion de entrada sin una segunda etapa de refinamiento. La variante "s" (small) reduce anchura y profundidad respecto a las variantes m, l y x, a costa de menor precision.

Mobilint no entrena el modelo: parte de los pesos publicados por Ultralytics y aplica su toolchain (hash 2ce0bc8a4676, release check 1.5.1) para cuantizar y compilar la red a su formato MXQv7. No se documentan en la informacion disponible los datos de entrenamiento originales de Ultralytics (composicion del dataset, numero de imagenes, uso de aumento de datos o ajuste fino), ni si hubo tecnicas como QAT o calibracion con un conjunto concreto. Tampoco se detalla la innovacion tecnica del compilador de Mobilint mas alla de los cuatro modos de ejecucion soportados.

## Capacidades

- Deteccion de objetos con cajas delimitadoras y segmentacion de instancias con mascara por objeto, sobre las clases de COCO.
- Segmentacion de instancias a nivel de pixel: devuelve mascaras binarias, no solo bounding boxes.
- Inferencia en cuatro modos de ejecucion (single, multi, global4, global8), orientados a distintos esquemas de paralelizacion o reparto de carga en el acelerador.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision por computador.
- Capacidades multilingues: no aplica.
- No dispone de modos de vision-lenguaje, audio ni thinking.

## Casos de uso

- Conteo y segmentacion de objetos en linea de produccion: el modelo devuelve mascaras por instancia, lo que permite contar piezas, medir areas y descartar objetos por forma en cintas transportadoras, usando el modo single para baja latencia.
- Analisis de imagenes medicas o de laboratorio con clases genericas: segmentacion de celulas o regiones de interes cuando las clases de COCO son suficientes como proxy, sobre hardware Aries-RB en el borde.
- Automocion y robotica: percepcion de obstaculos y segmentacion de peatones o vehiculos en tiempo real, aprovechando el tamano reducido del artefacto (15 MB) para dispositivos con poca memoria.
- Control de calidad industrial con mascaras: inspeccion de defectos por comparacion de area de mascara frente a un patron, con el modo multi para procesar varios flujos de camara.
- Agricultura de precision: segmentacion de frutos o vegetacion en imagenes de campo, donde el modelo cuantizado cabe en un dispositivo embebido alimentado por bateria.
- Procesamiento por lotes de imagenes en servidor: el modo global8 permite repartir la carga entre varias instancias del acelerador para吞吐 alto en tareas de etiquetado o pre-anotacion de datasets.
- Pre-anotacion para entrenamiento de modelos propios: generar mascaras iniciales sobre imagenes propias y revisarlas manualmente, reduciendo el coste de anotacion.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son los del release check 1.5.1 sobre COCO (5000 muestras, val2017 completo, protocolo coco/coco-mask-map@1):

| Metrica | Valor |
|---|---|
| mAP50-95 (mascara) | 0,35843 |
| Retencion de mAP50-95 tras cuantizacion | 99,4148 % |
| Conjunto de evaluacion | coco/val2017/all (5000 muestras) |
| Run ID | 20261205T091459Z-f56b0353 |
| Toolchain | 2ce0bc8a4676 |

No se han publicado en la informacion disponible resultados de otros benchmarks (mAP50, mAP75, latencia, throughput) ni comparativas con el modelo base sin cuantizar mas alla del porcentaje de retencion.

## Requisitos de hardware

- El artefacto esta compilado para el acelerador Aries-RB de Mobilint; no es ejecutable directamente en GPU generica sin pasar por el toolchain del fabricante.
- VRAM estimada: no disponible. El artefacto MXQv7 ocupa 15,2 MB, pero no se publica la memoria de trabajo en tiempo de ejecucion (activaciones y buffers).
- GPU recomendadas: no aplica en el sentido habitual; el hardware objetivo es Aries-RB. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en hardware de borde por el tamano del peso (15 MB), pero la compatibilidad depende del acelerador, no de la VRAM de una GPU consumer.
- Opciones de despliegue: runtime de Mobilint con la libreria `mobilint`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM y no aplican a este modelo). El tag onnx sugiere un intermedio ONNX, pero no se detalla un camino de exportacion a ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8s-seg (MXQv7) | no disponible (variante s) | imagen, resolucion no especificada | mAP50-95 0,35843 en COCO val2017 | AGPL-3.0 | Hugging Face, para Aries-RB |
| Ultralytics YOLOv8s-seg (base) | no disponible | imagen | no disponible en esta ficha | AGPL-3.0 | Ultralytics GitHub / pip |
| Ultralytics YOLOv8m-seg | no disponible | imagen | no disponible en esta ficha | AGPL-3.0 | Ultralytics GitHub / pip |
| Mask R-CNN (detectron2) | no disponible | imagen | no disponible en esta ficha | Apache-2.0 / licencias de detectron2 | detectron2 |

La comparativa se limita a caracteristicas verificables: el artefacto de Mobilint es una version cuantizada y compilada del base de Ultralytics, con licencia AGPL-3.0 heredada, y solo es desplegable en su acelerador. No hay datos de rendimiento de los alternativas en la informacion proporcionada para una comparacion numerica.

## Limitaciones y advertencias

- Licencia AGPL-3.0: obliga a liberar el codigo fuente de las obras derivadas que se distribuyan o se ofrezcan como servicio en red; es restrictiva para uso comercial propietario. Conviene revisar con el departamento legal antes de integrarlo en producto.
- Dependencia de hardware: el formato MXQv7 solo es utilizable con el runtime y el acelerador de Mobilint; no es portable a GPU consumer ni a servidores estandar sin recompilar.
- Precision reducida por cuantizacion: la retencion del 99,41 % de mAP50-95 indica una perdida pequena pero real; en dominios distintos de COCO el impacto puede ser mayor y no esta medido.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre COCO, hereda los sesgos de clase y de dominio de ese dataset (predominio de clases cotidianas, menor cobertura de objetos raros o de contextos no occidentales).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si hay falsos positivos de deteccion y mascaras imprecisas en objetos pequenos u ocluidos, propias de la variante small.
- Limitaciones de resolucion y de idioma: no se especifica la resolucion de entrada soportada ni el comportamiento con imagenes de alta resolucion; el modelo no procesa texto.
- Caveat de produccion: el modelo se publica con estado "release-check" y un unico run de evaluacion; no hay informes de robustez ante distribuciones fuera de COCO ni de latencia en el dispositivo, por lo que conviene validar en el dominio objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8s-seg
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLOv8s_seg
- Codigo fuente de Ultralytics: https://github.com/ultralytics/ultralytics
