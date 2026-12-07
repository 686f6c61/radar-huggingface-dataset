# MIC-DKFZ/nnUNet_tom500

## Resumen

nnU-Net_tom500 es un modelo de segmentación de imágenes médicas publicado por MIC-DKFZ (División de Computing in Medicine del German Cancer Research Center, DKFZ). Se trata de una configuración concreta del framework nnU-Net entrenada sobre el dataset TOM500, compuesto por resonancias magnéticas orbitarias T2 de pacientes con oftalmopatía tiroidea (thyroid eye disease) procedentes del Shanghai Ninth People's Hospital. El modelo segmenta nueve estructuras orbitarias: cinco músculos extraoculares, nervio óptico, grasa orbitaria, glándula lagrimal y globo ocular.

El modelo no es un LLM ni un transformer generativo, sino una red neuronal convolucional 3D para segmentación volumétrica densa. Emplea el plan `nnUNetTrainer__nnUNetPlans__3d_fullres`, que es la configuración por defecto de nnU-Net para imágenes 3D de resolución completa, entrenada con validación cruzada de 5 folds y predicción final en modo fold_all con test-time mirroring.

Su relevancia radica en dos factores: por un lado, demuestra el flujo de publicación de modelos nnU-Net en el Hub de Hugging Face mediante la librería `nnunet` y el comando `nnUNetv2_hub`; por otro, ofrece un modelo listo para producción clínica o de investigación con licencia CC0-1.0 tanto en pesos como en datos, algo poco habitual en imagen médica. El repositorio ocupa 3,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net, plan `nnUNetTrainer__nnUNetPlans__3d_fullres` (U-Net 3D convolucional con configuración automática) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación por vóxeles, no de secuencia de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de imagen, no texto) |
| Licencia | CC0-1.0 (pesos y datos de entrenamiento) |
| Formato de pesos | no disponible (pesos nnU-Net, librería `nnunet`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es la de nnU-Net, un framework de auto-configuración para segmentación biomédica que deriva automáticamente la topología de red, el preprocesado, la estrategia de aumento de datos y el esquema de entrenamiento a partir de las propiedades del dataset. En este caso se usa el plan `3d_fullres` con el trainer por defecto, que corresponde a una U-Net 3D con normalización por instancia, convoluciones isotrópicas y entrenamiento sobre parches volumétricos. El repositorio incluye además resultados de dos variantes con encoder residual (`nnUNetResEncUNetLPlans` y `nnUNetResEncUNetMPlans`), pero el modelo publicado corresponde a la variante por defecto.

El entrenamiento se realizó sobre los 400 casos oficiales de entrenamiento del dataset TOM500; los 100 casos de validación oficial no se usaron. La entrada es un único canal T2w en formato `.nii.gz`. No se documenta en la model card el número de épocas, la composición exacta del dataset más allá de su procedencia ni si hubo estrategias de refinamiento posteriores. La predicción final emplea fold_all (entrenamiento sobre todos los folds) con test-time mirroring, y el repositorio conserva las predicciones de validación de cada fold junto con los `summary.json` por etiqueta y por caso.

## Capacidades

- Segmentación volumétrica 3D de nueve estructuras orbitarias en resonancia magnética T2: recto superior, recto lateral, recto medial, recto inferior, nervio óptico, grasa orbitaria, glándula lagrimal, oblicuo superior y globo ocular.
- Salida en formato de etiquetas discretas (valores 0 a 9) sobre el volumen de entrada, en `.nii.gz`.
- Inferencia mediante CLI (`nnUNetv2_hub predict tom500 -i image.nii.gz -o seg.nii.gz`) o API de Python (`from nnunetv2.hub import load`).
- Uso de test-time mirroring para mejorar la robustez de la predicción.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Planificación quirúrgica en oftalmopatía tiroidea: el modelo delimita músculos extraoculares y nervio óptico, lo que permite medir volúmenes musculares y evaluar el grado de afectación antes de una descompresión orbitaria.
- Seguimiento longitudinal de pacientes: al ser una segmentación automática y reproducible, permite comparar volúmenes de estructuras entre estudios sucesivos y detectar progresión de la enfermedad.
- Investigación clínica multicéntrica: la licencia CC0-1.0 facilita su uso en estudios académicos sin restricciones de redistribución de pesos ni de datos derivados.
- Radiómica orbitaria: extracción de características de forma e intensidad por estructura segmentada para modelos predictivos de respuesta a tratamiento.
- Docencia y validación de anotaciones: sirve como referencia automática para comparar con segmentaciones manuales de residentes y detectar discrepancias.
- Integración en pipelines de imagen médica: el formato NIfTI y la API de Python permiten encadenarlo con herramientas de preprocesado, registro y visualización (por ejemplo, MONAI o 3D Slicer) dentro de un flujo de investigación.
- Benchmarking de métodos de segmentación: al publicar predicciones de validación de los 5 folds y los `summary.json`, es útil como línea base reproducible para comparar nuevos métodos en el mismo dataset.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card (CV Dice, media por etiqueta con los cinco folds agrupados):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0.9411 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0.9410 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0.9408 | sí |

La propia model card advierte de que esta métrica no es comparable con métricas de reto como el Dice por lesión, ya que promedia por etiqueta y no pondera por tamaño. No se han publicado resultados por etiqueta individual en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Al tratarse de una U-Net 3D con parches de resolución completa, el consumo depende del tamaño del parche y del volumen de entrada; en la práctica suele requerir una GPU con al menos 8-16 GB de VRAM para volúmenes orbitarios completos, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no disponible. Por el tipo de modelo, una GPU de datacenter (A100, H100) o una consumer de gama alta (RTX 4090, RTX 3090) son opciones razonables, pero el autor no publica requisitos.
- ¿Cabe en GPU consumer? No confirmado; el tamaño del repositorio (3,9 GB) sugiere que los pesos caben en cualquier GPU moderna, pero el cuello de botella es la memoria de activaciones durante la inferencia 3D.
- Opciones de despliegue: librería `nnunet` (CLI `nnUNetv2_hub` y API `nnunetv2.hub.load`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Estructuras | Contexto / entrada | CV Dice | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nnU-Net_tom500 (este) | nnU-Net 3D fullres | 9 estructuras orbitarias | MRI T2w, volumen 3D | 0.9411 | CC0-1.0 | Hugging Face |
| nnU-Net base (Isensee et al., 2021) | nnU-Net genérico | según dataset | multimodal 3D | no aplica (framework) | Apache-2.0 (código) | GitHub / pip |
| Variantes ResEnc del mismo dataset | nnU-Net con encoder residual | 9 estructuras orbitarias | MRI T2w, volumen 3D | 0.9410 / 0.9408 | CC0-1.0 | Incluidas en el mismo repo |

No se dispone de información sobre otros modelos públicos específicos de segmentación orbitaria en TOM500 con los que comparar directamente; la comparativa se limita al propio framework nnU-Net y a sus variantes.

## Limitaciones y advertencias

- Modelo específico de una única modalidad (MRI T2w) y de una única anatomía (órbita); no generaliza a otras secuencias, regiones corporales ni modalidades como CT.
- Entrenado exclusivamente con datos de un único centro (Shanghai Ninth People's Hospital); puede presentar degradación ante diferencias de protocolo, fabricante de escáner o población en otros hospitales.
- La métrica CV Dice de 0.9411 es un promedio por etiqueta y no debe compararse con métricas de retos clínicos; el rendimiento en estructuras pequeñas o raras puede ser inferior al promedio.
- Riesgo de alucinación en el sentido de segmentaciones falsas positivas en estructuras ausentes o parcialmente visibles; la model card indica que un caso predicho pero ausente en la referencia cuenta como 0 en el CV Dice.
- No se documentan sesgos demográficos ni análisis de subgrupos (edad, sexo, etnia) en la información disponible.
- Licencia CC0-1.0: permite uso comercial y redistribución sin restricciones, pero no exime de las responsabilidades regulatorias aplicables a software sanitario.
- No es un dispositivo médico validado; su uso en decisión clínica requiere validación local y, en la UE, conformidad con MDR.
- No se especifican requisitos de hardware ni latencias, lo que dificulta estimar costes de despliegue en producción.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso comunitario ni de validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_tom500
- Dataset TOM500 (figshare, versión 1): https://springernature.figshare.com/articles/dataset/TOM500_A_Multi-Organ_Annotated_Orbital_MRI_Dataset_for_Thyroid_Eye_Disease/27133389?file=49499655
- Artículo del dataset (Scientific Data, 2025): https://doi.org/10.1038/s41597-025-04427-9
- nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H., Nature Methods 18(2), 203-211
- nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F.
- Repositorio de código nnU-Net: no disponible en la información proporcionada
- Demo o espacio interactivo: no disponible
