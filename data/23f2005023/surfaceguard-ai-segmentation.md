# 23f2005023/surfaceguard-ai-segmentation

## Resumen

SurfaceGuard AI es un proyecto de segmentación semántica multi-etiqueta orientado a la detección de anomalías superficiales en imágenes industriales, desarrollado por el usuario 23f2005023 en el contexto de una competición de Kaggle. El sistema recibe imágenes en escala de grises de 800 x 128 píxeles y produce cuatro máscaras binarias por imagen, una por cada tipo de defecto anonimizado (defect_a, defect_b, defect_c y defect_d), permitiendo además que una imagen sin defectos se prediga como máscara vacía.

Técnicamente se apoya en la librería segmentation_models_pytorch y compara tres arquitecturas: una U-Net entrenada desde cero (7,8 M de parámetros), una U-Net con encoder ResNet34 preentrenado en ImageNet (24,4 M de parámetros) y una FPN con encoder ResNet34, que resultó ser el modelo individual con mejor puntuación. El conjunto de datos es muy desbalanceado: solo el 0,77 % de los píxeles corresponden a defectos y el 48,4 % de las imágenes no contienen ningún defecto.

El modelo es relevante como referencia práctica de un pipeline completo de segmentación industrial: incluye decodificación de máscaras RLE, cacheado en arrays `.npy`, aumento de datos con volteos, pérdida combinada BCE + Dice, ajuste de umbrales por tipo de defecto, test-time augmentation con cuatro volteos y seguimiento de experimentos con Weights & Biases. No obstante, se trata de un artefacto de competición con 0 descargas y sin licencia declarada, por lo que su uso en producción requiere validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net y FPN con encoder ResNet34 (segmentation_models_pytorch) |
| Parametros totales | 7,8 M (U-Net desde cero); 24,4 M (U-Net + ResNet34); FPN + ResNet34 no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 800 x 128 píxeles en escala de grises) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de segmentación de imágenes) |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos almacenados como artefactos de Weights & Biases) |

## Arquitectura y entrenamiento

El modelo emplea arquitecturas convolucionales de segmentación semántica. La U-Net consta de un encoder que reduce la resolución y extrae características, un decoder que la reconstruye y conexiones skip que copian detalle del encoder al decoder para preservar bordes nítidos de las máscaras; cada bloque es Conv3x3 + BatchNorm + ReLU aplicado dos veces. La variante con ResNet34 sustituye el encoder por una red residual preentrenada en ImageNet, con conexiones residuales del tipo y = F(x) + x, y se afina con tasas de aprendizaje de 3e-4 y después 1e-4. La FPN toma características de cuatro escalas del encoder y las fusiona de arriba abajo con conexiones laterales, lo que la hace adecuada para defectos de tamaños muy dispares. La salida tiene 4 canales con activación sigmoide, de modo que cada tipo de defecto se decide de forma independiente (multi-etiqueta).

El entrenamiento usa 11.393 imágenes de entrenamiento y 3.000 de test, con un split estratificado 80/20 por imagen (9.114 / 2.279). El aumento de datos se limita a volteos horizontales y verticales aleatorios solo en entrenamiento. La función de pérdida combina BCE con logits (gradientes estables por píxel) y Dice loss (1 - soft Dice, centrada en el solapamiento para que los defectos pequeños pesen pese al 99 % de fondo). Se optimiza con Adam, scheduler de learning rate coseno y precisión mixta. Tras el entrenamiento se ajustan por búsqueda en rejilla el umbral y el área mínima de máscara por tipo de defecto sobre validación, y la predicción de test usa test-time augmentation de cuatro volteos. Todo el seguimiento se registra en Weights & Biases con los runs `unet_scratch`, `unet_resnet34`, `unet_resnet34_ft` y `fpn_resnet34`.

## Capacidades

- Segmentación semántica multi-etiqueta de imágenes en escala de grises de 800 x 128 píxeles.
- Detección de cuatro categorías de defecto anonimizadas de forma independiente por imagen.
- Predicción de máscara vacía para pares imagen-categoría sin defecto.
- Salida en formato de máscara por píxel, codificable en run-length encoding (column-major, 1-indexado) para envío.
- Manejo de defectos de tamaños muy distintos gracias a la fusión multi-escala de la FPN.
- Tratamiento de máscaras NaN como máscaras vacías.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, multilingües ni modo de pensamiento; es un modelo puramente de visión.

## Casos de uso

- Inspección visual automatizada en líneas de fabricación: el modelo recibe imágenes de superficie en escala de grises y devuelve máscaras por píxel de cada tipo de defecto, permitiendo localizar con precisión el punto de fallo en la pieza.
- Control de calidad en producción por lotes: integrado en un pipeline que procesa imágenes de 800 x 128 píxeles y genera un `submission.csv` con máscaras RLE, sirve como base para un sistema de rechazo automático de piezas defectuosas.
- Detección de defectos raros con ajuste de umbral: el entrenamiento con Dice loss y el ajuste por tipo de defecto permiten priorizar la categoría más rara (defect_b, 2,7 % de las imágenes) a costa de sacrificar precisión en las más frecuentes.
- Segmentación de anomalías de distinto tamaño: la FPN con conexiones laterales multi-escala resulta adecuada para superficies con defectos que van desde motas pequeñas hasta regiones extensas.
- Prototipado rápido de sistemas de inspección: el pipeline documentado (cacheado de arrays, split estratificado, TTA de cuatro volteos) sirve como plantilla reproducible para nuevos dominios industriales con datos escasos y desbalanceados.
- Investigación y docencia en segmentación desbalanceada: el proyecto ejemplifica el uso combinado de BCE + Dice, precisión mixta y búsqueda de umbrales en un caso con solo 0,77 % de píxeles positivos, útil como referencia metodológica.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes, medidos con la métrica de la competición (70 % Dice de foreground + 20 % score de falsos positivos + 10 % precisión de predicción vacía):

| Modelo | Encoder | Epocas | Val score | Kaggle score |
|---|---|---|---|---|
| U-Net desde cero (7,8 M) | Aleatorio | 10 | 0,594 | 0,585 |
| U-Net + ResNet34 (24,4 M) | ImageNet | 8 + 10 fine-tune | 0,678 | 0,651 |
| FPN + ResNet34 | ImageNet | 10 | 0,693 | 0,658 |
| Ensemble (Modelo 2 afinado + Modelo 3) | ImageNet | no disponible | no disponible | 0,66075 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7,8 M a 24,4 M de parámetros y entrada de 800 x 128 píxeles, la huella es muy reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA; el proyecto se ejecuta en el entorno de Kaggle con GPU habilitada. Para entrenamiento con precisión mixta se recomienda al menos una GPU tipo T4, RTX 3060 o superior.
- Cabe en GPU de consumo: sí, dado el reducido número de parámetros y la resolución de entrada.
- Opciones de despliegue: PyTorch con `segmentation_models_pytorch`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard AI (FPN + ResNet34) | 24,4 M (U-Net); FPN no disponible | Imagen 800 x 128 en grises | Kaggle score 0,658 | no disponible | Hugging Face, 0 descargas |
| SurfaceGuard AI (U-Net desde cero) | 7,8 M | Imagen 800 x 128 en grises | Kaggle score 0,585 | no disponible | Hugging Face, 0 descargas |
| U-Net estándar (referencia académica) | variable | variable | no disponible | variable | ampliamente disponible |
| FPN estándar (referencia académica) | variable | variable | no disponible | variable | ampliamente disponible |

No se dispone de datos de benchmarks comparables con otros modelos de detección de defectos en la información proporcionada.

## Limitaciones y advertencias

- El modelo sobrepredice defectos: aproximadamente el 29 % de las filas de test frente al 16 % real, lo que se señala como la principal área de mejora.
- Conjunto de datos muy desbalanceado (0,77 % de píxeles de defecto) y con la categoría defect_b especialmente rara (2,7 %), lo que limita el rendimiento en esa clase.
- Las cuatro categorías de defecto están anonimizadas, por lo que no se conoce su semántica real ni su generalización a otros dominios industriales.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El modelo está entrenado exclusivamente sobre imágenes en escala de grises de 800 x 128 píxeles; no se documenta comportamiento con otras resoluciones, formatos o imágenes en color.
- No hay información sobre sesgos, calibración ni robustez ante cambios de iluminación, dominio o tipo de superficie.
- Es un artefacto de competición con 0 descargas y 0 likes; no hay evidencia de validación externa ni de mantenimiento.
- Los pesos se almacenan como artefactos de Weights & Biases, no como ficheros `safetensors` o `GGUF` estándar, lo que complica su reutilización directa.

## Enlaces

- Hugging Face: https://huggingface.co/23f2005023/surfaceguard-ai-segmentation
- segmentation_models_pytorch (librería empleada): https://github.com/qubvel-org/segmentation_models.pytorch
- Weights & Biases (seguimiento de experimentos): https://wandb.ai
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios propios ni demos adicionales.
