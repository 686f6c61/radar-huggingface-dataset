# mobilint/VGG19_BN

## Resumen

VGG19_BN es una conversión cuantizada del modelo de clasificación de imágenes VGG-19 con normalización por lotes (Batch Normalization), originalmente entrenado sobre ImageNet-1K y disponible en `timm` como `vgg19_bn.tv_in1k`. El repositorio lo publica mobilint y distribuye los pesos en formato MXQv7, el formato propietario de su toolchain, empaquetados en la carpeta `aries-rb/` y orientados a su hardware de aceleración (modos de núcleo `single`, `multi`, `global4` y `global8`).

El modelo resuelve la tarea clásica de clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia es práctica: ofrece una referencia cuantizada y verificable (release check 1.5.1, run `20261205T091501Z-815d3b9c`) con una precisión top-1 de 0,74226 sobre las 50.000 muestras de validación de ImageNet, lo que supone una retención del 99,989 % respecto al modelo base en precisión top-1. No es un modelo generativo ni multimodal: es un backbone convolucional de visión para despliegue en inferencia.

El tamaño del repositorio es de 2,2 GB, mientras que el artefacto MXQ concreto ocupa 144.327.641 bytes (unos 144 MB), lo que refleja la compresión obtenida por la cuantización asimétrica de la variante `c0923-asym`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN VGG-19 con Batch Normalization (familia VGG, capas convolucionales 3x3 apiladas y capas fully connected) |
| Parametros totales | no disponible (el modelo base VGG-19 con BN ronda los 143,7 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | Cuantizacion asimetrica (variante `c0923-asym`) en formato MXQv7; no se detallan esquemas adicionales |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (formato propietario de mobilint); el modelo base esta en timm/PyTorch |

## Arquitectura y entrenamiento

La arquitectura corresponde a VGG-19 con normalizacion por lotes, tal como se distribuye en `torchvision` y `timm` (`vgg19_bn.tv_in1k`). Se trata de una red convolucional profunda compuesta por bloques de convoluciones 3x3 con activaciones ReLU y capas de max pooling, seguidas de un clasificador denso. El modelo base fue entrenado sobre ImageNet-1K (1.000 clases), y esta publicacion no reentrena el modelo, sino que lo cuantiza y lo compila para el runtime de mobilint.

No se proporcionan en la informacion disponible datos sobre el numero de tokens, composicion del dataset de entrenamiento, ni si hubo tecnicas de ajuste fino como RLHF o DPO (no aplicables a un clasificador de imagenes). La innovacion tecnica destacable es la propia cadena de cuantizacion y compilacion: el artefacto MXQv7 se evalua con el release check 1.5.1 (toolchain `2ce0bc8a4676`) y soporta cuatro modos de ejecucion de nucleo (`single`, `multi`, `global4`, `global8`), lo que permite adaptar el despliegue al hardware Aries-RB de mobilint.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet (top-1 de 0,74226 sobre 50.000 muestras de validacion).
- Extraccion de caracteristicas visuales mediante el backbone convolucional VGG-19 con BN.
- Inferencia compilada para el runtime de mobilint con soporte de modos de nucleo `single`, `multi`, `global4` y `global8`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode) ni de procesamiento de audio.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo etiqueta imagenes en una de las 1.000 clases de ImageNet con una precision top-1 de 0,74226, adecuado para pipelines de etiquetado automatico o triaje visual en entornos donde ya se despliega hardware Aries-RB.
- Moderacion y filtrado de contenido visual: como clasificador previo de bajo coste (artefacto de 144 MB) para descartar o enrutar imagenes antes de modelos mas pesados.
- Extraccion de embeddings para busqueda visual: usando las capas convolucionales como backbone de caracteristicas para indexar y recuperar imagenes por similitud.
- Control de calidad en linea de produccion industrial: deteccion de categorias de producto o defectos en imagenes de camara cuando las clases coinciden con las de ImageNet o se ha hecho un ajuste fino posterior.
- Benchmarking de hardware y toolchain: el repositorio incluye metadatos reproducibles (release check, SHA-256, run_id) que permiten validar el rendimiento de la compilacion MXQv7 y de los modos de nucleo en Aries-RB.
- Investigacion en cuantizacion: la variante `c0923-asym` y la retencion del 99,989 % en top-1 sirven como referencia para estudiar el impacto de la cuantizacion asimetrica en redes VGG.
- Prototipado de clasificadores de vision en entornos embebidos: al ser un artefacto compacto y con licencia BSD-3-Clause, es util para pruebas de concepto de inferencia en el borde.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,74226 | ImageNet (val) | 50.000 |
| Retencion top-1 respecto al base | 99,989 % | ImageNet (val) | 50.000 |

Los datos provienen del release check 1.5.1, run `20261205T091501Z-815d3b9c`, toolchain `2ce0bc8a4676`. No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa 144.327.641 bytes (unos 144 MB), por lo que la huella de memoria del modelo es reducida, aunque no se detalla el overhead del runtime.
- GPU recomendadas: el modelo esta compilado para el hardware Aries-RB de mobilint; no se indica compatibilidad con GPU comerciales (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: no disponible (el formato MXQv7 es propietario y no se documenta su ejecucion en GPU consumer).
- Opciones de despliegue: runtime de mobilint con los modos de nucleo `single`, `multi`, `global4` y `global8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vision en formato propietario).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/VGG19_BN (MXQv7) | no disponible | no aplica | Top-1 0,74226 en ImageNet (50.000 muestras) | BSD-3-Clause | Hugging Face (mobilint) |
| timm/vgg19_bn.tv_in1k (modelo base) | no disponible | no aplica | no disponible en la informacion proporcionada | BSD-3-Clause (segun el base) | timm / Hugging Face |
| Otras variantes VGG-19 con BN de torchvision | no disponible | no aplica | no disponible en la informacion proporcionada | BSD-3-Clause | torchvision |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de la misma categoria (por ejemplo, ResNet-50 o EfficientNet) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El formato de pesos es MXQv7, propietario de mobilint, y esta orientado al hardware Aries-RB; no se documenta su carga en frameworks estandar como PyTorch o ONNX Runtime.
- El modelo esta limitado a clasificacion de imagenes en las 1.000 clases de ImageNet; no generaliza a tareas generativas ni a clases fuera de ese conjunto sin ajuste fino.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en imagenes fuera de dominio o ambiguas, coherente con una precision top-1 del 74,2 %.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de ImageNet, hereda los sesgos de ese dataset.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribucion y sin endoso; conviene revisar los terminos del toolchain y del runtime de mobilint, que no se detallan.
- Caveat para produccion: el repositorio tiene 1 descarga y 0 likes, y el artefacto se publica como resultado de un release check; no hay evidencia de validacion en produccion ni de soporte a largo plazo.
- No se proporcionan datos de latencia, throughput ni consumo energetico, necesarios para dimensionar un despliegue real.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/VGG19_BN
- Repositorio de modelos de mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/VGG19_BN_IMAGENET1K_V1
- Fuente original del modelo: https://github.com/pytorch/vision
- Modelo base en timm: `timm/vgg19_bn.tv_in1k` (referencia en la model card; sin URL directa proporcionada)
