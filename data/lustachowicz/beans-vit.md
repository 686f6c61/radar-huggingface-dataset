# lustachowicz/beans-vit

## Resumen

beans-vit es un modelo de clasificación de imágenes basado en la arquitectura Vision Transformer (ViT), obtenido mediante fine-tuning de `google/vit-base-patch16-224` sobre el conjunto de datos `AI-Lab-Makerere/beans`. Lo desarrolla el usuario de Hugging Face lustachowicz en el contexto de un trabajo de laboratorio de la asignatura *Przetwarzanie Danych w Chmurze* (procesamiento de datos en la nube). Su propósito es concreto: clasificar hojas de judía (bean leaves) en tres categorías de estado fitosanitario: mancha angular de la hoja (angular_leaf_spot), roya de la judía (bean_rust) y hoja sana (healthy).

El modelo no introduce innovaciones arquitectónicas: reutiliza los pesos preentrenados de ViT-Base con parches de 16x16 píxeles y resolución de entrada de 224x224, y los ajusta durante tres épocas sobre el dataset de beans. Con 85,8 millones de parámetros y un tamaño de repositorio de 0,7 GB, se trata de un modelo pequeño y ligero, orientado a inferencia rápida en hardware modesto (fue entrenado en una GPU Colab T4 en fp16).

Su relevancia es acotada y de tipo educativo o demostrativo: sirve como ejemplo de fine-tuning de un ViT para una tarea de clasificación de imágenes de dominio específico (agricultura), con métricas publicadas en el split de test (accuracy 0,9688 y macro F1 0,9691). No está pensado como modelo generalista ni multilingüe: es un clasificador de imágenes de tres clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch size 16, resolución 224x224) |
| Parametros totales | 85.800.963 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ViT-Base estándar: divide la imagen de entrada en parches de 16x16 píxeles (196 parches para 224x224), los proyecta a un espacio de embeddings y los procesa con un encoder transformer con atención global. La cabeza de clasificación se sustituye por una de tres clases (angular_leaf_spot, bean_rust, healthy) y se ajusta sobre el dataset `AI-Lab-Makerere/beans`. No se documentan innovaciones como atención lineal, decodificación especulativa ni arquitecturas híbridas; es un fine-tuning convencional de un backbone preentrenado en ImageNet.

El entrenamiento se realizó durante 3 épocas, con learning rate 5e-05, batch size 32 y precisión fp16 sobre una Colab T4. Los experimentos se registraron con MLflow. No se especifica el número de imágenes de entrenamiento, la composición exacta del dataset ni si hubo aumentación de datos, balanceo de clases o técnicas de regularización adicionales. Tampoco se documenta el proceso de preentrenamiento del modelo base más allá de su procedencia (`google/vit-base-patch16-224`).

## Capacidades

- Clasificación de imágenes en tres clases: angular_leaf_spot, bean_rust y healthy.
- Inferencia mediante pipeline de `transformers` (`image-classification`) con salida de top-k probabilidades.
- Compatible con endpoints (tag `endpoints_compatible`).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión general más allá de la clasificación entrenada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, audio ni otras modalidades.

## Casos de uso

- Diagnóstico fitosanitario de hojas de judía en campo: el modelo clasifica una imagen de hoja en una de las tres categorías, permitiendo a un agricultor o técnico agrícola identificar mancha angular o roya frente a hoja sana con una accuracy de test de 0,9688.
- Aplicación móvil de asistencia agrícola: integrado en una app que captura una foto de la hoja y devuelve la clase predicha con su probabilidad, usando el pipeline de transformers en el dispositivo o en un endpoint remoto.
- Filtrado y triaje en sistemas de monitorización de cultivos: procesar lotes de imágenes de trampas o drones para separar hojas sanas de hojas enfermas antes de una revisión manual.
- Docencia y demostración de fine-tuning de ViT: sirve como ejemplo reproducible de ajuste de un backbone preentrenado sobre un dataset de dominio específico con métricas publicadas.
- Investigación en clasificación de imágenes agrícolas: punto de partida para comparar con otros backbones (ResNet, EfficientNet, ViT-Large) sobre el mismo dataset de beans.
- Prototipado rápido en entornos con recursos limitados: con 85,8 millones de parámetros y 0,7 GB de pesos, se puede desplegar en una GPU consumer o incluso en CPU para inferencia por lotes pequeños.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test del dataset `AI-Lab-Makerere/beans`:

| Métrica | Valor |
|---|---|
| Accuracy | 0,9688 |
| Macro F1 | 0,9691 |

| Clase | Precision | Recall | F1-score | Support |
|---|---|---|---|---|
| angular_leaf_spot | 1,0000 | 0,9302 | 0,9639 | 43 |
| bean_rust | 0,9149 | 1,0000 | 0,9556 | 43 |
| healthy | 1,0000 | 0,9762 | 0,9880 | 42 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos (85,8 M de parámetros) más memoria de activaciones; en la práctica, menos de 2 GB para lotes pequeños.
- En fp16: aproximadamente 0,17 GB de pesos, con requisitos totales por debajo de 1-2 GB según el tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, T4, RTX 4090, A100, H100). El modelo fue entrenado en una Colab T4, lo que confirma su viabilidad en GPUs modestas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline de `transformers`, endpoints de Hugging Face (tag `endpoints_compatible`), exportación a ONNX o TorchScript no documentada pero técnicamente posible; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes de este tamaño).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `google/vit-base-patch16-224` comparte arquitectura y número de parámetros (85,8 M) y está disponible públicamente, pero no se han publicado comparaciones de rendimiento sobre el dataset de beans en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lustachowicz/beans-vit | 85,8 M | no aplica | no disponible | Hugging Face |
| google/vit-base-patch16-224 (base) | 85,8 M | no aplica | no disponible en la información | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio muy específico: solo clasifica hojas de judía en tres clases; no generaliza a otras plantas, enfermedades ni tareas de visión.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: aunque las métricas de test son altas, el conjunto de test es pequeño (128 imágenes en total, 43/43/42 por clase), lo que limita la robustez estadística de las métricas.
- Posible sobreajuste: solo 3 épocas de entrenamiento y sin documentación de aumentación de datos ni validación cruzada; el rendimiento en imágenes reales de campo (iluminación, fondo, ángulo) puede degradarse respecto al test.
- Sesgos conocidos: no documentados; el dataset de origen puede tener sesgos de captura (condiciones de laboratorio, cámara, fondo) que se transfieren al modelo.
- Limitaciones de idioma: no aplica, es un modelo de visión sin capacidades lingüísticas.
- Restricciones de licencia para uso comercial: la licencia no está disponible en la información proporcionada; debe verificarse antes de cualquier uso comercial.
- Caveat para producción: el modelo fue desarrollado en un contexto educativo (laboratorio de asignatura), sin documentación de validación externa, versionado de datos ni pruebas de robustez; no se recomienda su uso en producción sin una evaluación adicional sobre datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lustachowicz/beans-vit
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Matriz de confusión (asset del repo): https://huggingface.co/lustachowicz/beans-vit/blob/main/assets/confusion_matrix.png
- Paper de ViT (referencia de la arquitectura base): https://arxiv.org/abs/2010.11929
