# Muthu27/riperoute-efficientnet-b0

## Resumen

RipeRoute es un clasificador de imágenes basado en EfficientNet-B0 que asigna a cada plátano una de cuatro clases de maduración (verde, maduro, muy maduro, podrido) y deriva de ahí una calificación comercial (A, B, C o rechazo), una estimación de vida útil y una decisión de envío. Lo desarrolla Muthu27 como proyecto de fin de carrera, y se publica con licencia Apache 2.0 en Hugging Face bajo el pipeline `image-classification`.

El modelo parte de pesos EfficientNet-B0 preentrenados en ImageNet y añade una cabeza de cuatro clases. Se distribuye en dos variantes: una entrenada sobre imágenes limpias con aumentos y otra afinada con ruido y desenfoque sintéticos para mejorar la robustez en condiciones de captura degradadas. La entrada es una imagen RGB de 224 × 224 con normalización ImageNet.

Su relevancia es acotada pero práctica: demuestra un pipeline completo de visión artificial aplicada a la cadena de suministro agroalimentaria, con Grad-CAM para interpretabilidad y generación de informes en PDF. No es un modelo de propósito general ni compite con los grandes modelos multimodales; es una herramienta de nicho para clasificación de maduración de plátano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (preentrenado en ImageNet) con cabeza de clasificación de 4 clases |
| Parámetros totales | no disponible (EfficientNet-B0 estándar ronda los 5,3 M, pero no se confirma en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`): `best_effnetb0.pth` y `effnetb0_noise_aug.pth` |

## Arquitectura y entrenamiento

La arquitectura es una CNN EfficientNet-B0 con inicialización en ImageNet y una cabeza fully-connected de cuatro salidas. La entrada es una imagen RGB de 224 × 224 píxeles con normalización ImageNet. El repositorio incluye dos checkpoints: uno entrenado sobre imágenes limpias con aumentos y otro afinado posteriormente con ruido y desenfoque sintéticos.

El entrenamiento se realizó sobre el Banana Ripeness Classification Dataset de S.M. Shahriar (Kaggle, Apache 2.0), con 13.478 imágenes repartidas en 11.793 de entrenamiento, 1.123 de validación y 562 de test. No se detallan en la model card el número de épocas, la tasa de aprendizaje, el optimizador ni si se aplicaron técnicas como RLHF (no aplicable aquí) o ajuste fino selectivo de capas. La innovación principal es el pipeline posterior a la clasificación: Grad-CAM para visualizar la región de la imagen que influye en la predicción, mapeo de la clase a una calificación comercial, estimación de vida útil y decisión de envío, más la generación de un informe en PDF.

## Capacidades

- Clasificación de imágenes de plátano en cuatro clases de maduración: unripe (verde), ripe (maduro), overripe (muy maduro) y rotten (podrido).
- Mapeo de la clase de maduración a una calificación comercial A, B, C o Reject.
- Estimación de vida útil y decisión de envío a partir de la clase predicha (valores asumidos, no un estándar oficial).
- Visualización de interpretabilidad mediante Grad-CAM sobre la imagen de entrada.
- Generación de informes en PDF con el resultado del análisis.
- Variante afinada con ruido y desenfoque sintéticos para mejorar la robustez ante capturas degradadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un clasificador de imagen puro.

## Casos de uso

- Clasificación de maduración en línea de envasado: el modelo recibe una imagen de cada plátano en la cinta transportadora y devuelve la clase de maduración en tiempo real, lo que permite separar lotes por grado de madurez antes del envío.
- Control de calidad en almacén: un operario fotografía una muestra del lote con el móvil y el modelo estima la clase de maduración y la vida útil restante, ayudando a decidir si el lote se envía, se mantiene en cámara o se descarta.
- Decisión de envío y enrutado logístico: la calificación A/B/C/Reject derivada de la clase de maduración se usa para decidir destinos (mercado local, exportación, industria de procesado) en función de la ventana de vida útil estimada.
- Trazabilidad y documentación: el pipeline genera un informe en PDF con la predicción, la calificación y la visualización Grad-CAM, útil para auditorías de calidad o para adjuntar al albarán de un lote.
- Investigación y docencia en visión artificial aplicada: el repositorio sirve como ejemplo completo de fine-tuning de EfficientNet, evaluación de robustez ante ruido y desenfoque, e interpretabilidad con Grad-CAM.
- Prototipado rápido de clasificadores agroalimentarios: al estar en PyTorch y con licencia Apache 2.0, puede reutilizarse como base para clasificar otros frutos o estados de maduración con un dataset propio.
- Monitorización en campo con imágenes de menor calidad: la variante afinada con ruido y desenfoque mantiene una precisión alta bajo esas degradaciones, lo que la hace adecuada para capturas con móviles de gama baja o condiciones de iluminación variables.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (562 imágenes):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| EfficientNet-B0 (original) | 98,9 % | 0,99 |
| ResNet50 (comparación) | 98,9 % | 0,99 |
| EfficientNet-B0 (afinado con ruido) | 99,5 % | no registrado |

Robustez del modelo afinado con ruido:

| Condición | Accuracy |
|---|---|
| Desenfoque (blur) | 98,9 % |
| Ruido gaussiano (sigma 25) | 98,8 % |
| Escala de grises | 83,5 % |
| Ruido gaussiano antes del ajuste fino | 23,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; EfficientNet-B0 en FP32 ocupa del orden de decenas de MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son más que suficientes. También funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: PyTorch nativo (script `app.py` incluido), exportación a TorchScript u ONNX, o servir con FastAPI/TorchServe. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la model card; para EfficientNet-B0 a 224 × 224 se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Accuracy en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RipeRoute (EfficientNet-B0) | no disponible (EfficientNet-B0 estándar ≈ 5,3 M) | 224 × 224 RGB | 98,9 % (99,5 % variante robusta) | Apache 2.0 | Hugging Face |
| ResNet50 (comparación del autor) | ≈ 25,6 M | 224 × 224 RGB | 98,9 % | Apache 2.0 (pesos ImageNet) | Amplia |
| EfficientNet-B0 estándar (ImageNet) | ≈ 5,3 M | 224 × 224 RGB | no aplica (1000 clases ImageNet) | Apache 2.0 | Amplia |

La comparación con ResNet50 la aporta el propio autor sobre el mismo conjunto de test; no hay comparación con otros clasificadores específicos de maduración de plátano en la información disponible.

## Limitaciones y advertencias

- El dataset es de una única fuente, con fondos uniformes y copias preaumentadas, por lo que la precisión en condiciones reales puede ser inferior a la reportada.
- En una foto de un racimo de plátanos en la planta, la confianza cayó al 83,6 %.
- La precisión en escala de grises es del 83,5 %, lo que indica una fuerte dependencia del color.
- La robustez ante ruido se evaluó solo con ruido gaussiano sintético, no con ruido real de cámara.
- Los valores de vida útil, tiempos de tránsito y el mapeo A/B/C son valores de ejemplo asumidos, no un estándar oficial; no deben usarse como referencia comercial sin validación.
- El modelo es solo de imagen: no evalúa calidad interna, longitud de los dedos ni defectos.
- Riesgo de sesgo por el dataset de origen (una sola variedad, iluminación y fondo homogéneos); no se documentan análisis de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero la precisión en dominios distintos al de entrenamiento no está garantizada.
- No se documentan versiones cuantizadas ni formatos GGUF/ONNX listos para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muthu27/riperoute-efficientnet-b0
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/shahriar26s/banana-ripeness-classification-dataset
