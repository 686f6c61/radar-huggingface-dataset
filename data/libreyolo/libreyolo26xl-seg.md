# LibreYOLO/LibreYOLO26xl-seg

## Resumen

LibreYOLO26xl-seg es el modelo de segmentación de instancias de mayor tamaño de la familia LibreYOLO26, desarrollado por el proyecto LibreYOLO. Resuelve la tarea de segmentación de instancias en tiempo real sobre las 80 clases de COCO, generando máscaras por objeto a partir de imágenes de entrada de 640 x 640 píxeles. Se distribuye como un checkpoint de 231,4 MB con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo se construye por ajuste fino del detector LibreYOLO26xl (a su vez derivado de LibreYOLO26xl-obj365) sobre COCO train2017 para la cabeza de segmentación. Con 57,46 millones de parámetros y 189,0 GFLOPs, alcanza un Mask mAP 50:95 de 49,5 en COCO val2017 según el model-index del autor, situándose como la variante más precisa de la familia a costa de una latencia de 16,13 ms en una T4.

Es relevante ahora porque combina un backbone basado en HGNetv2 con pesos abiertos y una licencia permisiva, en un momento en que muchas alternativas de segmentación en tiempo real mantienen licencias restrictivas o pesos cerrados. Su integración se realiza mediante la librería `libreyolo` a partir de la versión 1.10.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de detección/segmentación en tiempo real de la familia YOLO, con backbone HGNetv2 y cabeza de máscaras |
| Parametros totales | 57,46 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen fija de 640 x 640 píxeles) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch `.pt` (`LibreYOLO26xl-seg.pt`, 231,4 MB, SHA-256 `a0d9b15c2a89565f05b30e854354a18e1b4bbde3ccd6be143403295349a1cf9b`) |

## Arquitectura y entrenamiento

La arquitectura es una red de la familia YOLO orientada a segmentación de instancias, con backbone HGNetv2 y resolución de entrada de 640 x 640 píxeles. El presupuesto computacional declarado es de 189,0 GFLOPs y 57,46 M de parámetros, con una latencia de 16,13 ms por imagen en una GPU NVIDIA T4. El modelo se publica como variante "xl" (extra large) de la familia LibreYOLO26, junto a las variantes n, s, m y l.

El entrenamiento se documenta en cuatro fases: (1) el backbone HGNetv2 parte del checkpoint de D-FINE en Objects365, `dfine_x_obj365.pth`, que a su vez partió de pesos ImageNet de PaddleClas; (2) se entrena el detector completo sobre Objects365 v2, dando lugar a LibreYOLO26xl-obj365; (3) se ajusta fino sobre COCO train2017, obteniendo LibreYOLO26xl; y (4) se ajusta fino ese detector para segmentación de instancias sobre COCO train2017, produciendo este modelo. No se detallan en la información disponible el número total de tokens o imágenes, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO, que en un modelo de visión no son de aplicación habitual.

## Capacidades

- Segmentación de instancias: genera máscaras por objeto además de las cajas delimitadoras, sobre las 80 clases de COCO.
- Detección de objetos: hereda la capacidad de detección del detector base LibreYOLO26xl.
- Inferencia en tiempo real: 16,13 ms por imagen en T4 a 640 x 640 píxeles.
- Procesamiento de imagen: entrada fija de 640 x 640 píxeles.
- Guardado de resultados visuales mediante el parámetro `save=True` de la API de `libreyolo`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Control de calidad en líneas de fabricación: el modelo segmenta cada pieza o defecto sobre la imagen de la cámara a 640 x 640 píxeles en 16,13 ms en T4, lo que permite inspección en línea a decenas de imágenes por segundo y cálculo de áreas de defecto a partir de las máscaras.
- Análisis de tráfico y conteo de vehículos: la segmentación por instancia separa vehículos y peatones en escenas urbanas, y las máscaras permiten estimar ocupación de carriles y superficies ocupadas, no solo cajas.
- Segmentación de productos en comercio electrónico: extracción automática de la máscara del producto para generar fondos transparentes o composiciones, aprovechando las clases COCO más comunes (persona, ropa, accesorios).
- Imágenes médicas de apoyo en prototipos: segmentación de estructuras visibles en imágenes de tipo fotográfico o endoscópico para conteo y medición de área, como base de un pipeline de investigación antes de un ajuste fino específico.
- Análisis de imágenes satelitales o de dron: identificación y segmentación de edificios, vehículos y vegetación en fotogramas aéreos, con el modelo como extractor de máscaras en un pipeline de teledetección.
- Robótica y manipulación: generación de máscaras de los objetos presentes en la escena para seleccionar el objeto a agarrar y calcular su contorno, integrándose en un bucle de control de baja latencia.
- Anonimización de imágenes: segmentación de personas y rostros (clase persona de COCO) para aplicar desenfoque selectivo en flujos de vídeo antes de su publicación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card. No están verificados de forma independiente (`verified: false`).

| Modelo | Mask mAP 50:95 (COCO val2017) | Params (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-seg | 36,3 | 3,61 | 9,8 | 2,34 |
| LibreYOLO26s-seg | 43,5 | 9,74 | 31,6 | 4,84 |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 6,08 |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 10,52 |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 16,13 |

No se han publicado resultados de otros benchmarks (por ejemplo, de detección con cajas o de tareas distintas de segmentación) para este modelo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 57,46 M de parámetros en precisión de 32 bits, el checkpoint ocupa 231,4 MB, por lo que el peso de los parámetros es moderado; el consumo real dependerá de la resolución de entrada (640 x 640) y del tamaño de lote.
- GPU recomendadas: el autor reporta latencia sobre NVIDIA T4 (16,13 ms por imagen). Para mayor rendimiento se puede emplear cualquier GPU con soporte CUDA, como A100, H100 o RTX 4090, aunque no se publican mediciones específicas en esas tarjetas.
- Cabe en GPU de consumo: sí, con 57,46 M de parámetros y pesos de 231,4 MB es previsible que quepa en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, aunque la latencia exacta no está documentada.
- Opciones de despliegue: la vía oficial es la librería `libreyolo` (`pip install -U libreyolo`, disponible desde LibreYOLO 1.10.0), cargando `LibreYOLO26xl-seg.pt` con la clase `LibreYOLO`. No se documentan en la información disponible exportaciones a ONNX, TensorRT, OpenVINO, GGUF ni soporte en vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 16,13 ms por imagen en T4 a 640 x 640 píxeles, según el autor. El throughput correspondiente no se publica de forma explícita.

## Comparativa con modelos similares

| Modelo | Params (M) | Mask mAP 50:95 | FLOPs (G) | Latencia T4 (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| LibreYOLO26xl-seg | 57,46 | 49,5 | 189,0 | 16,13 | Apache 2.0 | Hugging Face y librería `libreyolo` |
| LibreYOLO26l-seg | 33,13 | 48,0 | 106,1 | 10,52 | Apache 2.0 | Hugging Face y librería `libreyolo` |
| LibreYOLO26m-seg | 13,41 | 45,4 | 45,7 | 6,08 | Apache 2.0 | Hugging Face y librería `libreyolo` |
| LibreYOLO26s-seg | 9,74 | 43,5 | 31,6 | 4,84 | Apache 2.0 | Hugging Face y librería `libreyolo` |

No se han proporcionado datos comparativos con modelos de otras familias (por ejemplo, segmentadores de instancias de otros proyectos) en la información disponible, por lo que la comparativa se limita a las variantes de la propia familia LibreYOLO26.

## Limitaciones y advertencias

- Alcance de clases: el modelo está entrenado sobre las 80 clases de COCO; cualquier objeto fuera de ese conjunto no se segmentará correctamente sin un ajuste fino adicional.
- Resolución fija: la entrada es de 640 x 640 píxeles, lo que limita la precisión de máscaras en objetos pequeños o en imágenes de muy alta resolución sin reescalado previo.
- Sesgos: no se documentan análisis de sesgos en la información proporcionada; al entrenarse sobre COCO y Objects365, hereda los sesgos de composición y etiquetado de esos conjuntos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y máscaras imprecisas en objetos parcialmente ocluidos o de clases ambiguas.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; las atribuciones a trabajos previos (D-FINE, PaddleClas, Objects365, COCO) figuran en el fichero NOTICE del repositorio.
- Verificación de métricas: el resultado de 49,5 de Mask mAP 50:95 está marcado como no verificado (`verified: false`) en el model-index; conviene reproducirlo antes de tomar decisiones de producción basadas en él.
- Soporte de idiomas y de texto: no aplica; el modelo no procesa lenguaje natural.
- Formatos de despliegue: la información disponible solo documenta la carga mediante `libreyolo` con el checkpoint `.pt`; no se detallan exportaciones a otros runtimes ni cuantizaciones.
- Latencia: la medición de 16,13 ms corresponde a una T4; el rendimiento en otras GPU o con lotes mayores no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-seg
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper (libreyolo26): https://github.com/LibreYOLO/libreyolo26
- Documentación de modelos LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección de todos los modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base (detector): https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Checkpoint de partida del backbone (D-FINE, Objects365): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_x_obj365.pth
- Variante en Objects365: https://huggingface.co/LibreYOLO/LibreYOLO26xl-obj365
- Otras variantes de segmentación: https://huggingface.co/LibreYOLO/LibreYOLO26n-seg, https://huggingface.co/LibreYOLO/LibreYOLO26s-seg, https://huggingface.co/LibreYOLO/LibreYOLO26m-seg, https://huggingface.co/LibreYOLO/LibreYOLO26l-seg
