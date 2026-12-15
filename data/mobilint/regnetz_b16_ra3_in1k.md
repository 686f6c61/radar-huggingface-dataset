# mobilint/regnetz_b16_ra3_in1k

## Resumen

`mobilint/regnetz_b16_ra3_in1k` es una conversión a formato MXQv7 del checkpoint `timm/regnetz_b16.ra3_in1k`, un clasificador de imágenes de la familia RegNetZ entrenado sobre ImageNet-1k con receta de aumento de datos RandAugment3 (ra3). Lo publica la empresa Mobilint dentro de su colección de modelos compilados para su acelerador Aries-RB, y el artefacto se distribuye como un único fichero MXQ de 61.308.616 bytes (unos 61 MB).

El modelo resuelve clasificación de imágenes en 1.000 clases de ImageNet, no generación de texto. Su interés radica en que Mobilint publica junto al artefacto los resultados de su *release check* sobre las 50.000 imágenes de validación de ImageNet, con una precisión top-1 de 0,8029 y una retención del 99,47 % respecto al modelo original, lo que permite verificar la fidelidad de la cuantización antes de desplegarlo.

No hay información publicada en la model card sobre número de parámetros, longitud de contexto (no aplica) ni idiomas; el modelo es puramente visual y no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetZ (familia RegNet, CNN con diseño de etapas parametrizado), variante b16 con receta ra3 |
| Parametros totales | no disponible en la model card (el fichero MXQ pesa 61.308.616 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); no se detalla el esquema de cuantización interno |
| Idiomas soportados | no disponible (modelo visual, sin entrada de texto) |
| Licencia | Apache-2.0 (el checkpoint upstream declara apache-2.0; el código de timm es Apache-2.0) |
| Formato de pesos | MXQv7 (artefacto único de 61.308.616 bytes, SHA-256 `2931b7f8303807b5122c0e87c75830945353428b3c0c780445466de205dcc504`) |

## Arquitectura y entrenamiento

RegNetZ es una variante de la familia RegNet de redes convolucionales, en la que el espacio de diseño de la red se parametriza de forma cuantizada y se derivan configuraciones óptimas mediante búsqueda. La variante `b16` corresponde a un ancho base de 16 canales y la receta `ra3` indica entrenamiento con RandAugment en su configuración de 3 operaciones. El checkpoint original procede del repositorio `pytorch-image-models` (timm) de Hugging Face y se entrenó sobre ImageNet-1k.

Mobilint no entrena el modelo: lo convierte y compila para su acelerador Aries-RB. La model card indica que el artefacto `aries-rb/` contiene el MXQ generado por el *release check* 1.5.1 (run `20261205T111608Z-055d5e01`, toolchain `2ce0bc8a4676`) y que soporta los modos de núcleo `single`, `multi`, `global4` y `global8`, además de un esquema de inferencia `all`. No se documentan detalles de datos de entrenamiento más allá de ImageNet-1k, ni si hubo destilación, poda o ajuste posterior.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Cuatro modos de ejecución de núcleo (`single`, `multi`, `global4`, `global8`) que permiten ajustar el paralelismo según el hardware.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde con hardware Mobilint: el modelo se ejecuta sobre el acelerador Aries-RB con el artefacto MXQv7 ya compilado, por lo que se puede integrar en dispositivos de inspección o cámaras inteligentes sin recompilar desde PyTorch.
- Verificación de fidelidad de cuantización: el *release check* reporta top-1 de 0,8029 sobre 50.000 muestras de validación y una retención del 99,47 %, lo que permite usar este modelo como referencia para validar pipelines de conversión MXQ frente al checkpoint original de timm.
- Filtrado previo en pipelines de visión: como clasificador de 1.000 clases de ImageNet, sirve para descartar o etiquetar imágenes antes de pasarlas a un modelo mayor (por ejemplo, un detector o un modelo visión-lenguaje).
- Etiquetado automático de conjuntos de datos: dado su coste computacional bajo (61 MB de pesos), es adecuado para preetiquetar grandes volúmenes de imágenes con categorías ImageNet y revisar después solo las muestras de baja confianza.
- Monitorización de flujos de vídeo: al ser una CNN ligera, puede ejecutarse por fotograma en aplicaciones de conteo o detección de presencia basadas en clases genéricas de ImageNet.
- Benchmark de rendimiento del acelerador: los modos `single`, `multi`, `global4` y `global8` permiten medir el escalado del acelerador Aries-RB con una carga de clasificación estándar y reproducible.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,8029 | ImageNet, 50.000 muestras de validación (`imagenet/imagenet-top1@1`) |
| Retención top-1 | 99,47 % | Respecto al checkpoint original, según el release check 1.5.1 |
| Release check | 1.5.1, run `20261205T111608Z-055d5e01` | Toolchain `2ce0bc8a4676` |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, latencia, throughput) ni comparativas con otros modelos.

## Requisitos de hardware

- El artefacto MXQv7 ocupa 61.308.616 bytes (aproximadamente 61 MB), por lo que el peso en memoria es reducido.
- Hardware objetivo: acelerador Aries-RB de Mobilint, con soporte para los modos de núcleo `single`, `multi`, `global4` y `global8`.
- No se indica compatibilidad con GPU convencionales (NVIDIA, AMD) ni con CPU; el formato MXQv7 es propietario y no se documenta en la model card un export a ONNX, GGUF u otro formato abierto, pese a que la etiqueta `onnx` aparece en los tags del repositorio.
- No se publican datos de latencia ni throughput.
- Opciones de despliegue: la librería `mobilint` y el contenido del directorio `aries-rb/` del repositorio `mobilint/mblt-model-arxiv`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de imágenes de este tipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/regnetz_b16_ra3_in1k | no disponible | no aplica | top-1 0,8029 en ImageNet (50.000 muestras) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/regnetz_b16.ra3_in1k | no disponible | no aplica | no disponible en la información proporcionada | Apache-2.0 | Hugging Face, pesos PyTorch (checkpoint upstream) |
| Otras variantes RegNetZ de timm | no disponible | no aplica | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |

La comparativa se limita al checkpoint upstream del que deriva este artefacto; no hay datos suficientes en la información proporcionada para comparar con arquitecturas alternativas como ResNet, EfficientNet o ConvNeXt.

## Limitaciones y advertencias

- El modelo solo clasifica imágenes en las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto sin reentrenamiento.
- No se documentan sesgos específicos, pero hereda los sesgos y desequilibrios del conjunto ImageNet-1k.
- Riesgo de clasificación errónea en imágenes fuera de dominio o con condiciones de iluminación, escala o recorte distintas a las de entrenamiento; no se publican métricas de calibración ni de robustez.
- El formato MXQv7 es propietario de Mobilint y está orientado al acelerador Aries-RB; no se garantiza su uso en otras plataformas.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no concede derechos adicionales sobre el checkpoint upstream y que no se registraron términos de dataset para ImageNet-1k en el momento de la incorporación.
- No se dispone de información sobre parámetros totales, esquema exacto de cuantización ni métricas de latencia, lo que dificulta estimar el rendimiento en producción sin medirlo directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/regnetz_b16_ra3_in1k
- Checkpoint upstream en Hugging Face: https://huggingface.co/timm/regnetz_b16.ra3_in1k/blob/72628fd8df3cef7a58d1128f0310e8aeafdb3a2c/README.md
- Repositorio pytorch-image-models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetz_b16_ra3_in1k
