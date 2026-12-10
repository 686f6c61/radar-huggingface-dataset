# Armand-NAHUET/bee-vision-yolo26

## Resumen

Bee-vision-yolo26 es un conjunto de dos detectores de objetos de una sola clase (abejas) desarrollados por Armand-NAHUET y publicados en Hugging Face. Se trata de un ajuste fino de los modelos YOLO26 de Ultralytics preentrenados en COCO, en sus variantes nano (2,5 millones de parametros) y small (9,9 millones), pensados para deteccion de abejas en imagenes y fotogramas de video, con soporte para seguimiento multiobjeto mediante ByteTrack y BoT-SORT a traves del codigo del proyecto companero.

El modelo resuelve un problema de vision por computador muy concreto: localizar abejas en imagenes de colmenas, un escenario en el que los objetos son pequenos y numerosos y donde los detectores genericos rinden peor. La relevancia practica esta en su aplicacion a monitorizacion de colmenas, estudios de comportamiento y conteo automatico de polinizadores, un nicho donde escasean los modelos publicos especializados.

Ambos checkpoints se entrenaron a resolucion 1280 durante 50 epocas sobre un dataset privado de imagenes en blanco y negro de abejas sobre marcos de colmena de madera. La licencia es AGPL-3.0, heredada de Ultralytics, lo que condiciona su uso comercial sin licencia empresarial. El repositorio tiene un tamano practicamente nulo (0,0 GB) y los pesos se distribuyen en formato `.pt` (pickle de PyTorch) en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 2,5 M (nano) / 9,9 M (small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; pesos publicados en FP16 |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (pickle de PyTorch, formato Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura es la de YOLO26 de Ultralytics, un detector de objetos de una etapa basado en red neuronal convolucional. El ajuste fino parte de los pesos preentrenados en COCO (`yolo26n.pt` y `yolo26s.pt`) y se entrena con 50 epocas a tamano de imagen 1280, optimizador AdamW con tasa de aprendizaje inicial 0,002, semilla 0, y tamanos de lote de 8 (nano) y 4 (small). Se emplean las augmentaciones por defecto de Ultralytics sobre imagenes completas sin recortar.

El dataset de entrenamiento es privado ("continuous_bee_dataset"), compuesto por imagenes en blanco y negro de abejas sobre marcos de colmena de madera, anotadas con una unica clase (`bee`) en formato YOLO y divididas aleatoriamente en entrenamiento, validacion y test. No se documenta el numero de imagenes ni el volumen total de datos. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector de vision. Como innovacion practica, el codigo companero aplica recorte de bordes (200 px a izquierda y derecha, 80 px abajo) y opcionalmente mejora de contraste CLAHE en inferencia, decisiones que no se aplicaron durante el entrenamiento.

## Capacidades

- Deteccion de objetos de una sola clase (`0: bee`) en imagenes y fotogramas de video.
- Seguimiento multiobjeto en video mediante ByteTrack y BoT-SORT a traves de la API `model.track` de Ultralytics.
- Funcionamiento a resolucion de inferencia 1280, el tamano de entrenamiento, recomendado para mantener la precision en objetos pequenos.
- Dos variantes con compromiso precision/velocidad: nano (mas rapida y ligera) y small (mas precisa).
- Compatibilidad con el ecosistema Ultralytics (exportacion a otros formatos, integracion con pipelines de vision).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente un modelo de vision.

## Casos de uso

- Monitorizacion de colmenas: el modelo detecta abejas en imagenes de marcos de colmena y, combinado con el tracker del proyecto companero, permite estimar actividad y contar individuos por fotograma en camaras fijas.
- Conteo automatico de polinizadores: en estudios ecologicos se puede procesar lotes de imagenes o videos para cuantificar abejas presentes en una zona, usando la variante small por su mayor mAP50-95 (0,756).
- Analisis de comportamiento en video: con `model.track` y ByteTrack se pueden seguir trayectorias de abejas a lo largo de secuencias, util para investigacion etologica.
- Despliegue en dispositivos de borde: la variante nano (2,5 M de parametros, 5,6 MB) cabe en hardware modesto y permite inferencia en tiempo real en camaras o Raspberry Pi con aceleracion adecuada.
- Preprocesado en pipelines de vision agricola: integracion como etapa de deteccion dentro de sistemas de monitorizacion de apiarios o invernaderos, con recorte de bordes y CLAHE como pasos previos.
- Prototipado rapido en investigacion: al cargarse con la libreria `ultralytics` en pocas lineas, sirve como linea base para comparar detectores o para reentrenar sobre nuevos datasets de abejas.

## Benchmarks y rendimiento

Metricas registradas por Ultralytics en el split de validacion en la mejor epoca (mAP50 con IoU 0,5; mAP50-95 con IoU 0,5 a 0,95). El split de validacion se uso tambien para seleccionar el mejor checkpoint, por lo que los valores son ligeramente optimistas y no son resultados de test.

| Modelo | Mejor epoca | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| `yolo26n_bee_v1` | 50 / 50 | 0,959 | 0,940 | 0,968 | 0,682 |
| `yolo26s_bee_v1` | 48 / 50 | 0,981 | 0,952 | 0,972 | 0,756 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas metricas de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,5 M (nano) y 9,9 M (small) de parametros en FP16, los pesos ocupan aproximadamente 5,6 MB y 20,4 MB respectivamente, por lo que la memoria dominante es la de las activaciones a resolucion 1280.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores permiten inferencia holgada. En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con suficiente memoria para el tamano de imagen 1280; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: libreria `ultralytics` (PyTorch), exportacion a otros formatos soportados por Ultralytics (ONNX, TensorRT, etc.), y uso mediante `hf_hub_download` para descargar los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables especializados en deteccion de abejas en la informacion proporcionada. Como referencia cualitativa, se puede comparar con los propios modelos base de Ultralytics:

| Modelo | Parametros | Clase | Licencia | Disponibilidad |
|---|---|---|---|---|
| `yolo26n_bee_v1` | 2,5 M | 1 (abeja) | AGPL-3.0 | Hugging Face |
| `yolo26s_bee_v1` | 9,9 M | 1 (abeja) | AGPL-3.0 | Hugging Face |
| YOLO26 nano (COCO) | 2,5 M (aprox.) | 80 (COCO) | AGPL-3.0 | Ultralytics |
| YOLO26 small (COCO) | 9,9 M (aprox.) | 80 (COCO) | AGPL-3.0 | Ultralytics |

No disponible para una comparativa cuantitativa con otros detectores especializados en abejas.

## Limitaciones y advertencias

- Entrenado sobre un unico dataset privado en blanco y negro; se espera menor precision con otras camaras, iluminaciones, fondos, especies de abejas o escalas de imagen. Revaluar antes de usarlo en un entorno nuevo.
- La brecha entre mAP50 (aproximadamente 0,97) y mAP50-95 (0,68 a 0,76) indica que localizar abejas es mas facil que ajustar con precision sus cajas delimitadoras.
- Los modelos detectan abejas pero no identifican individuos; las identidades de seguimiento provienen del tracker, no de estos pesos.
- Las metricas publicadas son de validacion y el split de validacion se uso para seleccionar el mejor checkpoint, por lo que son ligeramente optimistas; no son resultados de test.
- Licencia AGPL-3.0: el uso comercial exige cumplir la AGPL o adquirir una licencia empresarial de Ultralytics. El dataset puede tener sus propios terminos y no es publico.
- Los pesos son pickles de Python en formato `.pt` y requieren la libreria `ultralytics` para cargarse; su pickle contiene solo clases de `torch` y `ultralytics`.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos y negativos en escenas fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Armand-NAHUET/bee-vision-yolo26
- Codigo del proyecto companero (comparacion de modelos y tracking): https://github.com/Armand-NAHUET/Bee-vision
- Ultralytics (libreria y modelos YOLO26): https://github.com/ultralytics/ultralytics
