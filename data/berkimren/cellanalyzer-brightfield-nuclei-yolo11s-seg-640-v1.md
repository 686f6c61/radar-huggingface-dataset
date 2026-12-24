# berkimren/cellanalyzer-brightfield-nuclei-yolo11s-seg-640-v1

## Resumen

`cellanalyzer-brightfield-nuclei-yolo11s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, publicado por el usuario `berkimren`, especializado en la detección y segmentación de núcleos celulares (clase única `nucleus`) en microscopía de campo claro sobre muestras sin teñir. Resuelve una tarea de bioimagen concreta: identificar núcleos en imágenes brightfield de bajo contraste, donde los métodos clásicos de umbralización fallan.

Se trata de un baseline de tamaño "small" (YOLO11s) entrenado desde pesos preentrenados en COCO, a resolución de 640 píxeles, durante hasta 100 épocas en una única GPU. El modelo se apoya en el dataset `berkimren/cellanalyzer-brightfield-nuclei-yoloseg` (57 imágenes de cuatro líneas celulares, 20.753 polígonos), cuyas máscaras no son anotaciones manuales, sino generadas con Cellpose-SAM a partir de la imagen de fluorescencia Hoechst correspondiente.

Es relevante porque muestra un flujo de trabajo reproducible de "pseudoetiquetado con un modelo de fluorescencia para aprender brightfield", publicado con métricas abiertas en el model-index y entrenado en la plataforma EVREN. No obstante, sus métricas son moderadas (box mAP@50 de 0,481 y mask mAP@50 de 0,327), lo que lo sitúa como punto de partida experimental más que como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), red convolucional de detección y segmentación de instancias con cabeza de máscaras |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada de 640 px) |
| Tipos de cuantización | no disponible (pesos en `.pt` de PyTorch; no se publican variantes GGUF, ONNX ni TensorRT) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`), librería `ultralytics` |

## Arquitectura y entrenamiento

YOLO11S-SEG es una variante de Ultralytics YOLO11 con backbone y neck convolucionales y una doble cabeza (detección de cajas y prototipos de máscara), orientada a segmentación de instancias en una única pasada. El modelo se inicializó desde pesos preentrenados en COCO y se afinó a 640 píxeles durante hasta 100 épocas en una sola GPU sobre la plataforma EVREN.

Los datos provienen del dataset CellAnalyzer (DOI 10.5281/zenodo.24634230, CC BY 4.0): 57 imágenes de cuatro líneas celulares con 20.753 polígonos, manteniendo el split original de 46 / 3 / 8 (entrenamiento / validación / test). Las máscaras se generaron automáticamente con Cellpose-SAM a partir de la imagen de fluorescencia Hoechst emparejada; los TIFF de 16 bits se escalaron a PNG de 8 bits con percentiles 0,5–99,5. Las máscaras de confluencia no se incluyeron. No se documenta RLHF, DPO ni ninguna innovación técnica adicional (decodificación especulativa, attention lineal, etc.).

## Capacidades

- Segmentación de instancias de núcleos celulares en imágenes de microscopía de campo claro sin teñir, con una única clase (`nucleus`).
- Detección concurrente de cajas delimitadoras además de máscaras (cabeza box + mask).
- Producción de polígonos por instancia, aptos para recuento de núcleos y extracción de áreas/áreas de célula.
- Inferencia sobre imágenes de entrada a 640 px con el API estándar de `ultralytics` (`model.predict`).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de texto, audio o vídeo.
- No dispone de capacidad multilingüe (no es un modelo de lenguaje).

## Casos de uso

- Recuento automatizado de núcleos en cultivos celulares sin teñir: la salida por instancia permite contar objetos y agregar áreas, sustituyendo el conteo manual en experimentos de proliferación.
- Pretratamiento para estimación de confluencia: aunque el modelo no incluye máscaras de confluencia, las máscaras de núcleo sirven como paso previo para estimar ocupación celular.
- Punto de partida para fine-tuning con datos propios de laboratorio: al ser un baseline YOLO11s-seg entrenado desde COCO, puede ajustarse con anotaciones nuevas o etiquetas pseudo-generadas con Cellpose-SAM.
- Control de calidad en pipelines de bioimagen: detección de imágenes con núcleos mal segmentados o ausentes para marcarlas para revisión.
- Investigación en transferencia de dominio brightfield/fluorescencia: el modelo permite comparar cuánta señal de fluorescencia se puede recuperar en campo claro sin tinción.
- Benchmarking de segmentación de células: el `model-index` publica métricas oficiales que sirven como referencia reproducible para comparar nuevos modelos o hiperparámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validación del dataset `berkimren/cellanalyzer-brightfield-nuclei-yoloseg`:

| Métrica | Box | Mask |
|---|---|---|
| mAP@50 | 48,1 % | 32,7 % |
| mAP@50-95 | 19,9 % | 9,8 % |
| Precision | 61,7 % | 45,1 % |
| Recall | 30,0 % | 22,0 % |

Por clase (`nucleus`, validación):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| nucleus | 42,1 % | 53,4 % | 26,0 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para cuantizaciones específicas; el modelo es YOLO11s-seg (variante "small") y puede ejecutarse en GPU consumer de gama media con holgura.
- GPU recomendadas: no disponibles en la model card; dado el tamaño del modelo, una RTX 3060/4060 de 8 GB o superior es adecuada para inferencia.
- Cabe en GPU consumer: sí, en GPU con al menos 4–8 GB de VRAM (estimación basada en el tamaño de YOLO11s y la resolución de 640 px).
- Opciones de despliegue: `ultralytics` (Python, `model.predict`), exportación a ONNX/TensorRT/OpenVINO mediante `model.export(...)` de Ultralytics (no se publican artefactos exportados en el repo).
- Latencia y throughput estimados: no disponibles; dependen de la GPU y del backend de exportación.
- Tamaño del repositorio: 0,0 GB según la información de Hugging Face (pesos pequeños, no se indica el tamaño exacto de `best.pt`).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cellanalyzer-brightfield-nuclei-yolo11s-seg-640-v1 | YOLO11s-seg (detección + máscaras) | no disponible | 640 px | box mAP@50 48,1 %; mask mAP@50 32,7 % | AGPL-3.0 | Hugging Face, descargas 0 |
| Cellpose-SAM | Segmentación de células por instancia (SAM) | no disponible | nativa de 512 px | no disponible en la información | no disponible | Repositorio público independiente |
| YOLO11s-seg COCO (modelo base) | YOLO11s-seg | no disponible | 640 px | no disponible en la información | AGPL-3.0 (Ultralytics) | Ultralytics Hub |
| Otros modelos de segmentación de núcleos en brightfield | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tamaño de validación muy reducido (3 imágenes en validación, 8 en test sobre 57 totales): las métricas tienen alta varianza y no son extrapolables a otros laboratorios o condiciones de adquisición.
- Recall bajo (30,0 % box / 22,0 % mask): el modelo pierde muchos núcleos, especialmente en regiones densas o con bajo contraste, lo que infravalora recuentos reales.
- Las máscaras de entrenamiento son pseudoetiquetas generadas con Cellpose-SAM a partir de fluorescencia Hoechst, no anotaciones manuales: el modelo hereda los sesgos y errores de ese etiquetado.
- Clase única (`nucleus`): no segmenta membranas, citoplasma, confluencia ni otros orgánulos.
- Especializado en campo claro sin teñir; su rendimiento en fluorescencia, tinción histológica u otras modalidades no está documentado.
- Licencia AGPL-3.0 en los pesos por haber sido producidos con Ultralytics: cualquier uso comercial requiere licencia Enterprise de Ultralytics; los datos de entrenamiento son CC BY 4.0 y exigen atribución a sus autores (Balyasin et al., 2026).
- No se documentan sesgos por línea celular ni por condiciones de microscopio más allá de las cuatro líneas incluidas en el dataset.
- No se publican benchmarks comparativos ni evaluación en conjuntos externos; las métricas son solo las declaradas por el autor y no verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cellanalyzer-brightfield-nuclei-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/cellanalyzer-brightfield-nuclei-yoloseg
- DOI del dataset (Zenodo, CC BY 4.0): https://doi.org/10.5281/zenodo.24634230
- Página de entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/boyasiz-parlak-alan-mikroskopisinde-hucre-cek-yolo11s-seg
- Ultralytics YOLO (documentación de la librería): https://docs.ultralytics.com/ (no enlazada en la model card, referencia genérica de la librería `ultralytics`)
