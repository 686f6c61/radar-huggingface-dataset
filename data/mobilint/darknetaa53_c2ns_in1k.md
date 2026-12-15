# mobilint/darknetaa53_c2ns_in1k

## Resumen

`darknetaa53_c2ns_in1k` es un modelo de clasificacion de imagenes publicado por Mobilint a partir del checkpoint original de `timm` (PyTorch Image Models) `darknetaa53.c2ns_in1k`. Se trata de una red convolucional de la familia DarkNet-A (arquitectura CSPNet, segun la categoria declarada en los metadatos), entrenada sobre ImageNet-1k y redistribuida en formato ONNX/MXQ para su despliegue en el runtime `mobilint` sobre aceleradores `aries-rb`.

El modelo no es un modelo generativo ni un modelo de lenguaje: es un clasificador de imagen pura de proposito general, pensado para etiquetar una imagen de entrada con una de las 1.000 clases de ImageNet. Su relevancia practica radica en que Mobilint ha empaquetado el checkpoint con un informe de release verificable (hash SHA-256, conjunto de evaluacion con identidad de datos, y modos de compilacion soportados), lo que facilita la trazabilidad en pipelines de produccion.

Los datos disponibles son escasos: no se publican parametros totales, resolucion de entrada, ni detalles del entrenamiento original. El unico dato de rendimiento verificable es una top-1 accuracy de 0.80256 sobre las 50.000 muestras de validacion de ImageNet, obtenida con la release check 1.5.1 de la toolchain de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de la familia DarkNet-A / CSPNet (categoria declarada: `cspnet`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (formato de compilacion MXQv7; no se detallan precisiones) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), derivado de ONNX; checkpoint original en timm |

Datos adicionales del paquete de release:

| Campo | Valor |
|---|---|
| Tamano del artefacto | 37.218.602 bytes (~35,5 MiB) |
| SHA-256 | `079fbe9660e30e021b1fc6533dc3921373d4a90c9a7e90ebf2bd847d514f55d2` |
| Modos de compilacion soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de inferencia | `all` |
| Dataset de entrenamiento | ImageNet-1k |
| Release check | 1.5.1, run `20261205T111608Z-7403a390`, toolchain `2ce0bc8a4676` |

## Arquitectura y entrenamiento

La arquitectura corresponde a DarkNet-A con bloques CSP (Cross Stage Partial), la familia de backbone CNN introducida en el ecosistema YOLO/Darknet y mantenida en `timm` bajo el identificador `darknetaa53`. La variante `c2ns` hace referencia a la configuracion interna de canales y stages del checkpoint de timm. No se dispone de informacion sobre el numero exacto de capas, canales por stage, funcion de activacion, ni resolucion de entrada esperada; estos datos no aparecen en la model card ni en los metadatos proporcionados.

El entrenamiento se realizo sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imagenes de entrenamiento en el dataset estandar), segun declara la model card. No se documenta el numero de epochs, el esquema de aumento de datos, la funcion de perdida, ni si hubo tecnicas de regularizacion especificas (label smoothing, mixup, cutmix, EMA de pesos). Tampoco se indica si el checkpoint de timm fue reentrenado o simplemente recompilado por Mobilint; todo apunta a una recompilacion y reevaluacion del checkpoint original de timm, dado que la model card cita explicitamente la fuente `timm/darknetaa53.c2ns_in1k` y el campo `variant` es `vision-preset-reeval-a1-setcal`.

La innovacion tecnica relevante no esta en la arquitectura sino en el empaquetado: el modelo se distribuye como artefacto MXQv7 compilado para el runtime `mobilint` sobre hardware `aries-rb`, con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) que permiten elegir entre latencia y paralelismo de procesamiento por lotes. El informe de release incluye un `retention_percent` de 99,67 % en top-1 accuracy, lo que sugiere que la recompilacion conserva casi por completo la precision del checkpoint original.

## Capacidades

- Clasificacion de imagen en las 1.000 clases de ImageNet-1k (single-label).
- Inferencia por lotes en cuatro modos de compilacion: `single`, `multi`, `global4` y `global8`.
- Ejecucion sobre el runtime `mobilint` con aceleracion en hardware `aries-rb`.
- Exportacion a partir de un checkpoint `timm` estandar, lo que permite reutilizar el modelo en flujos PyTorch antes de compilarlo.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes, ni capacidades multilingues: es exclusivamente un clasificador de imagen.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Moderacion de contenido visual en pipelines de subida: el modelo clasifica cada imagen en una de las 1.000 clases de ImageNet y, combinado con una lista de clases prohibidas, permite filtrar contenido no deseado en un paso de preprocesado con latencia baja.
- Etiquetado automatico de catalogos de e-commerce: para productos que caen dentro de las categorias de ImageNet (muebles, ropa, vehiculos, alimentos, animales), el modelo genera etiquetas de forma automatica y reduce el coste de anotacion manual.
- Clasificacion de imagenes en dispositivos edge con `aries-rb`: al estar compilado en MXQv7 para el runtime `mobilint`, es adecuado para inferencia local en hardware dedicado sin depender de la nube.
- Prefiltrado en sistemas de vision por computador de dos etapas: usar `darknetaa53_c2ns_in1k` como primera etapa rapida para descartar imagenes irrelevantes antes de pasar las candidatas a un detector o a un modelo mas grande.
- Monitorizacion de flotas o CCTV: clasificacion de fotogramas en categorias gruesas (vehiculos, personas, animales, escenas) para disparar alertas o segmentar grabaciones.
- Benchmarking y validacion de toolchains de compilacion: el paquete incluye un informe reproducible (SHA-256, run_id, toolchain_hash, identidad del conjunto de evaluacion), por lo que sirve como referencia para comparar la fidelidad de compilacion entre versiones del runtime de Mobilint.
- Deteccion de regresiones en pipelines de vision: al ser un modelo pequeno (~35,5 MiB) y con accuracy conocida, es util como smoke test en CI para verificar que el runtime y el hardware funcionan correctamente tras actualizaciones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k (val) | Top-1 accuracy | 0.80256 | 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-7403a390` |
| ImageNet-1k (val) | Retencion de top-1 tras compilacion | 99,67 % | 50.000 muestras | `retention_percent.top1_accuracy` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible. La identidad del conjunto de evaluacion esta fijada mediante `annotation_sha256` (`f80f13d594e35ebdd744f5102c447f8d01099c8ef7ae802be868935c3fb80673`) y `sample_list_sha256` (`3d4b3ee17da81102ed92f797cefcba6379ac9507419ca8048dab3c0dd8c990c6`), lo que permite reproducir la evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto pesa 37.218.602 bytes (~35,5 MiB), por lo que el modelo cabe holgadamente en cualquier GPU consumer moderna incluso en precision completa; la memoria real dependera del tamano de lote y de la resolucion de entrada, datos no publicados.
- GPU recomendadas: el modelo esta compilado para el acelerador `aries-rb` de Mobilint, por lo que el despliegue previsto es sobre ese hardware. No se documentan requisitos para GPU NVIDIA.
- Cabe en GPU consumer: si, por tamano del artefacto (~35,5 MiB) es compatible con cualquier GPU consumer; sin embargo, la ejecucion nativa requiere el runtime `mobilint` y, presumiblemente, hardware `aries-rb`.
- Opciones de despliegue: runtime `mobilint` con artefacto MXQv7; el checkpoint original de `timm` puede cargarse en PyTorch para inferencia en GPU/CPU antes de compilar.
- Latencia y throughput estimados: no disponibles. Los modos `single`, `multi`, `global4` y `global8` sugieren distintos niveles de paralelismo por lote, pero no se publican cifras de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a los aspectos verificables (formato, licencia y accuracy cuando se conoce).

| Modelo | Familia | Parametros | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| `darknetaa53_c2ns_in1k` (este) | DarkNet-A / CSPNet | no disponible | 0.80256 (release check Mobilint) | Apache-2.0 | MXQv7 / ONNX (timm) |
| `timm/darknetaa53.c2ns_in1k` | DarkNet-A / CSPNet | no disponible | no disponible en la informacion | Apache-2.0 | PyTorch (timm) |
| Otras CNN de ImageNet en timm (ResNet, EfficientNet, ConvNeXt) | CNN | no disponible | no disponible en la informacion | Apache-2.0 (segun modelo) | PyTorch (timm) |

La unica comparacion directa posible es con el checkpoint original de `timm/darknetaa53.c2ns_in1k`, del que este modelo deriva: la retencion del 99,67 % en top-1 indica que la recompilacion a MXQv7 introduce una perdida minima de precision.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre ImageNet-1k, hereda los sesgos de ese dataset en cuanto a distribucion de clases, predominancia de ciertas categorias y sesgos geograficos y culturales en las anotaciones. No se documenta ningun analisis de sesgo en la model card.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo siempre devuelve una de las 1.000 clases con una puntuacion de confianza; imagenes fuera de la distribucion de ImageNet produciran etiquetas incorrectas con confianza potencialmente alta. Es necesario calibrar umbrales o anadir una clase de rechazo en produccion.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto. La resolucion de entrada esperada no esta documentada, lo que obliga a consultar el codigo de timm o el runtime de Mobilint para conocer el preprocesado correcto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia. La model card advierte de que la licencia del codigo de timm (Apache-2.0) sigue siendo aplicable y que la publicacion no concede derechos adicionales. No se registraron terminos especificos del dataset ImageNet-1k en el onboarding, lo que es un caveat a revisar si el uso comercial es sensible.
- Caveats para produccion: el modelo depende del runtime `mobilint` y del hardware `aries-rb` para su ejecucion nativa; no hay documentacion publica sobre latencia, throughput, consumo energetico ni comportamiento con lotes grandes. El numero de descargas y likes es 0, y el repositorio se creo en diciembre de 2026, por lo que no hay historial de uso en la comunidad.
- La informacion disponible no incluye parametros totales, resolucion de entrada, detalles de entrenamiento ni benchmarks adicionales, lo que limita la evaluacion completa del modelo.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mobilint/darknetaa53_c2ns_in1k
- Checkpoint original en timm: https://huggingface.co/timm/darknetaa53.c2ns_in1k/tree/367c5bfe5d9c1a8d9b2ab13f98cc08e6a4960756
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/darknetaa53_c2ns_in1k
