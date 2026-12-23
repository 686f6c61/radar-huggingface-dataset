# berkimren/european-hornet-vespa-crabro-yolo26s-seg-640-v1

## Resumen
El modelo `european-hornet-vespa-crabro-yolo26s-seg-640-v1` es un detector y segmentador de instancias basado en la arquitectura Ultralytics YOLO26S-SEG, entrenado específicamente para localizar y segmentar el avispón europeo (*Vespa crabro*) en fotografías de iNaturalist. Lo desarrolla el usuario `berkimren` y se distribuye bajo licencia AGPL-3.0 a través de Hugging Face con la librería `ultralytics`.

Resuelve un problema de nicho en ecología y seguimiento de biodiversidad: la identificación automática de una especie de insecto concreto en imágenes de campo, con una sola clase etiquetada. El modelo parte de pesos preentrenados en COCO y se ajusta a 640 píxeles durante hasta 100 épocas sobre un conjunto de 6.097 imágenes y 7.164 polígonos anotados manualmente.

Es relevante ahora porque demuestra un flujo de trabajo completo de fine-tuning de segmentación de instancias para una especie concreta, con métricas publicadas (mAP@50 de caja del 94,2 % y de máscara del 90,3 %), y porque el modelo es lo bastante pequeño (variante S) para desplegarse en hardware modesto en tareas de monitorización ecológica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector de instancias con rama de segmentación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch, formato Ultralytics) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de detección de instancias que combina una rama de detección de cajas con una rama de predicción de máscaras, siguiendo el paradigma YOLO de una sola etapa. La variante "S" corresponde al tamaño pequeño de la familia YOLO26. No se dispone de más detalle arquitectónico en la información proporcionada (número de capas, bloques, mecanismos de atención, etc.).

El entrenamiento parte de pesos preentrenados en COCO y se ejecuta a resolución de 640 píxeles durante hasta 100 épocas sobre una única GPU. El conjunto de datos es `berkimren/european-hornet-vespa-crabro-yoloseg`, compuesto por 6.097 fotografías de iNaturalist (CC0) con 7.164 polígonos anotados manualmente, con partición 4.268 / 915 / 914. Veintitrés filas originales anotadas como cajas se convirtieron en polígonos rectangulares. Solo se etiqueta la clase `european_hornet`; otros insectos presentes en las imágenes pueden quedar sin etiquetar. El entrenamiento se realizó en la plataforma EVREN. No se indica si hubo aumento de datos, técnicas de regularización o ajuste fino de hiperparámetros más allá de lo descrito.

## Capacidades
- Detección de cajas delimitadoras de instancias de avispón europeo en imágenes.
- Segmentación de instancias con máscaras por píxel para cada avispón detectado.
- Clasificación de una única clase (`european_hornet`).
- Inferencia sobre imágenes a 640 píxeles mediante la API de Ultralytics (`model.predict`).
- Integración con el ecosistema Ultralytics (entrenamiento, validación, exportación a otros formatos).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente de visión.
- No se documentan capacidades especiales adicionales (modo thinking, visión en vídeo, audio, etc.).

## Casos de uso
- Monitorización de biodiversidad en imágenes de ciencia ciudadana: el modelo permite filtrar y contar automáticamente avistamientos de *Vespa crabro* en lotes de fotografías de iNaturalist, aprovechando su mAP@50 de caja del 94,2 %.
- Alertas tempranas de invasión: en regiones donde el avispón europeo es una especie vigilada, el modelo puede procesar imágenes de trampas o cámaras para detectar su presencia y activar avisos.
- Apoyo a la anotación manual: las máscaras predichas (mAP@50 de máscara del 90,3 %) pueden precargarse en herramientas de etiquetado para acelerar la revisión humana.
- Estudios ecológicos de distribución: procesar grandes volúmenes de fotografías georreferenciadas para estimar la presencia de la especie por zona y fecha.
- Educación y divulgación: aplicación interactiva que resalta el avispón europeo en una foto aportada por el usuario, útil en materiales didácticos sobre insectos.
- Control de calidad en colmenares: procesar imágenes de colmenas o trampas para detectar avispones y distinguirlos de otras especies, aunque con la cautela de que solo se etiqueta una clase.
- Integración en pipelines de investigación: exportar el modelo a formatos ligeros (por ejemplo, ONNX o TensorRT mediante Ultralytics) para desplegarlo en dispositivos de borde en campo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 94,2 % | 90,3 % |
| mAP@50-95 | 60,1 % | 45,6 % |
| Precision | 93,4 % | 91,0 % |
| Recall | 88,1 % | 85,7 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| european_hornet | 94,2 % | 93,3 % | 88,2 % |

En el `model-index` de la model card figuran `box mAP@50 = 0,94162` y `box mAP@50-95 = 0,60132` sobre el conjunto `berkimren/european-hornet-vespa-crabro-yoloseg`. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; al ser una variante YOLO26S-SEG a 640 píxeles, es esperable que quepa en GPUs de consumo, pero no se aportan cifras.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una única GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: la librería `ultralytics` con pesos `best.pt`; no se documentan exportaciones a otros formatos (ONNX, TensorRT, OpenVINO) ni integraciones con servidores de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, dentro de la propia familia Ultralytics existirían otras variantes de YOLO (n, s, m, l, x) y otros modelos de segmentación de instancias (por ejemplo, Mask R-CNN o Segment Anything), pero no se aportan datos de parámetros, contexto ni rendimiento para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| european-hornet-vespa-crabro-yolo26s-seg-640-v1 | no disponible | no disponible | mAP@50 caja 94,2 % | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: el conjunto de entrenamiento procede de iNaturalist (CC0), lo que puede introducir sesgos de composición, iluminación, fondo y calidad de las fotografías de ciencia ciudadana.
- Riesgo de falsos positivos y negativos: solo se etiqueta la clase `european_hornet`; otros insectos presentes en las imágenes pueden quedar sin etiquetar y confundirse con la especie objetivo. El recall de caja es del 88,1 %, por lo que se esperan detecciones perdidas.
- Limitaciones de contexto o idioma: al ser un modelo de visión, no aplica el concepto de contexto lingüístico ni de idiomas; no procesa texto.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a sus autores.
- Caveat para producción: las métricas están declaradas por el autor y no verificadas; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación comunitaria. Conviene validarlo en el dominio concreto de despliegue antes de usarlo en producción.
- El modelo está entrenado a 640 píxeles; el rendimiento puede degradarse con resoluciones muy distintas o con objetos muy pequeños en la imagen.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/european-hornet-vespa-crabro-yolo26s-seg-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/european-hornet-vespa-crabro-yoloseg
- DOI del conjunto de datos (Zenodo): https://doi.org/10.5281/zenodo.22941923
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/avrupa-esek-arisi-bolutleme-inaturalist-cc0-yolo26s-seg
