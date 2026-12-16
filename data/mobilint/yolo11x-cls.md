# mobilint/YOLO11x-cls

## Resumen

YOLO11x-cls es la variante de clasificación de imágenes de mayor tamaño de la familia YOLO11 de Ultralytics, publicada en Hugging Face por Mobilint como un artefacto compilado y cuantizado para su acelerador ARIES-RB. No se distribuye como pesos estándar de PyTorch, sino como un paquete MXQv7 (formato propietario de Mobilint) generado mediante su toolchain de compilación, con modos de ejecución `single`, `multi`, `global4` y `global8`.

El modelo resuelve el problema de clasificación de imagen a nivel de imagen (ImageNet-1k, 1.000 clases) y es relevante porque demuestra el flujo de despliegue de un backbone YOLO11 en hardware de borde especializado, con métricas de retención de precisión tras la cuantización. El repositorio ocupa 0,4 GB y el artefacto MXQ concreto pesa 32.455.856 bytes (unos 31 MB).

La evaluación de release check 1.5.1 sobre las 50.000 muestras de validación de ImageNet reporta una top-1 accuracy de 0,78844, con una retención del 99,22 % respecto al modelo base sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLO11 (variante de clasificación, backbone YOLO11x) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | Cuantización integrada en el formato MXQv7; no se detallan los esquemas (INT8/INT16) en la información disponible |
| Idiomas soportados | no disponible (clasificación de imágenes, sin etiquetas de idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repo también incluye referencias a ONNX en los tags |

## Arquitectura y entrenamiento

El modelo deriva de `Ultralytics/YOLO11`, la familia de detectores y clasificadores de Ultralytics. La variante `x` es la de mayor capacidad de la gama y la sufija `-cls` indica que la cabeza es de clasificación de imagen completa, no de detección. La arquitectura es una red convolucional con los bloques característicos de YOLO11 (C3k2, SPPF y atención C2PSA en las versiones recientes), aunque la model card no detalla la configuración exacta de capas ni el número de parámetros.

No se documenta en la información disponible el dataset de entrenamiento (más allá de que la evaluación se hace sobre ImageNet-1k), el número de épocas, ni si hubo técnicas de aumento de datos o destilación. La innovación técnica destacable de esta publicación no está en el entrenamiento, sino en el pipeline de compilación: Mobilint exporta el modelo a su formato MXQv7 con soporte para cuatro modos de ejecución en el acelerador ARIES-RB y verifica la precisión tras la cuantización mediante un release check reproducible (run `20261205T091500Z-5995a714`, toolchain `2ce0bc8a4676`).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador ARIES-RB de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Ejecución cuantizada con retención de precisión del 99,22 % respecto al modelo base.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo thinking ni de entrada multimodal más allá de la imagen.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con acelerador ARIES-RB: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` permiten ajustar el paralelismo de ejecución según el número de núcleos disponibles, lo que encaja en cámaras inteligentes o pasarelas industriales con presupuesto de potencia limitado.
- Filtrado previo en pipelines de visión: usar la clasificación top-1/top-5 como etapa de descarte antes de un detector o un modelo más pesado, reduciendo el coste computacional en flujos de vídeo.
- Control de calidad en línea de producción: clasificar piezas o productos en categorías predefinidas (mapeando las clases de ImageNet o reentrenando la cabeza) con latencia baja sobre hardware dedicado.
- Moderación y etiquetado automático de contenido: clasificación rápida de imágenes subidas por usuarios para enrutarlas a revisión humana o a modelos especializados.
- Organización de bibliotecas de imágenes: etiquetado masivo de fondos fotográficos o catálogos con las 1.000 clases de ImageNet como taxonomía base.
- Benchmark de hardware: el release check reproducible (SHA-256 y run_id documentados) permite validar que un despliegue en ARIES-RB reproduce la precisión esperada antes de pasar a producción.
- Punto de partida para fine-tuning: al derivar de `Ultralytics/YOLO11`, se puede reentrenar la cabeza de clasificación con un dataset propio y volver a compilar con el toolchain de Mobilint.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,78844 | Release check 1.5.1, run `20261205T091500Z-5995a714` |
| ImageNet-1k | Retención top-1 vs. base | 99,22 % | Calculada sobre la precisión del modelo sin cuantizar |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- El artefacto MXQv7 pesa 32.455.856 bytes (aproximadamente 31 MB), por lo que el modelo cabe holgadamente en la memoria de cualquier acelerador de borde.
- Hardware objetivo: acelerador ARIES-RB de Mobilint. No se documenta soporte para GPU convencionales (NVIDIA, AMD) en esta publicación.
- Al no distribuirse pesos en safetensors ni GGUF, no es ejecutable directamente con vLLM, llama.cpp, Ollama o TGI; requiere el runtime de Mobilint (`library_name: mobilint`).
- No se proporcionan datos de latencia ni throughput en la información disponible.
- Los modos `single`, `multi`, `global4` y `global8` permiten escalar el uso de núcleos del acelerador, lo que sugiere que el rendimiento depende de la configuración de ejecución elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO11x-cls | no disponible | no aplica | Top-1 ImageNet 0,78844 | AGPL-3.0 | Hugging Face (formato MXQv7) |
| Ultralytics/YOLO11 (base) | no disponible | no aplica | No disponible en la información | AGPL-3.0 | GitHub / Hugging Face |
| Otras variantes YOLO11-cls (n/s/m/l) | no disponible | no aplica | No disponible en la información | AGPL-3.0 | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría (por ejemplo, ResNet, EfficientNet o ViT); se indica "no disponible".

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso en servicios en red puede obligar a liberar el código fuente del servicio que integra el modelo. Para uso comercial cerrado habría que negociar una licencia alternativa con Ultralytics/Mobilint.
- El modelo está compilado para el acelerador ARIES-RB; no es portable a otras plataformas sin volver a compilar desde el modelo base.
- La cuantización reduce la precisión en un 0,78 % en top-1 respecto al modelo base; en dominios distintos de ImageNet el impacto podría ser mayor y no está medido.
- Solo clasifica en las 1.000 clases de ImageNet; no detecta objetos, no segmenta y no genera texto.
- Riesgo de sesgo heredado del dataset de entrenamiento de YOLO11/ImageNet, no documentado en la model card.
- No se documentan limitaciones de resolución de entrada ni de preprocesado; habría que consultar la documentación de Ultralytics para YOLO11-cls.
- El repositorio tiene muy pocas descargas (8) y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO11x-cls
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLO11x_cls
- Código fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
