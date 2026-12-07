# MIC-DKFZ/nnUNet_brain-mets-lung-mri

## Resumen

nnUNet_brain-mets-lung-mri es un modelo de segmentacion de imagenes medicas basado en nnU-Net, desarrollado por el grupo MIC-DKFZ (Division de Computing in Medicine, Centro Aleman de Investigacion del Cancer). Se trata del modelo entrenado sobre el dataset 326, denominado Brain-Mets-Lung-MRI-Path-Segs, que aborda la segmentacion automatica de metastasis cerebrales derivadas de cancer de pulmon en resonancia magnetica preoperatoria.

El modelo resuelve un problema clinico concreto: delimitar el tumor completo y el nucleo tumoral (tumor core) en estudios de RM con secuencias T1CE y FLAIR. Para ello emplea la arquitectura nnU-Net, un metodo auto-configurable de segmentacion biomedica 3D que ajusta automaticamente el preprocesado, la arquitectura y el entrenamiento a las caracteristicas del dataset. La variante desplegada es `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres`, una U-Net residual de configuracion grande entrenada en 3D a resolucion completa.

Es relevante porque ofrece un modelo listo para usar sobre un dataset publico del TCIA (The Cancer Imaging Archive), con pesos liberados bajo licencia CC-BY-4.0 y resultados de validacion cruzada documentados. No es un modelo de lenguaje: es un segmentador de imagenes volumetricas que produce una mascara de etiquetas por vóxel a partir de dos canales de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net, variante ResEncUNetL (U-Net residual 3D, planes de configuracion grande) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repositorio de 2,9 GB en formato nnU-Net; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la metodologia nnU-Net, que configura de forma automatica el pipeline de segmentacion a partir de las propiedades del dataset (espaciado, intensidades, tamano de parche). La variante concreta es `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres`, es decir, una U-Net con bloques residuales, planes de configuracion "L" (grande) y entrenamiento volumetrico 3D a resolucion completa. El repositorio incluye tambien las variantes `nnUNetPlans` y `ResEncUNetMPlans`, con resultados de validacion cruzada ligeramente inferiores.

Los datos de entrenamiento provienen del dataset TCIA Brain-Mets-Lung-MRI-Path-Segs (version 2, 2025-11-13), con 99 estudios de 91 pacientes. Cada estudio aporta dos canales: T1CE y FLAIR. El FLAIR fue remuestreado a la rejilla del T1CE sin registro. Se excluyo un estudio cuya segmentacion caia en la zona desfigurada (defaced). Los folds de validacion cruzada estan agrupados por paciente para evitar fuga de informacion. El modelo desplegado se entreno con fold_all (todos los datos) y aplica test-time mirroring en inferencia.

## Capacidades

- Segmentacion volumetrica de metastasis cerebrales de cancer de pulmon en RM.
- Distincion de dos etiquetas: tumor completo sin el nucleo (valor 1) y nucleo tumoral (valor 2), ademas del fondo (valor 0).
- Procesamiento multimodal: combina secuencias T1CE y FLAIR como dos canales de entrada.
- Entrada en formato NIfTI (`.nii.gz`), un archivo por canal en el orden T1CE, FLAIR.
- Salida como array numpy con los valores de etiqueta por vóxel.
- Integracion via CLI (`nnUNetv2_hub predict`) y via API Python (`nnunetv2.hub.load`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo generativo de texto.

## Casos de uso

- Segmentacion preoperatoria asistida: dado un par T1CE/FLAIR de un paciente, el modelo genera una mascara de tumor completo y nucleo tumoral que el radiologo puede revisar y corregir, reduciendo el tiempo de delineacion manual.
- Cuantificacion de carga tumoral: el volumen de las etiquetas permite calcular volumen tumoral total y volumen del core, util para seguimiento longitudinal y respuesta a tratamiento.
- Investigacion en neurooncologia: generacion de segmentaciones a escala sobre cohorts del TCIA para estudios de imagenomics y radiomica, dado que el modelo esta entrenado sobre ese mismo dataset publico.
- Preprocesado para pipelines de radioterapia: las mascaras pueden servir como inicializacion para planificacion de dosis, siempre con validacion por especialista.
- Docencia y validacion de algoritmos: modelo de referencia con resultados de validacion cruzada publicados para comparar con otros segmentadores en la misma tarea.
- Prototipado clinico: la API Python permite integrar la inferencia en notebooks o servicios internos para pruebas de concepto sobre estudios anonimizados.

## Benchmarks y rendimiento

Resultados de validacion cruzada (CV Dice) publicados en la model card. La metrica agrega las predicciones de los 5 folds y promedia por etiqueta; no es comparable con metricas de reto tipo lesion-wise Dice.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,7703 | si |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,7694 | si |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,7682 | si |

No se han publicado en la informacion disponible resultados de benchmarks frente a otros modelos externos (MMLU, HumanEval, GSM8K no aplican; no hay comparacion con otros segmentadores).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un modelo 3D a resolucion completa, el consumo depende del tamano del volumen de entrada y del parche de inferencia; se recomienda GPU con al menos 16-24 GB para volumenes cerebrales completos, aunque este dato no esta confirmado por el autor.
- GPU recomendadas: no especificadas. Por la naturaleza de nnU-Net 3D fullres, son habituales A100, H100 o RTX 4090; no confirmado en la model card.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: CLI `nnUNetv2_hub predict` y API Python `nnunetv2.hub.load` (libreria `nnunet`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dataset | CV Dice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_brain-mets-lung-mri (este) | nnU-Net ResEncUNetL 3D fullres | TCIA Brain-Mets-Lung-MRI-Path-Segs | 0,7703 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNetPlans 3d_fullres (misma familia) | nnU-Net estandar 3D fullres | mismo dataset | 0,7694 | CC-BY-4.0 | incluido en el repo |
| nnUNetResEncUNetMPlans 3d_fullres (misma familia) | nnU-Net ResEnc M 3D fullres | mismo dataset | 0,7682 | CC-BY-4.0 | incluido en el repo |

No se dispone de comparacion con segmentadores externos (por ejemplo, Swin UNETR, nnFormer o MedNeXt) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un unico dataset pequeno (99 estudios, 91 pacientes) de una sola institucion (Yale); la generalizacion a otros escaneres, protocolos o poblaciones no esta validada.
- El FLAIR se remuestreo a la rejilla del T1CE sin registro, lo que puede introducir desalineaciones en casos con movimiento entre secuencias.
- Un estudio se excluyo por caer la segmentacion en zona desfigurada; el rendimiento en zonas defaced no esta caracterizado.
- La metrica CV Dice no es comparable con metricas de reto lesion-wise; el rendimiento real por lesion puede ser inferior al valor agregado.
- No es un dispositivo medico: no debe usarse para decision clinica sin supervision de un especialista y validacion regulatoria.
- Riesgo de falsos negativos en metastasis pequenas o de bajo contraste, habitual en segmentacion de lesiones.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; requiere citar nnU-Net y el dataset segun la model card.
- No procesa texto ni imagenes 2D genericas; la entrada debe ser NIfTI volumetrico con el orden de canales correcto (T1CE, FLAIR).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_brain-mets-lung-mri
- Dataset TCIA Brain-Mets-Lung-MRI-Path-Segs: https://www.cancerimagingarchive.net/collection/brain-mets-lung-mri-path-segs/
- DOI del dataset: https://doi.org/10.7937/k0sm-y874
- Paper nnU-Net (Nature Methods, 2021): Isensee et al., Nature Methods 18(2), 203-211
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al.
