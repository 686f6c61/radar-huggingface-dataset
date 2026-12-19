# MIC-DKFZ/nnUNet_msd-spleen

## Resumen

nnU-Net msd-spleen es un modelo de segmentación semántica 3D para imagen médica desarrollado por el grupo MIC-DKFZ (División de Computación Médica del Centro Alemán de Investigación Oncológica, DKFZ). Concretamente, es el modelo entrenado sobre la tarea Task09_Spleen del Medical Segmentation Decathlon (MSD), que segmenta el bazo en TC abdominal en fase venosa portal de pacientes sometidos a quimioterapia por metástasis hepáticas.

El modelo sigue el paradigma nnU-Net v2, un método auto-configurado de segmentación biomédica basado en arquitecturas U-Net 3D con planes de preprocesado y entrenamiento derivados automáticamente del dataset. El repositorio incluye tres variantes (U-Net por defecto, ResEnc M y ResEnc L) con 31 M, 102 M y 141 M de parámetros respectivamente, todas trabajando sobre vóxeles de TC a una resolución de 1,6 × 0,793 × 0,793 mm.

Es relevante porque demuestra el estado del arte reproducible en segmentación de órganos 3D con datos públicos (41 casos etiquetados de entrenamiento y 20 de test sin etiquetar), alcanzando un Dice de validación cruzada de 0,9707 con la variante ResEnc L. El modelo se distribuye a través de la librería `nnunet` y se puede invocar desde línea de comandos o Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net v2); variantes ResEnc M y ResEnc L con bloques residuales |
| Parametros totales | 31 M (U-Net por defecto), 102 M (ResEnc M), 141 M (ResEnc L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | pesos nnU-Net v2 (checkpoints `.pth` dentro del repositorio de 3,3 GB) |
| Modalidad de entrada | TC 3D en formato NIfTI (`.nii.gz`), un canal |
| Resolucion de red | 1,6 × 0,793 × 0,793 mm |
| Tamano de parche | 64 × 192 × 160 (U-Net); 80 × 256 × 256 (ResEnc L); 64 × 160 × 160 (ResEnc M) |
| Etiquetas | 0 = background, 1 = spleen |
| Mirroring en test (TTA) | ejes 0, 1 y 2 (opcional con `--tta`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura nnU-Net v2, un pipeline de segmentación 3D completamente configurado a partir de las propiedades del dataset (espaciado, tamaño de parche, normalización, aumentos de datos). La variante por defecto es una U-Net 3D estándar; las variantes ResEnc M y ResEnc L sustituyen los bloques convolucionales por bloques residuales con mayor capacidad. La red ve la imagen reescalada al espaciado indicado y procesa parches 3D, escribiendo la segmentación en la geometría original de la entrada.

El entrenamiento se realizó sobre los 41 casos etiquetados de Task09_Spleen del Medical Segmentation Decathlon (versión 1.0, 06/08/2018), sin modificaciones respecto a la publicación original. Se entrenó con validación cruzada de 5 folds y, en la configuración `fold_all` aquí publicada, con todos los casos de entrenamiento. No se especifica en la información disponible el número de épocas, la composición exacta de los aumentos de datos ni si hubo técnicas de regularización adicionales más allá del pipeline estándar de nnU-Net. No hay información sobre RLHF, DPO ni entrenamiento por preferencias, al no ser un modelo de lenguaje.

## Capacidades

- Segmentación semántica 3D binaria del bazo en TC abdominal en fase venosa portal.
- Entrada en formato NIfTI (`.nii.gz`) con un único canal (TC).
- Tres variantes con distintos equilibrios de capacidad y coste computacional (U-Net, ResEnc M, ResEnc L).
- Soporte de test-time augmentation (mirroring en los ejes 0, 1 y 2) mediante el flag `--tta`, con mejora leve de resultados a costa de hasta 8× más tiempo de inferencia.
- Inferencia vía línea de comandos (`nnUNetv2_hub predict`) y vía API de Python (`nnunetv2.hub.load`).
- Salida de segmentación en la geometría original de la imagen de entrada.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Segmentación de bazo en estudios de TC abdominal: el modelo toma un volumen NIfTI y devuelve una máscara binaria del bazo, utilizable directamente en pipelines de cuantificación de volumen esplénico.
- Cuantificación de volumen esplénico en pacientes oncológicos: al segmentar el bazo en TC de pacientes con metástasis hepáticas en quimioterapia, permite calcular volúmenes y monitorizar cambios a lo largo del tratamiento.
- Preprocesado para radiómica: la máscara del bazo sirve como ROI para extraer características radiómicas en estudios de investigación sobre respuesta a quimioterapia.
- Validación de pipelines de segmentación: al publicarse las predicciones de validación de los 5 folds y los `summary.json`, el modelo sirve como referencia reproducible para comparar otras implementaciones de segmentación de bazo.
- Integración en flujos clínicos de imagen: mediante la API de Python (`nnunetv2.hub.load`), se puede incorporar la inferencia en un script que procese lotes de estudios NIfTI y genere máscaras para revisión por radiólogos.
- Docencia e investigación en segmentación médica: el modelo y sus tres variantes permiten estudiar el efecto de la capacidad de la red (31 M vs 102 M vs 141 M parámetros) sobre el Dice en un dataset público bien caracterizado.
- Benchmarking de métodos de segmentación 3D: al estar entrenado sobre Task09_Spleen del MSD con splits y métricas publicadas, es un punto de comparación para nuevos métodos de segmentación de órganos.

## Benchmarks y rendimiento

Resultados de validación cruzada (CV Dice) publicados en la model card:

| Variante | CV Dice | fold_all | Parametros |
|---|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,9707 | si | 141 M |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,9691 | si | 31 M |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,9653 | si | 102 M |

Nota de la model card: el CV Dice es el Dice de validación cruzada de nnU-Net, con las predicciones de los 5 folds agrupadas de modo que cada caso de entrenamiento cuenta una vez; el Dice se calcula por caso y se promedia, y no es comparable con métricas de challenge como el Dice por lesión. No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, Dice en el conjunto de test del MSD, que no tiene etiquetas públicas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa, el parche de entrada de la variante ResEnc L es de 80 × 256 × 256 vóxeles, lo que implica un volumen de activaciones considerable; se recomienda GPU con al menos 16-24 GB de VRAM para inferencia en 3D full resolution.
- GPU recomendadas: no especificadas por el autor. Por el tamaño de parche y el número de parámetros (hasta 141 M), son adecuadas GPU de datacenter como A100 o H100 para procesar volúmenes completos con rapidez; GPU consumer de gama alta (RTX 4090, 24 GB) son viables para inferencia con parches de menor tamaño o procesamiento por ventanas.
- ¿Cabe en GPU consumer? No hay confirmación en la información disponible; el tamaño del parche de la variante ResEnc L sugiere que puede requerir más de 16 GB de VRAM en inferencia directa.
- Opciones de despliegue: la librería `nnunet` (nnU-Net v2), con los comandos `nnUNetv2_hub predict msd-spleen -i image.nii.gz -o seg.nii.gz` y la API `nnunetv2.hub.load('msd-spleen')`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card indica que activar `--tta` (mirroring en los ejes 0, 1 y 2) es hasta 8× más lento que la inferencia sin TTA.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| nnU-Net msd-spleen (este modelo) | U-Net 3D / ResEnc | 31 M – 141 M | TC 3D, parche 64×192×160 a 80×256×256 | CV Dice 0,9653 – 0,9707 | CC-BY-SA-4.0 |
| nnU-Net (implementación original, Isensee et al. 2021) | U-Net 3D auto-configurada | variable segun dataset | variable segun dataset | referencia en MSD | codigo abierto (ver repositorio oficial) |
| Otros modelos de segmentación de bazo en TC (p. ej. arquitecturas U-Net especificas) | U-Net 3D / 2D | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas numéricas con otros modelos concretos de segmentación de bazo; la comparación con la implementación original de nnU-Net es cualitativa y se basa en que este repositorio es una conversión 1:1 del Task09_Spleen del MSD al formato nnU-Net v2.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó únicamente con 41 casos de TC abdominal en fase venosa portal de pacientes con metástasis hepáticas en quimioterapia en un único centro (Memorial Sloan Kettering Cancer Center); su generalización a otras poblaciones, protocolos de adquisición o equipos no está garantizada.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos o negativos en la segmentación, especialmente en casos con anatomía atípica, artefactos o patología esplénica.
- Limitaciones de contexto o idioma: no aplica (no es un modelo de lenguaje). La limitación relevante es la modalidad de entrada: solo TC en NIfTI, un canal, a la resolución de red indicada.
- Restricciones de licencia: los pesos y los datos de entrenamiento están bajo CC-BY-SA-4.0, lo que permite uso comercial siempre que se atribuya y se comparta bajo la misma licencia cualquier obra derivada; hay que revisar el cumplimiento de la cláusula share-alike en productos derivados.
- Caveats para producción: el CV Dice de 0,9707 no es directamente comparable con métricas de challenge como el Dice por lesión; el modelo no se ha validado en un entorno clínico real; la inferencia con `--tta` es hasta 8× más lenta; el tamaño del repositorio (3,3 GB) y el requisito de GPU con VRAM suficiente deben tenerse en cuenta en despliegues.
- Los datos de test del MSD (20 casos) no tienen etiquetas públicas, por lo que no hay una evaluación independiente publicada en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-spleen
- Paper nnU-Net (Nature Methods 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper Medical Segmentation Decathlon (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper MSD (Nature Communications 2022): https://doi.org/10.1038/s41467-022-30695-9
- Paper nnU-Net Revisited (MICCAI 2024): https://arxiv.org/abs/2404.09556
- Sitio oficial del Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Repositorio oficial de nnU-Net: https://github.com/MIC-DKFZ/nnUNet
