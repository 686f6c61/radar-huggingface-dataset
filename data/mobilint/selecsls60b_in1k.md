# mobilint/selecsls60b_in1k

## Resumen

`selecsls60b_in1k` es un modelo de clasificacion de imagenes de la familia SelecSLS, publicado por Mobilint como exportacion compilada en formato MXQv7 (junto a una variante ONNX) a partir del checkpoint original de la libreria `timm` (PyTorch Image Models). El modelo clasifica imagenes en las 1000 clases de ImageNet-1k y esta pensado para ejecutarse sobre el hardware de aceleracion de Mobilint (referenciado en las etiquetas como `aries-rb`).

Se trata de una red convolucional ligera orientada a inferencia eficiente: el fichero MXQ pesa 36.738.025 bytes (unos 36,7 MB), lo que lo situa en la gama de modelos de vision compactos aptos para dispositivos con recursos limitados. La evaluacion declarada en la release check 1.5.1 sobre las 50.000 imagenes de validacion de ImageNet-1k reporta una top-1 accuracy de 0,78368 (78,37 %), con una retencion de precision del 99,95 % respecto al modelo de referencia.

Su relevancia es practica: permite desplegar un clasificador ImageNet con precision cercana al 80 % en top-1 en el runtime de Mobilint, con soporte para varios modos de ejecucion (`single`, `multi`, `global4`, `global8`), y con una licencia permisiva (CC BY 4.0) para el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de la familia SelecSLS (selecsls60b), modelo de clasificacion de imagenes |
| Parametros totales | no disponible (el fichero MXQ compilado ocupa 36.738.025 bytes) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye un artefacto compilado MXQv7; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | CC BY 4.0 para el checkpoint; el codigo de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint); etiqueta `onnx` en el repositorio |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SelecSLS, una arquitectura de red convolucional disenada para reducir el coste computacional manteniendo la precision en tareas de clasificacion. La variante `60b` es la de mayor profundidad de la familia y se entreno sobre ImageNet-1k, segun indica la model card del autor. El artefacto publicado por Mobilint no es el checkpoint PyTorch original, sino una compilacion en formato MXQv7 generada con su toolchain (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-1baa7294`), con esquema de inferencia `all` y soporte para los modos `single`, `multi`, `global4` y `global8`.

No se dispone de informacion detallada sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni sobre tecnicas de aumento de datos, regularizacion o destilacion empleadas en el entrenamiento original. Tampoco se documentan innovaciones tecnicas especificas mas alla de las propias de la arquitectura SelecSLS.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Inferencia optimizada para el runtime de Mobilint, con cuatro modos de ejecucion configurables (`single`, `multi`, `global4`, `global8`).
- Distribucion en formato compilado MXQv7, listo para el hardware objetivo de Mobilint (`aries-rb`).
- Etiqueta `onnx` en el repositorio, lo que sugiere disponibilidad de una variante en formato ONNX.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.
- No se documentan capacidades de deteccion de objetos, segmentacion ni vision-lenguaje.

## Casos de uso

- Clasificacion de imagenes en el borde (edge): el modelo, con 36,7 MB en MXQ, cabe en dispositivos con memoria limitada y permite clasificar imagenes localmente en camaras o sensores sin enviar datos a la nube.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias ImageNet para descartar o priorizar contenido antes de un analisis mas costoso.
- Etiquetado automatico de catalogos de producto: asignar categorias aproximadas a imagenes de inventario como paso previo a un etiquetado manual.
- Clasificacion en pipelines de vision industrial: inspeccion basica de piezas o productos en lineas de produccion donde se requiere baja latencia y ejecucion local.
- Prototipado rapido de aplicaciones de vision: servir como baseline de clasificacion ImageNet en pruebas de concepto antes de entrenar un modelo especifico.
- Benchmark de hardware de aceleracion: validar el rendimiento y la precision del runtime de Mobilint comparando la top-1 accuracy declarada (0,78368) con la referencia de timm.
- Clasificacion de imagenes en aplicaciones moviles o embebidas: al ser un modelo compacto y con modos de ejecucion configurables, permite ajustar el compromiso entre latencia y consumo.

## Benchmarks y rendimiento

| Benchmark | Dataset | Muestras | Metrica | Resultado |
|---|---|---|---|---|
| ImageNet-1k top-1 | imagenet/val/all-50000 | 50.000 | top1_accuracy | 0,78368 |
| Retencion de precision | ImageNet-1k | 50.000 | retention_percent top1 | 99,954 % |

Los datos provienen de la release check 1.5.1 (run `20261205T111608Z-1baa7294`, toolchain `2ce0bc8a4676`). No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto MXQ ocupa 36,7 MB, por lo que el modelo es muy compacto y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el modelo esta orientado al hardware de Mobilint (`aries-rb`); para ejecucion en GPU convencional se requeriria la variante ONNX o el checkpoint original de timm.
- Cabe en GPU consumer: si, dado el tamano del fichero (36,7 MB), es apto para GPUs de gama baja y dispositivos embebidos.
- Opciones de despliegue: runtime de Mobilint con formato MXQv7; variante ONNX para ejecucion con ONNX Runtime; checkpoint original disponible en `timm` para PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| selecsls60b_in1k (este) | no disponible (36,7 MB MXQ) | no aplica | 0,78368 | CC BY 4.0 (checkpoint) / Apache-2.0 (codigo timm) | Hugging Face (mobilint), timm |
| selecsls60_in1k | no disponible | no aplica | no disponible | CC BY 4.0 (checkpoint) | timm |
| Otras CNN ligeras de timm (p. ej. familia ResNet/MobileNet) | no disponible | no aplica | no disponible | variable | timm |

No se dispone de datos comparativos detallados de modelos alternativos en la informacion proporcionada; la comparativa se limita a la existencia de otras variantes de la familia SelecSLS en timm.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto ni soporta tareas de lenguaje, agentes o tool calling.
- Precision limitada a 1000 clases fijas de ImageNet-1k; no generaliza a categorias fuera de ese conjunto sin reentrenamiento.
- Riesgo de sesgos heredados del dataset ImageNet-1k (sesgos de representacion y etiquetado propios del dataset).
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion; no se documentan calibraciones ni umbrales de confianza.
- La licencia del checkpoint es CC BY 4.0, que exige atribucion; el codigo de timm es Apache-2.0. La model card advierte de que la publicacion no otorga derechos adicionales y que la licencia upstream sigue aplicando.
- No se registraron terminos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que puede afectar a usos comerciales.
- El artefacto principal es un formato propietario compilado (MXQv7) para hardware Mobilint; su portabilidad a otras plataformas depende de la variante ONNX o del checkpoint timm.
- No hay informacion sobre latencia, throughput ni requisitos de memoria en runtime.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/selecsls60b_in1k
- Checkpoint original en timm: https://huggingface.co/timm/selecsls60b.in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/selecsls60b_in1k
