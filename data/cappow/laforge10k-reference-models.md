# CapPow/laforge10k-reference-models

## Resumen

LaForge10k – Reference Segmentation Checkpoints es una colección de pesos de referencia publicada por CapPow para verificar las métricas reportadas en un estudio sobre mezcla de datos sintéticos en segmentación semántica (Powell et al., en prensa). No es un modelo de lenguaje ni un modelo generativo: son checkpoints de DeepLabV3 con backbone ResNet101 entrenados para segmentación de imágenes de especímenes de herbario. El repositorio agrupa ocho checkpoints que corresponden a distintas proporciones de datos reales frente a sintéticos en dos conjuntos de datos (Hussein y Milleville).

El propósito declarado por el autor es exclusivamente reproducibilidad científica: todos los modelos comparten una configuración de entrenamiento fija (arquitectura, optimizador, aumento de datos y número máximo de épocas) para aislar el efecto de la mezcla de datos sintéticos. El autor advierte explícitamente que los pesos no están optimizados para rendimiento máximo y no deben usarse como modelos de segmentación en producción. El tamaño del repositorio es de 6,7 GB, coherente con ocho checkpoints de DeepLabV3-ResNet101 más los datos de test.

La relevancia de esta ficha es acotada: se trata de material de verificación para un artículo académico, no de un modelo desplegable. Aun así, resulta útil para investigadores que quieran reproducir los resultados de mezcla de datos sintéticos o reutilizar los pesos como punto de partida controlado en experimentos de segmentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeepLabV3 con backbone ResNet101 (segmentación semántica) |
| Parámetros totales | no disponible (no se indica en la model card; DeepLabV3-ResNet101 ronda los 58-60 M en la implementación de torchvision, dato no confirmado por el autor) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`.pt` / `.pth`) con diccionario `model_state_dict`, metadatos de entrenamiento y métricas de validación/test |

## Arquitectura y entrenamiento

Los checkpoints son DeepLabV3 con backbone ResNet101, inicializados desde pesos preentrenados en COCO con etiquetas VOC (`DeepLabV3_ResNet101_Weights.COCO_WITH_VOC_LABELS_V1` de torchvision) y con la cabeza clasificadora reemplazada por una convolución 1×1 cuyo número de canales de salida depende del conjunto: 2 clases para Hussein (fondo/hoja) y 5 clases para Milleville (otro/planta/barra de escala/notas/carta de color). Según la model card, todos los modelos comparten una configuración de entrenamiento idéntica y fija (arquitectura, optimizador, aumento de datos y número máximo de épocas) elegida para aislar el efecto de la mezcla de datos sintéticos de las variables de optimización del modelo.

El eje experimental es la proporción de datos reales frente a sintéticos: los checkpoints cubren desde 0 % real / 100 sintéticos hasta 100 % real / 0 sintéticos, pasando por mezclas intermedias (por ejemplo, 1 % real / 377 sintéticos en Hussein o 20 % real / 500 sintéticos en Milleville). Los datos sintéticos provienen del dataset LaForge10k (Zenodo, licencia MIT) y los datos de test han sido armonizados: rotados, remuestreados a 640×960 y alineados en valores de clase según la tabla de armonización de la model card. No se detalla en la información disponible el número de tokens ni composición del dataset de entrenamiento más allá de las proporciones real/sintético indicadas.

## Capacidades

- Segmentación semántica de imágenes de especímenes de herbario en dos taxonomías: binaria (Hussein: fondo/hoja) y de cinco clases (Milleville: otro, planta, barra de escala, notas, carta de color).
- Verificación de métricas de un artículo científico: cada checkpoint reproduce una celda concreta de la matriz de resultados de mezcla de datos.
- Punto de partida controlado para experimentos de mezcla de datos reales/sintéticos en segmentación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la segmentación para la que fue entrenado.

## Casos de uso

- Reproducción de resultados académicos: cargar cada checkpoint con el script de la model card y evaluar sobre `test_data/` para verificar los valores de IoU y mIoU reportados en el artículo de Powell et al.
- Estudio del efecto de datos sintéticos: comparar los ocho checkpoints para aislar cuánto aporta la mezcla sintética frente al entrenamiento solo con datos reales en cada conjunto.
- Docencia e investigación en segmentación: usar los checkpoints como ejemplo de configuración fija y controlada para enseñar experimentación reproducible en visión por computador.
- Punto de partida para fine-tuning en herbarios: reutilizar los pesos como inicialización en dominios botánicos similares, aceptando que no están optimizados para rendimiento máximo.
- Auditoría de pipelines de conversión de datasets: emplear los notebooks de conversión del repositorio de GitHub junto con los checkpoints para validar la armonización de clases.
- Validación de infraestructura de evaluación: comprobar que un entorno de evaluación propio (carga de pesos, preprocesado a 640×960, alineación de máscaras) produce las mismas métricas que las publicadas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son las métricas de test de cada checkpoint, extraídas de la model card:

| Conjunto | Checkpoint | Real / Synth | Métrica de test |
|---|---|---|---|
| Hussein | `Hussein_mixing_4_real_0_synth.pt` | 1 % / 0 | IoU (leaf) = 0,9387 |
| Hussein | `Hussein_mixing_4_real_377_synth.pt` | 1 % / 377 | IoU (leaf) = 0,9736 |
| Hussein | `Hussein_mixing_0_real_100_synth.pt` | 0 / 100 | IoU (leaf) = 0,6163 |
| Hussein | `Hussein_mixing_377_real_0_synth.pt` | 100 % / 0 | IoU (leaf) = 0,9840 |
| Milleville | `Milleville_mixing_38_real_0_synth.pt` | 20 % / 0 | mIoU = 0,7425 |
| Milleville | `Milleville_mixing_38_real_500_synth.pt` | 20 % / 500 | mIoU = 0,8515 |
| Milleville | `Milleville_mixing_0_real_100_synth.pt` | 0 / 100 | mIoU = 0,6095 |
| Milleville | `Milleville_mixing_190_real_0_synth.pt` | 100 % / 0 | mIoU = 0,9013 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un DeepLabV3-ResNet101 en FP32 requiere típicamente varios GB de VRAM, pero el autor no publica cifras.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; el modelo se carga con `torch.load` y `torchvision`, por lo que en principio puede ejecutarse en GPU de consumo si la memoria es suficiente, pero no hay datos publicados.
- Opciones de despliegue: carga mediante PyTorch y torchvision (script incluido en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaForge10k reference checkpoints | DeepLabV3 + ResNet101 | no disponible | no aplica | MIT | Hugging Face (repo CapPow) |
| DeepLabV3-ResNet101 (torchvision, COCO/VOC) | DeepLabV3 + ResNet101 | no disponible | no aplica | BSD-3-Clause (torchvision) | torchvision |
| DeepLabV3-MobileNetV3 (torchvision) | DeepLabV3 + MobileNetV3 | no disponible | no aplica | BSD-3-Clause (torchvision) | torchvision |
| Segment Anything (SAM) | ViT + prompt encoder | no disponible | no aplica | Apache 2.0 | Meta AI |

La comparación con alternativas genéricas es limitada porque los checkpoints de LaForge10k están especializados en herbarios y su propósito es la verificación de métricas, no el rendimiento general. No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente que los pesos no están optimizados para rendimiento máximo y no deben usarse como modelos de segmentación en producción.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre herbarios, el dominio está restringido a ese tipo de imágenes.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de segmentaciones erróneas fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo opera sobre imágenes de 640×960 tras la armonización descrita.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el autor desaconseja el uso en producción por motivos de calidad, no de licencia.
- Caveat importante: los datos de test de Hussein provienen de un dataset con licencia CC-BY-4.0 y los de Milleville de una publicación de 2023; conviene revisar las condiciones de atribución al redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/CapPow/laforge10k-reference-models
- GitHub del proyecto: https://github.com/CapPow/synthetic_segmentation
- Notebooks de conversión de datasets: https://github.com/CapPow/synthetic_segmentation/tree/main/dataset_conversions
- Código de entrenamiento: https://github.com/CapPow/synthetic_segmentation/tree/main/training_code
- Dataset LaForge10k (Zenodo): https://doi.org/10.5281/zenodo.14675918
- Dataset UBD Herbarium (Hussein): https://doi.org/10.17632/2rr85gkv5s.1
