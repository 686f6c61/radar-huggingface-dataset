# mobilint/resnetv2_101_a1h_in1k

## Resumen

`mobilint/resnetv2_101_a1h_in1k` es una conversión del modelo de clasificación de imágenes ResNetV2-101 (variante A1H, entrenada sobre ImageNet-1k) publicada por Mobilint dentro de su catálogo de modelos para su plataforma de aceleración Aries-RB. El checkpoint original procede del proyecto `timm` (PyTorch Image Models) de Hugging Face, y esta versión redistribuye los pesos en formato MXQv7, el formato propio del toolchain de Mobilint, junto con un fichero ONNX.

El modelo resuelve el problema clásico de clasificación de imágenes en 1.000 categorías (ImageNet-1k) mediante una red convolucional profunda de la familia ResNetV2 con bloque bottleneck y 101 capas. Su relevancia es acotada: no es un modelo de propósito general ni un modelo de lenguaje, sino un artefacto de inferencia empaquetado para hardware específico, con una precisión top-1 verificada de 0,82886 sobre las 50.000 imágenes de validación de ImageNet.

La ficha se centra en el artefacto tal como se distribuye en Hugging Face: pesos preconvertidos, modos de ejecución soportados (`single`, `multi`, `global4`, `global8`) y métricas de la release check interna de Mobilint (release 1.5.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNetV2-101 (CNN con bloques bottleneck pre-activation), variante A1H de timm |
| Parametros totales | No disponible de forma explícita; el fichero MXQ pesa 47.133.160 bytes (~47,1 MB), coherente con ~44,5 M parámetros en fp32 o cuantización equivalente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible; el formato MXQv7 almacena pesos cuantizados, pero no se especifica el esquema exacto |
| Idiomas soportados | No aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint) y ONNX |

## Arquitectura y entrenamiento

La arquitectura es una ResNetV2 de 101 capas con bloques bottleneck y normalización por lotes en configuración pre-activation, tal como se implementa en `timm` bajo el identificador `resnetv2_101.a1h_in1k`. La variante "a1h" corresponde a un conjunto de hiperparámetros de entrenamiento (receta A1 con ajuste de resolución) definido en el repositorio de `pytorch-image-models`. No se trata de una red con mecanismos de atención, ni MoE, ni SSM: es una CNN pura.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases), según indica la model card. No se documentan en la información disponible el número exacto de épocas, el tamaño del batch, el uso de aumentos de datos concretos, ni si hubo fases de ajuste fino o destilación. Tampoco se describe ninguna innovación técnica adicional más allá del propio empaquetado en MXQv7 para el acelerador Aries-RB, que permite ejecutar la inferencia en cuatro modos (`single`, `multi`, `global4`, `global8`).

## Capacidades

- Clasificación de imágenes en 1.000 categorías de ImageNet-1k.
- Inferencia en cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, orientados a distintos niveles de paralelismo o agregación en el acelerador Aries-RB.
- Distribución en formato ONNX, lo que permite inspección y despliegue fuera del runtime propietario de Mobilint.
- Distribución en formato MXQv7 para ejecución optimizada en hardware Aries-RB.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el modelo se carga en formato MXQv7 y se ejecuta con los modos `single`, `multi`, `global4` o `global8` según el presupuesto de latencia y el número de aceleradores disponibles.
- Etiquetado automático de catálogos de producto: con una precisión top-1 de 0,82886 sobre ImageNet, el modelo es adecuado para preetiquetar imágenes en 1.000 categorías genéricas antes de una revisión humana o de un ajuste fino específico del dominio.
- Filtrado y moderación de contenido visual: se puede usar como primera etapa para descartar o marcar imágenes que contengan categorías sensibles de ImageNet (por ejemplo, armas o contenido para adultos), combinado con un clasificador específico posterior.
- Extracción de características para búsqueda visual: la salida de la penúltima capa de la ResNetV2-101 sirve como embedding para indexar imágenes y recuperar vecinos cercanos en un motor de búsqueda vectorial.
- Validación de pipelines de conversión: al ser una conversión de un checkpoint de `timm` a MXQv7 y ONNX, sirve como caso de prueba para verificar que el toolchain de Mobilint (release 1.5.1, toolchain `2ce0bc8a4676`) reproduce la precisión del modelo original (retención top-1 del 99,85 %).
- Benchmark de aceleradores: el modelo se puede usar como carga de trabajo de referencia para medir throughput y latencia de Aries-RB en los cuatro modos soportados frente a ejecuciones en GPU con ONNX Runtime.
- Sistemas de visión embebidos: con un peso de ~47 MB en MXQv7, el modelo cabe en dispositivos con memoria limitada y permite clasificación en el borde sin depender de la nube.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,82886 | 50.000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-b7ab2c2c`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retención top-1 | 99,853 % | 50.000 muestras | Respecto al checkpoint original de timm |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El fichero MXQv7 ocupa 47.133.160 bytes (~47,1 MB), por lo que la huella de pesos es inferior a 50 MB; el consumo total depende del runtime y del tamaño de batch.
- GPU recomendadas: el artefacto está orientado al acelerador Aries-RB de Mobilint. Para la versión ONNX se puede ejecutar en cualquier GPU compatible con ONNX Runtime (por ejemplo, NVIDIA T4, A100, H100 o RTX 4090), aunque no se publican cifras de rendimiento por GPU.
- Cabe en GPU de consumo: sí, con la versión ONNX y un runtime estándar, dado el tamaño reducido de los pesos; no se especifican requisitos mínimos concretos.
- Opciones de despliegue: runtime de Mobilint para el formato MXQv7; ONNX Runtime para el fichero ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnetv2_101_a1h_in1k | ~44,5 M (estimado por tamaño del fichero) | No aplica | 0,82886 (release check) | Apache-2.0 | Hugging Face, formato MXQv7 y ONNX |
| timm/resnetv2_101.a1h_in1k | ~44,5 M | No aplica | No disponible en la información | Apache-2.0 | Hugging Face, pesos PyTorch |
| Otras ResNetV2-101 de timm | ~44,5 M | No aplica | No disponible en la información | Apache-2.0 | Hugging Face, pesos PyTorch |

La comparativa se limita al checkpoint original de `timm` del que deriva esta conversión; no se dispone de datos de benchmarks de terceros en la información proporcionada para establecer comparaciones con otras familias (EfficientNet, ConvNeXt, ViT).

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1.000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto sin ajuste fino.
- Riesgo de sesgo heredado del conjunto ImageNet-1k: desequilibrios de clase y sesgos de representación en las anotaciones originales.
- Riesgo de alucinación en el sentido de predicciones confiadas pero incorrectas: la precisión top-1 es del 82,886 %, por lo que aproximadamente una de cada seis imágenes se clasifica mal; no se debe usar como único criterio en decisiones críticas.
- La licencia Apache-2.0 cubre el código de `timm` y, según la model card, el checkpoint declara también Apache-2.0; no se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial a gran escala.
- El formato MXQv7 es propietario de Mobilint y requiere su toolchain y hardware Aries-RB; fuera de ese entorno solo es utilizable la versión ONNX.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en producción sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB pese a que el fichero MXQ pesa ~47 MB; conviene verificar la integridad del artefacto con el SHA-256 publicado (`b993837d8812505c1a5026150c7d9a8ebe1dafbef74db2aa1fbc1a2af88f54eb`).

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnetv2_101_a1h_in1k
- Checkpoint original en timm: https://huggingface.co/timm/resnetv2_101.a1h_in1k/tree/155e705ee1fa3b6d63e84880b7aadd1a6e45df21
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnetv2_101_a1h_in1k
