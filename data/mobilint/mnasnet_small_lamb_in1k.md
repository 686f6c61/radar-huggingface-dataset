# mobilint/mnasnet_small_lamb_in1k

## Resumen

`mnasnet_small_lamb_in1k` es un clasificador de imágenes de tipo CNN ligera basado en la arquitectura MnasNet, publicado por Mobilint como conversión del checkpoint original de `timm` (`mnasnet_small.lamb_in1k`). El modelo original fue entrenado sobre ImageNet-1k con el optimizador LAMB y la arquitectura de búsqueda neuronal MnasNet, pensada para dispositivos con recursos limitados.

La publicación de Mobilint no distribuye los pesos en formato PyTorch, sino como un artefacto compilado en formato propietario MXQv7 destinado a su runtime `aries-rb`, con modos de ejecución `single`, `multi`, `global4` y `global8`. El paquete pesa aproximadamente 3,5 MB y reporta una precisión top-1 del 65,368 % sobre las 50 000 imágenes de validación de ImageNet, con una retención del 98,69 % respecto al modelo de referencia.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un clasificador de imágenes muy pequeño orientado a inferencia en el hardware y el stack de Mobilint. Para desarrolladores que ya trabajan con `aries-rb` puede ser un artefacto listo para desplegar; fuera de ese ecosistema, el checkpoint original de `timm` es la vía natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MnasNet (CNN, familia `mnasnet_small`) |
| Parametros totales | no disponible (el paquete MXQv7 ocupa 3 505 593 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | no disponible (artefacto compilado en MXQv7; no se especifica el esquema numérico) |
| Idiomas soportados | no aplica (clasificación de imágenes con etiquetas de ImageNet-1k) |
| Licencia | Apache-2.0 (código de timm y model card del checkpoint) |
| Formato de pesos | MXQv7 (runtime `aries-rb`); el upstream en `timm` usa pesos PyTorch |

## Arquitectura y entrenamiento

MnasNet es una red neuronal convolucional obtenida mediante búsqueda de arquitectura neuronal (NAS) con un objetivo de recompensa multiobjetivo que combina latencia en dispositivo móvil y precisión. La variante `small` reduce el coste computacional frente a las versiones mayores de la familia. El checkpoint `mnasnet_small.lamb_in1k` de `timm` se entrenó sobre ImageNet-1k (1 000 clases) empleando el optimizador LAMB, de ahí el sufijo `lamb_in1k`.

Mobilint no ha realizado un reentrenamiento: la model card indica que la fuente es el repositorio `huggingface/pytorch-image-models` y que el artefacto es una compilación del checkpoint de `timm` para su toolchain (release check 1.5.1, toolchain `2ce0bc8a4676`, esquema de inferencia `all`). No se documentan detalles adicionales sobre aumento de datos, número de épocas ni recetas de entrenamiento más allá de lo que declara el README original de `timm`.

## Capacidades

- Clasificación de imágenes en las 1 000 clases de ImageNet-1k (probabilidad top-1 y top-k).
- Inferencia de baja latencia y bajo consumo de memoria, adecuada para dispositivos con recursos restringidos.
- Ejecución en cuatro modos declarados por el runtime: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de visión generativo ni de salida en lenguaje natural: únicamente etiquetas de clase.

## Casos de uso

- Clasificación de imágenes en el borde en hardware compatible con `aries-rb`: el modelo se carga como MXQv7 y devuelve la clase ImageNet más probable con un coste de memoria de unos pocos megabytes, lo que permite ejecutarlo en dispositivos embebidos.
- Filtrado previo en pipelines de visión: usar la etiqueta top-1 como etapa de descarte rápido antes de invocar un modelo mayor (detección, segmentación o un VLM), reduciendo el coste computacional en el caso común.
- Monitorización de cámaras con categorías genéricas de ImageNet: escenas, objetos cotidianos, animales o vehículos pueden clasificarse localmente sin enviar vídeo a la nube.
- Prototipado de aplicaciones de clasificación: punto de partida para validar un pipeline de preprocesado y despliegue antes de sustituir el clasificador por uno afinado a un dominio concreto.
- Benchmarking de hardware y runtime: al ser un modelo pequeño y con precisión publicada (65,368 % top-1), sirve para medir latencia y throughput de `aries-rb` en un dispositivo objetivo.
- Indexación y etiquetado automático de catálogos de imágenes: generación de etiquetas aproximadas a escala sobre grandes volúmenes donde no se requiere alta precisión por imagen.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50 000 muestras) | Top-1 accuracy | 0,65368 | Release check 1.5.1, run `20261205T111608Z-002987d6`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retención top-1 | 98,69 % | Respecto al modelo de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto MXQv7 ocupa 3 505 593 bytes, por lo que la huella de pesos es de unos 3,5 MB y el consumo total dependerá de los buffers de activación del runtime.
- GPU recomendadas: no disponible. El artefacto está orientado al runtime `aries-rb` de Mobilint, no a GPUs de propósito general.
- Compatibilidad con GPU de consumo: no disponible. Para ejecutar el modelo original en PyTorch/timm basta una GPU de consumo modesta o incluso CPU, pero el paquete MXQv7 requiere el stack de Mobilint.
- Opciones de despliegue: runtime `aries-rb` (formato MXQv7). Para el checkpoint original, PyTorch con `timm`, exportación a ONNX y, en su caso, conversión a otros formatos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/mnasnet_small_lamb_in1k` | no disponible (3,5 MB en MXQv7) | Imagen (resolución no indicada) | 65,368 % | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/mnasnet_small.lamb_in1k` | no disponible | Imagen | no disponible en la información | Apache-2.0 | Hugging Face, pesos PyTorch |
| Otras CNN ligeras de ImageNet-1k (p. ej. MobileNetV3, EfficientNet-B0) | no disponible | Imagen | no disponible en la información | variable | Hugging Face / timm |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El artefacto publicado no son pesos PyTorch estándar, sino un binario MXQv7 para el runtime `aries-rb`; no es directamente utilizable con `transformers`, `timm`, ONNX Runtime o llama.cpp sin el toolchain de Mobilint.
- Precisión top-1 del 65,368 %: adecuada para tareas de filtrado o etiquetado aproximado, insuficiente para aplicaciones que exijan alta exactitud por imagen.
- Entrenado exclusivamente sobre ImageNet-1k: el vocabulario de salida se limita a sus 1 000 clases y el modelo puede degradarse en dominios alejados de la distribución de ImageNet (imágenes médicas, industriales, satelitales, etc.).
- No se documentan sesgos específicos, pero hereda los sesgos y desequilibrios de ImageNet-1k.
- La licencia Apache-2.0 cubre el código de `timm` y la model card del checkpoint; la model card indica que no se registró un análisis de términos del dataset de entrenamiento (ImageNet-1k), por lo que conviene revisar las condiciones de uso de ImageNet para usos comerciales.
- No se especifican la resolución de entrada esperada, la normalización ni el esquema de cuantización del artefacto MXQv7; deben consultarse en la documentación del runtime `aries-rb`.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/mnasnet_small_lamb_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/mnasnet_small.lamb_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mnasnet_small_lamb_in1k
