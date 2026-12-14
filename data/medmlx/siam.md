# MedMLX/siam

## Resumen

SIAM (Segment It All Model) es una red de segmentación 3D de imagen médica desarrollada por Romain Valabregue y coautores, diseñada para segmentar tejidos cerebrales y de la cabeza completa a partir de volúmenes de resonancia magnética (T1, T2, FLAIR) o tomografía computarizada (CT). El repositorio MedMLX/siam no es el modelo original, sino un reempaquetado de los pesos oficiales para su ejecución nativa en Apple Silicon mediante MLX, manteniendo la fidelidad numérica respecto a la implementación de referencia en PyTorch nnU-Net.

La arquitectura subyacente es nnU-Net con encoder residual (trainer `nnUNetTrainerNoDA`, configuración `3d_fullres`), entrenada sobre imágenes sintéticas generadas a partir de un conjunto reducido de plantillas de alta calidad. Esta estrategia de entrenamiento sintético hace que el modelo sea independiente del contraste de entrada, de modo que un mismo conjunto de pesos procesa T1, T2, FLAIR o CT sin reentrenamiento. La versión 0.3 incorpora una etiqueta adicional de anomalías para señalizar patología.

El modelo predice a 0,75 mm isotrópico y devuelve 17 etiquetas tisulares sobre la rejilla del volumen de entrada. Su relevancia actual radica en que permite ejecutar localmente en hardware Apple un pipeline de segmentación de cabeza completa con precisión clínica de investigación, sin depender de GPU NVIDIA ni de servicios en la nube, y con una fidelidad voxel a voxel superior al 99,99 % frente a la referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net 3D fullres con encoder residual (trainer nnUNetTrainerNoDA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | float32 safetensors; sin cuantización en el release (no se han publicado variantes GGUF ni int8) |
| Idiomas soportados | en (documentación y etiquetas) |
| Licencia | cc-by-4.0 (pesos); código upstream Apache-2.0 |
| Formato de pesos | safetensors float32 (2,8 GB de repositorio) |
| Resolución de predicción | 0,75 mm isotrópico |
| Modalidades de entrada | MRI T1, T2, FLAIR, CT (independiente de contraste) |
| Numero de etiquetas | 17 (16 tejidos + anomalías) |
| Framework de inferencia | MLX (Apple Silicon, Metal), Python 3.13 |

## Arquitectura y entrenamiento

SIAM se construye sobre nnU-Net, el framework de segmentación biomédica auto-configurable, en su variante 3D de resolución completa con encoder residual. La innovación principal no reside en la topología de red sino en el régimen de entrenamiento: el modelo se entrena con imágenes sintéticas generadas a partir de un número reducido de plantillas de cabeza de alta calidad, lo que le confiere invariancia al contraste de adquisición. Esto contrasta con los enfoques convencionales, que requieren datasets etiquetados por modalidad y sufren degradación cuando cambia la secuencia de adquisición.

La conversión a MLX se realizó desde el release de cinco folds publicado en Zenodo (checkpoint `pred_DS108_LcsfP_Ano`, época 4000). No hubo reentrenamiento, poda ni cuantización: los pesos se almacenan como safetensors float32. La inferencia replica fielmente el comando `siam-pred -m 0`: reorientación a orden de vóxel RAS sin interpolación, ensamblado de los cinco folds con ventanas deslizantes gaussianas a paso 0,5 y sin espejado, y reorientación de la máscara resultante de vuelta a la rejilla de entrada. La validación frente a PyTorch nnU-Net 2.8.1 en CPU reporta un 99,995 % de coincidencia voxel a voxel en un T1 de cabeza completa, con Dice mínimo de 0,9996 por etiqueta (0,998 para anomalías) y diferencias de probabilidad de clase de hasta 0,004.

## Capacidades

- Segmentación 3D de cabeza completa y cerebro en volúmenes MRI (T1, T2, FLAIR) y CT, sin dependencia del contraste de entrada.
- Predicción de 17 etiquetas: sustancia gris cortical, sustancia blanca, LCR, ventrículos, sustancia gris cerebelosa, tálamo, pálido, putamen, caudado, accumbens, amígdala, hipocampo, duramadre, vascular, cráneo, tejido blando extracraneal y anomalías.
- Detección de anomalías como etiqueta adicional (versión 0.3), útil para señalizar patología en casos con glioma u otras lesiones.
- Segmentación a 0,75 mm isotrópico con devolución de la máscara en la rejilla del volumen de entrada.
- Ensamblado de cinco folds con ventanas deslizantes gaussianas para robustez de predicción.
- Opción de seleccionar un fold individual o el ensemble completo, y de ajustar el tamaño de vóxel para cabezas pequeñas (por ejemplo, neonatos).
- No soporta tool calling, agentes ni generación de texto: es un modelo puramente de segmentación de imagen.
- Capacidades multilingües no aplican; la documentación y las etiquetas están en inglés.

## Casos de uso

- Investigación en neuroimagen estructural: segmentación automática de tejidos cerebrales y estructuras subcorticales en cohortes de MRI para estudios de morfometría, volumetría y análisis de grupo, aprovechando la independencia de contraste para homogeneizar datos de distintos escáneres.
- Procesamiento de datos OpenNeuro: ejecución local sobre datasets públicos (por ejemplo, ds000001) para generar máscaras de referencia sin subir datos a la nube, con la ventaja de privacidad y reproducibilidad que ofrece el hardware Apple.
- Segmentación de casos oncológicos: la etiqueta de anomalías permite señalizar gliomas y lesiones en T1, T1 con contraste, T2 y FLAIR, útil como paso previo a la delineación manual o al análisis de volumen tumoral en investigación.
- Skull stripping y extracción de tejido blando: la predicción de cráneo, duramadre y tejido blando extracraneal facilita pipelines de eliminación de cráneo y de modelado de conductividad para estudios de EEG/MEG.
- Análisis de CT de cabeza: al ser independiente de contraste, el modelo procesa CT para segmentar tejidos y estructuras, lo que sirve en estudios de correlación MRI-CT y en investigación sobre calcificaciones y anatomía ósea.
- Segmentación de neonatos y cabezas pequeñas: el parámetro `voxel_size` reproduce la opción `-voxelsize` de SIAM para ajustar la rejilla a campos de visión reducidos, caso frecuente en neuroimagen pediátrica.
- Integración en pipelines de investigación reproducibles: el paquete `nnunet-mlx` y el CLI de MedMLX permiten incorporar la segmentación como paso programático en flujos de preprocesamiento, con salida NIfTI lista para herramientas como FreeSurfer o FSL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la conversión MLX frente a la implementación de referencia en PyTorch:

| Comparación | Coincidencia voxel | Dice mínimo | Diferencia de probabilidad |
|---|---|---|---|
| T1 cabeza completa (5 folds) | 99,995 % | 0,9996 (0,998 anomalías) | ≤ 0,004 |
| T1 glioma skull-stripped, fold 0, orientación LPS | 99,990 % | 0,9995 | no disponible |

## Requisitos de hardware

- Memoria unificada estimada: unos 16 GB para una MRI de cabeza típica; el consumo crece con el campo de visión.
- Hardware objetivo: Apple Silicon con Metal (chips de la familia M). No se soportan GPU NVIDIA ni CUDA en esta implementación.
- Cabe en equipos consumer Apple con 16 GB o más de memoria unificada; no se especifican modelos concretos de chip.
- Opciones de despliegue: paquete `nnunet-mlx` (Python 3.13), CLI `medmlx` con servidor MCP, o invocación directa desde Python mediante `nnunet_mlx.named_models.siam.run`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: repositorio de 2,8 GB; los pesos se descargan a la caché compartida de MedMLX en el primer uso.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Etiquetas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIAM v0.3 (MedMLX/siam) | nnU-Net 3D fullres, encoder residual | MRI T1/T2/FLAIR, CT | 17 + anomalías | CC-BY-4.0 | MLX (Apple Silicon), pesos en HF y Zenodo |
| SIAM original (romainVala/SIAM) | nnU-Net 3D fullres | MRI T1/T2/FLAIR, CT | 17 + anomalías | CC-BY-4.0 | PyTorch, pesos en Zenodo |
| nnU-Net genérico (arXiv:1809.10486) | nnU-Net auto-configurable | Depende del dataset | Depende del dataset | Apache-2.0 (código) | PyTorch, requiere entrenamiento por tarea |

La comparación con otros segmentadores de cabeza (por ejemplo, SynthStrip o ROBEX) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación, sin validación clínica.
- La etiqueta de anomalías tiene menor fidelidad que el resto (Dice 0,998 frente a 0,9996 en el caso sano evaluado), por lo que su uso en cuantificación de patología requiere cautela.
- El rendimiento depende de la calidad y del campo de visión del volumen de entrada; cabezas pequeñas requieren ajuste explícito de `voxel_size`.
- No se han publicado evaluaciones de sesgo ni de robustez frente a artefactos de adquisición, movimiento o metales.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos o negativos en la detección de anomalías.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero la model card restringe el uso a investigación y educación; conviene verificar la compatibilidad antes de un despliegue productivo.
- Dependencia exclusiva de Apple Silicon: no hay soporte CUDA ni variantes GGUF/int8, lo que limita el despliegue en clústeres NVIDIA.
- La conversión no incluye estado del optimizador ni alias duplicados del decoder, por lo que no es apta para reanudar entrenamiento.
- Idioma: documentación y etiquetas solo en inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/siam
- Página del modelo en MedMLX: https://medmlx.org/models/siam/
- GitHub de la conversión MLX: https://github.com/MedMLX/nnunet-mlx
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original de SIAM: https://github.com/romainVala/SIAM
- Paper de SIAM: https://arxiv.org/abs/2605.02737
- Paper de nnU-Net: https://arxiv.org/abs/1809.10486
- Pesos originales en Zenodo: https://zenodo.org/records/17733431
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia del código upstream: https://github.com/romainVala/SIAM/blob/main/LICENSE
- Dataset OpenNeuro ds000001: https://openneuro.org/datasets/ds000001
- Caso de glioma (Bartnik et al.): https://doi.org/10.5281/zenodo.22205631
