# creative-graphic-design/mvanet-dis5k

## Resumen

MVANet (Multi-View Aggregation Network) es un modelo de segmentación de primer plano (saliency detection / dichotomous image segmentation) que predice máscaras binarias de alta resolución a partir de imágenes RGB. Fue desarrollado por Qian Yu, Xiaoqi Zhao, Youwei Pang, Lihe Zhang y Huchuan Lu, y presentado en CVPR 2024 bajo el título "Multi-view Aggregation Network for Dichotomous Image Segmentation" (arXiv:2404.07445). Esta ficha corresponde a la publicación en Hugging Face de `creative-graphic-design/mvanet-dis5k`, un checkpoint convertido a `transformers` a partir de los pesos `Model_80.pth` entrenados sobre el conjunto DIS5K.

La arquitectura combina vistas de la imagen a distancia y en primer plano dentro de un único encoder-decoder, lo que permite capturar simultáneamente el contexto global y los detalles finos del contorno del objeto. La inferencia redimensiona por defecto a 1024 × 1024, aplica test-time augmentation con flip horizontal y tres escalas, promedia los logits, aplica sigmoide y devuelve la máscara con las dimensiones originales de la entrada. El tamaño del repositorio es de 0,4 GB y la licencia declarada en el Hub es MIT.

Es relevante porque cubre una tarea específica de segmentación de alta precisión orientada a flujos de edición de imagen y diseño gráfico, con una implementación lista para usar en `transformers` (modelo, procesador de imagen y pipeline de segmentación), a diferencia de los repositorios de investigación que solo distribuyen pesos sin integración con el ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MVANet (Multi-View Aggregation Network), encoder-decoder con agregación de vistas distante y cercana |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); tamaño de entrada por defecto 1024 × 1024, configurable con `MVANetConfig.input_size` (mínimo 128, divisible por 32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (NLP no aplicable); etiqueta de idioma del repositorio: en |
| Licencia | MIT (código fuente upstream); la licencia de los pesos originales `Model_80.pth` no está declarada por los autores |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

MVANet es una red de segmentación binaria de primer plano que combina dos vistas de la misma imagen —una distante, de menor resolución, y otra cercana, de mayor detalle— en un único encoder-decoder. Esta agregación multi-vista permite conservar tanto la información semántica global como los bordes finos, algo crítico en segmentación dicotómica de alta resolución. La salida es una máscara binaria de primer plano con las dimensiones originales de la imagen de entrada.

El checkpoint publicado deriva de `Model_80.pth`, liberado por los autores originales y entrenado sobre el conjunto DIS5K. La model card indica que el repositorio fuente reporta entrenamiento y evaluación sobre DIS5K, incluyendo los subconjuntos DIS-TE1 a DIS-TE4 y DIS-VD, pero **no identifica qué subconjunto concreto se usó para este checkpoint**. El paquete de `transformers` realiza la conversión de pesos y no entrena el modelo. No se dispone de información sobre el número de tokens, composición del dataset ni si hubo etapas de refinamiento posteriores.

## Capacidades

- Segmentación binaria de primer plano (foreground mask) a partir de imágenes RGB.
- Predicción de máscaras a la resolución original de la imagen de entrada (por ejemplo, 517 × 381 o 4160 × 3120).
- Test-time augmentation integrada: flip horizontal y tres escalas, con promedio de logits y sigmoide final.
- Tamaño de entrada configurable mediante `MVANetConfig.input_size` (cuadrado, ≥ 128 y divisible por 32).
- Integración con `transformers`: `MVANetModel`, `MVANetImageProcessor` y `MVANetPipeline`.
- No realiza clasificación de categorías de objeto, comprensión semántica de la imagen ni generación de texto.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (NLP no aplicable).

## Casos de uso

- **Edición de imagen y diseño gráfico**: aislar el sujeto principal de una fotografía para recomponerlo sobre un fondo nuevo. La máscara de alta resolución a tamaño original permite recortes con bordes finos sin perder resolución.
- **Automatización de recorte en pipelines de diseño**: integrar `MVANetPipeline` en un flujo que procesa lotes de imágenes y genera máscaras para composición posterior, aprovechando la API de `transformers`.
- **Preprocesado para modelos generativos**: usar la máscara como condicionamiento de inpainting o composición, delimitando qué región conservar y qué región regenerar.
- **Catálogos de producto**: segmentar automáticamente el producto sobre fondo neutro antes de aplicar plantillas de marketing, reduciendo el trabajo manual de recorte.
- **Procesado de imágenes de alta resolución**: el modelo devuelve máscaras a las dimensiones originales (se ha probado con una fotografía de 4160 × 3120), lo que lo hace apto para material fotográfico de gran tamaño.
- **Investigación en segmentación dicotómica**: servir como línea base reproducible para comparar métodos sobre DIS5K, con verificación de paridad de máscaras frente a la implementación del vendedor.
- **Verificación de paridad en integraciones**: la model card documenta pruebas de paridad de máscara (error máximo y acuerdo binario) sobre entradas sintéticas y una fotografía natural, útil para validar conversiones de pesos.

## Benchmarks y rendimiento

Los únicos datos declarados en el `model-index` de la model card son de verificación de paridad, no métricas de calidad sobre el dataset:

| Tarea | Dataset | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| Saliency detection | DIS5K (MVANet fixed-image fixture) | test | Mask parity (maximum error and binary agreement), tipo `vendor-parity` | tolerance-verified | false |

La model card indica explícitamente que **no se reclaman métricas a nivel de dataset**. Las entradas de paridad son una imagen sintética 1024 × 1024, una imagen sintética 517 × 381 y una fotografía natural de bosque de 4160 × 3120 procedente de Wikimedia Commons (CC0 1.0). No se han publicado resultados de benchmarks estándar (por ejemplo, métricas de DIS5K como HCE, F-measure o MAE) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. El repositorio ocupa 0,4 GB, lo que da una cota inferior del peso de los parámetros; la inferencia a 1024 × 1024 con test-time augmentation (flip y tres escalas) incrementa el consumo de memoria respecto a una pasada simple.
- **GPU recomendadas**: no disponible en la información proporcionada. La model card muestra inferencia en `cuda` sin especificar modelo de GPU.
- **Consumer GPU**: no confirmado; por el tamaño del repositorio (0,4 GB) es plausible que quepa en GPUs de consumo, pero no hay datos verificados en la información disponible.
- **Opciones de despliegue**: `transformers` con `MVANetModel`, `MVANetImageProcessor` y `MVANetPipeline`; instalación vía `pip` desde el repositorio `creative-graphic-design/design-generators` o con `uv sync --package mvanet`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de segmentación).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos con otros modelos de segmentación dicotómica (por ejemplo, variantes de IS-Net, BiRefNet o U2-Net). La model card no incluye tabla comparativa ni referencias a alternativas.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MVANet (este) | no disponible | 1024 × 1024 configurable | solo paridad de máscara verificada | MIT (código); pesos originales sin licencia declarada | Hugging Face + repo GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia de los pesos**: el código upstream es MIT, pero la model card advierte de que la licencia de `Model_80.pth` no está declarada por los autores. Conviene revisar el uso comercial de los pesos antes de desplegar en producción.
- **Subconjunto de entrenamiento desconocido**: la model card no identifica qué subconjunto de DIS5K se usó para este checkpoint (DIS-TE1 a DIS-TE4 o DIS-VD), lo que dificulta interpretar su rendimiento real.
- **Rendimiento fuera de dominio desconocido**: no hay evaluación más allá de las pruebas de paridad; el comportamiento sobre dominios distintos al de DIS5K no está caracterizado.
- **Sin métricas de calidad**: no se reclaman métricas a nivel de dataset; la única verificación es de paridad de máscara con tolerancia, marcada como no verificada (`verified: false`).
- **Sin comprensión semántica**: el modelo no identifica categorías de objeto ni entiende la imagen; solo predice una máscara de primer plano.
- **Riesgo de máscaras imprecisas**: la model card recomienda revisar las máscaras sobre el dominio de imagen previsto antes de usarlas en un flujo de producción.
- **Sesgos**: no se documentan sesgos específicos, pero al estar entrenado sobre DIS5K su comportamiento puede degradarse en tipos de imagen no representados en ese dataset.
- **Idioma**: no aplica (modelo de visión); la etiqueta `en` del repositorio no implica capacidades lingüísticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/creative-graphic-design/mvanet-dis5k
- Paper (arXiv:2404.07445): https://arxiv.org/abs/2404.07445
- Repositorio original MVANet: https://github.com/qianyu-dlut/MVANet
- Pesos originales `Model_80.pth`: https://drive.google.com/file/d/1_gabQXOF03MfXnf3EWDK1d_8wKiOemOv/view?usp=sharing
- Instrucciones de reproducción y conversión: https://github.com/creative-graphic-design/design-generators/blob/main/models/mvanet/REPRODUCING.md
- Repositorio de integración `design-generators`: https://github.com/creative-graphic-design/design-generators
- Documentación de `transformers`: https://huggingface.co/docs/transformers/index
- Imagen de prueba (Wikimedia Commons, CC0): https://commons.wikimedia.org/wiki/File:Image_of_a_forest.jpg
