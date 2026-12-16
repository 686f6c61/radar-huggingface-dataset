# mobilint/tf_efficientnet_lite0_in1k

## Resumen

`mobilint/tf_efficientnet_lite0_in1k` es una conversión y empaquetado del conocido clasificador de imágenes EfficientNet-Lite0 de la librería `timm` (originalmente de Google, adaptado por Hugging Face), publicado por Mobilint en formato propietario MXQv7 para su despliegue en su plataforma Aries-RB. Se trata de una red convolucional ligera de la familia EfficientNet-Lite, pensada para inferencia en dispositivos con recursos limitados, entrenada sobre ImageNet-1k (1000 clases).

El modelo no es un modelo de lenguaje sino un clasificador de imágenes: recibe una imagen y devuelve una distribución de probabilidad sobre las 1000 clases de ImageNet. Su relevancia radica en que Mobilint distribuye una versión compilada y verificada del checkpoint original con métricas reproducibles (top-1 accuracy de 0,74848 sobre las 50.000 imágenes de validación de ImageNet) y soporte para varios modos de ejecución en hardware Aries-RB (`single`, `multi`, `global4`, `global8`).

El repo ocupa aproximadamente 0 GB (el fichero MXQ pesa 5.517.664 bytes, unos 5,26 MiB), lo que confirma que es un modelo muy pequeño y adecuado para edge computing. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-Lite0 (CNN, convolucional) |
| Parametros totales | no disponible (no declarado en la model card; EfficientNet-Lite0 ronda los 4,7 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es un MXQv7 compilado |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet-1k en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el checkpoint upstream en `timm` esta en formato PyTorch |

## Arquitectura y entrenamiento

EfficientNet-Lite0 es una variante de EfficientNet optimizada para dispositivos moviles: sustituye la convolución estándar por convoluciones separables en profundidad, elimina la squeeze-and-excitation (SE) y usa activaciones ReLU6 en lugar de Swish, lo que facilita su cuantizacion y despliegue en hardware de bajo consumo. La arquitectura escala de forma compuesta profundidad, anchura y resolución, y en el caso de Lite0 corresponde al nivel base de la familia.

El entrenamiento se realizó sobre ImageNet-1k (1000 clases, aproximadamente 1,28 millones de imágenes de entrenamiento y 50.000 de validación). La model card no detalla el número exacto de épocas, la composición del dataset más allá de "imagenet-1k", ni si hubo técnicas de aumento de datos o regularizacion específicas. El artefacto publicado por Mobilint es una compilación del checkpoint original de `timm` (commit `e074755b...`) mediante su toolchain (hash `2ce0bc8a4676`), con verificación de release 1.5.1 y run `20261205T111608Z-2c7cede9`.

## Capacidades

- Clasificacion de imágenes en las 1000 clases de ImageNet-1k.
- Inferencia optimizada para hardware Aries-RB de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Modelo muy ligero (5,26 MiB en MXQv7), apto para edge computing y dispositivos embebidos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es exclusivamente un clasificador de imágenes.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en dispositivos embebidos: el modelo cabe en unos 5 MiB y puede ejecutarse en hardware Aries-RB de Mobilint, lo que lo hace adecuado para sistemas con memoria y cómputo muy restringidos.
- Filtrado previo en pipelines de vision: usar EfficientNet-Lite0 como primera etapa para descartar o etiquetar imágenes antes de pasar a modelos más pesados, reduciendo el coste computacional total.
- Clasificacion de productos en retail o inventario: con las clases de ImageNet-1k se pueden reconocer categorías genéricas de objetos; útil como baseline rápido antes de un fine-tuning específico.
- Monitorizacion de camaras de seguridad: clasificacion de fotogramas a baja latencia en el propio dispositivo, sin enviar vídeo a la nube.
- Prototipado rapido de aplicaciones de vision: al ser un checkpoint estándar de `timm` con métricas verificadas (top-1 0,74848), sirve como referencia reproducible para comparar con modelos propios.
- Benchmarking de hardware de inferencia: el modelo es lo bastante pequeño como para medir throughput y latencia en Aries-RB en los distintos modos (`single`, `multi`, `global4`, `global8`).
- Educacion y demostraciones: ejemplo sencillo de despliegue de un clasificador CNN en formato compilado para enseñar el flujo checkpoint -> compilacion -> inferencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,74848 |
| ImageNet-1k | Retencion de top-1 respecto al modelo de referencia | 99,9866 % |

Datos tomados del bloque JSON de la model card (release check 1.5.1, run `20261205T111608Z-2c7cede9`, toolchain `2ce0bc8a4676`, protocolo `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000`). No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el artefacto MXQv7 pesa 5.517.664 bytes (unos 5,26 MiB), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; el modelo está compilado para la plataforma Aries-RB de Mobilint, no para GPUs de propósito general.
- Cabe en GPU consumer: no hay información sobre ejecución en GPUs consumer (RTX 4090, etc.) con el formato MXQv7; el checkpoint upstream de `timm` en PyTorch sí podría ejecutarse en cualquier GPU con PyTorch, pero no se detalla en la model card.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con modos `single`, `multi`, `global4` y `global8`; para el checkpoint upstream, `timm`/PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador CNN).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_efficientnet_lite0_in1k | no disponible (EfficientNet-Lite0, ~4,7 M segun la familia, no confirmado) | no aplica | 0,74848 | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/tf_efficientnet_lite0.in1k | no disponible en la informacion | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (PyTorch) |
| EfficientNet-Lite1 / Lite2 / Lite3 / Lite4 | no disponible en la informacion | no aplica | no disponible en la informacion | Apache-2.0 (upstream) | Hugging Face / timm |

No se dispone en la informacion proporcionada de resultados de benchmarks de los modelos comparables, por lo que la comparativa se limita a licencia, formato y disponibilidad. El modelo de Mobilint es esencialmente el mismo checkpoint que `timm/tf_efficientnet_lite0.in1k`, recompilado para Aries-RB.

## Limitaciones y advertencias

- Solo reconoce las 1000 clases de ImageNet-1k; cualquier objeto fuera de ese vocabulario se clasificará erróneamente en la clase más parecida.
- No es un modelo generativo ni multimodal: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- El formato MXQv7 es propietario de Mobilint y requiere su toolchain/runtime; no es directamente cargable en PyTorch, ONNX Runtime estándar ni en la mayoría de frameworks de inferencia convencionales.
- La model card no detalla sesgos del dataset ImageNet-1k (sesgos de género, raza, geografía y clase), aunque son conocidos en la literatura; deben tenerse en cuenta en producción.
- Riesgo de alucinación en el sentido de clasificaciones confiadas pero incorrectas en imágenes fuera de distribución; se recomienda calibrar umbrales de confianza.
- La licencia Apache-2.0 cubre el código de `timm` y el checkpoint según la model card; no se registraron términos específicos del dataset ImageNet-1k en el onboarding, lo que conviene verificar antes de uso comercial.
- No hay información sobre latencia, throughput ni comportamiento en GPUs consumer; el despliegue está pensado para Aries-RB.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_lite0_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/tf_efficientnet_lite0.in1k/blob/e074755b39c3cd8ca77d917a7cfb62e70da6bf88/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_lite0_in1k
