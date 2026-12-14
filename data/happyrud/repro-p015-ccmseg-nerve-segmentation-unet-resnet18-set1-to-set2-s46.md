# happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set1-to-set2-s46

## Resumen

Este repositorio contiene un checkpoint de segmentación de imágenes entrenado de forma independiente para la tarea de segmentación de nervios en microscopía confocal corneal (CCM). Se trata de una reproducción del trabajo de Qiao, Cao y Hou, publicado en *Scientific Data* (2026), que introduce el conjunto de datos CCM-Seg para segmentación de nervios y caracterización clínica. El autor del repositorio, happyRud, entrena una U-Net con encoder ResNet-18 usando el split Set1 del dataset y evalúa sobre Set2, con la semilla 46.

El modelo resuelve un problema concreto de visión por computador biomédica: identificar píxeles de nervio en imágenes de microscopía confocal de la córnea, una tarea relevante para el diagnóstico de neuropatías periféricas como la neuropatía diabética. Al no existir un checkpoint oficial publicado por los autores del paper, esta reproducción independiente cubre un hueco práctico para quien necesite un punto de partida reproducible.

Arquitectónicamente es una U-Net estándar con encoder ResNet-18 preentrenado en ImageNet, 14.333.521 parámetros y entrada en escala de grises de 384×384 píxeles. El contexto relevante no es textual sino visual: la ventana de entrada es una imagen de 384×384 y la salida es una máscara binaria de la misma resolución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-18 (segmentation-models-pytorch) |
| Parámetros totales | 14.333.521 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 384×384, 1 canal) |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente FP32) |
| Idiomas soportados | no disponible (modelo de visión, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una U-Net clásica implementada con la librería segmentation-models-pytorch 0.5.0, con encoder ResNet-18 inicializado con pesos de ImageNet y adaptado a una única canal de entrada (escala de grises). La cabeza de segmentación produce una salida de un canal que se umbraliza con sigmoide estricta (> 0.5) para obtener la máscara binaria de nervio. La entrada de inferencia son imágenes en escala de grises de 384×384 normalizadas a [0,1].

El entrenamiento usó el split Set1 del dataset CCM-Seg (revisión 18779434, CC BY 4.0), dividido a nivel de participante con ratio de validación oficial 0.1 y semilla de split 42. Se entrenaron 20 épocas con batch de 8, optimizador Adam a 0.001, precisión FP32 y una función de pérdida que combina Dice y soft-clDice con pesos iguales. El checkpoint seleccionado minimiza la pérdida de validación. El autor indica que las semillas del paper original no estaban disponibles y que se eligieron semillas 42–46, usando hardware y versiones de software distintas a las del paper (V100, PyTorch 2.6.0, Lightning 2.6.6).

## Capacidades

- Segmentación binaria de nervios en imágenes de microscopía confocal corneal (CCM) en escala de grises.
- Entrada de imagen de un solo canal a 384×384 píxeles; salida de máscara binaria de la misma resolución.
- Entrenamiento con pérdida combinada Dice + soft-clDice, orientada a métricas de solapamiento topológico en estructuras tubulares finas.
- No soporta tool calling ni function calling: es un modelo puramente de visión, sin interfaz de texto.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- Capacidad especial: umbral de decisión estricto (> 0.5) para clasificar píxeles de nervio, documentado en la model card.

## Casos de uso

- Investigación en neuropatía diabética: el modelo segmenta fibras nerviosas en imágenes CCM para cuantificar densidad y morfología nerviosa, un biomarcador establecido en estudios clínicos. Su entrenamiento específico en CCM-Seg lo hace adecuado para este dominio concreto.
- Reproducción y validación de resultados científicos: sirve como checkpoint de referencia para replicar las métricas clDice del paper de Qiao et al., ya que los autores no publicaron pesos oficiales.
- Punto de partida para fine-tuning: al ser una U-Net ResNet-18 ligera (14,3 M de parámetros), puede reentrenarse con datasets propios de segmentación de estructuras tubulares en imágenes médicas.
- Preprocesado en pipelines de análisis de imágenes oftalmológicas: integrable como paso de segmentación previo a la extracción de características morfológicas (longitud, tortuosidad, densidad de fibras) en herramientas de análisis automatizado.
- Docencia y experimentación en segmentación biomédica: su tamaño reducido y su licencia de código subyacente (segmentation-models-pytorch) lo hacen manejable en entornos académicos con recursos limitados.
- Benchmark de reproducibilidad: útil para estudiar la variabilidad entre semillas y configuraciones de hardware en tareas de segmentación médica, dado que el autor documenta la comparación con las cinco ejecuciones del paper.

## Benchmarks y rendimiento

El único benchmark reportado en la información disponible es el clDice sobre el conjunto de test externo Set2 (200 imágenes de 54 participantes):

| Fuente | clDice medio | IC 95% |
|---|---:|---:|
| Paper, cinco ejecuciones | 0,9154 ± 0,0048 DE | No reportado |
| Checkpoint oficial | No disponible | — |
| Reproducción independiente, semilla 46 | 0,920501 | [0,916129, 0,924732] |

La diferencia para esta semilla es de +0,005101 respecto a la media del paper. El intervalo de confianza se calculó con 2.000 réplicas bootstrap a nivel de participante y captura la variabilidad de muestreo del test condicionada a esta semilla. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (14,3 M de parámetros, ~57 MB de pesos); el consumo real dependerá del tamaño de batch y de las activaciones intermedias, pero es holgadamente manejable en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el autor entrenó en una V100, pero la inferencia cabe en GPUs consumer modestas (GTX 1650, RTX 3050, etc.).
- Cabe en GPU consumer: sí, sin problema, en prácticamente cualquier GPU dedicada moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con segmentation-models-pytorch y safetensors (ver snippet de la model card); exportable a TorchScript u ONNX para servir con ONNX Runtime o TensorRT. No aplican vLLM, llama.cpp ni Ollama por ser un modelo de visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (U-Net ResNet-18) | 14,3 M | 384×384, 1 canal | Segmentación de nervios CCM | no disponible | Hugging Face |
| Checkpoint oficial del paper CCM-Seg | no disponible | no disponible | Segmentación de nervios CCM | no disponible | No publicado |
| U-Net genérica de segmentation-models-pytorch | variable según encoder | variable | Segmentación de imágenes general | licencia de la librería | Pública |

No se dispone de información sobre otros modelos comparables específicos para segmentación de nervios en CCM. La comparación más directa es con el checkpoint oficial del paper, que no está disponible públicamente.

## Limitaciones y advertencias

- Licencia no especificada: el repositorio no declara licencia, y el repositorio GitHub original del paper tampoco especificaba licencia de software en la revisión fijada. El uso comercial queda en un limbo legal que conviene aclarar antes de cualquier despliegue en producción.
- Dominio muy restringido: el modelo solo se ha entrenado y evaluado en imágenes CCM en escala de grises de 384×384; no generaliza a otras modalidades de imagen ni a otras resoluciones sin reentrenamiento.
- Riesgo de sobreajuste al dataset: al entrenarse únicamente con Set1 (con validación del 10 %), su rendimiento en poblaciones o equipos de captura distintos a los del dataset CCM-Seg no está caracterizado.
- Sesgos poblacionales: el dataset proviene de una cohorte concreta de 54 participantes en test; no hay información sobre diversidad demográfica, tipo de microscopio o condiciones de captura, lo que puede introducir sesgos sistemáticos.
- Reproducibilidad parcial: las semillas del paper original no estaban disponibles y el hardware y versiones de software difieren, por lo que la comparación con las cinco ejecuciones del paper no es una replicación exacta.
- Umbral fijo: la inferencia usa un umbral estricto > 0.5 documentado; en producción podría requerir calibración del umbral según la aplicación.
- Sin garantías clínicas: es un checkpoint de investigación; no está validado como dispositivo médico ni debe usarse para diagnóstico sin supervisión facultativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set1-to-set2-s46
- Paper de referencia: https://doi.org/10.1038/s41597-026-07418-6
- Código de los autores: https://github.com/qlnfm/CCM-Seg
- Dataset CCM-Seg (revisión 18779434, CC BY 4.0): no disponible enlace directo en la información proporcionada
- Librería segmentation-models-pytorch: no disponible enlace directo en la información proporcionada
