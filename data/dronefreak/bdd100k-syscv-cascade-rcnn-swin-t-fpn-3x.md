# dronefreak/bdd100k-syscv-cascade-rcnn-swin-t-fpn-3x

## Resumen

El modelo `dronefreak/bdd100k-syscv-cascade-rcnn-swin-t-fpn-3x` es un detector de objetos de dos etapas basado en Cascade R-CNN con backbone Swin Transformer Tiny y cuello FPN, entrenado sobre el conjunto de datos BDD100K para deteccion en escenas de conduccion. Lo publica el usuario dronefreak como espejo (mirror) del modelo original del zoo de modelos de SysCV (ETH Zurich), ya que el host oficial `dl.cv.ethz.ch` esta fuera de linea y los pesos se recuperaron mediante la Wayback Machine. Es relevante porque preserva y hace accesibles unos pesos que de otro modo se habrian perdido, con un entorno fijado y un script de inferencia reproducible.

El modelo detecta 10 clases propias de BDD100K (peatón, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico) sobre imagenes de 1280 x 720, el tamano nativo del dataset, sin reescalado. Con 72,6 millones de parametros y un checkpoint de aproximadamente 1,2 GB, es un detector de tamano moderado orientado a investigacion en vision para conduccion autonoma.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Su utilidad es exclusivamente de vision por computador para deteccion de objetos en imagenes y video de trafico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN con backbone Swin Transformer Tiny y FPN |
| Parametros totales | 72.606.594 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone Swin Transformer Tiny (ventanas desplazadas, parches de 4x4 y ventana de 7, segun el paper Swin Transformer de ICCV 2021) con un cuello Feature Pyramid Network y una cabeza Cascade R-CNN de tres etapas de refinamiento de propuestas. El backbone se inicializa con pesos de ImageNet (`swin_tiny_patch4_window7_224.pth`).

El entrenamiento se realizo sobre las 70.000 imagenes de entrenamiento de BDD100K durante 36 epocas (esquema 3x), con optimizador AdamW, learning rate 0.0001, weight decay 0.05, decaimiento de la tasa en las epocas 27 y 33, batch de 32 (8 GPU x 2) y aumento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). En inferencia se aplica umbral de puntuacion 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. La entrada es de 1280 x 720 en RGB con media y desviacion estandar de ImageNet.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion en las 10 clases de BDD100K.
- Deteccion sobre video (el script `infer.py` acepta archivos de video y webcam).
- Deteccion multi-clase con cajas delimitadoras y puntuaciones de confianza.
- Salida en formato BDD100K mediante la opcion `--json`.
- Uso sobre CPU o GPU (entornos de requisitos separados `requirements-cpu.txt` y `requirements-cu118.txt`).
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades de generacion de texto, razonamiento, codigo ni matematicas.
- No tiene capacidades multilingues ni de audio.

## Casos de uso

- Investigacion en deteccion para conduccion autonoma: sirve como linea base reproducible sobre BDD100K para comparar nuevas arquitecturas o estrategias de aumento de datos, gracias a que los pesos y la configuracion estan fijados y verificados por MD5.
- Analisis de video de trafico: `infer.py` procesa archivos de video y webcam, lo que permite extraer detecciones fotograma a fotograma en clips diurnos y nocturnos, como demuestra el banner de la model card.
- Etiquetado asistido (pre-anotacion): el modelo puede generar cajas candidatas en formato BDD100K (`--json`) para acelerar el etiquetado manual de nuevos conjuntos de imagenes de carretera.
- Auditoria de seguridad vial: deteccion de peatones, ciclistas y senalizacion para analizar escenarios de riesgo en grabaciones de camara de salpicadero.
- Educacion y docencia: ejemplo completo de pipeline mmdetection 2.x con un detector de dos etapas y backbone transformer, con entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10).
- Reproduccion de resultados publicados: permite verificar el Box AP reportado por SysCV (36.0 en validacion) sin depender del host oficial caido.
- Prototipado en sistemas embebidos o CPU: el script admite ejecucion en CPU, util para pruebas de concepto sin GPU dedicada.

## Benchmarks y rendimiento

Resultados de Box AP (%) en BDD100K reportados por SysCV (ficheros de puntuacion de SysCV; el autor del espejo no verifico caja por caja):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 36.0 | 61.0 | 35.8 | 17.2 | 41.9 | 57.2 |
| test | 35.3 | 58.6 | 36.1 | 18.0 | 42.5 | 53.4 |

AP por clase en validacion:

| Peaton | Rider | Coche | Camion | Autobus | Tren | Moto | Bici | Semaforo | Senal |
|---|---|---|---|---|---|---|---|---|---|
| 38.9 | 30.3 | 54.0 | 49.0 | 51.8 | 6.5 | 30.2 | 29.9 | 26.9 | 41.9 |

El model-index declara un Box AP de 35.95 en validacion (no verificado). No se han publicado en la informacion disponible datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 72,6 millones de parametros y entrada de 1280 x 720, un detector de este tamano suele requerir del orden de 2 a 4 GB de VRAM en precision completa, aunque el autor no publica la cifra.
- GPU recomendadas: el entorno fijado usa CUDA 11.8 (`requirements-cu118.txt`), compatible con A100, H100, RTX 3090, RTX 4090 y tarjetas consumer con CUDA 11.8.
- Cabe en GPU consumer: si, el checkpoint es de aproximadamente 1,2 GB y el modelo es de tamano moderado.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 sobre Python 3.10; tambien hay un entorno de CPU (`requirements-cpu.txt`). El script `infer.py` acepta imagen, carpeta de imagenes, video y webcam.
- Latencia y throughput estimados: no disponibles; la model card indica que la velocidad no se midio.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores. Como referencia de categoria, este modelo se situa en la familia de detectores de dos etapas para BDD100K del zoo de SysCV (por ejemplo, variantes con backbone ResNet o Swin de mayor tamano), pero no se dispone de sus cifras para una tabla comparativa fiable.

| Modelo | Parametros | Contexto | AP val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Cascade R-CNN Swin-T-FPN 3x) | 72,6 M | no aplica | 36.0 | bdd100k (no comercial) | Hugging Face (espejo) |
| Alternativas de SysCV BDD100K | no disponible | no aplica | no disponible | no disponible | host oficial caido |

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion adicional.
- El autor no verifico las predicciones caja por caja; los resultados provienen de los ficheros de puntuacion de SysCV y el AP del model-index figura como no verificado.
- El rendimiento en la clase tren es muy bajo (AP 6.5), y las clases pequenas (APs 17.2 en validacion) muestran debilidad en objetos de tamano reducido.
- Entrenado exclusivamente con BDD100K: puede generalizar mal a dominios distintos (otras camaras, paises, condiciones meteorologicas o iluminacion no representadas en el dataset).
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades multilingues.
- Depende de un stack antiguo (mmdetection 2.x, mmcv-full 1.7.2, torch 2.0.1) que puede dificultar la integracion en entornos modernos.
- Riesgo de falsos positivos y negativos en escenas nocturnas o con oclusiones; el umbral por defecto de 0.3 en `infer.py` puede requerir ajuste segun la aplicacion.
- La model card advierte que el video de demostracion se reviso para evitar matriculas legibles y rostros identificables; en produccion deben aplicarse medidas de privacidad equivalentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-swin-t-fpn-3x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-swin-t-fpn-3x/blob/main/LICENSE.txt
- Zoo de modelos de SysCV (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/cascade_rcnn_swin-t_fpn_3x_det_bdd100k.py
- Paper Swin Transformer (ICCV 2021): https://arxiv.org/abs/2103.14030
- Pesos de inicializacion ImageNet del backbone: https://github.com/SwinTransformer/storage/releases/download/v1.0.0/swin_tiny_patch4_window7_224.pth
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
