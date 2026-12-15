# mobilint/mobilenetv1_100_ra4_e3600_r224_in1k

## Resumen

`mobilenetv1_100_ra4_e3600_r224_in1k` es una conversión y validación del checkpoint `timm/mobilenetv1_100.ra4_e3600_r224_in1k`, un clasificador de imágenes MobileNetV1 de 100 canales base entrenado sobre ImageNet-1k. Lo publica la cuenta `mobilint` como artefacto listo para su toolchain de compilación e inferencia (formato MXQv7), con un informe de release check que documenta la precisión obtenida tras la compilación.

El modelo resuelve clasificación de imágenes genérica en 1.000 clases de ImageNet con un coste computacional muy bajo, lo que lo hace adecuado para despliegue en dispositivos con recursos limitados. La relevancia de esta ficha concreta no está en la arquitectura (MobileNetV1 es de 2017) sino en el empaquetado: incluye modos de ejecución (`single`, `multi`, `global4`, `global8`), hashes verificables y una métrica de retención de precisión tras la compilación del 99,90 % respecto al modelo de referencia.

No se dispone de información sobre parámetros totales, longitud de contexto (no aplica, es un clasificador) ni idiomas; el artefacto se distribuye bajo licencia Apache-2.0 heredada de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV1 (CNN con depthwise separable convolutions), variante `ra4_e3600_r224` de timm |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes, entrada 224x224) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en formato MXQv7 compilado; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (tarea no lingüística) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint); el checkpoint original de timm no se incluye en este repo |
| Tamano del artefacto | 4.570.625 bytes (SHA-256 `6ea6e0358e78d3d5f20cd6a93b1dc73427896044900c5fa68c0b5373d18db185`) |
| Entrada | 224x224, 3 canales (según sufijo `r224`) |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNetV1, una red convolucional diseñada para eficiencia mediante convoluciones separables en profundidad (depthwise separable convolutions). El sufijo `100` indica el multiplicador de canales base (width multiplier 1.0), y `ra4_e3600_r224` corresponde a la receta de entrenamiento de timm (RandAugment con magnitud 4, 3.600 épocas de entrenamiento y resolución de entrada 224x224). El entrenamiento se realizó sobre ImageNet-1k; no se documenta en la información disponible si hubo fases adicionales de destilación, RLHF u otras técnicas.

La innovación relevante de esta publicación no es arquitectónica sino de despliegue: Mobilint compila el checkpoint de timm a su formato MXQv7 y ejecuta un release check (versión 1.5.1, run `20261205T111608Z-d42e2a85`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validación de ImageNet. El resultado es una top-1 accuracy de 0,76016 con una retención del 99,90 % respecto al modelo de referencia, lo que indica que la compilación introduce una degradación mínima. El artefacto soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), presumiblemente orientados a distintos esquemas de paralelización o agregación de lotes en el acelerador de destino.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia sobre entradas de 224x224 píxeles y 3 canales RGB.
- Ejecución en cuatro modos (`single`, `multi`, `global4`, `global8`) según el esquema de compilación elegido.
- Artefacto compilado y verificado con hash SHA-256 y métricas de release check reproducibles.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderación de contenido en el borde: clasificar imágenes entrantes en un dispositivo o gateway antes de reenviarlas a un servicio central, usando la salida de 1.000 clases como señal preliminar de categoría (por ejemplo, detectar clases sensibles) con un coste de cómputo mínimo.
- Etiquetado automático de catálogos de producto: asignar categorías ImageNet a fotografías de inventario en pipelines de ingesta, aprovechando la ventana de 224x224 y el bajo coste por inferencia para procesar lotes grandes.
- Filtrado previo en sistemas de visión: actuar como primera etapa de un pipeline de detección o segmentación, descartando imágenes sin objetos de interés antes de invocar modelos más pesados.
- Clasificación en dispositivos embebidos: desplegar el artefacto MXQv7 en hardware acelerado de Mobilint para tareas de inspección visual en fábrica o agricultura de precisión, donde el presupuesto de potencia y memoria es reducido.
- Benchmark de toolchain: usar el release check documentado (top-1 0,76016 sobre 50.000 muestras, retención 99,90 %) como referencia reproducible para validar versiones del compilador o comparar modos `single`/`multi`/`global4`/`global8`.
- Prototipado de investigación en clasificación: disponer de una línea base MobileNetV1 con receta timm `ra4_e3600` y métricas verificadas para comparar contra modelos más recientes en tareas de clasificación de 1.000 clases.
- Preetiquetado para entrenamiento: generar pseudoetiquetas ImageNet sobre un corpus propio antes de un proceso de fine-tuning supervisado, reduciendo el coste de anotación manual.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,76016 | ImageNet val, 50.000 muestras (`imagenet/imagenet-top1@1`) |
| Retención de top-1 tras compilación | 99,9001 % | Relativo al modelo de referencia |
| Release check | 1.5.1, run `20261205T111608Z-d42e2a85` | Toolchain `2ce0bc8a4676` |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 4,57 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer y en aceleradores embebidos.
- GPU recomendadas: no se especifican; el formato MXQv7 está orientado al toolchain de Mobilint (etiqueta `aries-rb`), por lo que el despliegue previsto es en hardware compatible con ese runtime más que en GPU de propósito general.
- Cabe en GPU consumer: sí, por tamaño (4,57 MB), siempre que el runtime soporte el formato MXQv7; para ejecución en GPU estándar habría que usar el checkpoint original de timm en PyTorch/ONNX.
- Opciones de despliegue: runtime de Mobilint para MXQv7 (modos `single`, `multi`, `global4`, `global8`); el checkpoint fuente `timm/mobilenetv1_100.ra4_e3600_r224_in1k` puede ejecutarse con PyTorch/timm, ONNX Runtime o exportarse a otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilenetv1_100_ra4_e3600_r224_in1k (esta ficha) | no disponible | 224x224 | 0,76016 (release check Mobilint) | Apache-2.0 | MXQv7 compilado |
| timm/mobilenetv1_100.ra4_e3600_r224_in1k | no disponible | 224x224 | no disponible en esta ficha | Apache-2.0 | Checkpoint timm (PyTorch) |
| MobileNetV2 / MobileNetV3 (timm) | no disponible | 224x224 | no disponible en esta ficha | Apache-2.0 | Checkpoint timm |
| ResNet-50 (timm) | no disponible | 224x224 | no disponible en esta ficha | Apache-2.0 | Checkpoint timm |

No se dispone en la información proporcionada de métricas de los modelos alternativos para una comparación cuantitativa rigurosa; la comparativa se limita a señalar que esta ficha es una compilación verificada del checkpoint de timm, no un modelo nuevo.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet: no generaliza a categorías fuera de ese conjunto sin fine-tuning.
- No es un modelo generativo ni multimodal: no admite prompts, texto, tool calling ni razonamiento multi-paso.
- La precisión reportada (0,76016) corresponde al artefacto compilado en el release check de Mobilint; no se documenta top-5 ni métricas por clase, por lo que el comportamiento en clases raras o desbalanceadas es desconocido.
- El formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` dependen del runtime de Mobilint; la portabilidad a otros frameworks no está garantizada por esta publicación.
- La licencia Apache-2.0 se hereda del checkpoint de timm; la model card advierte de que la publicación no concede derechos adicionales y que los términos del dataset (ImageNet-1k) no se registraron en el onboarding, por lo que el uso comercial debe verificar las condiciones de ImageNet.
- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre ImageNet-1k cabe esperar los sesgos típicos de ese dataset (sesgo geográfico y de representación de clases), aunque no se cuantifican aquí.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea confiada en clases ambiguas o fuera de distribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0.0 GB (redondeo); el artefacto real pesa 4,57 MB.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mobilenetv1_100_ra4_e3600_r224_in1k
- Checkpoint fuente en timm: https://huggingface.co/timm/mobilenetv1_100.ra4_e3600_r224_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Carpeta del artefacto en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mobilenetv1_100_ra4_e3600_r224_in1k
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
