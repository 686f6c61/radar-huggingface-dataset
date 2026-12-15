# mobilint/mobilenetv4_conv_small_e2400_r224_in1k

## Resumen

`mobilint/mobilenetv4_conv_small_e2400_r224_in1k` es un modelo de clasificación de imágenes publicado por Mobilint, derivado del checkpoint `timm/mobilenetv4_conv_small.e2400_r224_in1k` de la librería `pytorch-image-models` (timm). Se trata de una conversión y empaquetado del modelo original de la familia MobileNetV4 (arquitectura convolucional ligera de Google Research, publicada en 2024) en formato MXQv7, el formato nativo del toolchain de Mobilint para su acelerador Aries-RB, orientado a inferencia en el borde.

El modelo está entrenado sobre ImageNet-1k y resuelve la tarea de clasificación de imágenes en 1.000 clases con una resolución de entrada de 224x224 píxeles. Su relevancia práctica radica en que permite ejecutar un clasificador de imágenes de alta eficiencia (una variante "conv small" con expansión 2400 y resolución 224) directamente sobre hardware de Mobilint, con modos de ejecución configurables (`single`, `multi`, `global4`, `global8`) y una precisión top-1 verificada de 0,73818 sobre las 50.000 muestras de validación de ImageNet.

No es un modelo de lenguaje ni multimodal generativo: es un clasificador de visión por computador puro, pensado para despliegue en dispositivos con restricciones de cómputo y memoria. El repositorio ocupa aproximadamente 0,0 GB según Hugging Face, con un artefacto MXQ de 4.425.957 bytes (unos 4,2 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4, variante convolucional "conv small" (CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (artefacto de 4.425.957 bytes); el upstream de timm usa safetensors/PyTorch |

## Arquitectura y entrenamiento

MobileNetV4 es una familia de redes neuronales convolucionales diseñadas para eficiencia en dispositivos móviles y de borde, introducida por Google Research en 2024. La variante `conv_small` emplea bloques convolucionales con operaciones de agregación universal (UIB) y una configuración de expansión `e2400` (ratio de expansión de canales) con resolución de entrada `r224` (224x224 píxeles). No es un transformer ni un modelo MoE: es una CNN pura optimizada para latencia y consumo de memoria.

El entrenamiento upstream se realizó sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imágenes de entrenamiento), según indica la model card. No se dispone de información detallada sobre recetas de aumentación, número de épocas, uso de destilación o técnicas de regularización en la información proporcionada. La publicación de Mobilint no añade entrenamiento propio: es una conversión del checkpoint de timm al formato MXQv7 mediante su toolchain (release check 1.5.1, run `20261205T111608Z-45b01915`, toolchain hash `2ce0bc8a4676`), con esquema de inferencia `all` y soporte para los modos `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k con entrada de 224x224 píxeles.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Modos de ejecución configurables (`single`, `multi`, `global4`, `global8`) que permiten ajustar el esquema de compilación y paralelismo según el despliegue.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni visión generativa.
- No dispone de modo "thinking" ni de etiquetas think.
- No es un modelo multimodal: no procesa texto ni audio, solo imágenes.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo, con un artefacto MXQ de 4,2 MB, puede desplegarse en hardware Aries-RB para etiquetar imágenes localmente sin conexión a la nube, algo adecuado para cámaras inteligentes y sensores industriales.
- Control de calidad en líneas de producción: clasificación de piezas o productos en tiempo real sobre ImageNet-1k o clases derivadas por fine-tuning, aprovechando la baja huella de memoria del modelo.
- Filtrado y organización de galerías fotográficas: categorización automática de imágenes en aplicaciones móviles o sistemas de gestión documental con presupuesto de cómputo reducido.
- Detección de contenido en pipelines de moderación: primera etapa de clasificación rápida para descartar o priorizar imágenes antes de modelos más costosos.
- Prototipado de visión en robótica: clasificación de escenas u objetos en robots con recursos limitados, usando los modos `single` o `multi` según el número de núcleos disponibles en el acelerador.
- Investigación en eficiencia de modelos: punto de referencia para comparar conversiones MXQv7 frente al checkpoint original de timm, con una retención de precisión top-1 del 98,92 % respecto al modelo upstream.
- Sistemas de vigilancia con privacidad: inferencia local que evita enviar imágenes a servidores externos, reduciendo exposición de datos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,73818 (73,82 %) | Release check 1.5.1, run `20261205T111608Z-45b01915` |
| Retencion respecto al upstream | Top-1 accuracy | 98,9172674403023 % | Calculado sobre la precision del checkpoint original |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa 4.425.957 bytes (unos 4,2 MB), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible. El modelo está orientado al acelerador Aries-RB de Mobilint, no a GPU convencionales.
- Cabe en GPU consumer: no disponible; el formato MXQv7 es específico del toolchain de Mobilint y no es directamente ejecutable en CUDA sin conversión.
- Opciones de despliegue: toolchain de Mobilint (librería `mobilint`, formato MXQv7, modos `single`, `multi`, `global4`, `global8`). Para el checkpoint upstream de timm se podría usar PyTorch/timm, pero no se documenta en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/mobilenetv4_conv_small_e2400_r224_in1k | no disponible | 224x224 px | Top-1 73,82 % (ImageNet-1k) | apache-2.0 | Hugging Face (formato MXQv7) |
| timm/mobilenetv4_conv_small.e2400_r224_in1k | no disponible | 224x224 px | Upstream de referencia (precision no indicada en la informacion) | apache-2.0 | Hugging Face (PyTorch/safetensors) |
| Otras variantes MobileNetV4 (conv medium, hybrid) | no disponible | 224x224 px | no disponible | apache-2.0 (segun timm) | Hugging Face (timm) |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas como EfficientNet, MobileNetV3 o ResNet; se indica "no disponible" para esos valores.

## Limitaciones y advertencias

- Modelo puramente discriminativo de visión: no genera texto ni mantiene conversaciones; cualquier uso fuera de clasificación de imágenes requiere fine-tuning.
- Entrenado exclusivamente sobre ImageNet-1k: las clases se limitan a las 1.000 categorías de ese dataset; el rendimiento en dominios fuera de distribución (imágenes médicas, satelitales, etc.) no está caracterizado.
- Sesgos potenciales heredados de ImageNet-1k: desbalance de clases y sesgos demográficos y geográficos del dataset original.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes ambiguas o fuera de distribución; no se documentan métricas de calibración.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de timm sigue siendo aplicable y la publicación no otorga derechos adicionales. Los términos del dataset de entrenamiento (ImageNet-1k) no se registraron en el onboarding, lo que puede afectar a usos comerciales.
- Formato MXQv7 propietario: no es portable a otros runtimes sin el toolchain de Mobilint; la disponibilidad de herramientas y soporte puede ser limitada.
- Sin información sobre cuantización, latencia o throughput verificados fuera del entorno de release check de Mobilint.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy baja y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mobilenetv4_conv_small_e2400_r224_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mobilenetv4_conv_small_e2400_r224_in1k
