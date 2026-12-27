# MohsinElis/patch-mfft-trialoc

## Resumen

Patch-MFFT y TriaLoc es un conjunto de checkpoints de investigación publicados por MohsinElis (repositorio `MohsinElis/patch-mfft-trialoc`) para detección y localización de manipulación en imágenes. El modelo clasifica una imagen en tres clases (auténtica, completamente generada por IA o editada localmente) y, en el caso de edición local, devuelve una máscara con los píxeles modificados. El trabajo estudia explícitamente hasta qué punto el rendimiento medido depende de atajos (shortcut learning) presentes en las colecciones de entrenamiento y no de la edición en sí misma.

Técnicamente combina dos propuestas: Patch-MFFT, una familia de clasificadores de parches con transformada de Fourier (versiones Tiny, Base y Large) evaluada sobre el Corpus A (60.000 imágenes, 34 ejecuciones), y TriaLoc, un localizador de ediciones entrenado y evaluado sobre el Corpus B (59.998 imágenes) a 384 px y 640 px, con y sin bandas de Fourier. Se incluyen además nueve líneas base, diez ablaciones y cuatro fuentes mantenidas fuera del entrenamiento (`logo_holdout_*`) para medir la generalización.

Es relevante porque publica no solo pesos, sino también predicciones por imagen, manifiestos, auditorías del probe de atajos, espectros y resultados de localizadores externos (TruFor y PSCC-Net), lo que permite reproducir todas las tablas y figuras del artículo sin GPU. El repositorio ocupa 8,5 GB y el artículo asociado está en revisión, por lo que no hay cita publicada ni resultados de benchmarks en el material disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Patch-MFFT (clasificador por parches con transformada de Fourier) y TriaLoc (localizador de ediciones); definiciones en `model/patch_mfft.py`, `pilot/pilot_jobs.py` y `first_study/pipeline_v2.py` |
| Parametros totales | no disponible (variantes Tiny, Base y Large de Patch-MFFT; sin recuento publicado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada de TriaLoc: 384 px y 640 px) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch `best.pt`/`last.pt`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de imagen; no aplica texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`torch.load`, diccionario con claves `model`, `epoch`, `val_macro_f1`); predicciones en `.npz`; manifiestos en `.csv` y `.json` |

## Arquitectura y entrenamiento

Patch-MFFT analiza la imagen por parches y utiliza características espectrales (transformada de Fourier, MFFT) para decidir si la imagen es auténtica, completamente sintética o editada de forma local. Se entrenaron tres tamaños (Tiny, Base y Large) con varias semillas sobre el Corpus A (60.000 imágenes) dentro del primer estudio (`runs_v2/`), que también incluye nueve líneas base, diez ablaciones y cuatro fuentes excluidas del entrenamiento (`logo_holdout_*`) para medir la fuga de pistas del corpus.

TriaLoc es el localizador de ediciones: predice una máscara por píxel de la región editada. Su búsqueda de diseño se documenta en `runs_pilot/` (evaluada solo sobre validación) y su evaluación final en `runs_v3/` sobre el Corpus B (59.998 imágenes) en tres configuraciones: TriaLoc a 384 px (`s3_encoder_*`), TriaLoc con bandas de Fourier (`s3_bands_*`) y TriaLoc a 640 px (`s3_encoder640_*`), cada una con semillas 42, 123 y 456. El estudio incluye conjuntos de test degradados (JPEG, blur, ruido y reescalado), predicciones de TruFor y PSCC-Net como localizadores de referencia, y un `audit_v3.json` con un probe de atajos y espectros en `spectra_v3.npz`. No se detalla en la información disponible el número de tokens, la composición exacta del dataset, ni si se empleó RLHF o DPO (no tiene sentido en una tarea de visión de este tipo, pero no está documentado).

## Capacidades

- Clasificación de imágenes en tres clases: auténtica, completamente generada por IA y editada localmente.
- Localización de edición por píxel: devuelve máscara con métricas de intersección, unión y área (`inter`, `union`, `mask_area` en las predicciones).
- Detección de inpainting y de manipulación local (`inpainting-detection`, `image-manipulation-detection`).
- Detección de imágenes generadas por IA (`ai-generated-image-detection`).
- Análisis en el dominio de la frecuencia mediante transformada de Fourier (etiqueta `fourier-transform`, bandas de Fourier en TriaLoc).
- Evaluación de robustez frente a degradaciones: JPEG, desenfoque, ruido y reescalado (conjuntos `predictions_test_<jpeg|blur|noise|rescale>_*.npz`).
- Soporte de tool calling, agentes, multi-step reasoning y capacidades multilingües: no disponible (el modelo es de imagen; no se documentan).
- Modo de razonamiento explícito con etiquetas think: no disponible.
- Auditoría de atajos: el paso de auditoría permite comprobar si las decisiones dependen de pistas del corpus (`audit_v3.json`, `spectra_v3.npz`).

## Casos de uso

- Verificación de autenticidad en redacciones y agencias de prensa: clasificar imágenes recibidas de terceros en auténtica, generada o editada y señalar visualmente la zona modificada mediante la máscara de TriaLoc.
- Detección de inpainting en comercio electrónico y catálogos: localizar retoques locales sobre fotografías de producto antes de su publicación para cumplir políticas de transparencia.
- Moderación de contenido en plataformas: usar la salida de tres clases como primer filtro (todo auténtico, todo sintético o edición parcial) y enviar a revisión humana solo la clase editada con su máscara.
- Análisis forense de documentos y evidencias: localizar regiones manipuladas en capturas y fotografías aportadas como prueba, con métricas IoU y área de máscara registradas por imagen.
- Investigación en seguridad de modelos generativos: evaluar cómo se degrada la detección bajo compresión JPEG, ruido o reescalado usando los conjuntos de test degradados publicados.
- Detección de logos y marcas alterados: los conjuntos `logo_holdout_*` permiten medir la generalización a fuentes no vistas, útil en protección de marca.
- Auditoría de sesgo de benchmark: el probe de atajos y los espectros permiten comprobar si un detector de manipulación está aprendiendo del contenido del corpus en lugar de la edición.
- Reproducción de resultados: `python analysis/reproduce.py` verifica hashes y recalcula todas las tablas y figuras del artículo sin GPU, útil para revisión por pares y replicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio sí contiene los datos necesarios para calcularlos: registros por época (`metrics/metrics.csv`), métricas almacenadas (`results.json`), predicciones por imagen (`test_predictions.npz`, `predictions_val.npz`, `predictions_test.npz`, `predictions_extra.npz`), intervalos de confianza de AUC y de área (`auc_ci.json`, `area_ci.json`) y las tablas LaTeX del artículo en `analysis/tables/`. El checkpoint guarda `val_macro_f1` como criterio de selección, pero no se indica su valor en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en los datos provided. El repositorio pesa 8,5 GB con decenas de checkpoints (34 ejecuciones del primer estudio, ejecuciones piloto y tres configuraciones de TriaLoc con tres semillas cada una); el tamaño aproximado por checkpoint es de decenas a cientos de MB, pero no se publica el recuento de parámetros.
- GPU recomendadas: no disponible. Inferencia en CPU posible con `torch.load(..., map_location="cpu")`; el propio autor indica que la reproducción de tablas y figuras no requiere GPU ni tokens.
- Encaje en GPU de consumo: probable pero no confirmado, al no conocerse parámetros totales ni resolución exacta de toda la red.
- Opciones de despliegue: no hay conversión a GGUF, ONNX ni TensorRT publicada; el uso previsto es PyTorch con las definiciones de red del repositorio de código (`github.com/MIHMahmudEli/patch-mfft-trialoc`). vLLM, llama.cpp, Ollama y TGI no son aplicables a un modelo de clasificación de imagen.
- Latencia y throughput: no disponible.
- Almacenamiento: unos 8,5 GB para el repositorio completo; solo el checkpoint necesario con `hf_hub_download` (no hace falta descargar el conjunto).

## Comparativa con modelos similares

| Modelo | Tipo | Params | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Patch-MFFT / TriaLoc | Clasificación y localización de manipulación | no disponible | no disponible (384 px y 640 px en TriaLoc) | Resultados no publicados; predicciones y métricas en el repo | MIT | HF `MohsinElis/patch-mfft-trialoc` + GitHub |
| TruFor | Localización de manipulación | no disponible | no disponible | Usado como referencia en el Corpus B; resultados en `data_v3/trufor/` | Licencia de sus autores | Código y pesos oficiales |
| PSCC-Net | Localización de manipulación | no disponible | no disponible | Usado como referencia en el Corpus B; resultados en `data_v3/pscc/` | Licencia de sus autores | Código y pesos oficiales |
| Resto de baselines del artículo (9) | Clasificación de manipulación | no disponible | no disponible | Ejecuciones `bl_*` en `runs_v2/` | no disponible | Código del repo del autor |

## Limitaciones y advertencias

- Repositorio de artefactos de investigación, no producto: el README lo describe como material de experimentos de un artículo aún en revisión; no hay model card de inferencia, API ni versionado de pesos.
- Riesgo documentado de shortcut learning: el propio trabajo mide cuánto del rendimiento procede de pistas del corpus de entrenamiento; los resultados de clasificación deben interpretarse con esa advertencia.
- Sin datos de rendimiento publicados en el repositorio: cualquier número de precisión, AUC o IoU debe recalcularse a partir de las predicciones.
- Idiomas y datos no documentados en la información disponible: no se indica la composición exacta de los corpus ni los criterios de exclusión más allá de `rejected_v3.json`.
- Las imágenes de entrenamiento no se redistribuyen: provienen de CASIA v2.0, DEFACTO, SAGI-D, COCO 2017, Places365, OpenImages, CocoGlide y colecciones de imágenes generadas, cada una bajo sus propios términos. La licencia MIT del repositorio no cubre esas imágenes ni los pesos de TruFor y PSCC-Net.
- Licencia MIT para los pesos, pero sin declaración explícita de uso comercial permitido más allá del texto de la licencia; falta la cita del artículo hasta su publicación.
- Los conjuntos de test incluyen versiones degradadas (JPEG, blur, ruido, reescalado): conviene verificar el rendimiento en la degradación real del despliegue objetivo y no solo en el test limpio.
- Número de descargas y de likes igual a cero: no hay señales de uso comunitario ni validación independiente de los checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/MohsinElis/patch-mfft-trialoc
- Repositorio de código, pipelines y análisis: https://github.com/MIHMahmudEli/patch-mfft-trialoc
- Reproducción de resultados (sin GPU): comando `python analysis/reproduce.py` del repositorio de código
- Checkpoint de ejemplo: `runs_v3/s3_encoder_s42/checkpoints/best.pt` en el repositorio de Hugging Face
- Artículo: en revisión (referencia pendiente de añadir por el autor)
- Datasets citados, no redistribuidos: CASIA v2.0, DEFACTO, SAGI-D, COCO 2017, Places365, OpenImages, CocoGlide
- Localizadores de referencia: TruFor y PSCC-Net, con su código y pesos oficiales bajo las licencias de sus autores
