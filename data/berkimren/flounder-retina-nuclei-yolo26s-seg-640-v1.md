# berkimren/flounder-retina-nuclei-yolo26s-seg-640-v1

## Resumen

flounder-retina-nuclei-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, especializado en la detección y segmentación de núcleos celulares en montajes completos de retina de lenguado (flounder) mediante microscopía confocal con tinción DAPI. El modelo resuelve la tarea de contabilizar y segmentar automáticamente núcleos en imágenes de tejido retiniano, una tarea tediosa y propensa a errores cuando se realiza manualmente en neurobiología.

Se trata de un modelo de una sola clase (cell nucleus) entrenado a partir de pesos preentrenados en COCO durante hasta 100 épocas a una resolución de 640 píxeles, sobre un conjunto de datos de 200 teselas de 512x512 píxeles con 6.937 polígonos. Su relevancia radica en que ofrece una línea base reproducible y ligera para pipelines de morfometría y conteo celular en investigación biológica, con resultados de validación notables (mAP@50 superior al 95 %).

El modelo se publica con licencia AGPL-3.0 y está pensado exclusivamente para uso de investigación, dado que el entrenamiento se realizó con la librería Ultralytics.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), red de segmentación de instancias basada en CNN de una etapa |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada de entrenamiento 640x640 px) |
| Tipos de cuantización | no disponible (pesos PyTorch `best.pt`; Ultralytics soporta cuantización INT8/FP16 en exportaciones pero no se declara) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`, librería `ultralytics`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Ultralytics YOLO26S-SEG, una red de segmentación de instancias de una sola etapa que combina un backbone tipo CSP, un cuello de agregación multiescala y una cabecera de segmentación que predice máscaras e instancias junto a las cajas delimitadoras. Se inicializó desde pesos preentrenados en COCO y se ajustó a una única clase ("cell nucleus") a resolución 640 píxeles durante hasta 100 épocas en una sola GPU.

Los datos provienen del conjunto berkimren/flounder-retina-nuclei-yoloseg (CC BY 4.0, DOI 10.5281/zenodo.23250454), compuesto por 200 teselas de 512x512 píxeles extruidas de 50 campos anotados de 1024x1024 píxeles con 6.602 núcleos, con 6.937 polígonos en total. El split se realizó por espécimen (128 / 44 / 28), y se excluyeron 272 fragmentos de borde muy pequeños. El entrenamiento se ejecutó en la plataforma EVREN. No se declara información sobre refinamiento por RLHF/DPO ni de técnicas de decodificación especulativa, dado que no aplican a un modelo de visión de segmentación.

## Capacidades

- Segmentación de instancias de núcleos celulares marcados con DAPI en imágenes de microscopía confocal de retina de lenguado.
- Detección de cajas delimitadoras simultánea a la predicción de máscaras por instancia.
- Clasificación de una única clase ("cell nucleus").
- Generación de máscaras poligonales utilizables para conteo y morfometría.
- Inferencia sobre imágenes individuales o por lotes vía la API de Ultralytics (`model.predict`).
- Exportación a distintos formatos soportados por Ultralytics (ONNX, TensorRT, etc.), aunque no verificada en la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al tratarse de un modelo exclusivamente visual.

## Casos de uso

- Conteo automatizado de núcleos en montajes de retina de lenguado: el modelo genera máscaras por instancia que permiten contar núcleos de forma reproducible en campos de microscopía DAPI, sustituyendo el conteo manual.
- Morfometría celular en neurobiología: las máscaras predicidas permiten medir área, perímetro y densidad de núcleos por campo, útiles para estudios de distribución retiniana.
- Análisis de densidad retiniana por regiones: al obtener cajas y máscaras por campo, puede agregarse la densidad nuclear a lo largo de la retina para comparar regiones.
- Pipeline de investigación reproducible: integrable mediante la API `ultralytics` en cuadernos de análisis y flujos de procesamiento por lotes de imágenes confocales.
- Validación de anotaciones manuales: el modelo puede usarse como referencia para detectar discrepancias entre anotaciones humanas y predicciones, agilizando la revisión de datasets.
- Herramienta didáctica en biología computacional: por su naturaleza ligera y de una sola etapa, sirve como ejemplo base para introducir pipelines de segmentación celular en docencia e investigación.
- Pre-anotación en nuevos conjuntos de retina: puede predecir máscaras como paso inicial para anotadores humanos antes de refinar los datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validación del dataset berkimren/flounder-retina-nuclei-yoloseg:

| Métrica | Caja (Box) | Máscara (Mask) |
|---|---|---|
| mAP@50 | 95.1 % | 95.3 % |
| mAP@50-95 | 52.4 % | 53.0 % |
| Precisión | 92.6 % | 93.2 % |
| Recall | 87.1 % | 87.3 % |

Resultado por clase:

| Clase | AP@50 | Precisión | Recall |
|---|---|---|---|
| cell nucleus | 95.1 % | 92.8 % | 87.1 % |

El model-index oficial reporta `box mAP@50 = 0.95099` y `box mAP@50-95 = 0.5244`. No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el autor indica que el entrenamiento se realizó en 1 GPU, pero no especifica VRAM. Para un modelo YOLO-S de segmentación a 640 px se puede esperar un consumo reducido (aproximadamente 1-2 GB en FP16 con lotes pequeños) como referencia orientativa, sin dato oficial.
- GPU recomendadas: no disponibles; al ser un modelo pequeño de una etapa, es apto para GPUs de consumo.
- Cabe en GPU de consumo: sí, al tratarse de una variante "S" de YOLO; no se detallan modelos concretos (RTX 4090, RTX 3060, etc. no especificados).
- Opciones de despliegue: `ultralytics` (Python), `huggingface_hub` para descarga de pesos, y exportaciones estándar de Ultralytics (ONNX/TensorRT, no verificadas en la model card). No se mencionan vLLM, llama.cpp ni Ollama (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se declaran alternativas dentro de la model card ni del repositorio.

| Modelo | Parámetros | Contexto/resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flounder-retina-nuclei-yolo26s-seg-640-v1 | no disponible | 640 px | mAP@50 95.1 % (box) / 95.3 % (mask) | AGPL-3.0 | Hugging Face |
| Alternativas de segmentación celular | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para núcleos en retina de lenguado con tinción DAPI y microscopía confocal; no se ha validado en otras especies, tejidos, tinciones o modalidades de imagen.
- Solo detecta una clase ("cell nucleus"); no distingue tipos celulares ni estados.
- El conjunto de entrenamiento es pequeño (200 teselas, 6.937 polígonos) y está restringido a un único espécimen por split; puede tener problemas de generalización a nuevas muestras o equipos.
- Riesgo de alucinación: como todo detector visual, puede generar falsos positivos y segmentaciones erróneas en artefactos de imagen, bordes de campo o núcleos solapados; el recall de validación (87.1 %) implica que aproximadamente uno de cada ocho núcleos puede quedar sin detectar.
- Restricciones de licencia: los pesos son AGPL-3.0 por haberse generado con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Usatov y Pushchin, 2026, Zenodo DOI 10.5281/zenodo.23250454).
- El autor indica explícitamente "Research use only" para el conjunto de datos.
- No se proporcionan datos de cuantización, latencia, VRAM exacta ni parámetros totales, lo que dificulta el dimensionamiento para producción.
- Los resultados de validación están declarados por el autor y marcados como no verificados en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/flounder-retina-nuclei-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/flounder-retina-nuclei-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.23250454
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/pisi-baligi-retinasinda-hucre-cekirdegi-bolut-yolo26s-seg
