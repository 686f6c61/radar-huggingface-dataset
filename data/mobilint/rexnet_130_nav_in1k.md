# mobilint/rexnet_130_nav_in1k

## Resumen

`mobilint/rexnet_130_nav_in1k` es una version empaquetada y verificada para el runtime de Mobilint del clasificador de imagenes ReXNet-130 en su variante `nav_in1k`, originalmente publicada por el proyecto `timm` (huggingface/pytorch-image-models) y entrenada sobre ImageNet-1k. El modelo realiza clasificacion de imagenes en 1.000 clases y se distribuye en el formato propietario MXQv7 (MXQ), pensado para ejecutarse sobre el acelerador ARIES-RB de Mobilint en lugar de en GPU convencional.

El interes de esta ficha no esta en la arquitectura en si (ReXNet es una familia de redes convolucionales ligeras y eficientes publicada en 2020, con escalado de canales ajustado para maximizar precision por FLOP), sino en que Mobilint publica un artefacto reproducible con hash SHA-256, protocolo de evaluacion y resultados de una "release check" sobre las 50.000 imagenes de validacion de ImageNet. El paquete ocupa unos 12 MB (11.999.514 bytes), lo que corresponde a un checkpoint cuantizado para inferencia en hardware dedicado.

Es relevante para desarrolladores que evaluan modelos de vision para despliegue en el borde o en aceleradores NPU: permite comparar la precision del checkpoint cuantizado (top-1 de 0,79044) frente al modelo original de `timm` y decidir si la perdida de precision es aceptable para su caso de uso. No es un modelo de lenguaje ni un modelo multimodal generativo: es exclusivamente un clasificador de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReXNet-130 (red convolucional), variante `nav_in1k` de `timm` |
| Parametros totales | no disponible (no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible en detalle; el artefacto se distribuye en formato MXQv7 (MXQ) para el runtime de Mobilint |
| Idiomas soportados | no aplica (clasificacion de imagenes en 1.000 clases de ImageNet-1k) |
| Licencia | MIT (segun la model card del checkpoint); el codigo de `timm` es Apache-2.0 |
| Formato de pesos | MXQv7 (MXQ); el repositorio incluye la carpeta `aries-rb/` con el MXQ generado por la release check |
| Tamano del artefacto | 11.999.514 bytes (aproximadamente 12 MB); SHA-256 `671e181ef6392d2be1b5c8b1a9c17027faeff45c0303c4108643c071e4ea1095` |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Tarea | `image-classification` (pipeline de Hugging Face) |
| Libreria | `mobilint` |
| Dataset de entrenamiento | ImageNet-1k (segun la model card) |

## Arquitectura y entrenamiento

ReXNet (Rank Expansion Network) es una familia de redes neuronales convolucionales propuesta para corregir el "representational bottleneck" de las CNN eficientes: en lugar de escalar uniformemente el numero de canales por bloque, aplica una expansion de rango progresiva y ajusta el numero de capas y canales por etapa. La variante `130` corresponde al escalado de profundidad/ancho de la familia ReXNet y `nav_in1k` indica que el checkpoint procede del conjunto de pesos preentrenados de `timm` sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imagenes de entrenamiento y 50.000 de validacion).

No se dispone en la informacion proporcionada de detalles sobre el esquema de entrenamiento (funcion de perdida, aumento de datos, numero de epocas, optimizador) ni sobre tecnicas de compresion aplicadas al checkpoint MXQ. Lo que si documenta la model card es el proceso de verificacion de la release: la release check 1.5.1, con run `20261205T111608Z-282cff9e` y toolchain `2ce0bc8a4676`, evalua el artefacto compilado sobre las 50.000 muestras de validacion de ImageNet y reporta una retencion de precision top-1 del 99,44 % respecto al modelo de referencia. El campo `"inference_scheme": "all"` del JSON de release indica que se compilan todos los esquemas de inferencia soportados por el runtime.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k (top-1 reportado de 0,79044 sobre el conjunto de validacion completo).
- Inferencia sobre el acelerador ARIES-RB de Mobilint mediante el runtime `mobilint`, con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) que permiten ajustar el esquema de paralelismo o batching segun el dispositivo.
- Artefacto reproducible: hash SHA-256 publicado, protocolo de evaluacion (`imagenet/imagenet-top1@1`), identificadores de anotaciones y de lista de muestras, lo que permite auditar la evaluacion.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.
- No dispone de modo "thinking" ni de etiquetas think; es un modelo puramente discriminativo.
- No se documentan capacidades de deteccion, segmentacion ni clasificacion multi-etiqueta: solo clasificacion de imagen completa en una clase.

## Casos de uso

- Clasificacion de imagenes en el borde con NPU dedicada: el artefacto MXQ esta pensado para ejecutarse sobre ARIES-RB, por lo que encaja en dispositivos con acelerador de Mobilint donde no hay GPU y se busca un consumo bajo con un modelo de unos 12 MB.
- Filtrado y moderacion de contenido visual en pipelines de subida: clasificar imagenes en categorias de ImageNet permite descartar o etiquetar contenido antes de almacenarlo, con una huella de memoria minima.
- Etiquetado automatico de catalogos de producto: para inventarios que se mapean razonablemente a clases de ImageNet (animales, vehiculos, objetos de uso comun), el modelo sirve como primer nivel de anotacion que luego se revisa.
- Prototipado de sistemas de vision en investigacion: al ser un checkpoint de `timm` con resultados de release verificados, es util como linea base reproducible para comparar cuantizaciones o runtimes alternativos.
- Clasificacion en tiempo real en camaras o sensores: con 12 MB de pesos y modos `global4`/`global8` orientados a paralelismo, es adecuado para flujos de video donde se necesita clasificar fotogramas a baja latencia.
- Verificacion de pipelines de compilacion: el JSON de release (schema 3, toolchain hash, retencion de precision) permite usar el modelo como caso de prueba de regresion en el toolchain de Mobilint, comprobando que una nueva version del compilador no degrada la precision top-1.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,79044 | ImageNet-1k, 50.000 muestras de validacion | Release check 1.5.1, run `20261205T111608Z-282cff9e` |
| Retencion de top-1 | 99,4389 % | ImageNet-1k | Respecto al modelo de referencia de `timm` |
| Protocolo | `imagenet/imagenet-top1@1` | ImageNet val all-50000 | Identidad de datos verificada por SHA-256 |

No se han publicado en la informacion disponible resultados de top-5, latencia, throughput ni comparaciones con otros modelos. El unico dato de rendimiento es la precision top-1 anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el artefacto esta compilado para el acelerador ARIES-RB de Mobilint, no para GPU. El tamano del fichero MXQ es de aproximadamente 12 MB.
- GPU recomendadas: no disponible. El modelo no se distribuye en formato para GPU (no hay safetensors, GGUF ni ONNX en el repositorio; la etiqueta `onnx` aparece en los tags, pero el contenido descrito es MXQv7).
- Cabe en consumer GPU: no se documenta una ruta de ejecucion en GPU para este artefacto concreto; para usar el modelo original de `timm` en GPU habria que descargar el checkpoint `timm/rexnet_130.nav_in1k`, cuyos requisitos no se detallan aqui.
- Opciones de despliegue: runtime `mobilint` sobre ARIES-RB, con los modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/rexnet_130_nav_in1k` (este) | no disponible | Imagen (clasificacion ImageNet-1k) | top-1 0,79044 (release check 1.5.1) | MIT (checkpoint); Apache-2.0 (codigo timm) | MXQv7 para ARIES-RB |
| `timm/rexnet_130.nav_in1k` | no disponible | Imagen (clasificacion ImageNet-1k) | no disponible en esta ficha (referencia del 99,44 % de retencion) | MIT (checkpoint); Apache-2.0 (codigo timm) | Pesos de `timm` para PyTorch |
| Otras variantes ReXNet de `timm` (p. ej. `rexnet_100`, `rexnet_150`, `rexnet_200`) | no disponible | Imagen (clasificacion ImageNet-1k) | no disponible | MIT / Apache-2.0 | Pesos de `timm` para PyTorch |

No se dispone de datos suficientes en la informacion proporcionada para comparar con arquitecturas alternativas (EfficientNet, MobileNetV3, RegNet) mas alla de la referencia generica a la familia ReXNet. Cualquier comparacion numerica con esos modelos requeriria consultar sus respectivas fichas.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet-1k; cualquier objeto o concepto fuera de ese vocabulario se asignara a la clase mas cercana, con riesgo de error sistematico.
- Riesgo de alucinacion en el sentido de falsos positivos: una imagen ambigua o fuera de dominio siempre produce una etiqueta con cierta confianza, sin mecanismo de absteccion documentado.
- La precision top-1 de 0,79044 implica que aproximadamente 1 de cada 5 imagenes de validacion se clasifica incorrectamente; no es adecuado para tareas donde un error tenga consecuencias criticas sin revision humana.
- Sesgos conocidos: no se documentan en la informacion proporcionada, pero al entrenarse sobre ImageNet-1k hereda los sesgos de ese conjunto (desequilibrio de clases, sesgos geograficos y culturales en las categorias).
- La licencia del checkpoint es MIT segun la model card, mientras que el codigo de `timm` es Apache-2.0; la model card advierte explicitamente de que "publication grants no additional rights" y de que no se registro un hallazgo de terminos del dataset de entrenamiento en el onboarding. Conviene revisar los terminos de ImageNet-1k antes de un uso comercial.
- El artefacto esta acoplado al runtime y al acelerador de Mobilint (MXQv7, ARIES-RB); no es portable a GPU o CPU sin pasar por el toolchain de compilacion del fabricante.
- No se documentan requisitos de version del runtime, ni compatibilidad hacia atras entre versiones del toolchain.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado por Hugging Face es de 0.0 GB, lo que sugiere que el artefacto puede no estar completamente indexado o que el campo de tamano no se ha actualizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/rexnet_130_nav_in1k
- Checkpoint original de `timm`: https://huggingface.co/timm/rexnet_130.nav_in1k/blob/3a16ec74a1ed549d312f03f12d2c9c75daeaa799/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/rexnet_130_nav_in1k
