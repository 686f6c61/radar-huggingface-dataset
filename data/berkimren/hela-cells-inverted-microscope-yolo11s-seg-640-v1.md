# berkimren/hela-cells-inverted-microscope-yolo11s-seg-640-v1

## Resumen

`hela-cells-inverted-microscope-yolo11s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO11S-SEG, entrenado para detectar y segmentar celulas HeLa en imagenes de microscopia invertida. Lo publica el usuario `berkimren` en Hugging Face, con el pipeline `image-segmentation` y una unica clase (`hela_cell`).

El modelo se entrena desde pesos preentrenados en COCO a 640 px durante hasta 100 epocas en una sola GPU, sobre un conjunto de 104 imagenes de 1344x1024 px con 1.757 poligonos anotados manualmente. En validacion alcanza un mAP@50 de 84,8 % en caja y 86,7 % en mascara, y un mAP@50-95 de 55,6 % en caja y 62,4 % en mascara, metricas declaradas por el autor (no verificadas externamente).

Su relevancia radica en que ofrece una linea base reproducible para segmentacion de celulas en cultivo, con licencia AGPL-3.0 heredada de Ultralytics. El repositorio es muy reciente (creado y actualizado el 24 de diciembre de 2026) y no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), deteccion y segmentacion de instancias, red ligera de tipo YOLO |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica; sin datos de idiomas |
| Licencia | AGPL-3.0 (pesos); uso comercial requiere licencia Enterprise de Ultralytics |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics |

Datos adicionales: resolucion de entrada de entrenamiento 640 px; dataset de entrenamiento `berkimren/hela-cells-inverted-microscope-yoloseg` con licencia CC BY 4.0, 104 imagenes crudas de 1344x1024 px, 1.757 poligonos, particion 72 entrenamiento / 32 validacion y una sola clase (`hela_cell`).

## Arquitectura y entrenamiento

YOLO11S-SEG es la variante pequeña de la familia YOLO11 de Ultralytics orientada a segmentacion de instancias: sobre un backbone y un cuello de tipo convolucional con agregado de caracteristicas, incorpora una cabeza que produce simultaneamente cajas delimitadoras y mascaras por instancia. El modelo parte de pesos preentrenados en COCO y se ajusta fino a 640 px durante hasta 100 epocas en una GPU.

El conjunto de datos se obtuvo a partir del dataset "Annotated HeLa Cell Dataset in COCO format" (Krisciunas, Kraujalis y Kersys, 2025, Zenodo, CC BY 4.0), con poligonos convertidos de COCO a formato YOLO. Se mantuvo la particion original (72 imagenes de entrenamiento y 32 de validacion). Las imagenes de validacion provienen de otra fecha y son significativamente mas dispersas: aproximadamente 4 celulas por imagen frente a unas 22 en entrenamiento, lo que debe tenerse en cuenta al interpretar las metricas. El entrenamiento se realizo en la plataforma EVREN (`evren.ssyz.org.tr`). La model card no detalla hiperparametros de aumento de datos, funcion de perdida o estrategias de regularizacion.

## Capacidades

- Segmentacion de instancias de celulas HeLa en imagenes de microscopia invertida, con una unica clase (`hela_cell`).
- Produccion simultanea de cajas delimitadoras y mascaras por objeto, con metricas separadas para caja y mascara.
- Inferencia sobre imagenes a 640 px mediante la API de Ultralytics (`model.predict(..., imgsz=640)`).
- Integracion directa con el ecosistema Ultralytics (extraccion de resultados, visualizacion, exportacion de pesos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Conteo y morfologia celular automatizada en laboratorio: por cada imagen, el modelo devuelve una mascara por celula, util para contar celulas y medir areas y formas sin anotacion manual.
- Control de calidad de cultivos: aplicar el modelo a imagenes capturadas periodicamente para detectar cambios en densidad o tamano de colonias en cultivos HeLa.
- Preprocesado para pipelines de analisis de imagen: exportar las mascaras como entrada para herramientas de analisis (por ejemplo, cuantificacion de senales fluorescentes por celula) en flujos scientificos en Python.
- Linea base de referencia para investigacion: comparar arquitecturas o conjuntos de datos frente al mAP@50 de 84,8 % en caja y 86,7 % en mascara reportado por el autor.
- Prototipado rapido de experimentos de segmentacion: al cargar un unico `best.pt` con Ultralytics, permite montar un prototipo de segmentacion en minutos en un portatil con GPU.
- Validacion de anotaciones: usar las predicciones como preanotacion para revisar manualmente poligonos y acelerar la creacion de nuevos conjuntos de datos.
- Docencia y demostraciones academicas: ejemplo reproducible de fine-tuning de YOLO11-SEG sobre datos biologicos con muy pocas imagenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente) sobre el conjunto de validacion de `berkimren/hela-cells-inverted-microscope-yoloseg`:

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 84,8 % (0,84785) | 86,7 % |
| mAP@50-95 | 55,6 % (0,55598) | 62,4 % |
| Precision | 77,9 % | 85,1 % |
| Recall | 82,0 % | 78,2 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| hela_cell | 84,7 % | 78,0 % | 81,7 % |

El model-index oficial solo registra las metricas de caja (mAP@50 = 0,84785 y mAP@50-95 = 0,55598); los valores de mascara y por clase provienen de la tabla de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamano reducido de YOLO11S-SEG a 640 px, cabe en GPUs consumer modestas, aunque no se publican cifras exactas.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una sola GPU en la plataforma EVREN.
- Compatibilidad con GPU consumer: previsiblemente si (tarjetas RTX y similares), pero sin datos de rendimiento publicados.
- Opciones de despliegue: Ultralytics (PyTorch) como opcion principal; exportacion a otros formatos (ONNX, TensorRT, etc.) no documentada en la model card. No hay pesos GGUF ni soporte declarado para llama.cpp u Ollama, al tratarse de un modelo de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la model card ni datos de otros modelos en la informacion proporcionada. El autor solo describe el modelo como linea base YOLO11S-SEG sobre el dataset en cuestion.

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `hela-cells-inverted-microscope-yolo11s-seg-640-v1` | Segmentacion de instancias (celulas HeLa) | no disponible (YOLO11S-SEG) | no aplica | mAP@50 caja 84,8 %; mAP@50-95 caja 55,6 % (autor, no verificado) | AGPL-3.0 | Hugging Face |
| Alternativas similares | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. Esto es un caveat critico para produccion.
- Las metricas no estan verificadas externamente (`verified: false` en el model-index); deben tomarse como datos declarados por el autor.
- Gran desbalance entre particiones: validacion con aproximadamente 4 celulas por imagen frente a 22 en entrenamiento, y distinta fecha de captura; el rendimiento en escenarios de mayor densidad puede diferir de las metricas reportadas.
- Conjunto de datos muy pequeno (104 imagenes, una sola clase): riesgo de generalizacion limitada a otras lineas celulares, microscopios, aumentos, iluminacion o condiciones de cultivo.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion/falsos positivos: no disponible; no se documentan analisis de errores.
- No soporta idiomas ni texto: cualquier descripcion textual debe generarse con otro modelo.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: sin evidencia de comunidad ni mantenimiento continuo.
- Antes de usar en produccion: validar en y con imagenes propias, revisar la licencia del dataset CC BY 4.0 y citar a sus autores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/hela-cells-inverted-microscope-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/hela-cells-inverted-microscope-yoloseg
- DOI del dataset original: https://doi.org/10.5281/zenodo.17719468
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/ters-mikroskopta-hela-hucresi-bolutleme-yolo11s-seg
- Ultralytics (frameworks y licenciamiento): no disponible en la informacion proporcionada.
