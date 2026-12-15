# mobilint/mobilenetv4_conv_aa_large_e230_r448_in12k_ft_in1k

## Resumen

`mobilenetv4_conv_aa_large_e230_r448_in12k_ft_in1k` es un clasificador de imagenes basado en MobileNetV4, publicado por el usuario `mobilint` en Hugging Face como compilacion en formato MXQ (MXQv7) orientada al runtime NPU `aries-rb` de Mobilint. El modelo deriva del checkpoint original de `timm` (`mobilenetv4_conv_aa_large.e230_r448_in12k_ft_in1k`), entrenado sobre ImageNet-12k y afinado sobre ImageNet-1k, con resolucion de entrada de 448x448 y factor de expansion 2.30 en los bloques convolucionales.

No es un modelo de lenguaje ni un modelo generativo: es una red convolucional de vision para clasificacion de imagenes en 1.000 clases. Su relevancia practica radica en que ofrece un artefacto ya compilado y verificado para hardware de borde (edge AI), con una precision top-1 declarada de 0,84534 sobre las 50.000 imagenes de validacion de ImageNet, lo que permite desplegar clasificacion de alta resolucion en dispositivos con presupuesto energetico y de computo reducido.

El repositorio tiene un tamano de 0,0 GB declarado y 0 descargas en el momento de la consulta, lo que indica una publicacion reciente y de nicho, dirigida a integradores del SDK de Mobilint mas que a un publico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4 (CNN), variante `conv_aa_large`, factor de expansion 2.30, resolucion 448 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 448x448) |
| Tipos de cuantizacion | no disponible (artefacto MXQ compilado; modos de ejecucion `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | Apache-2.0 (codigo timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (artefacto compilado para runtime `aries-rb`); checkpoint original en timm/PyTorch |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional de la familia MobileNetV4, disenada para eficiencia en dispositivos moviles y de borde. La variante `conv_aa_large` emplea bloques convolucionales con atencion ("aa", attention-augmented) y un factor de expansion de 2.30, con resolucion de entrada de 448x448. El sufijo `in12k_ft_in1k` indica un preentrenamiento sobre ImageNet-12k seguido de un ajuste fino (fine-tuning) sobre ImageNet-1k.

No se dispone de informacion detallada sobre el numero de tokens, la composicion exacta del dataset, ni sobre el uso de tecnicas como RLHF o DPO (no aplicables a un clasificador de vision). La model card declara los datasets de entrenamiento como `imagenet-1k` e `imagenet-12k`, sin registrar terminos de dataset en el onboarding. El artefacto publicado es una compilacion MXQv7 verificada con la release 1.5.1 del toolchain de Mobilint (hash `2ce0bc8a4676`), con SHA-256 `41a35432adbf04eebb02d2520c268790dfd9784adfa3960a9804a24aa41ab475` y un tamano de 35.284.691 bytes.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet (top-1 accuracy de 0,84534 sobre 50.000 muestras de validacion).
- Inferencia optimizada para el runtime NPU `aries-rb` de Mobilint, con cuatro modos de ejecucion soportados: `single`, `multi`, `global4` y `global8`.
- Procesamiento de imagenes de alta resolucion (448x448), adecuado para tareas donde el detalle fino importa.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni vision generativa.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en dispositivos de borde: el modelo compilado en MXQv7 esta pensado para ejecutarse en el NPU `aries-rb`, permitiendo clasificar imagenes de 448x448 en camaras, drones o sensores industriales sin depender de la nube.
- Control de calidad visual en linea de produccion: con una precision top-1 del 84,5 % sobre ImageNet, puede usarse como filtro rapido para detectar categorias de producto o defectos groseros en cadenas de montaje.
- Moderacion de contenido basica: clasificacion de imagenes subidas por usuarios en categorias predefinidas antes de un analisis mas profundo con modelos mayores.
- Clasificacion de flora, fauna o especies en aplicaciones de campo: la resolucion de 448x448 favorece la identificacion de rasgos finos en fotografias de movil.
- Preetiquetado en pipelines de anotacion: generar etiquetas iniciales sobre grandes volumenes de imagenes para acelerar el etiquetado humano posterior.
- Sistemas de vision embebidos en robotica: integracion como modulo de percepcion de bajo consumo en robots moviles o vehiculos autonomos ligeros.
- Filtrado previo en pipelines de recuperacion de imagenes: reducir el espacio de busqueda clasificando primero las imagenes candidatas por categoria.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,84534 | ImageNet (val) | 50.000 |
| Retencion top-1 | 99,47 % | ImageNet (val) | 50.000 |

Los datos provienen de la release check 1.5.1 (run `20261206T043833Z-68b60732`, toolchain `2ce0bc8a4676`) sobre el protocolo `imagenet/imagenet-top1@1` con el conjunto `imagenet/val/all-50000`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un clasificador de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQ ocupa 35.284.691 bytes (aproximadamente 33,6 MiB), lo que sugiere un modelo muy ligero, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible. El modelo esta compilado para el runtime NPU `aries-rb` de Mobilint, no para GPU generica.
- Compatibilidad con GPU consumer: no disponible; el formato MXQv7 no es un formato estandar de GPU (no es safetensors ni GGUF).
- Opciones de despliegue: runtime `aries-rb` de Mobilint (SDK `mblt-model-arxiv`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilenetv4_conv_aa_large_e230_r448_in12k_ft_in1k (este) | no disponible | 448x448 | 0,84534 | Apache-2.0 | Hugging Face (MXQv7) |
| Checkpoint original timm `mobilenetv4_conv_aa_large.e230_r448_in12k_ft_in1k` | no disponible | 448x448 | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes MobileNetV4 de timm | no disponible | variable | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, EfficientNet o ConvNeXt) en terminos de precision y latencia en el mismo hardware.

## Limitaciones y advertencias

- Es un clasificador de vision cerrado a las 1.000 clases de ImageNet; no generaliza a categorias fuera de ese conjunto sin reentrenamiento.
- El artefacto publicado esta compilado en MXQv7 para el runtime `aries-rb`; no es directamente portable a PyTorch, ONNX Runtime, TensorRT o llama.cpp sin reconversion.
- La model card advierte de que la licencia del checkpoint es Apache-2.0 y que el codigo de timm es Apache-2.0, pero no se registraron terminos de dataset en el onboarding; el uso comercial debe verificar las condiciones de ImageNet-12k e ImageNet-1k.
- Riesgo de alucinacion no aplica (modelo discriminativo), pero si existe riesgo de clasificacion erronea en clases visualmente similares o imagenes fuera de distribucion.
- No hay informacion sobre sesgos demograficos o de dominio del modelo.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se especifican requisitos de memoria ni latencia, por lo que el dimensionamiento en produccion requiere pruebas propias sobre el hardware `aries-rb`.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mobilenetv4_conv_aa_large_e230_r448_in12k_ft_in1k
- Checkpoint original en timm: https://huggingface.co/timm/mobilenetv4_conv_aa_large.e230_r448_in12k_ft_in1k
- Repositorio timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mobilenetv4_conv_aa_large_e230_r448_in12k_ft_in1k
