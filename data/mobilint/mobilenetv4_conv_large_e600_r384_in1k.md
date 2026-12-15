# mobilint/mobilenetv4_conv_large_e600_r384_in1k

## Resumen

`mobilint/mobilenetv4_conv_large_e600_r384_in1k` es una redistribucion en formato MXQ del checkpoint `mobilenetv4_conv_large.e600_r384_in1k` de la libreria `timm` (PyTorch Image Models), publicada por Mobilint para su uso con su toolchain y su acelerador ARIES-RB. El modelo original es una red convolucional MobileNetV4 en su variante "conv large", entrenada sobre ImageNet-1k durante 600 epocas con resolucion de entrada de 384x384 y destinada a clasificacion de imagenes.

La relevancia de esta ficha no esta en la arquitectura en si, sino en el empaquetado: Mobilint compila el checkpoint a su formato propietario MXQv7 para ejecucion en hardware dedicado, y aporta una verificacion de release reproducible con una precision top-1 de 0,82776 sobre las 50.000 imagenes de validacion de ImageNet, lo que supone una retencion del 99,27 % respecto al modelo de referencia. Es, por tanto, un artefacto orientado a despliegue en borde (edge) mas que a investigacion.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Su unica tarea es clasificacion de imagenes en 1.000 clases de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV4 (variante conv large, MobileNetV4-Conv-Large) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 384x384) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; modos soportados: single, multi, global4, global8) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (tamano 36.044.159 bytes; SHA-256 `265133e5e2b23c031d033cd3a59ed4c04b8908ae396a2e03fac9cc6fe0392da5`) |

## Arquitectura y entrenamiento

MobileNetV4 es una familia de redes convolucionales disenada para eficiencia en dispositivos de borde, con bloques de convolucion universal (UIB) que combinan convoluciones profundas y expansiones para reducir coste computacional manteniendo capacidad representativa. La variante `conv_large` es la de mayor capacidad dentro de la rama puramente convolucional de la familia, y el sufijo `e600_r384_in1k` indica 600 epocas de entrenamiento sobre ImageNet-1k con imagenes de entrada de 384x384.

El checkpoint original proviene de `timm` (https://github.com/huggingface/pytorch-image-models), con licencia Apache-2.0 tanto para el codigo como declarada en la model card del checkpoint. La model card no documenta el numero de tokens, la composicion detallada del dataset ni si hubo fases de ajuste fino adicionales; el unico dato de entrenamiento registrado es el dataset `imagenet-1k`. Mobilint no reentrena el modelo: lo compila al formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release 1.5.1) y lo publica junto con el resultado de una verificacion de release reproducible (run `20261206T043833Z-6681ff77`).

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia en resolucion de entrada de 384x384 pixeles.
- Ejecucion sobre el acelerador ARIES-RB de Mobilint mediante el runtime `mobilint`.
- Cuatro modos de ejecucion declarados: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o reparto de carga en el hardware.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa lenguaje natural.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware ARIES-RB: el artefacto MXQv7 esta compilado para ese acelerador y se ejecuta con el runtime `mobilint`, con una precision top-1 verificada de 0,82776 sobre ImageNet, suficiente para tareas de etiquetado generico de 1.000 clases.
- Filtrado y moderacion de contenido en pipelines de ingesta: al ser una CNN ligera de borde, puede clasificar imagenes entrantes en categorias de ImageNet antes de decidir si pasan a un modelo mayor o a revision humana.
- Clasificacion en dispositivos de borde sin GPU: MobileNetV4-Conv-Large esta disenado para eficiencia computacional, y el formato MXQv7 apunta a aceleradores de bajo consumo, lo que permite inferencia local en camaras, kioscos o equipos industriales.
- Etiquetado automatico de datasets para entrenamiento posterior: el modelo puede pre-etiquetar grandes volumenes de imagenes con las 1.000 clases de ImageNet y servir de base para curación o para entrenamiento de clasificadores especificos.
- Validacion de cadena de compilacion y reproducibilidad: el repositorio incluye hashes de anotaciones, de lista de muestras y del propio artefacto, ademas de un `run_id` de release check, lo que permite auditar que el modelo compilado mantiene la precision del original (retencion del 99,27 %).
- Benchmark de referencia para hardware ARIES-RB: al ser un modelo con precision conocida y tamano fijo (36 MB), sirve como prueba de humo para validar toolchain, drivers y modos de ejecucion (`single`, `multi`, `global4`, `global8`) en ese acelerador.
- Integracion en sistemas de vision clasica: como backbone congelado para extraccion de caracteristicas en tareas de recuperacion de imagenes o clasificacion de dominio especifico, si se dispone de acceso a los pesos en un formato ejecutable fuera del runtime de Mobilint (no disponible en este repositorio).

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,82776 | ImageNet val, 50.000 muestras | Release check 1.5.1, run `20261206T043833Z-6681ff77` |
| Retencion top-1 | 99,266 % | ImageNet val | Respecto al checkpoint de referencia |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | Identidad de datos verificada por SHA-256 |

No se han publicado en la informacion disponible resultados de top-5 accuracy, latencia, throughput ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto pesa 36.044.159 bytes (aproximadamente 34,4 MiB) en formato MXQv7, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible. El modelo esta compilado para el acelerador ARIES-RB de Mobilint, no para GPU de proposito general.
- Compatibilidad con GPU de consumo: no disponible. No hay evidencia en la informacion proporcionada de que el formato MXQv7 pueda ejecutarse en RTX 4090, RTX 3090 u otras GPU consumer.
- Opciones de despliegue: runtime `mobilint` sobre hardware ARIES-RB. No se mencionan vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, aunque la etiqueta `onnx` aparece en los tags del repositorio sin mas detalle sobre su uso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilenetv4_conv_large_e600_r384_in1k (este) | no disponible | 384x384 | 0,82776 (verificado en MXQ) | Apache-2.0 | MXQv7 |
| timm/mobilenetv4_conv_large.e600_r384_in1k | no disponible | 384x384 | no disponible en esta ficha | Apache-2.0 | safetensors / PyTorch (segun timm) |
| Otras variantes MobileNetV4 de timm | no disponible | no disponible | no disponible | Apache-2.0 | safetensors / PyTorch |

La unica comparativa documentada es contra el checkpoint upstream de timm, del que este artefacto deriva y respecto al cual conserva el 99,27 % de la precision top-1. No se dispone de datos para comparar con EfficientNet, ConvNeXt u otras familias.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto ni soporta ninguna tarea de lenguaje, razonamiento o agentes.
- Dominio limitado a las 1.000 clases de ImageNet-1k; no reconoce categorias fuera de ese vocabulario.
- El formato MXQv7 es propietario de Mobilint y esta orientado al acelerador ARIES-RB; no hay informacion sobre portabilidad a otras plataformas.
- La model card no documenta sesgos del dataset de entrenamiento (ImageNet-1k tiene sesgos conocidos de representacion geografica y de clases), numero de parametros, ni detalles de cuantizacion.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea con alta confianza en imagenes fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial, pero la publicacion por parte de Mobilint no otorga derechos adicionales sobre el checkpoint upstream; la licencia original de timm sigue siendo aplicable.
- No se registraron terminos de uso del dataset en el onboarding, lo que puede ser relevante para despliegues comerciales que requieran trazabilidad completa de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado del repo es 0.0 GB pese a que el artefacto pesa 36 MB; conviene verificar la integridad al descargar usando el SHA-256 proporcionado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mobilenetv4_conv_large_e600_r384_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/mobilenetv4_conv_large.e600_r384_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mobilenetv4_conv_large_e600_r384_in1k
