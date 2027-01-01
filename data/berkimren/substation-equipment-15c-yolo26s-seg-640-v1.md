# berkimren/substation-equipment-15c-yolo26s-seg-640-v1

## Resumen

`substation-equipment-15c-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, publicado por el usuario `berkimren`, especializado en la detección y segmentación de equipos de subestaciones eléctricas en 15 clases. El modelo parte de pesos preentrenados en COCO y se ha ajustado durante hasta 100 épocas a 640 píxeles sobre un único conjunto de datos de imágenes diurnas y nocturnas de una subestación en Brasil.

La relevancia práctica está en la inspección automatizada de infraestructura crítica: permite localizar y segmentar elementos como transformadores de potencia, interruptores, aisladores, pararrayos o reconectadores en imágenes capturadas por robots terrestres, cámaras fijas o cámaras de mano. La salida combina cajas delimitadoras y máscaras de instancia, lo que facilita tanto el inventario como la estimación de estado de los equipos.

El modelo se distribuye en formato `.pt` de Ultralytics con licencia AGPL-3.0, por lo que cualquier uso comercial requiere una licencia Enterprise de Ultralytics. El repositorio pesa 0,0 GB en el momento de la consulta y no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentación de instancias, variante small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin idioma de texto asociado) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics `best.pt`) |
| Tamaño del repositorio | 0,0 GB |
| Pipeline | image-segmentation |
| Librería | ultralytics |
| Resolución de entrenamiento | 640 px |
| Número de clases | 15 |

## Arquitectura y entrenamiento

YOLO26S-SEG es un detector-segmentador de la familia Ultralytics YOLO26 en su variante small. Produce simultáneamente cajas delimitadoras y máscaras de instancia por objeto detectado. El modelo se inicializó desde pesos preentrenados en COCO y se ajustó durante hasta 100 épocas en una sola GPU sobre el conjunto `berkimren/substation-equipment-15c-yoloseg`, con imágenes redimensionadas a 640 px.

El conjunto de entrenamiento contiene 1.659 imágenes de equipos de subestaciones eléctricas capturadas de día y de noche por robot terrestre, cámaras fijas y cámaras de mano, con 50.507 polígonos repartidos en 15 clases y 6 imágenes sin etiquetas. Las imágenes se redujeron a un máximo de 1.280 px y se excluyeron los polígonos de tipo «Background» (agujeros) del origen. La partición agrupa las imágenes por día de grabación (1.161 / 259 / 239). Todas las imágenes provienen de una única subestación en Brasil; las clases están desbalanceadas y más de la mitad de las etiquetas corresponden a aisladores de pasador de porcelana. El entrenamiento se ejecutó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias con salida conjunta de cajas y máscaras para 15 clases de equipos de subestación.
- Detección en condiciones diurnas y nocturnas, según la composición del conjunto de entrenamiento.
- Clases reconocidas: `fuse_disconnect_switch`, `closed_blade_disconnect_switch`, `breaker`, `porcelain_pin_insulator`, `recloser`, `power_transformer`, `glass_disc_insulator`, `closed_tandem_disconnect_switch`, `tripolar_disconnect_switch`, `open_blade_disconnect_switch`, `muffle`, `potential_transformer`, `current_transformer`, `lightning_arrester` y `open_tandem_disconnect_switch`.
- Inferencia mediante la librería Ultralytics con `YOLO(...).predict(..., imgsz=640)`.
- Soporte de tool calling / function calling: no aplica (modelo de visión).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Capacidad especial: distinción entre estados abierto/cerrado en cuchillas de seccionadores (`open_*` / `closed_*`).

## Casos de uso

- Inspección automatizada de subestaciones: una flota de robots terrestres o drones equipados con cámara captura imágenes y el modelo localiza y segmenta cada equipo, generando un inventario por ubicación y día de grabación.
- Monitorización de estado de seccionadores: las clases `open_blade_disconnect_switch`, `closed_blade_disconnect_switch`, `open_tandem_disconnect_switch` y `closed_tandem_disconnect_switch` permiten inferir la posición de las cuchillas y detectar cambios no programados.
- Detección de activos críticos: segmentación de `power_transformer`, `breaker` y `recloser` para alertar de presencia, ausencia o desplazamiento de equipos en comparaciones entre pasadas.
- Revisión de aislamiento: las clases `porcelain_pin_insulator` y `glass_disc_insulator` sirven para contar aisladores y priorizar revisiones donde la densidad o el estado cambien entre visitas.
- Documentación visual: generar máscaras anotadas para informes técnicos, expedientes de mantenimiento o visores GIS a partir de las imágenes de campo.
- Prototipado de visión en pipelines Ultralytics: al estar en `.pt` estándar, se integra directamente en scripts de Python con `hf_hub_download` y `YOLO`, apto para pruebas de concepto en inspección de redes eléctricas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (métricas principales):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 65,9 % | 55,4 % |
| mAP@50-95 | 39,8 % | 25,0 % |
| Precision | 73,3 % | 66,9 % |
| Recall | 61,5 % | 54,4 % |

Desglose por clase (AP@50 / Precision / Recall, cajas):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| fuse_disconnect_switch | 98,0 % | 81,5 % | 98,0 % |
| closed_blade_disconnect_switch | 85,7 % | 81,6 % | 80,8 % |
| breaker | 80,9 % | 71,7 % | 77,9 % |
| porcelain_pin_insulator | 72,8 % | 75,6 % | 66,8 % |
| recloser | 72,5 % | 70,2 % | 67,8 % |
| power_transformer | 69,8 % | 77,5 % | 63,6 % |
| glass_disc_insulator | 67,6 % | 82,7 % | 59,5 % |
| closed_tandem_disconnect_switch | 61,6 % | 63,7 % | 65,6 % |
| tripolar_disconnect_switch | 61,6 % | 72,8 % | 57,4 % |
| open_blade_disconnect_switch | 58,3 % | 79,5 % | 46,7 % |
| muffle | 57,5 % | 61,6 % | 67,5 % |
| potential_transformer | 56,0 % | 79,4 % | 47,1 % |
| current_transformer | 54,2 % | 69,9 % | 46,8 % |
| lightning_arrester | 50,3 % | 70,3 % | 41,5 % |
| open_tandem_disconnect_switch | 43,0 % | 60,9 % | 33,1 % |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; YOLO26S-SEG a 640 px suele operar con requisitos modestos, pero el dato concreto no está publicado.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizó en 1 GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño de la variante small y la resolución de 640 px es plausible en GPU de consumo, pero no se aporta confirmación.
- Opciones de despliegue: librería Ultralytics (`YOLO(...).predict`), carga vía `huggingface_hub.hf_hub_download` del archivo `best.pt`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican por ser un modelo de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con modelos alternativos en la información proporcionada; no se han publicado resultados de otros modelos de segmentación de equipos de subestación en la ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| substation-equipment-15c-yolo26s-seg-640-v1 | no disponible (variante small de YOLO26S-SEG) | no aplica | box mAP@50 65,9 %; mask mAP@50 55,4 % | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos de dominio: todas las imágenes provienen de una única subestación en Brasil, por lo que la generalización a otros emplazamientos, países o tipos de subestación no está validada.
- Clases desbalanceadas: más de la mitad de las etiquetas son aisladores de pasador de porcelana; las clases minoritarias muestran AP@50 y recall bajos (por ejemplo, `open_tandem_disconnect_switch` con 43,0 % y 33,1 %).
- Riesgo de alucinación: como todo detector, puede generar falsos positivos en equipos visualmente similares; el recall moderado (61,5 % en cajas) implica objetos no detectados.
- Limitación de resolución: entrenado a 640 px; objetos pequeños o muy alejados pueden degradar la precisión.
- Se excluyeron los polígonos de tipo «Background» del origen, lo que puede afectar la definición de máscaras en regiones con huecos.
- Restricción de licencia: pesos bajo AGPL-3.0; el uso comercial requiere licencia Enterprise de Ultralytics.
- Datos de entrenamiento bajo CC BY 4.0; es necesario citar a los autores del dataset.
- Repositorio sin descargas ni validación comunitaria: las métricas son declaradas por el autor y no están verificadas (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/substation-equipment-15c-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/substation-equipment-15c-yoloseg
- DOI del dataset original: https://doi.org/10.5281/zenodo.7884270
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/trafo-merkezi-ekipmani-bolutleme-yolo26s-seg
