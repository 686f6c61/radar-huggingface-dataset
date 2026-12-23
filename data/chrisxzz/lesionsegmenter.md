# ChrisXzZ/LesionSegmenter

## Resumen

LesionSegmenter es un checkpoint de nnUNet v2 publicado por el usuario ChrisXzZ en Hugging Face, orientado a la segmentación automática de lesiones multiórgano en volúmenes de tomografía computarizada (CT) abdominal. El modelo segmenta tanto órganos sanos (hígado, páncreas, riñón izquierdo y derecho, colon) como lesiones en esos mismos órganos, a partir de ficheros NIfTI tridimensionales (`.nii.gz`).

El repositorio tiene un tamaño de 42,2 GB, lo que es coherente con un ensemble de checkpoints nnUNet v2 en precisión completa. La model card describe el entrenamiento sobre un dataset multicéntrico a gran escala con máscaras anotadas por expertos, aunque no detalla el número de volúmenes, la composición exacta ni los resultados de validación.

Su relevancia es acotada: se trata de un modelo de nicho para investigación en imagen médica, con muy poca tracción en la plataforma (0 descargas, 1 like) y una licencia restrictiva CC BY-NC-ND 4.0 que impide uso comercial y obras derivadas. No es un modelo de lenguaje ni un modelo multimodal general, sino una herramienta de segmentación 3D específica de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnUNet v2 (red neuronal convolucional 3D tipo U-Net con configuración autoadaptativa de nnUNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint nnUNet v2 en precisión completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen; la model card está en inglés) |
| Licencia | cc-by-nc-nd-4.0 |
| Formato de pesos | checkpoint nnUNet v2 (estructura de directorios `nnUNet_eval/Dataset1357/`), entrada y salida en NIfTI `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue el framework nnUNet v2 del DKFZ (División de Informática Médica del Centro Alemán de Investigación Oncológica). nnUNet v2 es un pipeline de segmentación que determina automáticamente la configuración de la red (resolución, profundidad, tamaño de parche, augmentación) a partir de las propiedades del dataset, y entrena un ensemble de redes U-Net 3D con conexiones residuales y normalización por instancia. El repositorio incluye scripts `inference.sh` y `post_process.sh` que orquestan la inferencia y el posprocesado a formato BDMAP.

Según la model card, el entrenamiento se realizó sobre un dataset multicéntrico de CT abdominales con máscaras de lesión anotadas por expertos en hígado, páncreas, riñón y colon. No se especifica el número de volúmenes, la resolución espacial, el espaciado de vóxel, la estrategia de validación cruzada, ni si hubo aumentación adicional más allá de la estándar de nnUNet. Tampoco se documenta ninguna innovación técnica más allá del propio pipeline nnUNet v2. El identificador de dataset `Dataset1357` sugiere un entrenamiento personalizado fuera del conjunto de datasets públicos de nnUNet.

## Capacidades

- Segmentación 3D de órganos abdominales: hígado, páncreas, riñón izquierdo, riñón derecho y colon.
- Segmentación de lesiones en esos mismos órganos: `liver_lesion`, `colon_leison` (sic, errata en la model card), `kidney_lesion`, `pancreatic_lesion`.
- Generación de máscaras combinadas (`combined_labels.nii.gz`) y máscaras por estructura en formato BDMAP.
- Procesamiento de volúmenes CT completos en formato NIfTI (`.nii.gz`), no de imágenes 2D sueltas.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de capacidades de visión general fuera del dominio CT abdominal.

## Casos de uso

- Investigación en segmentación de lesiones abdominales: el modelo permite obtener máscaras de referencia automáticas sobre cohortes de CT para estudios retrospectivos, siempre que el uso sea no comercial y sin obras derivadas según la licencia.
- Preanotación para revisión por radiólogos: generar propuestas iniciales de contorno de órganos y lesiones que el especialista corrige, reduciendo el tiempo de delineación manual en volúmenes 3D.
- Control de calidad de datasets: ejecutar el modelo sobre CT de un estudio para detectar volúmenes con anotaciones anómalas comparando las máscaras del modelo con las del dataset.
- Análisis volumétrico de lesiones hepáticas o pancreáticas: extraer volúmenes de lesión por órgano a partir de las máscaras generadas para cuantificar carga tumoral en series longitudinales.
- Reproducción de pipelines nnUNet v2: el repositorio incluye scripts de inferencia y posprocesado que sirven como plantilla para desplegar otros modelos nnUNet en el mismo entorno (Linux, CUDA 12.8, driver 570.124.05).
- Docencia y formación en imagen médica computacional: usar los CT de ejemplo incluidos en `nnUNet_eval/Dataset1357/imagesTs/` para demostrar el flujo completo de inferencia y posprocesado a formato BDMAP.
- Benchmarking interno de segmentación: comparar las máscaras del modelo con anotaciones propias en un subconjunto de CT para evaluar su viabilidad antes de adoptarlo en un proyecto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de validación (Dice, HD95, sensibilidad por órgano o por lesión) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 42,2 GB, lo que sugiere un ensemble de checkpoints nnUNet v2 en precisión completa; la VRAM necesaria depende de la configuración de parche y del número de folds cargados simultáneamente.
- GPU recomendadas: no se especifican modelos concretos. La model card exige NVIDIA GPU con driver 570.124.05 y CUDA 12.8 como mínimo.
- Compatibilidad con GPU de consumo: no confirmada. Los ensembles nnUNet 3D con parches grandes suelen requerir más de 16 GB de VRAM; no hay datos para confirmar si cabe en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: el flujo documentado es nnUNet v2 nativo sobre Linux con conda (Python 3.10), mediante `inference.sh` y `post_process.sh`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Órganos/lesiones | Licencia | Disponibilidad |
|---|---|---|---|---|
| LesionSegmenter (ChrisXzZ) | nnUNet v2, CT abdominal 3D | Hígado, páncreas, riñones, colon y lesiones en ellos | CC BY-NC-ND 4.0 | Hugging Face, 0 descargas |
| nnUNet v2 (MIC-DKFZ) | Framework genérico de segmentación | Depende del dataset entrenado | Apache 2.0 (código) | GitHub, ampliamente usado |
| TotalSegmentator | Segmentación multiórgano CT | >100 estructuras anatómicas (sin lesiones) | Apache 2.0 (código) / CC BY 4.0 (pesos según versión) | Amplia adopción |
| Modelos de la familia nnUNet en datasets públicos (p. ej. Task03 Liver) | nnUNet v2 | Hígado y tumor hepático | Variable según dataset | Medical Segmentation Decathlon |

No se dispone de comparaciones de rendimiento publicadas entre LesionSegmenter y estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-ND 4.0: prohíbe uso comercial y obras derivadas. Cualquier aplicación clínica, producto o servicio que genere ingresos queda excluida sin permiso explícito del autor.
- Tracción mínima: 0 descargas y 1 like en el momento de la consulta; no hay evidencia de validación externa ni de uso en producción.
- Ausencia de métricas: no se publican Dice, HD95, sensibilidad ni especificidad por órgano o lesión, lo que impide evaluar su calidad clínica.
- Sin datos de entrenamiento: no se documenta el número de volúmenes, la distribución por centro, el balance de clases ni el protocolo de validación; el riesgo de sesgo por centro o por fabricante de escáner es desconocido.
- Riesgo de alucinación en el sentido de falsos positivos/negativos en la segmentación: sin métricas publicadas no es posible acotar la tasa de error, especialmente en lesiones pequeñas.
- Dependencia estricta del entorno: requiere Linux, Python 3.10, CUDA 12.8 y driver NVIDIA 570.124.05 o superior; no hay soporte documentado para CPU ni para otros sistemas operativos.
- Nomenclatura de salida con errata: la model card escribe `colon_leison` en lugar de `colon_lesion` en las rutas de salida, lo que puede romper pipelines que esperen el nombre correcto.
- Restricción de formato de entrada: los CT deben ser volúmenes 3D en `.nii.gz` con sufijo `_0000.nii.gz`; no se documenta soporte para DICOM directo ni para imágenes 2D.
- Modelo de dominio muy específico: no es un modelo de propósito general; no debe evaluarse con criterios de modelos de lenguaje o multimodales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ChrisXzZ/LesionSegmenter
- nnUNet v2 (repositorio oficial del framework): https://github.com/MIC-DKFZ/nnUNet
- Documentación de nnUNet v2 (referenciada implícitamente por el repositorio): https://github.com/MIC-DKFZ/nnUNet/blob/master/documentation/README.md
