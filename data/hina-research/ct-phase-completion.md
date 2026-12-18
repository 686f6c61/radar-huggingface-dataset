# HINA-Research/CT-Phase-Completion

## Resumen

CT Phase Completion es un modelo de imagen médica desarrollado por HINA-Research que sintetiza volúmenes de tomografía computarizada (TC) abdominal con contraste a partir de una TC sin contraste (NCCT). El sistema genera de forma independiente las fases arterial (A), venosa (V) y tardía (D), cada una con su propio checkpoint entrenado durante 68.500 actualizaciones. La arquitectura es una U-Net 3D que predice la mejora en ocho canales de Haar, fusiona características de la NCCT en el decodificador y suma la mejora reconstruida a la entrada.

El modelo resuelve un problema clínico relevante: obtener información equivalente a una fase con contraste sin administrar contraste al paciente, lo que reduce riesgos de nefrotoxicidad y alergias. La inferencia se realiza únicamente con la NCCT y devuelve un volumen NIfTI en unidades Hounsfield sobre la rejilla de entrada, procesando parches solapados de 64 × 256 × 256 en FP32 con ventana de Hann. El repositorio ocupa 40,5 GB e incluye pesos, resultados por registro y código de reproducción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net 3D con predicción en 8 canales de Haar y fusión de características NCCT en el decodificador |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen 3D; entrada axial 512 × 512 reorientada a LAI) |
| Tipos de cuantización | no disponible (inferencia en FP32) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (.pt), tres ficheros (A, V, D) con digests SHA-256 en CHECKPOINTS.json |

## Arquitectura y entrenamiento

El modelo es una U-Net 3D que opera sobre volúmenes de TC. Predice la mejora de contraste en ocho canales de Haar, fusiona características de la NCCT en el decodificador y suma la mejora reconstruida al volumen de entrada. La inferencia evalúa parches solapados de 64 × 256 × 256 en FP32, los mezcla con una ventana de Hann y restaura la orientación original. Cada fase (arterial, venosa y tardía) tiene un checkpoint independiente entrenado durante 68.500 actualizaciones.

El repositorio documenta el historial de entrenamiento y permite continuar A, V o D desde la actualización 68.500, con tres estados completos de continuación y una herramienta para generar el siguiente plan de muestreo. Los datos de entrenamiento provienen del conjunto HINA-CT (curación v0.3), de acceso controlado, con imágenes, anotaciones y activos de preprocesamiento descritos en DATASET.md. No se detalla en la información disponible el número total de tokens ni la composición exacta del dataset; tampoco se indica si hubo RLHF o DPO, algo esperable en un modelo de imagen.

## Capacidades

- Síntesis de fase de contraste en TC abdominal: genera volúmenes arterial, venoso o tardío a partir de una NCCT.
- Salida en unidades Hounsfield sobre la rejilla de entrada en formato NIfTI.
- Procesamiento de volúmenes 3D con parches solapados de 64 × 256 × 256 y mezcla con ventana de Hann.
- Restauración automática de la orientación original tras la inferencia.
- Evaluación integrada con métricas PSNR, 3D-SSIM, Dice20, Recall20, Precision20 y AP75 mediante el módulo `hina_v2.evaluate`.
- Reproducción de tablas de resultados en CPU con los datos por registro incluidos en el repositorio.
- No es un modelo de texto: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Planificación de radioterapia: generar una fase de contraste sintética cuando el paciente no puede recibir contraste, manteniendo la geometría sobre la rejilla de la NCCT para delinear órganos y volúmenes objetivo.
- Pacientes con insuficiencia renal o alergia al contraste yodado: obtener una aproximación a la fase arterial, venosa o tardía sin administrar contraste, reduciendo el riesgo de nefrotoxicidad.
- Investigación retrospectiva: completar cohortes históricas que solo disponen de NCCT con fases sintéticas para análisis de imagen cuantitativa.
- Validación de pipelines de imagen médica: usar el modelo como generador de datos controlados para probar segmentadores y detectores en dominios con contraste.
- Reproducción y auditoría de resultados: el repositorio permite recalcular métricas por registro en CPU y verificar los valores publicados, útil para revisión por pares.
- Docencia y formación en radiología: mostrar la contribución del contraste sobre una NCCT real mediante volúmenes sintéticos etiquetados como predicción.
- Comparación de métodos: el repositorio incluye recetas base (Pix2Pix, U-Net 3D, cWDM, SMILE) para evaluar el modelo frente a alternativas en el mismo soporte común.

## Benchmarks y rendimiento

Resultados en el conjunto de test interno (media ponderada por grupos NCCT):

| Test interno | Registros / grupos NCCT | PSNR (dB) | 3D-SSIM | Dice20 | AP75 |
|---|---:|---:|---:|---:|---:|
| Arterial | 54 / 50 | 33,41 | 0,922 | 0,737 | 0,641 |
| Venosa | 43 / 40 | 34,21 | 0,929 | 0,903 | 0,738 |
| Tardía | 49 / 45 | 35,68 | 0,939 | 0,883 | 0,707 |

Resultados en cohortes externas arteriales (campo de visión común):

| Cohorte externa | Registros | PSNR (dB) |
|---|---:|---:|
| UCSF-RMaC | 80 | 22,12 |
| C4KC-KiTS | 91 | 25,83 |

Registro individual de test arterial (TEST-A / R0001, reproducido el 8 de diciembre de 2026 en NVIDIA T4, revisión `fcc6ff9`):

| Registro | PSNR (dB) | 3D-SSIM | Dice20 | Recall20 | Precision20 | AP75 |
|---|---:|---:|---:|---:|---:|---:|
| TEST-A / R0001 | 33,260805 | 0,927699 | 0,565187 | 0,539627 | 0,593288 | 0,296824 |

La región de puntuación de ese registro contenía 4.800.658 vóxeles y 2.543.212 centros SSIM válidos; los seis valores recalculados coincidieron con los publicados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 40,5 GB e incluye tres checkpoints completos, por lo que el peso de un checkpoint individual no se detalla.
- GPU recomendadas: el entorno de inferencia registrado usa PyTorch 2.11.0 con CUDA 12.8; se ha verificado la reproducción en una NVIDIA T4.
- Inferencia en consumer GPU: no se confirma; la T4 es una GPU de centro de datos de gama de entrada.
- Opciones de despliegue: inferencia directa con el módulo `hina_v2` (PyTorch) y ejecución por lotes mediante `sbatch` en clúster con partición GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El repositorio incluye recetas base para comparar en el mismo soporte común, pero no se publican sus métricas en la información disponible.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CT Phase Completion (HINA) | U-Net 3D, síntesis de fase TC | no disponible | axial 512 × 512 | no disponible | Hugging Face, acceso abierto a pesos y código |
| Pix2Pix (receta base) | imagen a imagen 2D/3D | no disponible | no disponible | no disponible | incluida en el repositorio |
| U-Net 3D (receta base) | U-Net 3D | no disponible | no disponible | no disponible | incluida en el repositorio |
| cWDM (receta base) | modelo de difusión | no disponible | no disponible | no disponible | incluida en el repositorio |
| SMILE (configuración del autor) | no disponible | no disponible | no disponible | no disponible | incluida en el repositorio |

## Limitaciones y advertencias

- El propio autor indica que la salida es una predicción de investigación de una fase con contraste, no un estudio clínico validado.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Los datos de entrenamiento (HINA-CT) son de acceso controlado; la reproducibilidad completa requiere solicitar imágenes, anotaciones y activos de preprocesamiento.
- El rendimiento cae notablemente en cohortes externas (22,12 dB en UCSF-RMaC frente a 33,41 dB en el test interno arterial), lo que sugiere sensibilidad al dominio y a las diferencias de adquisición.
- La inferencia espera una matriz axial de 512 × 512 tras reorientación a LAI; entradas con otra geometría requieren preprocesamiento.
- No se dispone de datos sobre sesgos de población, edad o patología del conjunto de entrenamiento.
- El modelo solo genera las fases A, V y D documentadas; no se indica soporte para otras fases.
- Riesgo de alucinación de estructuras o realces no presentes en el paciente: al ser un modelo generativo, la salida debe tratarse como aproximación y no como medida clínica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HINA-Research/CT-Phase-Completion
- Resultados por registro: https://huggingface.co/HINA-Research/CT-Phase-Completion/tree/main/results
- Guía de entrenamiento: TRAINING.md (en el repositorio)
- Card del dataset: DATASET.md (en el repositorio)
- Recetas base: baselines/README.md (en el repositorio)
- Cohortes externas: external/README.md (en el repositorio)
- Digests de checkpoints: CHECKPOINTS.json (en el repositorio)
