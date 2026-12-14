# happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set2-to-set1-s45

## Resumen

Este repositorio contiene un checkpoint de segmentación de imágenes entrenado de forma independiente para la tarea de segmentación de nervios en imágenes de microscopía confocal corneal (CCM). El modelo es una U-Net con encoder ResNet-18 inicializado con pesos de ImageNet, desarrollada con la librería segmentation-models-pytorch. Lo publica el usuario happyRud como reproducción del trabajo de Qiao, Cao y Hou, "An Annotated Corneal Confocal Microscopy Dataset for Nerve Segmentation and Clinical Characterization" (Scientific Data, 2026).

El modelo resuelve un problema concreto: dado un recorte en escala de grises de 384×384 píxeles procedente de microscopía confocal corneal, produce una máscara binaria que identifica los píxeles pertenecientes a fibras nerviosas. Es relevante porque el artículo original y su repositorio no publican un checkpoint oficial de segmentación, de modo que esta reproducción independiente ofrece un punto de partida verificable para quien quiera reentrenar o evaluar sobre el dataset CCM-Seg.

Se trata de un modelo pequeño, con 14.333.521 parámetros totales y un tamaño de repositorio de 0,1 GB, orientado exclusivamente a investigación en imagen médica. No es un modelo de lenguaje ni un modelo multimodal general: su alcance se limita a la segmentación binaria de una modalidad de imagen muy específica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-18 (segmentation-models-pytorch) |
| Parametros totales | 14.333.521 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP32) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Canales de entrada | 1 (escala de grises) |
| Resolucion de entrada | 384 × 384 |
| Clases de salida | 1 (segmentacion binaria, sigmoide > 0,5) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net clásica con encoder ResNet-18, inicializado con pesos de ImageNet, adaptada a una única canal de entrada (escala de grises) y una única clase de salida. La función de pérdida combina Dice y soft-clDice con pesos iguales, una elección habitual en segmentación de estructuras tubulares finas como las fibras nerviosas, donde la métrica clDice penaliza mejor las desconexiones topológicas que el Dice estándar.

El entrenamiento se realizó sobre el split Set2 del dataset CCM-Seg (revisión 18779434, licencia CC BY 4.0), dividido a nivel de participante con la ratio de validación oficial de 0,1 y semilla de split 42. Se usaron 20 épocas, batch de 8, optimizador Adam con tasa 0,001, precisión FP32 y semillas de entrenamiento 42–46 (esta ficha corresponde a la semilla 45, ya que las cinco semillas del artículo no estaban disponibles). El checkpoint seleccionado minimiza la pérdida de validación. El entrenamiento se ejecutó en una V100 con PyTorch 2.6.0, Lightning 2.6.6 y segmentation-models-pytorch 0.5.0, hardware y versiones que difieren de los del artículo original.

## Capacidades

- Segmentación binaria de fibras nerviosas en imágenes de microscopía confocal corneal en escala de grises a 384×384.
- Inferencia determinista mediante umbral estricto de sigmoide > 0,5 para clasificar píxeles como nervio.
- Carga directa con `safetensors.torch.load_file` y `segmentation_models_pytorch.Unet`, con `strict=True`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento, visión general, audio ni otras modalidades.

## Casos de uso

- Reproducción de resultados científicos: sirve para verificar la métrica clDice reportada en el artículo original sobre el conjunto de test Set1, comparando la semilla 45 con las cinco ejecuciones del paper.
- Punto de partida para reentrenamiento: al no existir checkpoint oficial, este modelo permite inicializar un pipeline de segmentación corneal y ajustar hiperparámetros sobre el dataset CCM-Seg.
- Evaluación de robustez entre dominios: entrenado en Set2 y evaluado en Set1, es útil para estudiar la variabilidad entre conjuntos de adquisición distintos en imagen médica.
- Análisis morfológico de fibras nerviosas: las máscaras generadas pueden alimentar métricas de densidad, longitud y ramificación de nervios para caracterización clínica.
- Docencia y experimentación con U-Net en imagen biomédica: por su tamaño reducido (14,3 M de parámetros) y su licencia de datos CC BY 4.0, es adecuado para prácticas sobre segmentación médica.
- Integración en pipelines de investigación con segmentation-models-pytorch: permite incorporar el modelo como baseline en estudios comparativos frente a otras arquitecturas de segmentación.

## Benchmarks y rendimiento

| Fuente | clDice medio | IC 95% |
|---|---:|---|
| Artículo, cinco ejecuciones | 0,8884 ± 0,0048 SD | No reportado |
| Checkpoint oficial | no disponible | — |
| Reproducción independiente, semilla 45 | 0,885273 | [0,875610, 0,893923] |

La diferencia de esta semilla respecto al artículo es de −0,003127. La evaluación se realizó sobre las 210 imágenes de Set1 de 34 participantes, cada una una sola vez. El intervalo de confianza se calculó con 2.000 réplicas de bootstrap a nivel de participante y captura la variabilidad de muestreo del test condicionada a esta semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, por debajo de 2 GB en FP32 dado el tamaño del modelo (14,3 M de parámetros) y la resolución de entrada de 384×384.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento original se hizo en una V100.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs con 4 GB de VRAM.
- Despliegue: al ser un modelo de PyTorch con segmentation-models-pytorch, se sirve con TorchServe, FastAPI o un script de inferencia directo; no aplican vLLM, llama.cpp ni Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (U-Net ResNet-18) | 14,3 M | 384×384, 1 canal | clDice 0,885273 (Set1) | no disponible | Hugging Face |
| Checkpoint oficial del artículo | no disponible | 384×384, 1 canal | clDice 0,8884 (media de 5 ejecuciones) | no disponible | No publicado |
| Otras arquitecturas de segmentación (p. ej. U-Net con encoder más profundo) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría más allá del propio artículo de referencia.

## Limitaciones y advertencias

- No existe checkpoint oficial del artículo, por lo que la comparación directa con los resultados publicados queda limitada a métricas agregadas.
- El modelo se entrenó con una única semilla (45) y 20 épocas; el artículo usó cinco semillas no disponibles, de modo que la variabilidad entre ejecuciones no está caracterizada aquí.
- Hardware y versiones de software difieren de los del artículo original, lo que puede introducir pequeñas desviaciones numéricas.
- El modelo está especializado en una única modalidad (microscopía confocal corneal en escala de grises) y no generaliza a otras tareas de segmentación.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos y negativos en la máscara binaria, especialmente en imágenes fuera de la distribución de Set2.
- La licencia del checkpoint no está especificada, lo que impide confirmar si su uso comercial está permitido; los datos de entrenamiento sí son CC BY 4.0.
- El repositorio original de GitHub no especificaba licencia de software en la revisión fijada, lo que añade incertidumbre sobre la reutilización del código.
- No debe usarse como herramienta de diagnóstico clínico sin validación adicional y supervisión profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set2-to-set1-s45
- Artículo de referencia: https://doi.org/10.1038/s41597-026-07418-6
- Repositorio del artículo: https://github.com/qlnfm/CCM-Seg
- Librería segmentation-models-pytorch: https://github.com/qubvel-org/segmentation_models.pytorch
