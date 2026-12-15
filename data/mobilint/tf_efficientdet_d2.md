# mobilint/tf_efficientdet_d2

## Resumen

`mobilint/tf_efficientdet_d2` es un artefacto de despliegue del detector de objetos EfficientDet-D2 en formato MXQv7, publicado por Mobilint para su plataforma de aceleracion Aries-RB. No es un modelo entrenado desde cero por Mobilint: deriva del implementation de referencia `efficientdet-pytorch` de Ross Wightman (`tf_efficientdet_d2`, pesos portados de TensorFlow) y se distribuye compilado para inferencia en el runtime de Mobilint, con modos de ejecucion `single`, `multi`, `global4` y `global8`.

El paquete ocupa 19 957 421 bytes (aproximadamente 20 MB) y reporta un mAP@[0.5:0.95] de 0,42703 sobre las 5000 imagenes de `coco/val2017`, medido en la release check 1.5.1 (run `20261205T091500Z-87fa4a57`). El campo `retention_percent` indica una retencion del 98,46 % respecto al modelo de referencia, es decir, la cuantizacion y compilacion a MXQv7 introducen una perdida de precision inferior al 2 % en la metrica principal.

Su relevancia es acotada pero clara: sirve como referencia reproducible y verificable por hash para integrar deteccion de objetos EfficientDet-D2 en hardware Aries-RB, con trazabilidad completa de toolchain, dataset de evaluacion y ficheros de anotaciones. Para desarrolladores fuera del ecosistema Mobilint, su utilidad es limitada porque el formato MXQv7 no es directamente consumible por runtimes genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-D2 (familia EfficientNet + BiFPN, deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (artefacto precompilado en formato MXQv7; no se detalla el esquema numerico) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); el modelo original esta en ONNX segun los tags del repositorio |
| Tamano del artefacto | 19 957 421 bytes (SHA-256 `1b6abf75695e0c8a9c4a8854810103283b46b5d31f4764a09fb4bf0b1e72aa6a`) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de inferencia | `all` |
| Libreria | `mobilint` |
| Pipeline | `object-detection` |

## Arquitectura y entrenamiento

EfficientDet-D2 es un detector de objetos en una etapa que combina un backbone EfficientNet con una red de fusion bidireccional de caracteristicas (BiFPN) y cabezas de prediccion compartidas para clasificacion y regresion de cajas. La variante D2 corresponde a un escalado compuesto intermedio de la familia EfficientDet, con resolucion de entrada y profundidad mayores que D0 y D1. El modelo original fue entrenado sobre COCO y portado a PyTorch en el repositorio `rwightman/efficientdet-pytorch`, del que procede esta version.

La informacion disponible no detalla el proceso de entrenamiento (numero de tokens o imagenes, composicion del dataset, tecnicas de aumento de datos, uso de AutoML o de pesos preentrenados de EfficientNet). Lo que si se documenta es el proceso de compilacion y verificacion: el artefacto se genera con la toolchain `2ce0bc8a4676` en la release 1.5.1, y se evalua con el protocolo `coco/coco-bbox-map@1` sobre `coco/val2017/all` con 5000 muestras, identificando los ficheros de anotaciones y de lista de muestras mediante SHA-256. La metrica de retencion del 98,46 % sugiere que la conversion a MXQv7 preserva practicamente todo el rendimiento del modelo de referencia.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras y etiquetas de clase del conjunto COCO (80 categorias).
- Prediccion de cajas en formato estandar COCO bbox, evaluable con el protocolo `coco/coco-bbox-map@1`.
- Ejecucion en cuatro modos de compilacion (`single`, `multi`, `global4`, `global8`), orientados a distintos esquemas de paralelismo o reparto de carga en el acelerador Aries-RB.
- Inferencia optimizada para el runtime de Mobilint; no se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, que no aplican a un detector de objetos.
- No se documentan capacidades de segmentacion, estimacion de poses, vision-lenguaje ni modo de razonamiento.

## Casos de uso

- Deteccion de objetos en flujos de video industrial: el modelo puede procesar fotogramas en el acelerador Aries-RB para localizar personas, vehiculos o equipos en lineas de produccion, con la ventaja de que el artefacto ya esta compilado y verificado por hash para ese hardware.
- Moderacion de contenido visual: clasificacion y localizacion de objetos en imagenes subidas por usuarios, usando las 80 clases COCO como base para filtrar contenido no deseado antes de un analisis mas fino.
- Analisis de aforo y trafico: conteo de personas y vehiculos en imagenes o secuencias, aprovechando el mAP de 0,427 en COCO como indicador de calidad suficiente para tareas de conteo agregado.
- Sistemas de vigilancia y seguridad perimetral: deteccion de intrusiones o presencia de objetos en zonas restringidas, integrando el modelo en un pipeline de alertas sobre el runtime de Mobilint.
- Automatizacion de inventario y logistica: localizacion de paquetes, palets o productos en imagenes de almacen, con la ventaja de un artefacto de 20 MB facil de desplegar en dispositivos edge con Aries-RB.
- Validacion de pipelines de vision en produccion: uso como modelo de referencia reproducible (hash, toolchain y dataset de evaluacion documentados) para comprobar que una actualizacion de runtime o de hardware no degrada la precision por debajo del umbral de retencion del 98,46 %.
- Prototipado de aplicaciones de vision en entornos Mobilint: punto de partida para desarrolladores que necesitan un detector COCO funcional sin entrenar ni convertir pesos, con la posibilidad de cambiar entre los modos `single`, `multi`, `global4` y `global8` segun el despliegue.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP@[0.5:0.95] | 0,42703 | COCO val2017 (5000 muestras) | Release check 1.5.1, run `20261205T091500Z-87fa4a57`, toolchain `2ce0bc8a4676` |
| Retencion de mAP@[0.5:0.95] | 98,46 % | COCO val2017 | Respecto al modelo de referencia antes de la compilacion a MXQv7 |
| Protocolo de evaluacion | `coco/coco-bbox-map@1` | `coco/val2017/all` | Identidad de datos verificada por SHA-256 de anotaciones y lista de muestras |

No se han publicado en la informacion disponible resultados de mAP@0.5, latencia, throughput ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto pesa aproximadamente 20 MB, pero no se documenta el consumo de memoria del runtime ni el de las activaciones.
- GPU recomendadas: el modelo esta compilado para el acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con otras plataformas.
- Cabe en GPU consumer: no disponible. Al estar en formato MXQv7, no es ejecutable directamente en GPUs convencionales sin una conversion previa al modelo original en ONNX o PyTorch.
- Opciones de despliegue: runtime de Mobilint con soporte para MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@[0.5:0.95] COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/tf_efficientdet_d2` (MXQv7) | no disponible | no aplica | 0,42703 (release check 1.5.1) | Apache 2.0 | Hugging Face, formato MXQv7 para Aries-RB |
| `tf_efficientdet_d2` (efficientdet-pytorch, referencia) | no disponible en la informacion | no aplica | no disponible en la informacion (la retencion del 98,46 % implica un valor de referencia ligeramente superior) | Apache 2.0 | GitHub `rwightman/efficientdet-pytorch` |
| EfficientDet-D2 original (TensorFlow, Google Brain) | no disponible en la informacion | no aplica | no disponible en la informacion | Apache 2.0 | Repositorio oficial de EfficientDet |
| Otros detectores COCO de tamano similar (por ejemplo, variantes de YOLO o RetinaNet) | no disponible en la informacion | no aplica | no disponible en la informacion | variable | variable |

La comparativa se limita a lo documentado; no se dispone de cifras de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto esta en formato MXQv7 y solo es ejecutable en el runtime de Mobilint sobre Aries-RB; no es portable a otros frameworks sin volver al modelo original en ONNX o PyTorch.
- No se documenta el esquema de cuantizacion ni el numero de bits, por lo que no se puede evaluar el impacto de la cuantizacion mas alla de la retencion global del 98,46 % en mAP.
- La evaluacion se limita a COCO val2017; no hay datos sobre robustez ante dominios distintos (imagenes medicas, satelitales, baja iluminacion, condiciones adversas).
- No se documentan sesgos conocidos del modelo ni del dataset COCO subyacente, aunque COCO presenta desequilibrios de clase y sesgos geograficos y demograficos habituales en datasets web.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en deteccion, especialmente en clases poco representadas de COCO.
- La licencia Apache 2.0 permite uso comercial con atribucion y sin garantia; conviene revisar las obligaciones de distribucion de avisos de licencia al redistribuir el artefacto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el campo de idiomas no esta disponible; no hay evidencia de uso en produccion por parte de la comunidad.
- El modelo no incluye componente de lenguaje, por lo que no soporta instrucciones en lenguaje natural ni consultas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientdet_d2
- Repositorio de referencia `efficientdet-pytorch`: https://github.com/rwightman/efficientdet-pytorch
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/tf_efficientdet_d2
