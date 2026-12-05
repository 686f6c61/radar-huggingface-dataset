# MIC-DKFZ/nnUNet_msd-lung

## Resumen

nnUNet_msd-lung es un modelo de segmentación de imágenes médicas publicado por MIC-DKFZ (División de Física Médica Computacional del Centro Alemán de Investigación del Cáncer, DKFZ) en Hugging Face. No es un modelo de lenguaje: es un checkpoint de nnU-Net, el método de auto-configuración para segmentación biomédica, entrenado sobre la tarea Task06_Lung del Medical Segmentation Decathlon (MSD). Su función es delimitar tumores pulmonares de cáncer de pulmón no microcítico en tomografías computarizadas de tórax de sección fina.

El repositorio contiene el entrenamiento completo de la configuración `nnUNetTrainer__nnUNetPlans__3d_fullres` con validación cruzada de 5 folds y `fold_all`, es decir, los pesos del modelo final reentrenados sobre los 63 casos etiquetados del dataset. El modelo opera sobre volúmenes CT en formato NIfTI (`.nii.gz`) con un único canal de entrada y produce una máscara de segmentación binaria (fondo frente a tumor).

Su relevancia es práctica: sirve como referencia reproducible y como baseline listo para usar mediante la librería `nnunetv2.hub`, sin necesidad de reentrenar. El tamaño del repositorio (3.3 GB) refleja el peso de los checkpoints 3D y de las predicciones de validación de todos los folds, que se incluyen junto a los splits para permitir auditoría completa de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (U-Net 3D configurada automáticamente, variante `nnUNetPlans` con entrenador `3d_fullres`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (no es un modelo lingüístico) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | checkpoints nnU-Net (PyTorch); entrada y salida en NIfTI `.nii.gz` |
| Modalidad | CT de tórax de sección fina, 1 canal |
| Etiquetas | 0 = fondo, 1 = tumor pulmonar (cáncer de pulmón no microcítico) |
| Tarea de origen | Medical Segmentation Decathlon, Task06_Lung |
| Volumen de entrenamiento | 63 casos etiquetados; 32 casos de test sin etiquetar |
| Estrategia de inferencia | `fold_all` con test-time mirroring |
| Tamano del repositorio | 3.3 GB |

## Arquitectura y entrenamiento

El modelo sigue la metodología nnU-Net: una U-Net 3D con parámetros de arquitectura, preprocesado, aumento de datos y esquema de entrenamiento derivados automáticamente de las propiedades del dataset (resolución, spacing, tamaño de parche, intensidades). La configuración publicada es `nnUNetPlans` con entrenador `3d_fullres`, que procesa el volumen completo a resolución nativa en parches 3D. El repositorio incluye también los resultados de dos variantes de mayor capacidad (`nnUNetResEncUNetMPlans` y `nnUNetResEncUNetLPlans`), pero los pesos servidos por defecto corresponden a la configuración estándar.

El entrenamiento se realizó sobre Task06_Lung del MSD, convertido 1:1 desde la publicación original: 63 casos con etiquetas en `imagesTr/labelsTr` y 32 casos sin etiquetar en `imagesTs`. Los datos provienen de TC de tórax de pacientes con cáncer de pulmón no microcítico de Stanford University, publicados en TCIA como NSCLC Radiogenomics. El modelo se entrena con validación cruzada de 5 folds y se publica el modelo `fold_all`, reentrenado sobre todos los casos etiquetados, con test-time mirroring en inferencia. No se documenta uso de RLHF, DPO ni técnicas de alineación, que no aplican a este tipo de modelo.

## Capacidades

- Segmentación 3D de tumores pulmonares en CT de tórax de sección fina, con salida de máscara binaria (fondo/tumor) en el mismo espacio que la imagen de entrada.
- Procesamiento de volúmenes completos en formato NIfTI (`.nii.gz`) mediante la API de `nnunetv2.hub`.
- Inferencia con test-time mirroring y modelo `fold_all`, orientada a máximo rendimiento en producción más que a validación cruzada.
- Integración directa en pipelines Python (`from nnunetv2.hub import load`) y en línea de comandos (`nnUNetv2_hub predict msd-lung`).
- Reproducibilidad: el repositorio incluye las predicciones de validación de los 5 folds, los `summary.json` por etiqueta y por caso, y los splits de entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.

## Casos de uso

- Investigación en segmentación de tumores pulmonares: usar el checkpoint como baseline reproducible para comparar nuevas arquitecturas o estrategias de preprocesado sobre Task06_Lung, aprovechando que se publican los splits y las predicciones de validación de los 5 folds.
- Preanotación en flujos de trabajo de radiología: generar máscaras iniciales de tumor que un radiólogo revise y corrija, reduciendo el tiempo de delineación manual en estudios de TC de tórax.
- Extracción de biomarcadores volumétricos: calcular volumen tumoral y su evolución longitudinal a partir de las máscaras segmentadas, útil en estudios de respuesta a tratamiento.
- Docencia y formación: emplear el modelo y las predicciones incluidas para ilustrar el funcionamiento de nnU-Net y de la validación cruzada en segmentación 3D.
- Validación de pipelines de imagen médica: integrar el modelo en pruebas de extremo a extremo de infraestructura de inferencia (conversión NIfTI, orquestación, almacenamiento de resultados) gracias a su API simple de carga y predicción.
- Desarrollo de herramientas de anotación asistida: incorporar el modelo como sugerencia automática en plataformas de etiquetado, ya que acepta volúmenes CT completos y devuelve arrays NumPy con los valores de etiqueta documentados.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en el repositorio (CV Dice, media por etiqueta sobre los 5 folds con predicciones agrupadas):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0.6826 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0.6780 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0.6765 | sí |

El autor advierte que esta métrica no es comparable con métricas de reto como el Dice por lesión: los casos en los que la etiqueta aparece en la predicción pero no en la referencia cuentan como 0, y las etiquetas raras ponderan igual que las frecuentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de una U-Net 3D con parches de volumen, el consumo depende del tamaño de parche y del spacing del estudio. En la práctica, una GPU con 8-16 GB suele ser suficiente para configuraciones `3d_fullres` de nnU-Net.
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM; una RTX 3090/4090 (24 GB) o una A100/H100 ofrecen margen para parches grandes y mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 (12 GB) en adelante, aunque el dato exacto no está publicado.
- Opciones de despliegue: `nnunetv2.hub` (API Python y CLI `nnUNetv2_hub predict`), o el flujo estándar de nnU-Net v2 con los checkpoints del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Modalidad | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_msd-lung (este modelo) | CT tórax | Segmentación de tumor pulmonar (Task06_Lung) | Volumen NIfTI 3D | CC-BY-SA-4.0 | Hugging Face, vía nnunetv2.hub |
| nnUNet_msd-lung (variantes ResEnc M/L) | CT tórax | Segmentación de tumor pulmonar | Volumen NIfTI 3D | CC-BY-SA-4.0 | Incluidas en el mismo repo (resultados CV) |
| Otros checkpoints nnU-Net del MSD (otras tareas) | Diversas (CT, MRI) | Segmentación de órganos/lesiones | Volumen NIfTI 3D | CC-BY-SA-4.0 | Hugging Face (colección MIC-DKFZ) |
| Modelos de segmentación médica alternativos (p. ej. MONAI, Swin UNETR) | CT/MRI | Segmentación 3D | Volumen 3D | variable | variable |

No se dispone de comparaciones numéricas directas con modelos alternativos en la información proporcionada; los valores CV Dice solo son comparables entre las variantes nnU-Net del propio repositorio.

## Limitaciones y advertencias

- Sesgos de dominio: entrenado exclusivamente con TC de tórax de pacientes con cáncer de pulmón no microcítico de una única cohorte (Stanford/TCIA); el rendimiento puede degradarse en otras poblaciones, equipos o protocolos de adquisición.
- Volumen de datos reducido: solo 63 casos etiquetados, lo que limita la generalización y aumenta la varianza de las métricas.
- Riesgo de falsos negativos y positivos en tumores pequeños o de bajo contraste; el CV Dice de 0.6826 indica un margen de error considerable en la delineación.
- La métrica CV Dice no es comparable con métricas de reto (p. ej. Dice por lesión); no debe usarse para afirmar superioridad frente a otros métodos sin una evaluación homogénea.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribución y a compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para productos propietarios.
- Los datos de entrenamiento también están bajo CC-BY-SA-4.0, con las obligaciones que ello conlleva.
- No es un dispositivo médico: no debe usarse como única base para decisiones clínicas sin validación regulatoria y supervisión profesional.
- No disponible: información sobre cuantización, latencia, requisitos exactos de VRAM y comportamiento en idiomas o modalidades distintas del CT de tórax.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-lung
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper nnU-Net (Nature Methods, 2021): Isensee et al., https://doi.org/10.1038/s41592-020-01008-z
- Paper del dataset MSD (arXiv:1902.09063): https://arxiv.org/abs/1902.09063
- Paper del reto MSD (Nature Communications, 2022): https://doi.org/10.1038/s41467-022-30695-9
- nnU-Net Revisited (MICCAI 2024): Isensee et al.
- Repositorio nnU-Net v2: https://github.com/MIC-DKFZ/nnUNet
- Colección de modelos MIC-DKFZ en Hugging Face: https://huggingface.co/MIC-DKFZ
