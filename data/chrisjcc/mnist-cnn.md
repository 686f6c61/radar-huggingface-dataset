# chrisjcc/mnist-cnn

## Resumen

`chrisjcc/mnist-cnn` es una red neuronal convolucional (CNN) de referencia entrenada para clasificar dígitos manuscritos del conjunto MNIST (clases 0–9) sobre imágenes de 28×28 píxeles en escala de grises. Lo desarrolla el usuario de Hugging Face chrisjcc y su propósito principal no es competir en capacidad con modelos generativos, sino servir como implementación reproducible de un pipeline MLOps completo que integra Hydra, DVC, Weights & Biases, el Hub de Hugging Face y Docker Spaces.

Arquitectónicamente es una CNN clásica de dos bloques convolucionales con BatchNorm y MaxPool, seguida de una cabeza clasificadora con dos capas Dropout y dos capas lineales. El modelo tiene 421.834 parámetros entrenables (422.026 según los safetensors publicados) y un checkpoint de solo 1,61 MB en formato SafeTensors, lo que lo convierte en un ejemplo extremadamente ligero y desplegable en cualquier entorno, incluso en CPU.

Su relevancia actual es fundamentalmente educativa y de ingeniería: demuestra cómo estructurar un proyecto de visión por computador reproducible de principio a fin (semilla fija, versionado de datos con DVC, configuración con Hydra, tracking con W&B) y cómo publicar el resultado en el Hub. Alcanza un 98,74 % de accuracy en el conjunto de test de MNIST, un resultado competitivo para una CNN de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (`MNISTConvNet`): 2 bloques Conv2d + BatchNorm2d + ReLU + MaxPool2d, cabeza con Dropout + Linear |
| Parametros totales | 421.834 (422.026 según safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1×28×28) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; pesos en float32) |
| Idiomas soportados | inglés (metadatos de la model card); la tarea es clasificación de imágenes, no procesamiento de lenguaje |
| Licencia | MIT |
| Formato de pesos | SafeTensors (1,61 MB) y checkpoint completo PyTorch (4,85 MB) |
| Framework | PyTorch 2.15.0 |
| Entrada | tensor float32 `(B, 1, 28, 28)` normalizado con media 0,1307 y desviación 0,3081 |
| Salida | logits `(B, 10)` sin normalizar (clases 0–9) |
| Tamaño del repo | 0,0 GB (según Hub) |
| Descargas | 107 |

## Arquitectura y entrenamiento

El modelo es una CNN secuencial de dos bloques. El primer bloque aplica `Conv2d(1→32, 3×3, padding=1)`, BatchNorm2d, ReLU y MaxPool2d(2×2), reduciendo la resolución a 14×14. El segundo bloque aplica `Conv2d(32→64, 3×3, padding=1)`, BatchNorm2d, ReLU y MaxPool2d(2×2), llevando la resolución a 7×7. La cabeza clasificadora hace Flatten (3136 características), Dropout(p=0,25), Linear(3136→128), ReLU, Dropout(p=0,25) y Linear(128→10).

El entrenamiento se realizó sobre `ylecun/mnist` con una partición de 54.000 imágenes de entrenamiento, 6.000 de validación estratificada y 10.000 de test reservadas. Se usó el optimizador Adam con `lr=0,001` y `weight_decay=0,0`, 5 épocas sin early stopping, batch de 128 en entrenamiento y 256 en evaluación, semilla global 42 con modo determinista y ejecución en CPU. No se documenta uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador de imágenes. La innovación técnica destacable no está en la arquitectura (deliberadamente clásica) sino en la reproducibilidad del pipeline completo.

## Capacidades

- Clasificación de dígitos manuscritos individuales (0–9) en imágenes de 28×28 en escala de grises.
- Salida de logits por clase, lo que permite derivar probabilidades vía softmax y umbrales de confianza.
- Preprocesamiento integrado en el pipeline de inferencia (`preprocess_pil_image`) con opción de inversión de polaridad (`invert=True`) para imágenes con tinta oscura sobre fondo claro.
- Integración con el Hub de Hugging Face mediante `load_inference_model` y `predict_pil_image`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Docencia y demostraciones de visión por computador: el modelo sirve como ejemplo mínimo y funcional de una CNN entrenada, con arquitectura documentada capa por capa y métricas por clase, ideal para cursos introductorios de deep learning.
- Referencia de pipeline MLOps reproducible: equipos que quieran montar un flujo con Hydra + DVC + W&B + Hub pueden clonar este proyecto como plantilla y sustituir el modelo o el dataset sin reescribir la infraestructura.
- Pruebas de integración en CI/CD de despliegues de modelos: por su tamaño (1,61 MB) y latencia en CPU (0,171 ms por muestra), es adecuado para validar end-to-end el despliegue en Docker Spaces o servicios de inferencia sin coste de GPU.
- Validación de preprocesamiento de imágenes: útil para testear rutinas de normalización, inversión de polaridad y redimensionado antes de escalar a modelos de OCR reales.
- Demo interactiva en Streamlit: el Space `chrisjcc/mnist-lab` permite comparar esta CNN con la ViT hermana (`chrisjcc/mnist-vit`) en tiempo real, lo que resulta útil para ilustrar diferencias entre arquitecturas convolucionales y basadas en atención.
- Benchmarking de latencia en CPU: con throughput medido de hasta 17.576 muestras/s con batch 128, sirve como línea base para comparar optimizaciones de inferencia (ONNX, quantización, batching) en hardware sin GPU.
- Prototipado rápido de clasificadores de dígitos en formularios o digitalización de documentos simples, siempre que se controle la polaridad y el recorte del dígito.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de MNIST (N = 10.000):

| Métrica | Valor |
|---|---|
| Test accuracy | 0,9874 (98,74 %) |
| Test cross-entropy loss | 0,0348 |
| Macro precision | 0,9873 |
| Macro recall | 0,9873 |
| Macro F1 | 0,9873 |
| Weighted F1 | 0,9874 |

Rendimiento por clase (extracto):

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| 0 | 0,9919 | 0,9949 | 0,9934 | 980 |
| 1 | 0,9886 | 0,9965 | 0,9925 | 1135 |
| 5 | 0,9800 | 0,9910 | 0,9855 | 892 |
| 9 | 0,9869 | 0,9703 | 0,9785 | 1009 |

Latencia y throughput medidos en CPU (50 pasadas cronometradas tras 10 de calentamiento):

| Batch | Latencia media (ms) | P95 (ms) | Throughput (muestras/s) |
|---|---|---|---|
| 1 | 0,171 | 0,188 | 5.854,9 |
| 32 | 2,261 | 2,373 | 14.151,6 |
| 128 | 7,283 | 9,078 | 17.576,3 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo entrena y ejecuta en CPU. Los pesos ocupan 1,61 MB en SafeTensors y el checkpoint completo 4,85 MB.
- GPU recomendadas: no aplica; cualquier GPU con soporte PyTorch puede ejecutarlo, pero no aporta ventaja significativa frente a CPU para inferencia individual.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en dispositivos de borde, dado su tamaño inferior a 0,5 M de parámetros.
- Opciones de despliegue: PyTorch nativo, exportación a ONNX o TorchScript, Docker Spaces de Hugging Face, Streamlit. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia: 0,171 ms por muestra en CPU con batch 1; 17.576 muestras/s con batch 128. No se han publicado mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Accuracy MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chrisjcc/mnist-cnn` | 421.834 | Clasificación 0–9 | 0,9874 | MIT | Hugging Face |
| `chrisjcc/mnist-vit` | no disponible | Clasificación 0–9 | no disponible | no disponible | Hugging Face (modelo hermano) |
| LeNet-5 (referencia histórica) | ~60.000 | Clasificación 0–9 | ~0,99 en variantes modernas | no disponible | Implementaciones múltiples |

La comparativa con modelos de lenguaje de gran tamaño no procede: este modelo resuelve una tarea cerrada de visión y no comparte categoría con LLM ni con modelos multimodales. Frente a la ViT hermana del mismo autor, la CNN es más ligera y predecible en CPU, mientras que la ViT explora el paradigma de atención sobre la misma tarea.

## Limitaciones y advertencias

- No está diseñado para OCR de varios dígitos, reconocimiento de texto alfanumérico ni detección de texto en escenas naturales (SVHN, ICDAR).
- Sensible a la polaridad fondo/figura: MNIST son trazos blancos sobre fondo negro; las fotos de tinta oscura sobre papel blanco requieren inversión (`invert=True`).
- Entrenado únicamente con imágenes de 28×28 en escala de grises; cualquier entrada de otra resolución o con más canales requiere preprocesamiento externo.
- Riesgo de sobreajuste al dominio MNIST: el rendimiento en dígitos manuscritos reales (formularios, pizarras, cámaras) puede degradarse notablemente.
- No hay información sobre sesgos demográficos ni de otro tipo; al tratarse de dígitos manuscritos, posibles sesgos de estilo de escritura no están evaluados.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales documentadas.
- Las métricas del model-index están marcadas como no verificadas (`verified: false`); conviene reproducirlas antes de usarlas como referencia en producción.
- No se documentan cuantizaciones ni versiones optimizadas; el despliegue en producción requeriría exportación a ONNX u otro runtime si se busca minimizar latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrisjcc/mnist-cnn
- Modelo hermano ViT: https://huggingface.co/chrisjcc/mnist-vit
- Demo comparativa en Streamlit: https://huggingface.co/spaces/chrisjcc/mnist-lab
- Dataset MNIST original: https://huggingface.co/datasets/ylecun/mnist
- Dataset del autor: https://huggingface.co/datasets/chrisjcc/mnist-dataset
