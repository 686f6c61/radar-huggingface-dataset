# mobilint/swin_s3_base_224_ms_in1k

## Resumen

`swin_s3_base_224_ms_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes Swin Transformer V2 de la familia `swin_s3_base_224.ms_in1k`, originalmente publicado por la librería timm de Hugging Face. Lo distribuye mobilint bajo el identificador `mobilint/swin_s3_base_224_ms_in1k`, con pesos en formato MXQv7 (formato propietario de mobilint, derivado de ONNX) y metadatos orientados a su despliegue en aceleradores Aries-RB.

El modelo resuelve clasificación de imágenes en ImageNet-1k (1000 clases) con una arquitectura jerárquica de tipo transformer con ventanas desplazadas y resolución de entrada de 224x224. Su relevancia práctica es que ofrece un checkpoint listo para inferencia en el runtime de mobilint con modos de ejecución precompilados (`single`, `multi`, `global4`, `global8`), y con una precisión top-1 verificada de 0,83946 sobre las 50 000 imágenes de validación de ImageNet.

No es un modelo de lenguaje: no genera texto ni soporta instrucciones, tool calling ni razonamiento. Es un backbone/clasificador de visión para pipelines de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (family `swin_s3_base_224`, timm) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224) |
| Tipos de cuantizacion | no disponible (pesos empaquetados en MXQv7; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | MIT (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (almacenado en `aries-rb/`); origen ONNX |
| Tamano del repositorio | 0,1 GB (126 034 871 bytes) |
| SHA-256 del artefacto | `32a56ef7edd4691bd0d5fd22e40798423b348098c20910b728b31e540247c0f2` |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de entrenamiento | ImageNet-1k (`imagenet-1k`) |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo corresponde a la variante `swin_s3_base_224` de Swin Transformer V2 (timm), una arquitectura de vision transformer jerarquica que procesa la imagen en parches y aplica atencion por ventanas desplazadas (shifted windows) en etapas sucesivas de resolucion decreciente. La nomenclatura `s3` indica la tercera iteracion de la familia Swin dentro de timm, y `base` el tamano base de la serie; `224` fija la resolucion de entrada.

El entrenamiento se realizo sobre ImageNet-1k, segun la model card de origen (`timm/swin_s3_base_224.ms_in1k`). No se proporcionan en la informacion disponible detalles sobre numero de tokens, composicion del dataset, regimenes de aumento de datos, ni si hubo etapas de ajuste adicionales. El artefacto publicado por mobilint es una conversion del checkpoint original, no un reentrenamiento: el proceso de "release check" 1.5.1 (run `20261205T111608Z-897a4f29`, toolchain `2ce0bc8a4676`) compila el modelo a MXQv7 y verifica su precision sobre el conjunto de validacion de ImageNet.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (backbone) si se usa la salida intermedia del modelo, aunque la model card no documenta embeddings ni cabezas alternativas.
- Inferencia en cuatro modos precompilados: `single`, `multi`, `global4` y `global8`, orientados al acelerador Aries-RB.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes, capacidades multilingues ni modos de pensamiento.

## Casos de uso

- Clasificacion de imagenes en produccion sobre acelerador Aries-RB: el modelo se despliega directamente en formato MXQv7 con los modos `single`/`multi`/`global4`/`global8`, evitando la conversion manual desde ONNX y aprovechando la compilacion ya verificada por mobilint.
- Filtrado y moderacion de contenido visual: como clasificador ImageNet-1k puede actuar como primera etapa para descartar o etiquetar imagenes por categoria antes de pasar a modelos mas costosos.
- Etiquetado automatico de catalogos de producto: clasificacion de imagenes de inventario en las categorias ImageNet mas cercanas, util como preetiquetado para revision humana.
- Backbone para fine-tuning en tareas visuales especificas: el checkpoint `swin_s3_base_224` de timm sirve como inicializacion para clasificacion, deteccion o segmentacion con cabezas adaptadas.
- Benchmarking de hardware de inferencia: al tener una precision top-1 de referencia (0,83946) y un artefacto con SHA-256 fijo, es util para validar el rendimiento de un acelerador o runtime concreto.
- Pipeline de vision en el borde (edge): por su tamano (~126 MB en MXQv7) y su resolucion fija de 224x224, encaja en escenarios de inferencia local con presupuesto de memoria reducido.
- Seleccion de imagenes para datasets: filtrado por clase predicha para construir o depurar conjuntos de datos visuales.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto | Protocolo |
|---|---|---|---|---|
| ImageNet | top-1 accuracy | 0,83946 | `imagenet/val/all-50000` (50 000 muestras) | `imagenet/imagenet-top1@1` |
| ImageNet | retencion top-1 tras compilacion | 100,0405 % | — | `retention_percent.top1_accuracy` |

Los datos provienen del release check 1.5.1 de mobilint (run `20261205T111608Z-897a4f29`). No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El artefacto MXQv7 ocupa 126 034 871 bytes (~120 MiB), lo que da una cota inferior del espacio de pesos; el pico de memoria depende del runtime y del modo de ejecucion (`single`, `multi`, `global4`, `global8`).
- GPU recomendadas: el modelo esta empaquetado para el acelerador Aries-RB de mobilint; no se documentan GPU de NVIDIA u otras como objetivo.
- Compatibilidad con GPU de consumo: no disponible. No se indica soporte para RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: runtime de mobilint (libreria `mobilint`) sobre Aries-RB. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| `mobilint/swin_s3_base_224_ms_in1k` | no disponible | 224x224 | 0,83946 (verificado por mobilint) | MIT (checkpoint) | MXQv7 |
| `timm/swin_s3_base_224.ms_in1k` | no disponible | 224x224 | no disponible en la informacion | MIT (checkpoint) | safetensors / timm |
| Otras variantes Swin de timm (`swin_*`) | no disponible | 224x224 | no disponible en la informacion | MIT / Apache-2.0 segun variante | safetensors / timm |

La comparativa se limita al modelo de origen y a la familia Swin de timm, porque la informacion proporcionada no incluye resultados de otros clasificadores (ResNet, ConvNeXt, ViT) para contrastar.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto ni instrucciones; no debe presentarse como un modelo de lenguaje.
- Entrada restringida a 224x224 y a las 1000 clases de ImageNet-1k; no cubre categorias fuera de ese vocabulario.
- Riesgo de clasificacion erronea y sesgos heredados de ImageNet-1k: el dataset tiene desequilibrios conocidos de representacion por clase y por contexto geografico/cultural.
- La licencia del checkpoint es MIT, pero el codigo de timm es Apache-2.0; la model card advierte que "la licencia upstream sigue siendo aplicable y la publicacion no concede derechos adicionales". Conviene revisar ambas antes de uso comercial.
- No se registraron terminos de uso del dataset (`dataset_terms` sin hallazgos en el onboarding), por lo que la trazabilidad de derechos sobre los datos de entrenamiento es incompleta.
- El formato MXQv7 es propietario de mobilint: la portabilidad a otros runtimes no esta garantizada y depende del soporte de la herramienta de conversion.
- La cuantizacion aplicada en MXQv7 no se detalla; la precision reportada (0,83946) corresponde al artefacto compilado, no necesariamente al checkpoint original en precision completa.
- No hay informacion sobre latencia, throughput ni consumo energetico, por lo que no se pueden hacer estimaciones de rendimiento en produccion sin medirlo en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/swin_s3_base_224_ms_in1k
- Modelo de origen en timm: https://huggingface.co/timm/swin_s3_base_224.ms_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Model card de origen (README): https://huggingface.co/timm/swin_s3_base_224.ms_in1k/blob/ca2d2d933a7c2cfb03f669efe9408f33f5a3cda6/README.md
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swin_s3_base_224_ms_in1k
