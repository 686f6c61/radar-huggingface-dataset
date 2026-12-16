# mobilint/tf_efficientnet_b7_ns_jft_in1k

## Resumen

`mobilint/tf_efficientnet_b7_ns_jft_in1k` es una conversión a formato MXQv7 del conocido clasificador de imágenes EfficientNet-B7 de la librería `timm` (PyTorch Image Models). El checkpoint original fue entrenado con Noisy Student en ImageNet-1k tras un preentrenamiento en JFT-300M, y esta versión publicada por Mobilint lo empaqueta en su formato propietario MXQ para su despliegue en el runtime/acelerador `aries-rb`.

El modelo resuelve clasificación de imágenes en 1.000 categorías de ImageNet con una precisión top-1 de 0,86644 sobre las 50.000 muestras de validación, según la comprobación de release 1.5.1 registrada en la model card. Su relevancia práctica es que permite ejecutar un EfficientNet-B7 ya validado dentro del stack de Mobilint sin necesidad de reconvertir el checkpoint original.

No es un modelo generativo ni lingüístico: no procesa texto, no tiene ventana de contexto y su licencia declarada es Apache-2.0, tanto para el código de `timm` como para el checkpoint upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B7 (CNN con compound scaling, Noisy Student) |
| Parametros totales | no disponible (peso MXQ de 79.970.478 bytes; no se indica el número de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (formato MXQv7; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (SHA-256 `b5d22ccec1ef93374652c106bc48c915d8b9baa530532a2a40cc8995630e4ddb`) |

## Arquitectura y entrenamiento

EfficientNet-B7 es una red neuronal convolucional de la familia EfficientNet, que aplica escalado compuesto uniforme de profundidad, anchura y resolución de entrada. La variante `ns_jft_in1k` corresponde a un modelo preentrenado en JFT-300M y posteriormente afinado con Noisy Student en ImageNet-1k, una técnica de autoentrenamiento con pseudoetiquetas que mejora la precisión top-1 respecto al EfficientNet-B7 estándar.

El checkpoint original proviene del repositorio `huggingface/pytorch-image-models` (timm). La model card no detalla número de tokens, composición del dataset ni si hubo RLHF/DPO, ya que no aplica a un clasificador de imágenes. Mobilint ha convertido los pesos al formato MXQv7 y los ha validado con su toolchain (hash `2ce0bc8a4676`) y su release check 1.5.1, con `inference_scheme: all` y soporte para los modos `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia en los modos de ejecución `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- Compatible con el ecosistema `timm` en su versión original (previa a la conversión MXQ).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Mobilint: el modelo se carga en formato MXQv7 y se ejecuta con el runtime `aries-rb`, aprovechando la validación top-1 de 0,86644 sobre ImageNet para tareas de etiquetado genérico.
- Moderación de contenido visual: como clasificador de 1.000 clases, puede servir de primera etapa para filtrar categorías de ImageNet antes de un modelo más específico.
- Etiquetado automático de datasets: uso como anotador débil para preetiquetar imágenes en pipelines internos antes de revisión humana.
- Búsqueda y organización de catálogos de imágenes: clasificación por categoría para indexar activos visuales en bases de datos o gestores documentales.
- Validación de pipelines de conversión: el modelo sirve como referencia para comprobar que el toolchain de Mobilint produce resultados equivalentes al checkpoint original (retención top-1 del 99,79 % respecto al baseline).
- Benchmark de hardware: por su tamaño (79,97 MB en MXQ) y su precisión conocida, es útil para medir throughput y latencia de los modos `single`, `multi`, `global4` y `global8` en el acelerador `aries-rb`.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | top-1 accuracy | 0,86644 | Release check 1.5.1, run `20261205T111608Z-b2ce5823` |
| Retencion top-1 | porcentaje | 99,79 % | Respecto al baseline de referencia |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el peso MXQ ocupa 79,97 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; el modelo esta orientado al runtime `aries-rb` de Mobilint, no a GPU convencionales.
- Cabe en GPU consumer: no disponible; no se documenta soporte para CUDA ni para GPUs de consumo.
- Opciones de despliegue: runtime `mobilint` / `aries-rb` con formato MXQv7; el checkpoint original `timm/tf_efficientnet_b7.ns_jft_in1k` puede ejecutarse con PyTorch/timm.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_efficientnet_b7_ns_jft_in1k | no disponible (79,97 MB MXQ) | no aplica | top-1 0,86644 en ImageNet | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| timm/tf_efficientnet_b7.ns_jft_in1k | no disponible | no aplica | top-1 equivalente al checkpoint original | Apache-2.0 | Hugging Face (upstream) |
| EfficientNet-B7 (paper original) | ~66 M (referencia del paper) | no aplica | top-1 ~0,843 en ImageNet | Apache-2.0 (codigo) | TensorFlow/PyTorch |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto sin reentrenamiento.
- Riesgo de sesgo heredado del dataset ImageNet-1k y del preentrenamiento en JFT-300M, no cuantificado en la model card.
- No procesa texto ni tiene capacidades conversacionales; no debe usarse como modelo de lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no otorga derechos adicionales sobre el checkpoint upstream.
- El formato MXQv7 es propietario de Mobilint; la portabilidad fuera de su runtime `aries-rb` no está documentada.
- La model card no registra términos de uso del dataset de entrenamiento (ImageNet-1k), lo que conviene revisar antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria mínima.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_b7_ns_jft_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/tf_efficientnet_b7.ns_jft_in1k/tree/9917aa7be3cd9d7d8358271b19664d5caf161b65
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta de archivo MXQ: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_b7_ns_jft_in1k
