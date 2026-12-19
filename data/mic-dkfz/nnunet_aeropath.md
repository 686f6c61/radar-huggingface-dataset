# MIC-DKFZ/nnUNet_aeropath

## Resumen

nnUNet_aeropath es un modelo de segmentación de imagen médica 3D entrenado con el framework nnU-Net v2 sobre el conjunto de datos AeroPath. Desarrollado por el grupo MIC-DKFZ (División de Imagen Médica Computacional del Centro Alemán de Investigación del Cáncer), el modelo segmenta tomografías computarizadas (CT) de tórax en tres clases: fondo, pulmones y árbol traqueobronquial (tráquea y bronquios). Resuelve el problema de la segmentación automática de vías respiratorias en pacientes con patologías que deforman o comprometen la anatomía normal, como enfisema o tumores de gran tamaño.

El repositorio contiene tres variantes de la arquitectura U-Net de nnU-Net (la configuración por defecto, ResEnc M y ResEnc L), con 31 M y 102 M de parámetros respectivamente. La variante por defecto, ResEnc M, obtiene un Dice de validación cruzada de 0,9509 sobre las cinco particiones del dataset. Los pesos se distribuyen en formato de checkpoint de PyTorch para la librería `nnunetv2`, con un tamaño total de repositorio de 2,9 GB. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net v2); variantes ResEnc M y ResEnc L con bloques residuales |
| Parametros totales | 31 M (nnUNetPlans) / 102 M (ResEnc M y ResEnc L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentación, no de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en precisión de entrenamiento (checkpoint PyTorch) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoint de nnU-Net v2 (PyTorch); entrada y salida en NIfTI `.nii.gz` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura U-Net 3D de nnU-Net v2, un framework de segmentación biomédica auto-configurable. La variante por defecto (`nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres`) usa bloques residuales con un parche de entrada de 112 x 160 x 128 vóxeles y un espaciado de 0,703 x 0,5 x 0,703 mm. La variante ResEnc L amplía el parche a 160 x 224 x 192 vóxeles con la misma resolución. La variante clásica (`nnUNetPlans`) usa una U-Net estándar con 31 M de parámetros.

El entrenamiento se realizó sobre CT de tórax de 27 pacientes del benchmark AeroPath, con patologías que afectan a las vías respiratorias (desde enfisema hasta tumores grandes). Las dos máscaras originales de AeroPath (pulmones y vías respiratorias) se fusionaron en un único mapa de etiquetas donde los vóxeles de vía aérea sobrescriben a los de pulmón. El modelo se entrenó con validación cruzada de 5 particiones y se publica la variante `fold_all` (entrenada con todos los datos). No se menciona uso de RLHF, DPO ni técnicas de alineación, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Segmentación semántica 3D de CT de tórax en tres clases: fondo (0), pulmones (1) y vías respiratorias (2).
- Segmentación del árbol traqueobronquial (tráquea y bronquios) en presencia de patologías que alteran la anatomía.
- Inferencia sobre volúmenes NIfTI completos con reescritura de la segmentación en la geometría del volumen de entrada.
- Test-time mirroring (TTA) opcional sobre los ejes 0, 1 y 2, con mejora leve de resultados a costa de hasta 8 veces más tiempo de inferencia.
- Tres variantes seleccionables según compromiso entre precisión y coste computacional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, por ser un modelo de visión médica especializado.

## Casos de uso

- Planificación quirúrgica torácica: el modelo genera una máscara 3D del árbol traqueobronquial y los pulmones que el cirujano puede superponer a la CT para evaluar la extensión de tumores y la desviación de las vías aéreas antes de una resección.
- Cuantificación de volúmenes pulmonares en ensayos clínicos: la segmentación automática de pulmones permite calcular volúmenes y densidades de forma reproducible en cohortes de pacientes con enfisema, sustituyendo la delineación manual.
- Evaluación de patologías obstructivas: la segmentación de tráquea y bronquios facilita la medición del calibre y la tortuosidad de la vía aérea en pacientes con EPOC o estenosis.
- Apoyo a la radioterapia: la máscara de pulmones y vías respiratorias puede integrarse en el flujo de delineación de órganos de riesgo para tratamientos de cáncer de pulmón.
- Investigación en imagen médica: el modelo sirve como baseline reproducible (Dice CV de 0,9509) para comparar nuevos métodos de segmentación de vías respiratorias en el benchmark AeroPath.
- Procesamiento por lotes de estudios retrospectivos: la API de Python (`nnunetv2.hub.load('aeropath')`) permite procesar series de CT de forma desatendida en pipelines de análisis de datos hospitalarios.
- Docencia y validación de algoritmos: las predicciones por partición y los `summary.json` incluidos en el repositorio permiten auditar el rendimiento del modelo caso por caso.

## Benchmarks y rendimiento

Dice de validación cruzada (5 particiones, predicciones agrupadas; cada caso de entrenamiento cuenta una vez; media por etiqueta):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,9509 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,9469 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,9448 | sí |

La métrica CV Dice de nnU-Net no es comparable con métricas de desafío como el Dice por lesión. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el parche de entrada de 112 x 160 x 128 vóxeles (ResEnc M) implica volúmenes de activación del orden de varios GB, por lo que se recomienda al menos 16 GB de VRAM para inferencia con TTA desactivado.
- GPU recomendadas: A100, H100 o RTX 4090 para volúmenes completos; GPUs con 16-24 GB pueden ejecutar la variante por defecto con parches reducidos.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con la variante por defecto; la variante ResEnc L (parche 160 x 224 x 192) requiere más memoria.
- Opciones de despliegue: `nnUNetv2_hub predict aeropath -i image.nii.gz -o seg.nii.gz` (CLI) y `nnunetv2.hub.load('aeropath')` (Python). No se mencionan vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; el TTA multiplica el tiempo de inferencia hasta 8 veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / parche | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_aeropath (ResEnc M) | 102 M | 112 x 160 x 128 vóxeles | CV Dice 0,9509 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_aeropath (nnUNetPlans) | 31 M | 112 x 160 x 128 vóxeles | CV Dice 0,9448 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_aeropath (ResEnc L) | 102 M | 160 x 224 x 192 vóxeles | CV Dice 0,9469 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| Baseline AeroPath (método de referencia del dataset) | no disponible | no disponible | no disponible en esta ficha | CC-BY-4.0 (datos) | Repositorio raidionics/AeroPath |

## Limitaciones y advertencias

- Entrenado con solo 27 pacientes: el rendimiento puede degradarse en distribuciones de CT distintas (otro fabricante, otro protocolo de adquisición, pacientes pediátricos).
- Sesgo de dominio: el dataset AeroPath procede de un único centro; no se ha validado en cohortes externas.
- Riesgo de error en patologías extremas: aunque el dataset incluye enfisema y tumores grandes, la segmentación de vías aéreas distales puede fallar en anatomías muy deformadas.
- Sin componente lingüístico: no admite prompts en lenguaje natural ni interacción conversacional.
- La métrica CV Dice no es directamente comparable con métricas de desafío como el Dice por lesión.
- La licencia CC-BY-4.0 exige atribución; el uso comercial está permitido con esa condición.
- El TTA mejora ligeramente los resultados pero multiplica el tiempo de inferencia hasta 8 veces; en producción conviene evaluar si compensa.
- El repositorio no incluye información sobre cuantización ni despliegue en GPUs de baja memoria.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_aeropath
- Dataset AeroPath (GitHub): https://github.com/raidionics/AeroPath
- Dataset AeroPath (Zenodo): https://doi.org/10.5281/zenodo.10069289
- Artículo AeroPath (PLOS ONE): https://doi.org/10.1371/journal.pone.0311416
- nnU-Net (Nature Methods, 2021): Isensee et al., Nature Methods 18(2), 203-211
- nnU-Net Revisited (MICCAI 2024): Isensee et al., MICCAI 2024
