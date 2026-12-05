# MIC-DKFZ/nnUNet_msd-colon

## Resumen

nnU-Net msd-colon es un modelo de segmentación semántica 3D para imagen médica, concretamente para la detección del tumor primario de colon en tomografías computarizadas (CT). Lo desarrolla el grupo MIC-DKFZ (División de Imagen Médica Computacional del German Cancer Research Center, DKFZ) y se distribuye como un checkpoint de nnU-Net v2 entrenado sobre la tarea Task10_Colon del Medical Segmentation Decathlon (MSD). El problema que resuelve es la delineación automática de la lesión tumoral en volúmenes CT, una tarea de segmentación binaria (fondo frente a tumor de colon) que en la práctica clínica resulta laboriosa y con alta variabilidad interobservador.

El modelo no es un LLM ni un transformer generativo: es una red convolucional 3D del tipo U-Net residual (ResEncUNet) configurada automáticamente por el pipeline nnU-Net, con planes `nnUNetResEncUNetLPlans` y entrenamiento `3d_fullres`. Se sirve con la librería nnunet y se integra mediante el comando `nnUNetv2_hub predict` o la API `nnunetv2.hub.load`. Su relevancia actual radica en que es un ejemplo de modelo de referencia reproducible y de pesos abiertos para una tarea oncológica concreta, con resultados de validación cruzada publicados en el propio repositorio.

El repositorio ocupa 3,3 GB y contiene los pesos, las predicciones de validación de cada fold y los ficheros summary.json, además de los splits. La licencia es CC-BY-SA-4.0, la misma que la del dataset de origen, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net residual 3D (ResEncUNet) configurada por nnU-Net v2, planes `nnUNetResEncUNetLPlans`, variante `3d_fullres` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación por parche 3D; el campo receptivo y el tamaño de parche dependen de los planes de nnU-Net) |
| Tipos de cuantizacion | no disponible (pesos en precisión completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; entrada de imagen CT en formato `.nii.gz`) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | checkpoints de nnU-Net v2 (repositorio de 3,3 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 3D con bloques residuales (ResEncUNet), una de las variantes propuestas en nnU-Net Revisited (MICCAI 2024). nnU-Net se encarga de forma automática de la configuración del preprocesado, la selección de parches, la augmentación y el esquema de entrenamiento a partir de las propiedades del dataset, de modo que el modelo resultante es específico para esta tarea y no un modelo generalista. La variante desplegada es `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` con `fold_all` (entrenamiento con todos los casos etiquetados) e inferencia con test-time mirroring.

Los datos de entrenamiento proceden de la tarea Task10_Colon del Medical Segmentation Decathlon (versión 1.0, 06/08/2018): 126 casos etiquetados en `imagesTr/labelsTr` y 64 casos de test sin etiquetar en `imagesTs`. Se trata de CT de pacientes sometidos a resección de cáncer de colon primario en el Memorial Sloan Kettering Cancer Center, con protocolos heterogéneos y muchas exploraciones derivadas de instituciones externas. No se han realizado cambios sobre los datos originales. No se documenta en la información disponible el número de épocas, el volumen de tokens ni el uso de RLHF/DPO (no aplica en este tipo de modelo). La innovación técnica destacable es la configuración automática de nnU-Net y el uso de bloques residuales en la U-Net, junto con el entrenamiento con todos los folds y el espejado en inferencia.

## Capacidades

- Segmentación binaria 3D de tumor primario de colon en CT: etiqueta 0 para fondo y 1 para tumor primario de colon.
- Entrada de un único canal de imagen CT en formato NIfTI (`.nii.gz`).
- Salida como array NumPy con los valores de etiqueta indicados, o como fichero de segmentación.
- Inferencia con test-time mirroring para mejorar la robustez de la predicción.
- Ejecución mediante CLI (`nnUNetv2_hub predict msd-colon -i image.nii.gz -o seg.nii.gz`) y API de Python (`nnunetv2.hub.load`).
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de razonamiento: es un modelo puramente de segmentación de imagen médica.

## Casos de uso

- Delineación preoperatoria del tumor de colon: el modelo genera una máscara del tumor primario sobre el CT para apoyar la planificación quirúrgica, reduciendo el tiempo de contorneo manual y sirviendo como punto de partida que el radiólogo revisa y corrige.
- Investigación oncológica y análisis volumétrico: permite extraer de forma automatizada el volumen tumoral y su localización en cohortes retrospectivas de CT, facilitando estudios de correlación entre volumen y pronóstico.
- Cuantificación de carga tumoral en ensayos clínicos: al ser un modelo reproducible con pesos abiertos, se puede aplicar de forma consistente sobre series de imágenes para medir cambios de volumen entre exploraciones.
- Preprocesado en pipelines de radiómica: la máscara generada se usa como entrada para la extracción de características radiómicas del tumor, evitando la dependencia de segmentaciones manuales en cada caso.
- Docencia y validación de métodos de segmentación: sirve como referencia de nnU-Net sobre un dataset público (MSD Task10_Colon) para comparar nuevas propuestas de segmentación 3D en condiciones controladas.
- Evaluación de robustez frente a heterogeneidad de protocolos: al haberse entrenado con exploraciones de múltiples instituciones y protocolos, es útil para probar la generalización de sistemas de segmentación en entornos reales.
- Herramienta de segunda lectura en radiología: integrada en un visor, puede resaltar regiones candidatas de tumor para que el especialista las confirme, actuando como apoyo a la decisión y no como diagnóstico autónomo.

## Benchmarks y rendimiento

Los resultados publicados en el repositorio son de validación cruzada (CV Dice) de nnU-Net, con las predicciones de validación de los 5 folds agrupadas. No son comparables con métricas de reto como Dice por lesión.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,4808 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,4643 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,4560 | sí |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Al ser una U-Net 3D con planes `3d_fullres`, el consumo depende del tamaño de parche configurado por nnU-Net y del volumen de entrada; se recomienda GPU con al menos 16-24 GB para volúmenes CT completos, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. Por el tipo de carga (convoluciones 3D sobre parches), una GPU profesional tipo A100 o H100 ofrece margen amplio; una RTX 4090 también es plausible para inferencia, pero no se documenta.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: CLI `nnUNetv2_hub predict` y API `nnunetv2.hub.load` de la librería nnunet (nnU-Net v2). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto / entrada | CV Dice | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nnU-Net msd-colon (este) | Segmentación tumor colon | ResEncUNet 3D | CT `.nii.gz`, parche 3D | 0,4808 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |
| nnU-Net `nnUNetPlans` 3d_fullres | Segmentación tumor colon | U-Net 3D | CT `.nii.gz`, parche 3D | 0,4643 | CC-BY-SA-4.0 | Incluido en el mismo repo como variante |
| nnU-Net `nnUNetResEncUNetMPlans` 3d_fullres | Segmentación tumor colon | ResEncUNet 3D (M) | CT `.nii.gz`, parche 3D | 0,4560 | CC-BY-SA-4.0 | Incluido en el mismo repo como variante |

No se dispone en la información proporcionada de comparaciones con otros modelos externos de segmentación de colon (por ejemplo, variantes de Swin UNETR o MONAI) con métricas sobre este mismo dataset.

## Limitaciones y advertencias

- El CV Dice de 0,4808 es moderado: la segmentación de tumores de colon es una tarea difícil, con lesiones pequeñas y bordes poco definidos, por lo que las predicciones requieren revisión experta.
- El modelo está entrenado exclusivamente sobre Task10_Colon del MSD; no generaliza necesariamente a otros órganos, modalidades ni a CT con protocolos muy distintos a los del dataset.
- No es un dispositivo médico ni está validado clínicamente: no debe usarse para diagnóstico autónomo ni para decisiones terapéuticas sin supervisión de un especialista.
- La licencia CC-BY-SA-4.0 impone compartir las obras derivadas bajo la misma licencia y exige atribución; conviene revisar las implicaciones antes de un uso comercial o de integrarlo en productos propietarios.
- Riesgo de sesgo por la composición del dataset: procede de una única institución principal (Memorial Sloan Kettering) con exploraciones derivadas, lo que puede infrarepresentar poblaciones y equipos distintos.
- No se documentan análisis de sesgo demográfico ni de equidad, ni métricas de calibración de incertidumbre.
- El repositorio no incluye información sobre cuantización ni sobre optimizaciones de inferencia; el despliegue en producción requerirá pruebas propias de latencia y memoria.
- No procesa texto ni lenguaje natural: cualquier expectativa de uso como modelo conversacional o de razonamiento es inaplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-colon
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper del dataset MSD (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper del reto MSD (Nature Communications, 2022): https://doi.org/10.1038/s41467-022-30695-9
- nnU-Net Nature Methods (2021): referencia bibliográfica citada en la model card (Isensee et al., Nature Methods 18(2), 203-211)
- nnU-Net Revisited (MICCAI 2024): referencia bibliográfica citada en la model card (Isensee et al., 2024)
