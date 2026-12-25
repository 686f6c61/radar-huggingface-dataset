# JacobsFarmextra/farm_birds

## Resumen

Farm_birdsV3 es un modelo de deteccion de objetos basado en YOLO26m, desarrollado por JacobsFarmextra, especializado en la identificacion de aves y ratas en imagenes capturadas por una camara fija de granja. El modelo parte de los pesos preentrenados en COCO de `yolo26m.pt` (aproximadamente 20,4 millones de parametros y 67,9 GFLOPs) y se ha ajustado con la libreria Ultralytics sobre un conjunto de datos anotado a mano de 536 imagenes de 1920x1080 pixeles.

El modelo cubre seis clases: starling (estornino), magpie (urraca), crow (corneja), pigeon (paloma), sparrow (gorrion) y rat (rata). Alrededor del 92 % de los animales etiquetados son estorninos, por lo que el rendimiento es solido en esa clase (mAP@0.5 de 0,947) y razonable en ratas (0,890), mientras que las demas clases deben considerarse experimentales por la escasez de ejemplos. Su relevancia radica en que ofrece una solucion ligera y desplegable en hardware de consumo para monitorizacion automatica de fauna en entornos agricolas.

La licencia AGPL-3.0 y el formato de pesos PyTorch (`.pt`) de Ultralytics condicionan su uso en produccion, especialmente en escenarios comerciales cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | Aproximadamente 20,4 M (modelo base `yolo26m.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de vision; las clases estan etiquetadas en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`), compatible con Ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26m de Ultralytics, un detector de objetos de una etapa disenado para inferencia en tiempo real. Se parte de `yolo26m.pt` preentrenado en COCO, con aproximadamente 20,4 M de parametros y 67,9 GFLOPs, y se ajusta mediante transferencia de aprendizaje sobre el conjunto `JacobsFarmextra/farm_birds`. El entrenamiento se realizo con Ultralytics 8.4.48, PyTorch 2.14.1 (CUDA 13.0) y Python 3.11, en una unica GPU NVIDIA GeForce RTX 5060 Ti de 16 GB, con tamano de imagen 640, batch 16 y hasta 50 epocas con parada temprana (`patience=20`). Los mejores pesos corresponden a la epoca 40.

El conjunto de datos consta de 536 imagenes JPEG de 1920x1080 capturadas por una camara fija de granja en cuatro fechas (30 de noviembre, 1, 20 y 21 de diciembre de 2026), con anotaciones de cajas delimitadoras hechas a mano con etiquetado asistido. Aproximadamente el 42 % de las imagenes no contienen animales (etiqueta vacia) para reducir falsos positivos. La division se realizo de forma estratificada por la clase mas rara de cada imagen, con semilla 1337 y proporcion 85/15 (454 imagenes de entrenamiento y 82 de validacion), sin conjunto de test independiente. El desbalance de clases es severo: 1851 instancias de estornino frente a 4 de urraca, 5 de corneja, 6 de paloma, 59 de gorrion y 88 de rata.

Las tecnicas de aumento incluyen rotacion de +-10 grados, traslacion de 0,1, escala de 0,5, volteo horizontal de 0,5, perturbaciones HSV (0,015 / 0,7 / 0,4), mosaic con valor 1,0 (desactivado en las ultimas 10 epocas), RandAugment y random erasing con probabilidad 0,4. No se emplearon mixup, CutMix ni copy-paste. El optimizador fue el automatico de Ultralytics con `lr0=0.01`, `lrf=0.01`, `momentum=0.937`, `weight_decay=0.0005` y 3 epocas de warmup, con precision mixta (AMP).

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras y puntuacion de confianza para seis clases: starling, magpie, crow, pigeon, sparrow y rat.
- Deteccion fiable de estorninos (clase principal, mAP@0.5 de 0,947 sobre 284 instancias de validacion).
- Deteccion razonable de ratas (mAP@0.5 de 0,890 sobre 11 instancias de validacion).
- Clases experimentales (urraca, corneja, paloma, gorrion) con muy pocos ejemplos de entrenamiento; el gorrion se detecta deficientemente (recall de 0,125).
- Inferencia sobre imagenes individuales mediante la API de Ultralytics (`model.predict`) con parametros ajustables de `imgsz`, `conf` e `iou`.
- Capacidad de procesar imagenes de camaras fijas de granja con vista ampliada (zoom).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues al no ser un modelo de lenguaje.

## Casos de uso

- Monitorizacion de estorninos en explotaciones agricolas: el modelo puede procesar fotogramas de una camara fija con `imgsz=640` y umbral de confianza de 0,25 para contar y localizar estorninos en tiempo casi real, aprovechando su mAP@0.5 de 0,947 en esa clase.
- Control de roedores en instalaciones ganaderas: la deteccion de ratas con mAP@0.5 de 0,890 permite activar alertas cuando se supera un numero de detecciones por fotograma, aunque la baja cantidad de instancias de entrenamiento (88) aconseja validacion adicional en campo.
- Filtrado de falsos positivos en camaras de granja: el entrenamiento con un 42 % de imagenes sin animales reduce las detecciones espurias en escenas vacias, util para evitar alertas innecesarias.
- Analisis de presencia de aves en estudios de fauna agricola: el modelo puede servir como primer filtro para etiquetar automaticamente fotogramas y priorizar la revision humana de imagenes con estorninos.
- Despliegue en dispositivos de borde: con aproximadamente 20,4 M de parametros y 67,9 GFLOPs, el modelo es apto para ejecutarse en GPUs de consumo o sistemas embebidos con Ultralytics, integrándose en pipelines de captura y registro.
- Prototipado rapido de sistemas de vigilancia agricola: la API de Ultralytics permite integrar el modelo en scripts Python en pocas lineas, descargando los pesos desde Hugging Face con `hf_hub_download`.
- Generacion de datos anotados para reentrenamiento: las predicciones del modelo pueden usarse como preetiquetado asistido para ampliar el conjunto de datos en las clases con pocos ejemplos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de `JacobsFarmextra/farm_birds` (82 imagenes, 306 instancias), pesos de la epoca 40:

| Clase | Imagenes | Instancias | Precision | Recall | mAP@0.5 | mAP@0.5:0.95 |
|---|---:|---:|---:|---:|---:|---:|
| all | 82 | 306 | 0,817 | 0,624 | 0,695 | 0,492 |
| starling | 37 | 284 | 0,966 | 0,899 | 0,947 | 0,645 |
| magpie | 1 | 1 | 0,714 | 1,000 | 0,995 | 0,697 |
| crow | 1 | 1 | 1,000 | 0,000 | 0,000 | 0,000 |
| pigeon | 1 | 1 | 0,889 | 1,000 | 0,995 | 0,895 |
| sparrow | 4 | 8 | 0,443 | 0,125 | 0,342 | 0,171 |
| rat | 10 | 11 | 0,887 | 0,718 | 0,890 | 0,545 |

Estos resultados no estan verificados de forma independiente (`verified: false` en el model-index) y proceden del mismo split empleado para seleccionar la mejor epoca, sin conjunto de test separado. Las metricas de magpie, crow y pigeon se basan en una unica instancia cada una y tienen escaso valor estadistico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo de aproximadamente 20,4 M de parametros y entrada de 640x640, el consumo es bajo y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor entreno en una NVIDIA GeForce RTX 5060 Ti de 16 GB, pero la inferencia es viable en GPUs de gama media y baja con suficiente memoria (por ejemplo, RTX 3060 o superiores).
- Cabe en GPU de consumo: si, el entrenamiento completo (50 epocas) se realizo en una RTX 5060 Ti en aproximadamente 30 minutos.
- Opciones de despliegue: Ultralytics (libreria Python), con exportacion potencial a otros formatos soportados por Ultralytics (no documentados en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada frente a otros detectores especializados en fauna agricola. Como referencia estructural, el modelo se basa en YOLO26m (aproximadamente 20,4 M de parametros, 67,9 GFLOPs, licencia AGPL-3.0), pero no se aportan metricas de otros modelos en el mismo dominio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Farm_birdsV3 | Aproximadamente 20,4 M | No aplica | mAP@0.5 de 0,695 (global) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Desbalance severo de clases: aproximadamente el 92 % de las instancias etiquetadas son estorninos; urraca, corneja, paloma y gorrion tienen entre 4 y 59 instancias, por lo que su rendimiento no es fiable.
- El gorrion se detecta deficientemente (recall de 0,125, mAP@0.5 de 0,342) y la corneja presenta recall de 0,000 sobre una unica instancia.
- Las metricas de magpie, crow y pigeon se calculan sobre una sola instancia cada una y no permiten extraer conclusiones.
- El split de validacion se uso tambien para seleccionar la mejor epoca y no existe un conjunto de test independiente, lo que puede sobreestimar el rendimiento real.
- El modelo esta entrenado para una camara fija con vista ampliada (zoom) y fechas concretas; su generalizacion a otras camaras, angulos, iluminaciones o estaciones no esta validada.
- Riesgo de falsos positivos y negativos en escenas con animales parcialmente ocultos o en condiciones de baja visibilidad, no evaluado en la informacion disponible.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede exigir la publicacion del codigo fuente modificado; para uso comercial cerrado sera necesario evaluar una licencia comercial de Ultralytics.
- La model card indica que el repositorio de ejemplo de uso (`JacobsFarmextra/Farm_birdsV3`) puede no coincidir con el ID real del repositorio (`JacobsFarmextra/farm_birds`), lo que puede requerir ajustar el `repo_id` en la descarga.
- No se documentan tecnicas de cuantizacion ni formatos de exportacion alternativos, lo que limita el despliegue en hardware sin soporte PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JacobsFarmextra/farm_birds
- Conjunto de datos: https://huggingface.co/datasets/JacobsFarmextra/farm_birds
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: Ultralytics/YOLO26 (referenciado en los metadatos del modelo)
