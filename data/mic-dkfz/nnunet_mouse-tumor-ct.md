# MIC-DKFZ/nnUNet_mouse-tumor-ct

## Resumen

nnU-Net_mouse-tumor-ct es un modelo de segmentación de imágenes médicas preclínicas publicado por MIC-DKFZ (División de Computing in Medicine del German Cancer Research Center). Se trata de una implementación de nnU-Net v2 entrenada sobre el dataset Dataset081_MouseTumorCT, compuesto por 452 escaneos de micro-CT de cuerpo completo de ratones atímicos desnudos con tumores xenogénicos subcutáneos humanos, procedentes de la base de datos publicada por la Universidad de Copenhague y Rigshospitalet (Jensen et al. 2024).

El modelo resuelve la tarea de segmentación automática de tumores en volúmenes 3D de micro-CT preclínico, con una resolución isotrópica de 0,21 mm. La arquitectura es una U-Net 3D configurada automáticamente por el framework nnU-Net, con tres variantes disponibles (U-Net por defecto de 31 M de parámetros, y dos variantes ResEnc de 102 M). El modelo se distribuye a través del repositorio de modelos de nnU-Net Hub y se integra mediante la librería `nnunetv2`.

Su relevancia radica en que proporciona una línea base reproducible y de código abierto para cuantificación tumoral en estudios preclínicos con animales, un caso de uso habitual en investigación oncológica donde la segmentación manual de volúmenes 3D es costosa. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net v2); variantes ResEnc M y ResEnc L disponibles |
| Parametros totales | 31 M (variante por defecto); 102 M (variantes ResEnc M y L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentación, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos nnU-Net (checkpoint PyTorch dentro del repo de 2,9 GB); entrada/salida en NIfTI (`.nii.gz`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nnU-Net, una U-Net 3D con configuración automática de hiperparámetros (profundidad, número de canales, tamaño de parche, esquema de aumento de datos) derivada del dataset. La variante por defecto (`nnUNetTrainer__nnUNetPlans__3d_fullres`) procesa parches de 256 x 96 x 96 vóxeles a un espaciado de 0,21 x 0,21 x 0,21 mm. Las variantes ResEnc M y ResEnc L introducen bloques residuales y encoder más profundo, con parches de 256 x 96 x 96 y 256 x 192 x 160 respectivamente, y 102 M de parámetros.

El entrenamiento se realizó sobre 452 escaneos de 223 ratones, con etiquetas obtenidas mediante fusión STAPLE de tres anotadores. La validación cruzada de 5 folds agrupa los diez sub-datasets de origen para evitar fuga de datos entre particiones. Se aplicó validación cruzada con `fold_all` (entrenamiento sobre todos los folds para el modelo final) y test-time mirroring en los ejes 0, 1 y 2 como opción de inferencia (hasta 8 veces más lento, con mejora ligera). No se emplean técnicas de RLHF ni DPO, al no ser un modelo generativo de lenguaje.

## Capacidades

- Segmentación 3D de tumores xenogénicos subcutáneos en micro-CT de cuerpo completo de ratón.
- Salida en NIfTI con dos etiquetas: 0 (fondo) y 1 (tumor).
- Procesamiento de volúmenes 3D completos mediante inferencia por parches con solapamiento.
- Soporte de test-time mirroring opcional para mejorar la precisión a costa de mayor tiempo de cómputo.
- Tres variantes de red seleccionables (U-Net por defecto, ResEnc M, ResEnc L) con distintos compromisos de precisión y coste.
- Integración con la librería `nnunetv2` mediante API Python (`nnunetv2.hub.load`) y CLI (`nnUNetv2_hub predict`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Cuantificación de volumen tumoral en estudios preclínicos: el modelo segmenta automáticamente el tumor en cada escaneo de micro-CT, permitiendo calcular volúmenes y tasas de crecimiento a lo largo del tiempo en cohortes de ratones sin anotación manual.
- Evaluación de eficacia de tratamientos oncológicos: al procesar series longitudinales de 452 escaneos o más, se obtienen métricas objetivas de respuesta tumoral (reducción, estabilización, progresión) comparables entre grupos experimentales.
- Aceleración de pipelines de investigación: sustituye la delineación manual por un paso automático con Dice de validación cruzada de ~0,897, reduciendo el tiempo de anotación en estudios con decenas o cientos de animales.
- Control de calidad de anotaciones: las predicciones del modelo pueden compararse con segmentaciones humanas para detectar errores o inconsistencias en datasets existentes antes de su publicación.
- Integración en flujos de imagen preclínica: mediante la API de `nnunetv2.hub`, el modelo se incorpora a scripts de procesamiento por lotes que convierten DICOM o NIfTI en volúmenes segmentados y métricas agregadas.
- Docencia y validación metodológica: al ser un modelo público con folds, predicciones y `summary.json` incluidos en el repositorio, sirve como referencia reproducible para comparar nuevas arquitecturas de segmentación 3D en el dominio preclínico.
- Desarrollo de modelos derivados: los pesos y splits publicados permiten reentrenar o hacer fine-tuning sobre subconjuntos (por ejemplo, un tipo concreto de xenograft) manteniendo la configuración nnU-Net.

## Benchmarks y rendimiento

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0,8977 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,8964 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,8940 | sí |

El CV Dice se calcula por etiqueta y caso, promediando sobre los casos en los que la etiqueta está presente en la referencia o en la predicción, y agregando después entre etiquetas. No es directamente comparable con métricas de challenge como Dice por lesión. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con parches de 256 x 96 x 96 y 31 M de parámetros, la inferencia en GPU de consumo (8-12 GB) es viable; las variantes ResEnc con parches de 256 x 192 x 160 y 102 M requieren más memoria (estimación orientativa de 16-24 GB).
- GPU recomendadas: no especificadas por el autor; por tamaño de modelo, GPU con ≥12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) son suficientes para la variante por defecto; A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores para la variante por defecto; las variantes ResEnc pueden requerir 16 GB o más.
- Opciones de despliegue: `nnunetv2` (CLI `nnUNetv2_hub predict` y API Python `nnunetv2.hub.load`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el autor indica que el test-time mirroring puede multiplicar por hasta 8 el tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net mouse-tumor-ct (este modelo) | 31 M / 102 M | Parches 256x96x96 o 256x192x160 a 0,21 mm iso | CV Dice 0,894-0,898 | CC-BY-4.0 | Hugging Face (nnunet hub) |
| nnU-Net v2 genérico (Isensee et al. 2021, 2024) | Configurable por dataset | Configuración automática por dataset | Depende del dataset | MIT (código) | GitHub MIC-DKFZ/nnUNet |
| Otros modelos de segmentación tumoral preclínica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de una comparativa directa con otros modelos específicos de segmentación tumoral en micro-CT de ratón en la información proporcionada. La referencia metodológica más cercana es el framework nnU-Net general, del que este modelo es una instancia entrenada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente con micro-CT de ratones atímicos desnudos con xenografts subcutáneos humanos; no se ha validado en otras cepas, otros modelos tumorales (ortotópicos, metástasis) ni en otras modalidades de imagen.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos o negativos en la segmentación, especialmente en tumores pequeños o con bajo contraste.
- Limitaciones de contexto: la inferencia se realiza por parches con solapamiento; tumores que excedan el tamaño de parche o se sitúen en los bordes pueden segmentarse de forma subóptima. El espaciado de entrada debe ser compatible con 0,21 mm isotrópico (el modelo remuestrea internamente).
- Restricciones de licencia: pesos bajo CC-BY-4.0, que permite uso comercial con atribución; los datos de entrenamiento están bajo CC-BY (versión no especificada), por lo que conviene verificar la compatibilidad en usos derivados.
- Caveats para producción: el CV Dice reportado no es comparable con métricas de challenge como Dice por lesión; el test-time mirroring mejora ligeramente los resultados pero puede multiplicar por hasta 8 el tiempo de inferencia; el modelo no incluye detección de otras estructuras anatómicas ni cuantificación más allá de la etiqueta tumoral.
- El repositorio tiene un tamaño de 2,9 GB, lo que implica requisitos de almacenamiento y descarga considerables.
- No se han publicado datos de cuantización ni de optimización para despliegue en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_mouse-tumor-ct
- Dataset de origen (Jensen et al. 2024): https://doi.org/10.17894/UCPH.F7BCF864-BE18-4A16-95AD-6F22DEDB4265
- Artículo del dataset: https://doi.org/10.1038/s41597-024-03814-y
- nnU-Net (Nature Methods 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). Nature Methods, 18(2), 203-211.
- nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024).
- Repositorio de código nnU-Net: https://github.com/MIC-DKFZ/nnUNet
