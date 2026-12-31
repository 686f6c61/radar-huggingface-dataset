# MohsinElis/patch-mfft-tampering-checkpoints

## Resumen

Patch-MFFT y TriaLoc son dos familias de modelos de visión por computador orientadas a la forense de imágenes, desarrolladas por MohsinElis y publicadas junto al código y los resultados de un artículo en revisión. El repositorio aloja los checkpoints entrenados, las predicciones por imagen, los ficheros del corpus y los resultados derivados de dos estudios experimentales. La tarea que resuelven es triple: clasificar una imagen como auténtica, completamente generada por IA o editada localmente, y en este último caso localizar los píxeles manipulados mediante una máscara.

El modelo Patch-MFFT se publica en tres escalas (Tiny, Base y Large) entrenadas sobre un corpus de 60.000 imágenes, mientras que TriaLoc se evalúa en un segundo corpus de 59.998 imágenes a 384 px y 640 px, con y sin bandas de Fourier. La motivación central del trabajo es medir hasta qué punto el rendimiento observado depende de atajos (shortcut learning) presentes en las colecciones de entrenamiento en lugar de las señales reales de edición, un problema crítico en detección de manipulaciones. El repositorio tiene un tamaño de 259,5 GB, incluye pesos en formato PyTorch (`.pt`) y se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Patch-MFFT (red de parches con transformada rápida de Fourier, FFT) y TriaLoc; redes neuronales en PyTorch, detalles exactos no disponibles |
| Parámetros totales | No disponible (tres escalas: Tiny, Base y Large) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a 384 px y 640 px en TriaLoc) |
| Tipos de cuantización | No disponible (pesos en punto flotante PyTorch; no se documenta cuantización) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints PyTorch: `best.pt`, `last.pt`) |

## Arquitectura y entrenamiento

El repositorio incluye dos arquitecturas. Patch-MFFT combina procesamiento por parches con la transformada rápida de Fourier, lo que permite capturar artefactos espectrales asociados a la generación por IA y a la manipulación local. Se entrenaron versiones Tiny, Base y Large con varias semillas, junto a nueve modelos de referencia (baselines) y diez ablaciones, sobre el Corpus A (60.000 imágenes) con cuatro fuentes retenidas para evaluación (held-out). TriaLoc se diseña mediante una búsqueda de hiperparámetros evaluada solo en la partición de validación y se entrena después sobre el Corpus B (59.998 imágenes), en configuraciones a 384 px, con bandas de Fourier añadidas y a 640 px, cada una con semillas 42, 123 y 456.

La innovación metodológica del trabajo es el análisis de shortcut learning: se incluía una sonda (probe) sobre espectros para comprobar si las predicciones se apoyan en señales del conjunto de entrenamiento más que en la edición en sí. El repo alberga ese material en `data_v3/audit_v3.json` y `spectra_v3.npz`, y además los resultados de los localizadores TruFor y PSCC-Net ejecutados con su código y pesos oficiales. El entrenamiento se selecciona por macro-F1 en validación (`val_macro_f1`). No se especifican detalles sobre composición detallada del dataset, número de tokens (no aplica) ni uso de RLHF/DPO.

## Capacidades

- Clasificación de imágenes en tres clases: auténtica, completamente generada por IA y editada localmente.
- Localización de la zona manipulada mediante máscaras de píxeles (detección de inpainting y edición local).
- Detección de imágenes generadas por IA, con atención explícita a artefactos espectrales vía FFT.
- Evaluación robusta frente a degradaciones: el repositorio incluye conjuntos de prueba con JPEG, desenfoque, ruido y reescalado.
- Comparación con localizadores publicados (TruFor, PSCC-Net) y análisis de dependencia de atajos del corpus (shortcut probe).
- Reproducibilidad completa: `analysis/reproduce.py` recompone todas las tablas y figuras del artículo desde las predicciones por imagen, sin GPU.
- No tiene capacidades de generación de texto, tool calling, agentes ni multilingües: es un modelo exclusivamente de visión y clasificación de imágenes.

## Casos de uso

- Verificación de autenticidad en medios de comunicación: comprobar si una imagen editorial es original antes de publicarla, con salida de máscara que señala la zona retocada para revisión humana.
- Moderación de contenido en redes sociales: filtrar imágenes completamente generadas por IA o editadas localmente a escala masiva; la triple clase permite enrutar cada imagen a la cola de revisión adecuada.
- Peritaje forense visual: aportar una máscara de píxeles manipulados a un informe pericial; dispone de evaluación específica con conjuntos degradados (JPEG, ruido, reescalado) que aproxima condiciones reales de compresión.
- Detección de fraude documental o en seguros: localizar alteraciones locales en fotografías de siniestros o recibos, usando la capacidad de las bandas de Fourier para detectar inpainting.
- Investigación en detección de manipulaciones: reproducir los experimentos del artículo y usar el corpus y los checkpoints como línea base frente a TruFor y PSCC-Net con datos de evaluación auditados.
- Auditoría de datasets de entrenamiento: la sonda de shortcut learning del repo permite analizar si un modelo de detección aprende sesgos de colección antes de desplegarlo en producción.
- Control de autenticidad en plataformas de contenido generado: combinar la clasificación de tres clases con la máscara para separar material puramente sintético de material editado en un pipeline de ingesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. El repositorio almacena las métricas completas (`metrics/metrics.csv` por época, `results.json`, `analysis/analysis.json`, intervalos de confianza en `auc_ci.json` y `area_ci.json`) y el script que recomputa las tablas del artículo, pero los valores concretos no se incluyen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; dependiente de la escala (Tiny, Base, Large) y de la resolución de entrada (384 px o 640 px en TriaLoc).
- GPU recomendadas: no disponible; PyTorch estándar, soporte CUDA en GPU como A100, H100 o RTX 4090 previsible pero no documentado.
- ¿Cabe en GPU de consumo?: no confirmado; las variantes Tiny/Base probablemente sí, pero no hay estimaciones publicadas.
- Opciones de despliegue: carga directa con `torch.load` mediante `huggingface_hub.hf_hub_download` (ejemplo en la model card); no se documentan exportaciones a ONNX, TensorRT, vLLM ni Ollama.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio completo ocupa 259,5 GB, pero se puede descargar únicamente el checkpoint deseado para reducir uso.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Licencia | Notas |
|---|---|---|---|---|
| Patch-MFFT / TriaLoc | Clasificación + localización de edición | No disponible (Tiny/Base/Large) | MIT | Repo con pesos, predicciones y auditoría de atajos |
| TruFor | Localización de manipulación (forense) | No disponible | Licencia del autor (no redistribuida) | Evaluado en el propio repo como referencia |
| PSCC-Net | Localización de manipulación | No disponible | Licencia del autor (no redistribuida) | Evaluado en el propio repo como referencia |

No se dispone de tablas numéricas de comparación en la información proporcionada; la comparativa de resultados frente a TruFor y PSCC-Net está en `data_v3/results/` del repositorio, pero sus valores no se citan en la model card.

## Limitaciones y advertencias

- El propio artículo demuestra que parte del rendimiento medido depende de señales de las colecciones de entrenamiento (shortcut learning); los resultados pueden degradarse en imágenes fuera de la distribución del corpus.
- El repositorio no redistribuye las imágenes originales (CASIA v2.0, DEFACTO, SAGI-D, COCO 2017, Places365, OpenImages, CocoGlide y colecciones de imágenes generadas), que mantienen sus propios términos; reproducir el entrenamiento exige obtener esos datasets por separado.
- El artículo está en revisión y no hay referencia bibliográfica publicada ni resultados formales consolidados.
- No hay modelo card con métricas, detalles de arquitectura ni instrucciones de uso en producción más allá del ejemplo de carga.
- Licencia MIT del repositorio; las dependencias de terceros (TruFor, PSCC-Net y datasets) quedan fuera de esa licencia y deben revisarse aparte.
- Es un modelo solo de visión; no sirve para texto, agentes ni tareas multilingües.
- Repositorio de 259,5 GB: descargar el repo completo es costoso; conviene seleccionar ficheros concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MohsinElis/patch-mfft-tampering-checkpoints
- Código y pipelines: https://github.com/MIHMahmudEli/patch-mfft-trialoc
- Script de reproducción: https://github.com/MIHMahmudEli/patch-mfft-trialoc (comando `python analysis/reproduce.py`)
- Definición de Patch-MFFT: `model/patch_mfft.py` en el repo de código
- Baselines: `first_study/pipeline_v2.py` en el repo de código
- Definición de TriaLoc: `pilot/pilot_jobs.py` en el repo de código
