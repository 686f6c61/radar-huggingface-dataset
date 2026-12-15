# mobilint/resnetv2_18_ra4_e3600_r224_in1k

## Resumen

`mobilint/resnetv2_18_ra4_e3600_r224_in1k` es una version compilada y cuantizada del clasificador de imagenes ResNetV2-18 con recetas de entrenamiento RandAugment (`ra4`) y epocas extendidas (`e3600`), originalmente publicado por el proyecto `timm` (Ross Wightman) sobre el dataset ImageNet-1k. El modelo lo redistribuye Mobilint dentro de su linea de artefactos para aceleradores Aries-RB, empaquetado en formato MXQv7 y con modos de ejecucion `single`, `multi`, `global4` y `global8`.

El interes practico no esta en la arquitectura (una CNN ResNetV2 de 18 bloques, ya conocida y ampliamente estudiada) sino en que se trata de un artefacto listo para desplegar en hardware de borde de Mobilint, con una verificacion de release publica que reporta una precision top-1 de 0,75086 sobre las 50.000 imagenes de validacion de ImageNet. Es, por tanto, una referencia util para quien necesite un clasificador de imagenes ligero, con licencia Apache-2.0 y trazabilidad de compilacion, mas que un modelo de proposito general.

La ficha describe el artefacto tal como aparece en el repositorio de Hugging Face; los detalles de entrenamiento originales pertenecen al checkpoint de `timm` del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNetV2-18 (CNN con bloques residuales pre-activacion, variante `resnetv2_18`) |
| Parametros totales | no disponible (no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible en detalle; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet-1k en ingles) |
| Licencia | Apache-2.0 (codigo `timm` Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), 12.170.168 bytes, SHA-256 `088f269bfc1049e0951dbf7b23c29f31ddd49c52962834487ec863ca380f6a36` |

## Arquitectura y entrenamiento

El modelo es una ResNetV2-18, es decir, una red convolucional residual con normalizacion por lotes y activaciones pre-activacion, con 18 capas convolucionales y una cabeza de clasificacion lineal sobre 1.000 clases de ImageNet-1k. La variante `ra4_e3600_r224_in1k` corresponde a la receta de entrenamiento de `timm`: resolucion de entrada 224x224, RandAugment con parametro `ra4` y un calendario de entrenamiento de 3.600 epocas. El dataset declarado en la model card upstream es `imagenet-1k`.

No se dispone de informacion sobre el proceso de destilacion, ajuste fino, RLHF/DPO ni sobre tecnicas de cuantizacion concretas aplicadas por Mobilint (bits, granularidad, calibracion). Lo que si se documenta es el pipeline de compilacion: `inference_scheme: all`, release check 1.5.1, run `20261205T111608Z-2b5ff7d9` y toolchain `2ce0bc8a4676`, con cuatro modos de ejecucion soportados (`single`, `multi`, `global4`, `global8`). El porcentaje de retencion de precision top-1 respecto al modelo de referencia es del 99,647 %, lo que sugiere una perdida de precision muy baja tras la compilacion.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k a partir de entradas de 224x224.
- Extraccion de caracteristicas visuales intermedias (representaciones de la red convolucional) para tareas downstream, si se expone la salida de capas internas en el runtime.
- Inferencia optimizada para aceleradores Aries-RB de Mobilint mediante el formato MXQv7.
- Ejecucion en cuatro modos de compilacion (`single`, `multi`, `global4`, `global8`) que permiten ajustar el reparto de trabajo en el hardware.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, vision-lenguaje ni capacidades multilingues: es un clasificador puro de imagenes.

## Casos de uso

- Clasificacion de imagenes en el borde: el modelo cabe en un artefacto de 12,17 MB y esta compilado para Aries-RB, por lo que se puede ejecutar en dispositivos con recursos limitados para etiquetar fotos o frames en local sin enviar datos a la nube.
- Filtrado previo en pipelines de vision: usar la salida top-1/top-5 como primera etapa de descarte en un sistema de inspeccion visual, antes de invocar un modelo mas costoso solo en las clases de interes.
- Etiquetado automatico de datasets: generar pseudo-etiquetas ImageNet-1k sobre grandes volumenes de imagenes para preentrenar o depurar conjuntos propios, aprovechando la precision top-1 de 0,75086.
- Modulo de extraccion de caracteristicas: emplear las activaciones intermedias como embedding visual para busqueda por similitud, clustering o clasificadores lineales sobre dominios especificos.
- Benchmarking de hardware y toolchain: al ser un artefacto con release check publico (run `20261205T111608Z-2b5ff7d9`, toolchain `2ce0bc8a4676`) y SHA-256 verificable, sirve como caso de prueba reproducible para validar el compilador MXQv7 y comparar los modos `single`, `multi`, `global4` y `global8`.
- Control de calidad en linea de produccion: clasificacion rapida de productos, piezas o escenas en cadenas de montaje donde se requiere baja latencia y no se necesita un modelo generativo.
- Prototipado de aplicaciones de vision en entornos sin GPU: al ser una CNN de 18 bloques, es viable en CPU y en aceleradores de bajo consumo, lo que facilita demos y pruebas de concepto.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,75086 | `imagenet/val/all-50000` (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-2b5ff7d9`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | retencion top-1 | 99,647 % | mismo conjunto | Respecto al modelo de referencia previo a la compilacion |

No se han publicado en la informacion disponible resultados de top-5, latencia, throughput ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto pesa 12,17 MB, por lo que la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el destino principal son los aceleradores Aries-RB de Mobilint; en GPU convencional funciona sin problema en tarjetas de gama baja y media (por ejemplo, GTX 1650, RTX 3050 o superiores) y en CPU.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano del checkpoint.
- Opciones de despliegue: runtime de Mobilint para el formato MXQv7; para el checkpoint original de `timm` se puede usar PyTorch, ONNX Runtime o `timm` directamente. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet-1k | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `mobilint/resnetv2_18_ra4_e3600_r224_in1k` | no disponible | 224x224 | 0,75086 (release check) | Apache-2.0 | MXQv7 en Hugging Face |
| `timm/resnetv2_18.ra4_e3600_r224_in1k` | no disponible | 224x224 | no disponible en la informacion | Apache-2.0 | Pesos `timm` en Hugging Face |
| Otras variantes ResNetV2-18 de `timm` | no disponible | 224x224 | no disponible en la informacion | Apache-2.0 | Pesos `timm` |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros proveedores (por ejemplo, EfficientNet o MobileNet) en terminos de precision, latencia o numero de parametros.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet-1k: no responde a preguntas, no genera texto y no detecta objetos ni segmenta.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza, especialmente en imagenes fuera de la distribucion de ImageNet-1k; se recomienda calibrar umbrales o validar con un conjunto propio.
- La precision top-1 de 0,75086 es la del release check sobre ImageNet-1k; no hay datos publicados de robustez frente a corrupciones, cambios de dominio o imagenes medicas, satelitales o industriales.
- Sesgos heredados del dataset de entrenamiento ImageNet-1k: desequilibrios entre clases, sesgos geograficos y culturales en las etiquetas, y confusiones conocidas entre razas de animales o modelos de vehiculos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de `timm` sigue siendo aplicable y la publicacion no concede derechos adicionales; conviene revisar los terminos del dataset ImageNet-1k para usos derivados.
- El formato MXQv7 esta ligado al toolchain y al hardware de Mobilint; fuera de ese ecosistema habra que recurrir al checkpoint original de `timm`.
- No se documentan los detalles de cuantizacion, por lo que no se puede garantizar el comportamiento numerico en casos limite ni la equivalencia exacta con el modelo en punto flotante.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el campo de idiomas no esta disponible; no hay evidencia publica de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnetv2_18_ra4_e3600_r224_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/resnetv2_18.ra4_e3600_r224_in1k/tree/2125bf2240925a54bb991d833cf9da7e292cf77c
- Model card upstream: https://huggingface.co/timm/resnetv2_18.ra4_e3600_r224_in1k/blob/2125bf2240925a54bb991d833cf9da7e292cf77c/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnetv2_18_ra4_e3600_r224_in1k
