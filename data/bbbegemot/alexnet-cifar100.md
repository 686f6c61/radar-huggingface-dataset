# bbbegemot/alexnet-cifar100

## Resumen

AlexNet-CIFAR100 es una implementación de la arquitectura AlexNet adaptada para clasificación de imágenes de 32x32 píxeles sobre el conjunto de datos CIFAR-100 (100 clases). Lo desarrolla el usuario bbbegemot y se publica en Hugging Face bajo licencia MIT. El modelo resuelve el problema de clasificación de imágenes a pequeña escala con una red convolucional ligera de aproximadamente 7 millones de parámetros.

La arquitectura es una AlexNet modificada: cinco capas convolucionales con BatchNorm2d y ReLU, tres bloques de max pooling, y un clasificador fully-connected reducido (4096 → 1024 → 512 → 100) con dos capas de Dropout(0.5). Está entrenado durante 40 épocas con SGD y alcanza un 63,01 % de top-1 en el conjunto de test de CIFAR-100.

Es relevante como referencia educativa y de bajo coste computacional: el modelo cabe en cualquier GPU consumer y sirve para experimentar con clasificación de imágenes de baja resolución, aunque su rendimiento queda lejos de arquitecturas modernas como ResNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AlexNet modificada (CNN) con BatchNorm2d y ReLU |
| Parametros totales | 7.025.316 (aproximadamente 7,03 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth, checkpoint con `model_state_dict`, `epoch` y `test_acc`) |

## Arquitectura y entrenamiento

La red consta de cinco capas convolucionales con secuencia de canales 3 → 64 → 192 → 384 → 256 → 256, todas con `kernel_size=3`, `stride=1` y `padding=1`. Cada capa convolucional va seguida de BatchNorm2d y ReLU. Se aplican bloques de max pooling 2x2 tras la primera, segunda y quinta capa convolucional, reduciendo la resolución espacial de 32 a 4 píxeles. El tensor aplanado tiene dimensión 256 × 4 × 4 = 4096, que alimenta un clasificador fully-connected 4096 → 1024 → 512 → 100 con dos capas de Dropout(0.5).

El entrenamiento se realizó sobre CIFAR-100 durante 40 épocas, con batch size de 128, optimizador SGD (momentum 0,9, weight decay 5e-4), learning rate inicial 0,01 y scheduler StepLR (step_size 15, gamma 0,1). Se aplicó data augmentation con RandomCrop(32, padding=4) y RandomHorizontalFlip. La normalización de entrada usa las medias (0,5071, 0,4867, 0,4408) y desviaciones (0,2675, 0,2565, 0,2761) de CIFAR-100. La semilla aleatoria fue 42. No se menciona uso de RLHF, DPO ni técnicas de regularización adicionales más allá del Dropout y el data augmentation.

## Capacidades

- Clasificación de imágenes RGB de 32x32 píxeles en 100 clases (CIFAR-100).
- Salida de 100 logits por imagen.
- Inferencia en CPU o GPU mediante PyTorch.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de pensamiento, visión de alta resolución, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes de baja resolución en prototipos: el modelo acepta entradas de 32x32 píxeles y devuelve 100 logits, adecuado para validar pipelines de clasificación antes de escalar a modelos mayores.
- Experimentación educativa con arquitecturas CNN: su implementación explícita de AlexNet con BatchNorm y Dropout sirve para estudiar el efecto de cada componente en un dataset estándar.
- Benchmark de referencia ligero: con 7 M de parámetros y 63 % de top-1 en CIFAR-100, puede usarse como línea base en comparaciones de modelos pequeños.
- Inferencia en dispositivos con recursos limitados: al ocupar pocos cientos de MB en memoria, es viable en CPU y en GPUs de gama baja para tareas de demostración.
- Pruebas de integración de Hugging Face Hub: el repositorio incluye `model.py` y un checkpoint `.pth`, lo que facilita probar flujos de descarga y carga de pesos.
- Demostración interactiva: existe un Space asociado (`bbbegemot/alexnet-cifar100-demo`) para probar el modelo sin escribir código.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| CIFAR-100 top-1 accuracy (test) | 63,01 % (época 36) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (7 M de parámetros, aproximadamente 28 MB de pesos más activaciones de 32x32).
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) o incluso CPU.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: PyTorch nativo (carga con `torch.load`), exportación a TorchScript u ONNX si se requiere. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | Rendimiento CIFAR-100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlexNet-CIFAR100 (bbbegemot) | 7,03 M | 32x32 | 63,01 % top-1 | MIT | Hugging Face |
| ResNet-18 (referencia) | 11,7 M | 32x32 | no disponible en la información | no disponible | no disponible |
| AlexNet original (ImageNet) | 60 M | 224x224 | no disponible en la información | no disponible | no disponible |

No se dispone de datos comparativos detallados en la información proporcionada; la model card indica que el rendimiento esperado es inferior al de arquitecturas modernas como ResNet.

## Limitaciones y advertencias

- La entrada está fijada a 32x32 píxeles; imágenes reales reducidas pierden detalle y la generalización es limitada.
- CIFAR-100 contiene solo 500 imágenes de entrenamiento por clase y clases visualmente muy similares (por ejemplo, oak_tree, maple_tree, willow_tree), lo que limita la precisión.
- El clasificador fully-connected reducido y las 40 épocas de entrenamiento limitan la accuracy final, por debajo de arquitecturas modernas.
- El modelo no es apto para escenarios críticos de seguridad; la salida es solo de demostración.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí hay riesgo de clasificación errónea en clases visualmente cercanas.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía.
- No se han documentado sesgos específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bbbegemot/alexnet-cifar100
- GitHub: https://github.com/Wait4theWind/alexnet-cifar100
- Space de demostración: https://huggingface.co/spaces/bbbegemot/alexnet-cifar100-demo
