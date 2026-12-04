# LordVader09/brisc-resnet50-seed42

## Resumen

brisc-resnet50-seed42 es un modelo de clasificación de imágenes basado en ResNet50, preentrenado en ImageNet y afinado (fine-tuning) sobre el conjunto de datos BRISC para la detección de tumores cerebrales en imágenes de resonancia magnética (MRI). Lo desarrolla el usuario LordVader09 y se distribuye con licencia MIT. El modelo resuelve una tarea de clasificación de cuatro clases: glioma, meningioma, no_tumor y pituitary.

La relevancia del modelo es acotada pero clara: ofrece un punto de referencia reproducible (semilla 42, split fijo) para tareas de clasificación médica por imagen, con métricas de test reportadas por el autor (accuracy 0.9910, F1 macro 0.9920, ROC-AUC macro 0.9999). No es un modelo de lenguaje ni un modelo multimodal generativo: es un clasificador de imagen puro, por lo que su uso se limita a inferencia de etiquetas sobre imágenes MRI de 224x224.

El modelo tiene 23.569.348 parámetros totales, un tamaño de repo de 0.2 GB y se publica en formato PyTorch (archivo `best_model.pth`) junto con pesos en safetensors según los tags del repositorio. La información disponible no incluye detalles sobre composición del dataset, número de épocas ni hiperparámetros de entrenamiento más allá de la semilla y el tamaño de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (CNN residual, torchvision) |
| Parametros totales | 23.569.348 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no aplica) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen, no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model.pth`), safetensors (según tags) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet50 estándar de torchvision, con la capa fully-connected original sustituida por `Dropout(0.3)` seguido de `Linear(2048, 4)`. El modelo parte de pesos preentrenados en ImageNet y se afina sobre el conjunto BRISC redimensionado a 224x224 (`brisc_resized_224`). La entrada es, por tanto, una imagen RGB de 224x224 y la salida es un vector de 4 logits correspondiente a las clases glioma, meningioma, no_tumor y pituitary.

El entrenamiento se realizó con semilla 42 (tanto para el split de datos como para la inicialización del entrenamiento), según indica la model card. El split utilizado es train 3824 / val 675 / test 1000. No se documentan en la información disponible el número de épocas, el optimizador, la tasa de aprendizaje, el régimen de data augmentation ni si hubo técnicas adicionales como mixup o label smoothing. Tampoco se detalla la composición exacta del dataset BRISC ni su procedencia más allá del nombre.

## Capacidades

- Clasificación de imágenes MRI cerebrales en cuatro clases: glioma, meningioma, no_tumor y pituitary.
- Inferencia sobre imágenes de 224x224 píxeles en formato RGB.
- Salida de logits por clase, apta para calcular probabilidades vía softmax.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.
- No es un modelo generativo: no produce texto ni descripciones.

## Casos de uso

- Triaje asistido de resonancias magnéticas: el modelo puede clasificar una imagen MRI en una de las cuatro categorías para priorizar la revisión por parte de un radiólogo, dado que su ROC-AUC macro reportado es 0.9999 en el split de test del autor.
- Segunda opinión en investigación clínica: útil como clasificador de referencia en estudios que comparen arquitecturas CNN sobre BRISC, gracias a la semilla fija y al split documentado.
- Prototipado de pipelines de clasificación médica: al ser un ResNet50 estándar de torchvision, se integra fácilmente en pipelines existentes de PyTorch para experimentar con preprocesado, aumento de datos o calibración.
- Docencia y reproducción de experimentos: la semilla 42 y el split train/val/test permiten reproducir el resultado reportado y comparar con variantes (por ejemplo, los otros seeds del reporte de 3 semillas).
- Filtrado previo en conjuntos de datos de investigación: puede etiquetar automáticamente imágenes MRI para organizar cohortes antes de un análisis más profundo.
- Despliegue en entornos con recursos limitados: con 23,5 M de parámetros y 0.2 GB de pesos, cabe en GPU de consumo e incluso en CPU para inferencia por lotes pequeños, lo que facilita su uso en laboratorios sin infraestructura dedicada.

## Benchmarks y rendimiento

| Métrica | Valor (test) |
|---|---|
| Accuracy | 0.9910 |
| Precision macro | 0.9920 |
| Recall macro | 0.9919 |
| F1 macro | 0.9920 |
| ROC-AUC macro | 0.9999 |

Split: train 3824 / val 675 / test 1000. No se han publicado en la información disponible resultados comparativos con otros modelos sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote pequeño (23,5 M de parámetros, ~94 MB de pesos en FP32); en FP16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo (carga directa del `state_dict`), TorchServe, ONNX Runtime tras exportación, o integración en pipelines de torchvision. No se documentan despliegues con vLLM, llama.cpp ni Ollama (no aplican a un clasificador CNN).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brisc-resnet50-seed42 | 23,5 M | no aplica | Accuracy 0.9910 en test BRISC | MIT | Hugging Face |
| brisc-resnet50 (run original) | no disponible | no aplica | no disponible | no disponible | Hugging Face (repo `brisc-resnet50`) |
| brisc-resnet50-3seed-report | no disponible | no aplica | reporte de 3 semillas | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables (por ejemplo, EfficientNet, ViT o DenseNet afinados sobre BRISC) en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de clasificación de imagen, no de lenguaje: no procesa texto ni mantiene conversaciones.
- Entrenado exclusivamente sobre BRISC redimensionado a 224x224; su generalización a otras poblaciones, equipos de MRI o protocolos de adquisición no está documentada.
- Riesgo de sobreajuste al split concreto: las métricas reportadas son del test del autor y no de una validación externa independiente.
- No debe usarse como herramienta de diagnóstico clínico sin validación regulatoria y supervisión médica; la licencia MIT no implica aptitud clínica.
- Sesgos demográficos y de adquisición desconocidos: no se documenta la composición del dataset (edad, sexo, origen, fabricante del escáner).
- No se documentan cuantizaciones ni optimizaciones para despliegue en producción.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene muy pocas descargas (21) y ningún like, por lo que la validación por la comunidad es prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LordVader09/brisc-resnet50-seed42
- Reporte de 3 semillas: https://huggingface.co/LordVader09/brisc-resnet50-3seed-report
- Repositorio original (run 1): repo `brisc-resnet50` del mismo autor (no se dispone de URL directa en la información proporcionada)
