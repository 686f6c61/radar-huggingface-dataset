# gatheluck/asis-rotation-prediction-imagenet1k

## Resumen

RotNet · ImageNet-1K encoder es un codificador convolucional de estilo AlexNet entrenado con la tarea auto-supervisada de predicción de rotación (RotNet) sobre ImageNet-1K. Lo desarrolla el equipo Vision Model Baselines de gatheluck como parte del proyecto "Revisiting Vision Model Baselines in the Deep Learning Era", cuyo objetivo es reestablecer líneas base reproducibles y comparables para la visión por computador en la era del deep learning. El checkpoint publicado es únicamente el encoder: no incluye cabeza de clasificación ni estado del optimizador, y su propósito es la extracción de características de imagen (pipeline `image-feature-extraction`).

El modelo produce vectores de 256 dimensiones a partir de imágenes de 224 × 224 píxeles. Su relevancia es metodológica más que de rendimiento: sirve como referencia controlada para investigar el aprendizaje auto-supervisado por rotación y para comparar arquitecturas clásicas con enfoques modernos. La precisión declarada de 16,050 % top-1 en ImageNet-1K es baja en términos absolutos, coherente con un AlexNet entrenado solo con la tarea de rotación y sin ajuste fino supervisado.

El repositorio es de tamaño 0,0 GB y no registra descargas ni likes en el momento de la consulta. La licencia es MIT y el artefacto se distribuye como un experimento de investigación, sin evaluación de rendimiento en otros datos o entornos de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN convolucional estilo AlexNet (encoder de RotNet) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 × 3) |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente FP32) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional de estilo AlexNet cuya parte `encoder.features` se conserva como extractor. La salida se obtiene aplicando un *adaptive average pooling* global sobre las características y aplanando el resultado, lo que da un vector de 256 dimensiones. El checkpoint no incluye la cabeza de clasificación ni el optimizador, de modo que solo se publican los pesos del encoder.

El entrenamiento sigue el paradigma RotNet: se aplican rotaciones de 0°, 90°, 180° y 270° a cada imagen y la red aprende a predecir el ángulo aplicado, sin etiquetas manuales. Según la model card, la evaluación original reporta 16,050 % de top-1 en ImageNet-1K (cifra de la Figura 2, versión v45, no remedida durante la exportación). La comparación entre el checkpoint original y el exportado se limitó a tres imágenes de validación con preprocesado compartido (redimensionado del lado corto a 256 px con interpolación bilineal, recorte central a 224 × 224 y normalización con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225]), con diferencia absoluta máxima de cero. No se aportan datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Extracción de características de imagen: genera vectores de 256 dimensiones por imagen a partir de entradas de 224 × 224 píxeles.
- Aprendizaje auto-supervisado: representaciones entrenadas mediante predicción de rotación, sin anotaciones humanas.
- Uso como línea base: pensado para comparaciones controladas en investigación de visión por computador.
- Integración con PyTorch y torchvision: la implementación de referencia se carga con `runpy` y `safetensors`.
- No incluye cabeza de clasificación: no es un clasificador listo para usar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo *thinking*, visión generativa, audio ni otras capacidades multimodales más allá del procesamiento de imágenes.

## Casos de uso

- Investigación en aprendizaje auto-supervisado: usar el encoder como referencia RotNet para comparar con métodos como SimCLR, MoCo o DINO en tareas de representación visual, controlando la arquitectura y el preprocesado.
- Extracción de características para clasificación con sonda lineal: congelar el encoder y entrenar un clasificador ligero sobre los vectores de 256 dimensiones para medir la calidad de las representaciones.
- Recuperación de imágenes por similitud: indexar los vectores de 256 dimensiones y buscar vecinos cercanos en un corpus de imágenes, aprovechando la compacidad del embedding.
- Reproducibilidad de líneas base: validar pipelines de evaluación y exportación comprobando que el checkpoint exportado coincide bit a bit con el original (diferencia máxima cero en la comparación publicada).
- Docencia y divulgación: ilustrar el funcionamiento de RotNet y del aprendizaje auto-supervisado con un modelo pequeño y de licencia permisiva.
- Pruebas de integración de `safetensors` y PyTorch: verificar flujos de carga con hash SHA-256 y *strict loading* en entornos de CI.
- Ablaciones de arquitectura: sustituir el encoder por variantes (ResNet, ViT) manteniendo la tarea de rotación para aislar el efecto de la arquitectura.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| ImageNet-1K | Top-1 accuracy | 16,050 % |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparaciones numéricas con modelos similares. La cifra de ImageNet-1K procede de la evaluación original registrada en la Figura 2 (v45) y no fue remedida durante la exportación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y la arquitectura AlexNet, la huella es muy reducida, pero no se aporta una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna, aunque no se documenta explícitamente.
- Opciones de despliegue: PyTorch con torchvision y `safetensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder visual).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RotNet · ImageNet-1K encoder (este) | AlexNet + RotNet | no disponible | 224 × 224 × 3 | 16,050 % top-1 en ImageNet-1K | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (líneas base auto-supervisadas de visión) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Rendimiento bajo: 16,050 % top-1 en ImageNet-1K, muy por debajo de clasificadores supervisados modernos; no es adecuado como clasificador de producción.
- Sin cabeza de clasificación: requiere entrenar una sonda o cabeza adicional para tareas downstream.
- Artefacto de investigación: la model card indica explícitamente que el rendimiento en otros datos y entornos de despliegue no ha sido evaluado.
- Validación de exportación limitada: la equivalencia entre checkpoint original y exportado se comprobó solo en tres imágenes, no en el conjunto de validación completo.
- Sesgos: no documentados; al entrenarse sobre ImageNet-1K, puede heredar sesgos de ese dataset.
- Alucinación: no aplica en el sentido generativo, pero las representaciones pueden ser poco discriminativas para clases no representadas en el entrenamiento.
- Idiomas: no aplica (modelo puramente visual).
- Licencia MIT: permisiva para uso comercial, pero el autor lo describe como artefacto de investigación sin garantías de rendimiento.
- Dependencia de la implementación fijada: el ejemplo de uso exige un commit concreto del repositorio y verificación de hash SHA-256, lo que puede dificultar la integración en pipelines que no repliquen esa configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-rotation-prediction-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación de referencia (commit fijado): https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/rotation_prediction
- Configuración del encoder: https://huggingface.co/gatheluck/asis-rotation-prediction-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-rotation-prediction-imagenet1k/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/asis-rotation-prediction-imagenet1k/blob/main/NOTICE
