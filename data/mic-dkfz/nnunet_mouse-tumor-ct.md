# MIC-DKFZ/nnUNet_mouse-tumor-ct

## Resumen

nnUNet_mouse-tumor-ct es un modelo de segmentación de imágenes médicas preclínicas desarrollado por MIC-DKFZ (División de Imágenes Médicas Computacionales del German Cancer Research Center, DKFZ). Concretamente, se trata del modelo entrenado sobre el dataset `Dataset081_MouseTumorCT`, que segmenta tumores xenogénicos subcutáneos en ratones atímicos a partir de micro-CT de cuerpo completo. El modelo resuelve la tarea de delimitar automáticamente la región tumoral (etiqueta `tumor`) frente al fondo (`background`) en volúmenes 3D de roedores, sustituyendo la anotación manual en estudios preclínicos de imagen.

El modelo se distribuye a través del ecosistema nnU-Net Hub y se ejecuta con la librería `nnunet` (nnU-Net v2). Internamente corresponde al entrenamiento `nnUNetTrainer__nnUNetPlans__3d_fullres` con `fold_all` y test-time mirroring, es decir, el pipeline auto-configurado de nnU-Net para segmentación 3D a resolución completa. El repositorio ocupa 2,9 GB, coherente con un modelo 3D de segmentación con pesos en formato nativo de nnU-Net.

Su relevancia es doble: por un lado, demuestra el uso de nnU-Net en imagen preclínica (no solo clínica humana); por otro, publica resultados de validación cruzada reproducibles (CV Dice 0,8977) junto con las predicciones de validación de todos los folds, lo que facilita la auditoría metodológica. El modelo no es un LLM ni un modelo generativo de texto: es un segmentador de imágenes 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, trainer `nnUNetTrainer__nnUNetPlans__3d_fullres` (U-Net 3D auto-configurada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes; entrada volumétrica 3D) |
| Tipos de cuantizacion | no disponible (pesos nativos nnU-Net; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | CC-BY-4.0 (pesos); datos de entrenamiento bajo CC-BY (versión no especificada) |
| Formato de pesos | formato nativo nnU-Net (checkpoint `.pth` y planes JSON); entrada `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue la metodología nnU-Net, un framework auto-configurable que deriva la arquitectura, el preprocesado y el esquema de entrenamiento a partir de las propiedades del dataset (espaciado, tamaño de parche, intensidades). En este caso se emplea el plan `3d_fullres`, es decir, una U-Net 3D que procesa el volumen completo a la resolución nativa de la imagen (0,21 mm isotrópico en el micro-CT de origen). El entrenamiento usa `fold_all` (todos los casos disponibles para el modelo final) y aplica test-time mirroring en inferencia, una técnica de aumento en test que promedia predicciones sobre reflexiones del volumen.

Los datos de entrenamiento proceden de la base de datos publicada por Jensen et al. (2024): 452 escaneos de 223 ratones atímicos con tumores xenogénicos humanos subcutáneos, adquiridos con un Siemens Inveon. Las etiquetas son la fusión STAPLE de tres anotadores, lo que reduce el sesgo de anotación individual. Como los escaneos de un mismo ratón no están marcados en la fuente, los folds de validación cruzada mantienen juntos cada uno de los diez sub-datasets de origen para evitar fuga de información. No se documenta en la información disponible el número de épocas, la función de pérdida concreta ni si hubo aumento de datos adicional más allá del pipeline estándar de nnU-Net.

## Capacidades

- Segmentación 3D de tumores xenogénicos subcutáneos en micro-CT de ratón, con una única etiqueta de salida (`tumor`, valor 1) frente a `background` (valor 0).
- Procesamiento de volúmenes de cuerpo completo a resolución isotrópica de 0,21 mm.
- Inferencia con test-time mirroring para robustecer la predicción.
- Ejecución mediante CLI (`nnUNetv2_hub predict mouse-tumor-ct -i image.nii.gz -o seg.nii.gz`) y API Python (`from nnunetv2.hub import load`).
- Salida como array NumPy con los valores de etiqueta, exportable a `.nii.gz`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión/segmentación.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Análisis de eficacia antitumoral en estudios preclínicos: el modelo segmenta el tumor en cada micro-CT de seguimiento, permitiendo medir volumen tumoral de forma automática y consistente a lo largo del tiempo en cohortes de ratones.
- Cuantificación de carga tumoral en cribados de fármacos: al procesar lotes de 452 escaneos como los del dataset de origen, se obtienen volúmenes tumorales reproducibles sin anotación manual, acelerando la comparación entre brazos de tratamiento.
- Reducción de variabilidad inter-anotador: al estar entrenado sobre una fusión STAPLE de tres anotadores, el modelo ofrece una referencia objetiva que complementa o sustituye la delineación manual en laboratorios con un solo anotador.
- Investigación en imagen preclínica: sirve como baseline reproducible para comparar nuevas arquitecturas de segmentación 3D sobre el mismo dataset público (Jensen et al. 2024).
- Integración en pipelines de análisis de imagen: la API Python permite encadenar la segmentación con etapas posteriores de radiómica, análisis de textura o correlación con datos histológicos.
- Docencia y validación metodológica: al publicar las predicciones de validación de los cinco folds y los `summary.json` por etiqueta y por caso, el modelo es útil para enseñar evaluación rigurosa en segmentación médica 3D.
- Preprocesado para registro multimodal: la máscara tumoral generada puede emplearse para enfocar el registro entre micro-CT y otras modalidades (PET, histología) en estudios de imagen molecular.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card (CV Dice, predicciones de los 5 folds agrupadas):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0,8977 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,8964 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,8940 | sí |

La métrica CV Dice de nnU-Net se calcula por etiqueta y por caso y se promedia; no es directamente comparable con métricas de reto como Dice por lesión. No se han publicado en la información disponible resultados de benchmarks externos (por ejemplo, comparación con otros segmentadores en el mismo dataset).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo nnU-Net 3D `fullres` sobre volúmenes de cuerpo completo de ratón, se requiere una GPU con memoria suficiente para el parche 3D completo. No se especifica en la información proporcionada.
- GPU recomendadas: no disponible en la model card. Por el tamaño del repositorio (2,9 GB) y la naturaleza 3D del modelo, se espera que quepa en GPUs profesionales (A100, H100) y probablemente en consumer de gama alta (RTX 4090, 3090), aunque no se confirma.
- ¿Cabe en consumer GPU? No confirmado en la información disponible.
- Opciones de despliegue: `nnUNetv2_hub` (CLI y API Python), ecosistema nnU-Net v2. No se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dataset / tarea | CV Dice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_mouse-tumor-ct (este) | nnU-Net 3D fullres | Tumores xenogénicos en micro-CT de ratón | 0,8977 | CC-BY-4.0 | Hugging Face (nnU-Net Hub) |
| nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres | nnU-Net 3D ResEnc L | Mismo dataset | 0,8964 | CC-BY-4.0 (según repo) | Incluido en el mismo repo |
| nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres | nnU-Net 3D ResEnc M | Mismo dataset | 0,8940 | CC-BY-4.0 (según repo) | Incluido en el mismo repo |

No se dispone en la información proporcionada de comparaciones con segmentadores alternativos (por ejemplo, MONAI, Swin UNETR o MedNeXt) sobre este mismo dataset. Las tres variantes comparadas son configuraciones del propio nnU-Net y sus diferencias de Dice son marginales (0,0037 entre la mejor y la peor), lo que sugiere que el plan estándar `3d_fullres` es suficiente para esta tarea.

## Limitaciones y advertencias

- Modelo específico de dominio: solo segmenta tumores xenogénicos subcutáneos en ratones atímicos con micro-CT Siemens Inveon a 0,21 mm; no es transferible a imagen clínica humana ni a otras modalidades sin reentrenamiento.
- Una única etiqueta de salida (`tumor`); no distingue subtipos, necrosis, vasos ni órganos.
- Riesgo de falsos positivos y negativos en tumores pequeños o de bajo contraste; la métrica CV Dice de nnU-Net penaliza los casos con etiqueta ausente en la referencia, pero no caracteriza el rendimiento por tamaño de lesión.
- Posible sesgo derivado de la fuente de datos: un solo centro (University of Copenhagen / Rigshospitalet), un solo escáner y una única cepa de ratón; la generalización a otros equipos o protocolos no está validada.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero los datos de entrenamiento están bajo CC-BY con versión no especificada, lo que conviene verificar antes de un uso comercial.
- No se documentan sesgos demográficos (no aplica) ni evaluaciones de robustez frente a ruido, artefactos de reconstrucción o cambios de espaciado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni reportes de fallos.
- La fecha de creación del repositorio (2026-12-07) es posterior a la fecha actual habitual de consulta; conviene verificar la integridad y procedencia del artefacto antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_mouse-tumor-ct
- Dataset de origen (Jensen et al. 2024, ERDA): https://doi.org/10.17894/UCPH.F7BCF864-BE18-4A16-95AD-6F22DEDB4265
- Artículo del dataset: https://doi.org/10.1038/s41597-024-03814-y
- nnU-Net (paper original, Nature Methods 2021): Isensee et al., Nature Methods 18(2), 203-211
- nnU-Net Revisited (MICCAI 2024): Isensee et al.
- Repositorio nnU-Net v2: no disponible en la información proporcionada
- Demo o espacio interactivo: no disponible
