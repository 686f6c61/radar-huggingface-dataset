# HINA-Research/CT-Phase-Completion

## Resumen

CT Phase Completion es un modelo de síntesis de imágenes médicas desarrollado por HINA-Research que genera volúmenes de tomografía computarizada (TC) abdominal con contraste a partir de un TC sin contraste. El modelo predice la fase arterial (A), venosa (V) o de fase retardada (D) mediante un U-Net 3D que estima la mejora de contraste en ocho canales de Haar, fusiona características del NCCT en su decodificador y suma la mejora reconstruida a la entrada. Cada fase dispone de su propio checkpoint entrenado con 68.500 actualizaciones.

El modelo resuelve un problema clínico relevante: la adquisición de contraste intravenoso conlleva riesgos de reacción alérgica y nefrotoxicidad, además de costes y tiempo adicionales. La capacidad de sintetizar una fase de contraste a partir de un NCCT ya adquirido permitiría reducir exploraciones adicionales, aunque el propio autor lo posiciona explícitamente como una predicción de investigación, no como un sustituto diagnóstico.

Técnicamente se trata de un modelo image-to-image 3D en PyTorch con un repositorio de 24,8 GB que incluye los tres checkpoints, datos de resultados por registro y scripts de reproducción. La inferencia opera sobre parches solapados de 64 × 256 × 256 en FP32 con ventana de Hann, devuelve un volumen NIfTI en unidades Hounsfield sobre la rejilla de entrada y espera una matriz axial de 512 × 512 tras reorientación a LAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D con predicción en 8 canales de Haar y fusión de características NCCT en el decodificador |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; parches de 64 × 256 × 256 vóxeles) |
| Tipos de cuantizacion | no disponible (inferencia en FP32) |
| Idiomas soportados | en (metadatos y documentación) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (.pt) con digests SHA-256 en CHECKPOINTS.json; salida en NIfTI |

## Arquitectura y entrenamiento

El modelo es un U-Net 3D que predice la mejora de contraste en ocho canales de Haar en lugar de generar directamente el volumen con contraste. Las características del NCCT se fusionan en el decodificador y la mejora reconstruida se suma al volumen de entrada, de modo que la salida conserva la anatomía del estudio original y añade únicamente la componente de realce. Cada fase (arterial, venosa, retardada) tiene un checkpoint independiente entrenado con 68.500 actualizaciones. La inferencia evalúa parches solapados de 64 × 256 × 256 en FP32, los combina con ventana de Hann y restaura la orientación original de la entrada.

El entrenamiento se realizó sobre el dataset HINA-CT (curación v0.3), cuyo acceso es controlado y requiere solicitud. La documentación pública describe el linaje desde la inicialización y las recetas de la etapa final mediante planes A, V y D y estados de continuación, e incluye recetas de referencia para Pix2Pix, 3D U-Net, cWDM y una configuración SMILE proporcionada por el autor. No se detalla en la información disponible el número total de tokens ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente en este tipo de modelos).

## Capacidades

- Síntesis de fase arterial, venosa o retardada de TC abdominal a partir de un NCCT, con checkpoint específico por fase.
- Predicción de realce de contraste en unidades Hounsfield sobre la rejilla del estudio de entrada.
- Procesamiento de volúmenes 3D completos mediante parches solapados con mezcla por ventana de Hann.
- Salida en formato NIfTI con orientación restaurada a la entrada (reorientación a LAI, matriz axial 512 × 512).
- Evaluación integrada con métricas PSNR, 3D-SSIM, Dice20, Recall20, Precision20 y AP75.
- Soporte de ejecución en CPU para la reproducción de tablas de resultados y en GPU (CUDA) para la inferencia.
- No dispone de tool calling, capacidades de agente, modo de razonamiento ni procesamiento de lenguaje natural.

## Casos de uso

- Investigación en reducción de contraste: evaluar si un NCCT existente contiene información suficiente para predecir la fase arterial y evitar una adquisición adicional en estudios retrospectivos.
- Aumento de datos para entrenamiento: generar volúmenes con contraste sintético para aumentar cohortes de investigación en segmentación de órganos y lesiones, usando los checkpoints A, V o D según la fase objetivo.
- Validación de pipelines de imagen médica: emplear los scripts de reproducción y las métricas integradas para verificar la coherencia de un pipeline de preprocesamiento y evaluación sobre volúmenes CT.
- Estudio de realce diferencial por fase: comparar las predicciones arterial, venosa y retardada sobre el mismo NCCT para analizar qué estructuras captan contraste en cada fase, con fines docentes o de investigación anatómica.
- Benchmarking de métodos de síntesis de imagen médica: usar las recetas de referencia (Pix2Pix, 3D U-Net, cWDM, SMILE) y los rosters de test congelados para comparar nuevos métodos bajo el mismo protocolo de evaluación.
- Análisis de generalización entre cohortes: evaluar el modelo sobre cohortes externas como UCSF-RMaC y C4KC-KiTS con el preprocesamiento de soporte común incluido, para estudiar la transferibilidad del realce sintetizado.
- Reproducibilidad de resultados: ejecutar `reproduce.py` y `reproduce_downstream.py` en CPU para verificar las tablas publicadas con los datos por registro incluidos en el repositorio.

## Benchmarks y rendimiento

Resultados en test interno (medias ponderadas por grupo de NCCT):

| Test interno | Registros / grupos NCCT | PSNR (dB) | 3D-SSIM | Dice20 | AP75 |
|---|---:|---:|---:|---:|---:|
| Arterial | 54 / 50 | 33,41 | 0,922 | 0,737 | 0,641 |
| Venoso | 43 / 40 | 34,21 | 0,929 | 0,903 | 0,738 |
| Retardado | 49 / 45 | 35,68 | 0,939 | 0,883 | 0,707 |

Cohortes externas (arterial, campo de visión común):

| Cohorte | Registros | PSNR (dB) |
|---|---:|---:|
| UCSF-RMaC | 80 | 22,12 |
| C4KC-KiTS | 91 | 25,83 |

Registro individual de test (TEST-A / R0001, reproducido el 8 de diciembre de 2026 en NVIDIA T4):

| Registro | PSNR (dB) | 3D-SSIM | Dice20 | Recall20 | Precision20 | AP75 |
|---|---:|---:|---:|---:|---:|---:|
| TEST-A / R0001 | 33,260805 | 0,927699 | 0,565187 | 0,539627 | 0,593288 | 0,296824 |

La caída de PSNR en cohortes externas (22,12 y 25,83 dB frente a 33,41 dB en test interno) indica una generalización limitada fuera de la distribución de HINA-CT.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la inferencia opera en FP32 sobre parches de 64 × 256 × 256, lo que requiere una GPU con memoria suficiente para el U-Net 3D y el volumen de trabajo. El repositorio ocupa 24,8 GB, principalmente por los tres checkpoints.
- GPU recomendadas: el autor verificó la inferencia en una NVIDIA T4; por el tamaño del modelo y el procesamiento 3D en FP32, se recomiendan GPU con al menos 16 GB de VRAM (T4, RTX 4090, A100, H100) para volúmenes completos.
- GPU de consumo: probablemente viable en RTX 4090 y GPUs con 16 GB o más, aunque no se especifica el consumo exacto de VRAM.
- Despliegue: paquete Python propio (`python -m hina_v2`) con PyTorch 2.11.0 y CUDA 12.8; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo). Los scripts de reproducción de tablas funcionan en CPU con NumPy 2.5.2 y Python 3.13.
- Latencia y throughput: no disponible. La evaluación por lotes se plantea mediante arrays de Slurm (`discovery/evaluate.sbatch`) con una tarea por registro.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Contexto / parches | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CT Phase Completion (HINA) | U-Net 3D, 8 canales Haar | Síntesis de fase con contraste desde NCCT | Parches 64 × 256 × 256 | no disponible | Pesos públicos en HF |
| Pix2Pix (receta de referencia) | GAN 2D/3D | Traducción imagen-imagen | no disponible | no disponible | Receta incluida en baselines |
| 3D U-Net (receta de referencia) | U-Net 3D | Regresión directa de volumen | no disponible | no disponible | Receta incluida en baselines |
| cWDM (receta de referencia) | Modelo de difusión | Síntesis generativa | no disponible | no disponible | Receta incluida en baselines |
| SMILE (config. del autor) | no disponible | no disponible | no disponible | no disponible | Configuración incluida |

Las recetas de referencia se incluyen en el repositorio del autor para comparación bajo el mismo protocolo; no se dispone de sus resultados numéricos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que la salida es una predicción de investigación de una fase de contraste, no un estudio diagnóstico ni un sustituto de la adquisición real con contraste.
- Generalización limitada: el PSNR cae de 33,41 dB en test interno a 22,12 dB en UCSF-RMaC y 25,83 dB en C4KC-KiTS, lo que sugiere un rendimiento degradado fuera de la distribución de entrenamiento.
- Requiere acceso controlado al dataset HINA-CT para reproducir el entrenamiento y la evaluación completa; los pesos son públicos pero los datos no.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución de los pesos o las predicciones.
- Idiomas: la documentación y metadatos están en inglés; el modelo no procesa texto.
- Riesgo de alucinación anatómica: al ser un modelo generativo de imagen, puede introducir estructuras o realces inexistentes, especialmente en regiones poco representadas en el entrenamiento.
- Dependencia de la fase: se requiere seleccionar el checkpoint correcto (A, V o D); usar un checkpoint con la fase equivocada produce resultados no válidos.
- Requisitos de entrada estrictos: NCCT nativo en HU, reorientación a LAI y matriz axial 512 × 512; entradas fuera de este formato pueden requerir preprocesamiento adicional.
- Sin datos publicados sobre sesgos demográficos o de adquisición (equipo, protocolo, población) del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HINA-Research/CT-Phase-Completion
- Resultados por registro: https://huggingface.co/HINA-Research/CT-Phase-Completion/tree/main/results
- Digests de checkpoints: https://huggingface.co/HINA-Research/CT-Phase-Completion/blob/main/CHECKPOINTS.json
- Guía de entrenamiento: https://huggingface.co/HINA-Research/CT-Phase-Completion/blob/main/TRAINING.md
- Dataset card (acceso controlado): https://huggingface.co/HINA-Research/CT-Phase-Completion/blob/main/DATASET.md
- Recetas de referencia: https://huggingface.co/HINA-Research/CT-Phase-Completion/blob/main/baselines/README.md
- Cohortes externas: https://huggingface.co/HINA-Research/CT-Phase-Completion/blob/main/external/README.md
