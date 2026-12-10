# KomalKumar/surfaceguard-ai-models

## Resumen

SurfaceGuard AI es una colección de tres modelos de segmentación de imágenes orientados a la detección de defectos en superficies industriales. El repositorio, publicado por el usuario KomalKumar bajo el identificador `KomalKumar/surfaceguard-ai-models`, agrupa tres arquitecturas de segmentación semántica entrenadas sobre imágenes de tiras en escala de grises de resolución 128x800 píxeles, con el objetivo de localizar cuatro clases de defecto (defect_a, defect_b, defect_c y defect_d) a nivel de píxel. Los tres modelos comparten la misma tarea y formato de entrada, pero difieren en su construcción: un U-Net de cuatro niveles escrito desde cero, un U-Net con encoder ResNet-34 preentrenado en ImageNet y un U-Net++ con encoder EfficientNet-B0 también preentrenado.

El modelo de mayor rendimiento declarado es el U-Net++ con EfficientNet-B0, que alcanza una puntuación de validación aproximada de 0,7238, mientras que el ensemble de los tres modelos con test-time augmentation por volteo horizontal llega a 0,7268. La puntuación de validación no se especifica con qué métrica se ha calculado (probablemente una media de IoU o Dice por clase), por lo que debe interpretarse con cautela. El repositorio ocupa 0,1 GB y los pesos se almacenan en fp16.

La relevancia de esta ficha es limitada en el contexto de los modelos de lenguaje: no se trata de un LLM sino de un conjunto de modelos de visión por computador para un caso de uso industrial muy concreto (inspección de superficies). No hay información pública sobre licencia, idiomas, benchmarks estándar ni procedencia de los datos de entrenamiento más allá de la descripción de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tres modelos: U-Net de 4 niveles desde cero; U-Net + ResNet-34 (ImageNet); U-Net++ + EfficientNet-B0 (ImageNet) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 128x800 píxeles, 1 canal) |
| Tipos de cuantización | pesos en fp16; se recomienda convertir a fp32 para inferencia en CPU |
| Idiomas soportados | no aplica (modelo de segmentación de imágenes) |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp16) |
| Canales de entrada | 1 (escala de grises), normalización mean 0,5 / std 0,5 |
| Salida | 4 logits sigmoideos por píxel (una máscara por clase de defecto) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Los tres modelos son redes de segmentación semántica densa. El primero es un U-Net de cuatro niveles implementado desde cero. El segundo combina la arquitectura U-Net de la librería `segmentation-models-pytorch` (smp) con un encoder ResNet-34 preentrenado en ImageNet. El tercero, designado como "model of choice", emplea U-Net++ con encoder EfficientNet-B0, también preentrenado en ImageNet. Todos reciben una imagen de un solo canal de 128x800 píxeles y producen cuatro mapas de logits sigmoideos, uno por cada clase de defecto.

No se especifican en la model card el número de imágenes de entrenamiento, la composición del dataset, el número de épocas, la función de pérdida ni si se aplicaron técnicas de aumento de datos más allá del flip TTA en inferencia. Tampoco se documenta ningún proceso de ajuste fino con RLHF ni técnicas de razonamiento. La innovación técnica destacable es el ensemble ponderado de los tres modelos (pesos 0,5 / 1,0 / 1,5) combinado con test-time augmentation por volteo, que mejora ligeramente la puntuación de validación respecto al mejor modelo individual (0,7268 frente a 0,7238). El archivo `run_config.json` contiene umbrales por clase, tamaño mínimo de blob y área mínima de máscara ajustados sobre validación.

## Capacidades

- Segmentación semántica densa de imágenes industriales en escala de grises de 128x800 píxeles.
- Detección y localización a nivel de píxel de cuatro clases de defecto de superficie (defect_a, defect_b, defect_c, defect_d).
- Inferencia con umbrales por clase y filtrado por tamaño mínimo de blob y área mínima de máscara, configurables mediante `run_config.json`.
- Ensemble de tres modelos con ponderación configurable y test-time augmentation por volteo.
- Conversión de pesos fp16 a fp32 para ejecución en CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de una sola tarea.

## Casos de uso

- Inspección de calidad en línea de producción: el modelo se integra en una cámara industrial que captura tiras de superficie en escala de grises; cada imagen se redimensiona a 128x800 y se pasa por el ensemble para generar máscaras de defecto que activan el rechazo automático de la pieza.
- Clasificación y localización de defectos metálicos o textiles: las cuatro clases de defecto permiten etiquetar el tipo de fallo y su posición exacta, lo que facilita el análisis de causa raíz en el proceso de fabricación.
- Mantenimiento predictivo basado en imágenes: el histórico de máscaras generadas por el modelo se puede correlacionar con parámetros de la máquina para detectar derivas en la calidad de la superficie antes de que se produzcan fallos graves.
- Preetiquetado para anotación humana: las máscaras del U-Net++ con EfficientNet-B0 (la mejor puntuación individual) sirven como propuesta inicial para que los anotadores corrijan, reduciendo el coste de crear nuevos datasets de defectos.
- Control de calidad en lotes pequeños con CPU: al poder convertir los pesos a fp32 y ejecutarse en CPU, el modelo es adecuado para líneas de producción con hardware modesto o para validación offline de lotes ya fabricados.
- Investigación en segmentación industrial: los tres modelos con puntuaciones de validación cercanas (0,6688 a 0,7238) permiten comparar el impacto de encoders preentrenados frente a un U-Net desde cero en un dominio de imágenes de un solo canal y alta relación de aspecto.

## Benchmarks y rendimiento

La model card solo proporciona puntuaciones de validación aproximadas, sin especificar la métrica exacta ni el conjunto de evaluación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Modelo | Puntuación de validación aproximada |
|---|---|
| U-Net desde cero | 0,6706 |
| U-Net + ResNet-34 (ImageNet) | 0,6688 |
| U-Net++ + EfficientNet-B0 (ImageNet) | 0,7238 |
| Ensemble con flip TTA (pesos 0,5 / 1 / 1,5) | 0,7268 |

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,1 GB, por lo que los tres modelos juntos caben holgadamente en cualquier GPU consumer con más de 2 GB de VRAM en fp16.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; una RTX 3060 o superior permite ejecutar el ensemble con baja latencia. Para entrenamiento o ajuste fino se recomendaría al menos una RTX 4090 o A100, aunque no se documentan requisitos de entrenamiento.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también en CPU tras convertir los pesos a fp32.
- Opciones de despliegue: PyTorch nativo con `segmentation-models-pytorch` para los dos modelos preentrenados; el U-Net desde cero requiere cargar la definición de arquitectura del autor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, los tres modelos se basan en arquitecturas estándar de segmentación (U-Net, U-Net++, ResNet-34, EfficientNet-B0) ampliamente disponibles en `segmentation-models-pytorch`, pero no se han publicado comparaciones con otros modelos de segmentación de defectos industriales en la información disponible.

| Modelo | Arquitectura | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SurfaceGuard AI (U-Net++ EffNet-B0) | U-Net++ + EfficientNet-B0 | 128x800, 1 canal | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se especifica la licencia, lo que impide determinar si el uso comercial está permitido; es un riesgo legal relevante para producción.
- No se documentan los sesgos del dataset de entrenamiento ni su procedencia, composición o posibles desequilibrios entre las cuatro clases de defecto.
- La puntuación de validación no indica qué métrica se ha usado (IoU, Dice, precisión por píxel), lo que dificulta comparar con otros trabajos.
- El modelo está entrenado exclusivamente para imágenes de 128x800 píxeles en escala de grises y un solo canal; no generaliza a otros formatos, resoluciones o imágenes en color sin reentrenamiento.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la segmentación; los umbrales por clase y el filtrado por tamaño de blob deben recalibrarse en cada dominio de aplicación.
- Solo cubre cuatro clases de defecto predefinidas; defectos no contemplados no serán detectados.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento; cualquier caso de uso conversacional queda fuera de su alcance.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa por parte de la comunidad; la fiabilidad de las puntuaciones declaradas no está contrastada.
- Los pesos en fp16 deben convertirse a fp32 para inferencia en CPU, lo que puede introducir diferencias numéricas respecto a la inferencia en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KomalKumar/surfaceguard-ai-models
- Librería segmentation-models-pytorch (referenciada en los tags): https://github.com/qubvel-org/segmentation_models.pytorch
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
