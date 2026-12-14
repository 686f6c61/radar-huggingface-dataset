# happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set2-to-set1-s44

## Resumen

Este repositorio contiene un checkpoint de segmentación de imágenes obtenido mediante una reproducción independiente del trabajo de Qiao, Cao y Hou, publicado en *Scientific Data* (2026) bajo el título "An Annotated Corneal Confocal Microscopy Dataset for Nerve Segmentation and Clinical Characterization". El modelo segmenta fibras nerviosas en imágenes de microscopía confocal corneal (CCM), una técnica de imagen no invasiva empleada en el estudio de neuropatías de fibra pequeña, como la neuropatía diabética. Lo desarrolla el usuario de Hugging Face happyRud como parte de un esfuerzo de replicación, no el equipo autor del dataset original.

Técnicamente es una U-Net con encoder ResNet-18 preentrenado en ImageNet, implementada con la librería segmentation-models-pytorch. El modelo opera sobre entradas de un solo canal en escala de grises de 384×384 píxeles y produce una máscara binaria de nervio mediante un umbral sigmoide estricto de 0,5. Cuenta con 14.333.521 parámetros y un tamaño de repositorio de 0,1 GB.

Su relevancia es acotada pero específica: el paper original y el repositorio de los autores no publican un checkpoint oficial de segmentación, de modo que este tipo de reproducciones independientes son la única vía práctica para disponer de pesos reutilizables y verificables para la tarea. El checkpoint corresponde a una ejecución concreta (semilla 44) del escenario de transferencia Set2 → Set1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-18 (segmentation-models-pytorch) |
| Parametros totales | 14.333.521 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 384×384 píxeles, 1 canal) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidad de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net clásica con encoder ResNet-18 inicializado con pesos de ImageNet, adaptada a una única entrada de canal (`in_channels=1`) y una única salida (`classes=1`). La cabeza de segmentación produce un mapa de probabilidad por píxel que se binariza con un umbral sigmoide estricto mayor que 0,5 para identificar píxeles de nervio. La entrada de inferencia son imágenes en escala de grises de 384×384 reescaladas al rango [0,1].

El entrenamiento se realizó sobre el conjunto Set2 del dataset CCM-Seg (revisión 18779434, licencia CC BY 4.0), dividido a nivel de participante con la ratio de validación oficial de 0,1 y semilla de partición 42. Se emplearon 20 épocas, tamaño de lote 8, optimizador Adam con tasa de aprendizaje 0,001 y precisión FP32. La función de pérdida combina Dice y soft-clDice con pesos iguales, y el checkpoint conserva el estado que minimiza la pérdida de validación. El entrenamiento se ejecutó en una V100 con PyTorch 2.6.0, Lightning 2.6.6 y segmentation-models-pytorch 0.5.0. Dado que las cinco semillas del paper no estaban disponibles, la replicación utilizó las semillas 42 a 46, de las cuales esta ficha corresponde a la semilla 44.

## Capacidades

- Segmentación binaria de fibras nerviosas en imágenes de microscopía confocal corneal.
- Procesamiento de imágenes en escala de grises de un solo canal a resolución 384×384.
- Transferencia entre subconjuntos del dataset (entrenado en Set2, evaluado en Set1).
- Salida de máscara de probabilidad por píxel, binarizable con umbral configurable.
- No dispone de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa texto).
- Sin modo thinking, visión general, audio ni otras modalidades fuera de la imagen médica de entrada.

## Casos de uso

- Investigación en neuropatía de fibra pequeña: el modelo permite obtener máscaras de nervio de forma automática sobre imágenes CCM para cuantificar densidad y morfología de fibras, sustituyendo la anotación manual en estudios poblacionales.
- Reproducción y validación de resultados científicos: sirve como referencia independiente para comparar métricas clDice frente al paper original, ya que los autores no publican checkpoint oficial.
- Preprocesado en pipelines de análisis clínico: integrado en un flujo que recibe imágenes de microscopio confocal y entrega máscaras binarias listas para el cálculo de biomarcadores corneales.
- Docencia y formación en segmentación médica: al ser una U-Net ResNet-18 pequeña (14,3 M de parámetros), resulta adecuada para demostrar transferencia entre conjuntos y evaluación a nivel de participante.
- Punto de partida para fine-tuning: los pesos pueden inicializar modelos que se adapten a otros microscopios o protocolos de captura con pocos datos etiquetados.
- Evaluación de robustez entre dominios: el escenario Set2 → Set1 permite estudiar la degradación del rendimiento al cambiar de subconjunto de adquisición, útil para investigar generalización en imagen médica.

## Benchmarks y rendimiento

| Fuente | clDice medio | IC 95% |
|---|---:|---|
| Paper, cinco ejecuciones | 0,8884 ± 0,0048 SD | No reportado |
| Checkpoint oficial | No disponible | — |
| Reproducción independiente, semilla 44 | 0,889219 | [0,880154, 0,897475] |

La diferencia para esta semilla respecto al paper es de +0,000819. Se evaluaron las 210 imágenes de Set1 procedentes de 34 participantes, una vez cada una. El intervalo de confianza se calculó con 2000 réplicas de bootstrap a nivel de participante y captura la variabilidad de muestreo del test condicionada a esta semilla. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 14,3 M de parámetros en FP32 el modelo ocupa aproximadamente 57 MB de pesos, por lo que cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM efectiva para lotes pequeños a 384×384.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento de referencia se realizó en una V100. Para inferencia bastan tarjetas de gama de entrada.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y `segmentation_models_pytorch.Unet`; exportable a TorchScript u ONNX para servir con ONNX Runtime o Triton; no se documentan variantes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Este checkpoint (semilla 44) | U-Net ResNet-18 | 14,3 M | 384×384, 1 canal | clDice 0,889219 en Set1 | no disponible | Hugging Face |
| Checkpoint oficial del paper CCM-Seg | no disponible | no disponible | no disponible | no disponible | no disponible | No publicado |
| Otras semillas de la reproducción (42-46) | U-Net ResNet-18 | 14,3 M | 384×384, 1 canal | no disponible en esta ficha | no disponible | Mismo autor, presumiblemente |

No se dispone de información sobre otros modelos comparables de segmentación de nervio corneal en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con un único dataset (CCM-Seg) y un protocolo de captura concreto; puede degradarse con imágenes de otros microscopios, resoluciones o condiciones de iluminación.
- Riesgo de alucinación: en segmentación, el equivalente es la producción de máscaras espurias o la omisión de fibras finas; el umbral estricto de 0,5 puede infra-segmentar nervios de bajo contraste.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está restringida a imágenes de un canal a 384×384, y no se documenta comportamiento con otros tamaños o canales.
- Restricciones de licencia: la licencia del checkpoint no está disponible, lo que impide confirmar si se permite uso comercial. Los datos de entrenamiento son CC BY 4.0, pero el repositorio original de GitHub no especificaba licencia de software en la revisión fijada.
- Caveat para producción: es una reproducción independiente, no un modelo validado clínicamente; no debe usarse para diagnóstico sin validación adicional y supervisión médica.
- La evaluación se limita a una única semilla (44) y al escenario Set2 → Set1; la variabilidad entre semillas no está cuantificada en esta ficha.
- Diferencias de hardware y software respecto al paper (V100, PyTorch 2.6.0, Lightning 2.6.6, segmentation-models-pytorch 0.5.0) pueden afectar a la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set2-to-set1-s44
- Paper de referencia: https://doi.org/10.1038/s41597-026-07418-6
- Repositorio de los autores: https://github.com/qlnfm/CCM-Seg (commit b1581f375a0cffd97293e93885bad108f4619da5)
- Dataset CCM-Seg (revisión 18779434): no disponible como enlace directo en la información proporcionada
