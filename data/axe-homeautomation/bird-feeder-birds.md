# axe-homeautomation/bird-feeder-birds

## Resumen

Bird Feeder Detector es un modelo de deteccion de objetos basado en Ultralytics YOLO11 (variante YOLO11m) y ajustado finamente por el usuario axe-homeautomation para identificar especies de aves y ardillas en camaras de comederos domesticos. Resuelve un problema muy concreto de vision por computador aplicada: clasificar y localizar en tiempo real que animal visita un comedero, con 14 clases especificas de aves norteamericanas (cardinal, arrendajo azul, carbonero, herrerillo, trepador, pajaros carpinteros, etc.) y la ardilla gris oriental como intrusa relevante.

El modelo parte de los pesos COCO preentrenados de yolo11m.pt (20,0 M de parametros, 67,8 GFLOPs) y se ajusta con 25.833 imagenes (22.107 de entrenamiento, 3.726 de validacion) procedentes de 5.257 videos fuente etiquetados automaticamente con Grounding DINO, BioCLIP y seguimiento temporal, con revision censal posterior. Es relevante porque muestra un caso real de despliegue de bajo coste (40,5 MB de checkpoint) orientado a domotica, con un diseno deliberado de precision sobre recall: se eliminan las detecciones ambiguas en lugar de forzar una etiqueta generica.

El rendimiento global es moderado (mAP50 de 0,575 sobre 3.726 imagenes de validacion), con clases muy solidas (pajaro carpintero de vientre rojo con mAP50 0,983) y clases debiles o insuficientes (`mourning_dove`, `sparrow_sp`, `chickadee_sp`, `nuthatch_sp`, `woodpecker_sp`), por lo que solo es recomendable como componente dentro de un sistema de monitorizacion cuando las especies de interes estan entre las clases mejor soportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11m (detector de una etapa basado en CNN con bloques C3k2 y atencion; 125 capas fusionadas) |
| Parametros totales | 20,0 M (pesos base YOLO11m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision; entrada RGB 640x640) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato PyTorch .pt) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | agpl-3.0 |
| Formato de pesos | PyTorch .pt (checkpoint `bird-yolo-finetuned.pt`, 40,5 MB) |
| Entrada | imagen RGB redimensionada a 640x640 |
| Salida | cajas delimitadoras con nombre de clase y confianza |
| Numero de clases | 14 |
| Tamano del repositorio | 0,3 GB |
| Libreria | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

Se trata de un ajuste fino completo (no congelado) de `yolo11m.pt` preentrenado en COCO. La arquitectura sigue el diseno YOLO11 de Ultralytics: backbone con bloques extraidos de recientes mejoras sobre YOLOv8 (C3k2, C2PSA), cuello PAN-FPN y cabeza de deteccion densa con asignacion de etiquetas dinamica. Con 20,0 M de parametros y 67,8 GFLOPs a 640x640 ofrece un equilibrio entre capacidad y coste de inferencia orientado a borde.

El entrenamiento se realizo con el comando `yolo detect train data=dataset-bird-feeder/yolo/dataset.yaml model=yolo11m.pt epochs=150 imgsz=640 batch=16 device=0` sobre una NVIDIA GeForce RTX 4090 Laptop con Ultralytics 8.4.157, durante 10,3 horas, con parada temprana en la epoca 131 y mejor checkpoint en la epoca 31. El dataset de origen publica 24 clases etiquetadas de manera automatica con Grounding DINO + BioCLIP y seguimiento temporal, seguidas de una revision censal humana con correcciones incorporadas; para este modelo se redujo a 14 clases tras fusionar y descartar clases con pocas instancias. No hay informacion de RLHF, DPO ni decodificacion especulativa (no aplican en un detector). La innovacion metodologica destacable es la decision explicita de no usar la clase generica "bird": cualquier trayectoria que no resuelva con confianza a una especie concreta se descarta, de modo que todas las cajas del conjunto de entrenamiento nombran una especie real o una ardilla.

## Capacidades

- Deteccion de objetos en imagenes RGB con cajas delimitadoras, clase y puntuacion de confianza.
- Clasificacion de 14 clases: `northern_cardinal`, `eastern_gray_squirrel`, `tufted_titmouse`, `carolina_chickadee`, `blue_jay`, `mourning_dove`, `white_breasted_nuthatch`, `red_bellied_woodpecker`, `sparrow_sp`, `finch_sp`, `downy_hairy_woodpecker`, `chickadee_sp`, `nuthatch_sp`, `woodpecker_sp`.
- Inferencia por imagen o por directorio de clips mediante la API de Python de Ultralytics o la CLI `yolo predict`.
- Funcionamiento bajo umbral de confianza ajustable (por ejemplo 0,70), lo que permite priorizar precision sobre recall.
- No dispone de tool calling, agentes, razonamiento multi-paso, OCR, generacion de texto ni capacidades de audio o video nativas (el procesado de video se hace a nivel de fotogramas).
- Capacidades multilingues no aplicables: las etiquetas y el vocabulario de clases estan solo en ingles.
- Ninguna capacidad especial de modo de pensamiento ni etiquetas think (no aplica).

## Casos de uso

- **Monitorizacion de biodiversidad en jardines domesticos:** el modelo detecta y registra visitas de aves y ardillas a un comedero con camara; con salida de cajas y confianza 0,70 se obtiene una precision global de 0,669 y permite construir un registro de especies a lo largo del dia sin intervencion humana.
- **Domotica reactiva:** integrado en una camara IP o Raspberry Pi con Coral TPU o Jetson, dispara acciones cuando se detecta una ardilla (`eastern_gray_squirrel`, mAP50 0,915) o un pajaro carpintero, por ejemplo activar un disuasor o una grabacion clip.
- **Censos ciudadanos y ciencia participativa:** procesado por lotes de 5.257 clips de 2026-07-25 a 2026-12-16 para generar inventarios de especies con confianza trazable; util para proyectos de seguimiento de aves con participacion publica.
- **Filtrado de clips para revision humana:** alertas automaticas de "posible `mourning_dove`" o `sparrow_sp` que se envian a una cola de revision, aprovechando que el modelo evita etiquetas genericas y reduce falsas asignaciones de especie.
- **Aplicacion movil de identificacion de aves en comederos:** el checkpoint de 40,5 MB se puede embarcar en aplicaciones de escritorio o web (ONNX/TFLite via Ultralytics) para clasificar fotogramas de usuario, con la cautela de que solo cubre 14 clases.
- **Analisis de competencia entre ardillas y aves:** cuantificar tasas de visita y horarios relativos usando las dos clases mejor resueltas del modelo (`red_bellied_woodpecker` con mAP50 0,983 y `eastern_gray_squirrel` con 0,915) para estudiar el impacto de las ardillas en el acceso al comedero.
- **Entrenamiento posterior en nuevos entornos:** el modelo sirve como base de transferencia (fine-tune desde `bird-yolo-finetuned.pt`) para comederos con otras especies o con diferentes condiciones de iluminacion.

## Benchmarks y rendimiento

Resultados sobre validacion: 3.726 imagenes, 3.383 instancias.

| Clase / agregado | Precision | Recall | mAP50 | mAP50-95 | Imagenes / instancias |
|---|---|---|---|---|---|
| all | 0,629 | 0,564 | 0,575 | 0,473 | 3.726 / 3.383 |
| red_bellied_woodpecker | 0,895 | 0,978 | 0,983 | 0,852 | 222 / 223 |
| eastern_gray_squirrel | 0,892 | 0,898 | 0,915 | 0,804 | 438 / 451 |
| northern_cardinal | 0,877 | 0,868 | 0,909 | 0,768 | 445 / 470 |
| blue_jay | 0,875 | 0,762 | 0,857 | 0,757 | 314 / 328 |
| downy_hairy_woodpecker | 0,742 | 0,773 | 0,812 | 0,674 | 118 / 119 |
| tufted_titmouse | 0,654 | 0,727 | 0,760 | 0,612 | 382 / 399 |
| carolina_chickadee | 0,670 | 0,772 | 0,758 | 0,559 | 182 / 189 |
| finch_sp | 0,657 | 0,826 | 0,724 | 0,573 | 755 / 892 |
| white_breasted_nuthatch | 0,611 | 0,665 | 0,668 | 0,519 | 106 / 111 |
| sparrow_sp | 0,346 | 0,429 | 0,294 | 0,222 | 117 / 126 |
| mourning_dove | 0,351 | 0,152 | 0,176 | 0,148 | 39 / 39 |
| chickadee_sp | 0,235 | 0,044 | 0,133 | 0,092 | 21 / 23 |
| woodpecker_sp | 1,000 | 0,000 | 0,030 | 0,028 | 5 / 5 |
| nuthatch_sp | 0,000 | 0,000 | 0,029 | 0,015 | 8 / 8 |

A umbral de confianza 0,70, la precision global es 0,669 y el recall 0,445 sobre el mismo conjunto de validacion; la mayoria de clases se situan entre 0,75 y 0,96 de precision en ese umbral. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada:** no disponible en la informacion proporcionada; por arquitectura (20,0 M de parametros, 67,8 GFLOPs a 640x640) el checkpoint en FP32 ocupa unos 40,5 MB y la inferencia tipica se encuentra por debajo de 1 GB de memoria en GPU.
- **GPU de entrenamiento documentada:** NVIDIA GeForce RTX 4090 Laptop GPU, 10,3 horas para 131 epocas con batch 16 a 640x640.
- **GPU recomendadas para inferencia:** gama consumer (RTX 3060/4070/4090) o aceleradores embebidos (Jetson Orin, Coral TPU, Hailo) son suficientes por el tamano reducido; en CPU es viable a baja cadencia de fotogramas.
- **Despliegue:** Ultralytics Python API, CLI `yolo predict`, y exportaciones soportadas por Ultralytics (ONNX, TensorRT, TFLite, OpenVINO) aunque los formatos no se detallan en la model card; tambien es factible usar `ultralytics` dentro de pipelines con GPU.
- **Latencia y throughput:** no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bird Feeder Detector (YOLO11m fine-tune) | 20,0 M | Imagen 640x640 | 0,575 | AGPL-3.0 | Hugging Face, 372 descargas, 0 likes |
| Ultralytics YOLO11m (COCO) | 20,0 M | Imagen 640x640 | no disponible | AGPL-3.0 | Oficial de Ultralytics |
| Ultralytics YOLO11s | no disponible en la informacion proporcionada | Imagen 640x640 | no disponible | AGPL-3.0 | Oficial de Ultralytics |
| Modelos de deteccion de fauna basados en Grounding DINO / BioCLIP | no disponible | no disponible | no disponible | no disponible | Usados como etiquetadores en el dataset de origen |

La comparativa cuantitativa con alternativas de deteccion de fauna no esta disponible en la informacion proporcionada. Frente a un detector generico COCO, el valor diferencial es el vocabulario especifico de especies y la politica de no usar la clase "bird".

## Limitaciones y advertencias

- **Etiquetado automatico:** el dataset se construyo con autoetiquetado (Grounding DINO + BioCLIP + seguimiento temporal) y revision censal humana; pueden persistir errores residuales de etiqueta en clases con menos instancias.
- **Precision sobre recall por diseno:** el modelo descarta trayectorias que no resuelven con confianza a una especie concreta, por lo que es mas probable que pase por alto animales reales a que asigne una especie erronea.
- **Clases debiles:** `mourning_dove` y `sparrow_sp` tienen mAP50 por debajo de 0,30; `chickadee_sp`, `nuthatch_sp` y `woodpecker_sp` tienen menos de 25 instancias de validacion y no son fiables (mAP50 entre 0,029 y 0,133).
- **Cobertura de taxones limitada:** el dataset publica 24 clases y el modelo entrena con 14; las especies fuera de esas 14 no se detectaran o se asignaran a la clase entrenada mas cercana.
- **Sesgo de dominio:** entrenado exclusivamente con grabaciones de un comedero entre el 25-07-2026 y el 16-12-2026; se desconoce el comportamiento con otras camaras, angulos, iluminaciones o geografias.
- **Idioma:** etiquetas solo en ingles; no hay vocabulario en castellano ni capacidad de generacion de texto.
- **Riesgo de alucinacion:** no aplica como tal, pero si hay riesgo de falsas detecciones de especie en cajas de baja confianza; se recomienda umbral >= 0,70 para aplicaciones en produccion.
- **Licencia AGPL-3.0:** heredada de los pesos base de YOLO11; implica obligaciones de copyleft en servicios en red, por lo que conviene revisar el uso comercial en productos cerrados.
- **Aviso de veterinaria/ecologia:** no se ha validado como herramienta cientifica; cualquier uso en estudios de biodiversidad requiere validacion local con anotaciones humanas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axe-homeautomation/bird-feeder-birds
- Dataset: https://huggingface.co/datasets/axe-homeautomation/dataset-bird-feeder
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Repositorio de Ultralytics (libreria): https://github.com/ultralytics/ultralytics
