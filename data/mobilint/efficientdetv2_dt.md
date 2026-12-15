# mobilint/efficientdetv2_dt

## Resumen

`efficientdetv2_dt` es un modelo de deteccion de objetos publicado por Mobilint en Hugging Face, derivado de la implementacion de EfficientDetV2 de Ross Wightman (`rwightman/efficientdet-pytorch`). La variante `dt` corresponde a la configuracion "detector tiny" de la familia EfficientDetV2, pensada para inferencia de bajo coste en tareas de deteccion de bounding boxes sobre imagenes.

El artefacto distribuido no son pesos en formato PyTorch o safetensors, sino un paquete compilado en formato MXQv7 (27.785.322 bytes, SHA-256 `1e01722f...`) destinado al runtime de Mobilint, con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`. El modelo se evalua sobre COCO val2017 (5.000 muestras) con un mAP@[0.50:0.95] de 0,45363 y una retencion del 98,5 % respecto al modelo de referencia.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline de compilacion y evaluacion (release check 1.5.1, run `20261205T091500Z-6376a98f`, toolchain `2ce0bc8a4676`) para quien despliegue deteccion de objetos sobre hardware o toolchain de Mobilint, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDetV2 (detector "tiny", familia EfficientDet de deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (artefacto compilado en MXQv7; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (compilado para runtime Mobilint); no se distribuyen safetensors ni GGUF |
| Tamano del artefacto | 27.785.322 bytes (~27,8 MB) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Pipeline | object-detection |
| Libreria | mobilint |

## Arquitectura y entrenamiento

EfficientDetV2 es una familia de detectores de objetos de una etapa basada en un backbone tipo EfficientNet con una red de fusion de caracteristicas bidireccional (BiFPN) y cabezas de clasificacion y regresion de cajas ancoradas. La variante `dt` (detector tiny) reduce la profundidad y el ancho del backbone y de la BiFPN para minimizar el coste computacional, a cambio de un techo de precision inferior al de las variantes mayores (D0 a D7).

La model card no documenta el proceso de entrenamiento: no se indica el numero de tokens ni de imagenes, la composicion del dataset, ni si hubo tecnicas de aumento de datos o ajuste fino. Lo unico que se detalla es la evaluacion: sobre COCO val2017 completo (5.000 muestras, protocolo `coco/coco-bbox-map@1`) el modelo obtiene mAP@[0.50:0.95] = 0,45363, con una retencion del 98,4996 % respecto al modelo de referencia tras la compilacion. La innovacion tecnica destacable no esta en la arquitectura sino en el pipeline de despliegue: compilacion a MXQv7 con cuatro modos de ejecucion y verificacion de integridad mediante SHA-256.

## Capacidades

- Deteccion de objetos en imagenes: prediccion de bounding boxes con clase y puntuacion sobre las 80 categorias de COCO.
- Ejecucion en cuatro modos de compilacion (`single`, `multi`, `global4`, `global8`), orientados a distintos esquemas de paralelismo o reparto de carga en el runtime de Mobilint.
- Inferencia sobre imagenes individuales o lotes, segun el modo seleccionado.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector de objetos.
- No dispone de modo de pensamiento ni de salida en lenguaje natural.

## Casos de uso

- Deteccion de objetos en tiempo real en video: el modelo puede procesar fotogramas consecutivos con un coste de computo bajo gracias a la variante tiny, adecuado para vigilancia, conteo de peatones o analisis de trafico cuando la precision de 0,45363 mAP es suficiente.
- Preetiquetado en pipelines de anotacion: se puede usar para generar cajas candidatas sobre grandes volumenes de imagenes y reducir el trabajo manual de etiquetado, dejando la revision final a un anotador humano.
- Control de calidad en lineas de produccion: deteccion de piezas, defectos visibles o presencia/ausencia de componentes en imagenes de camara industrial, donde el modelo se ejecuta en el runtime de Mobilint junto al resto del pipeline.
- Analisis de imagenes de satelite o dron: deteccion de vehiculos, edificios o infraestructuras en lotes de imagenes, aprovechando los modos `multi`, `global4` y `global8` para repartir la carga.
- Moderacion de contenido visual: deteccion de objetos o categorias concretas en imagenes subidas por usuarios como primera capa de filtrado, complementada por un clasificador especifico.
- Benchmarking y validacion de toolchains: al publicar un run de evaluacion reproducible (release 1.5.1, run `20261205T091500Z-6376a98f`, toolchain `2ce0bc8a4676`), sirve como referencia para verificar que una compilacion nueva no degrada la precision (retencion del 98,5 %).
- Integracion en sistemas embebidos o aceleradores de borde: el artefacto de ~27,8 MB y el formato MXQv7 estan pensados para despliegue en hardware con recursos limitados, no para servidores con GPU de gran formato.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| COCO | mAP@[0.50:0.95] | 0,45363 | COCO val2017 (5.000 muestras) | Release check 1.5.1, run `20261205T091500Z-6376a98f`, toolchain `2ce0bc8a4676` |
| COCO | Retencion de mAP@[0.50:0.95] | 98,4996 % | COCO val2017 | Respecto al modelo de referencia tras compilacion |

No se han publicado resultados de benchmarks adicionales (mAP@0.50, latencia, throughput) en la informacion disponible. No se proporcionan comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto ocupa ~27,8 MB en disco, pero el runtime de Mobilint y el modo de ejecucion determinan el consumo real de memoria, que no se documenta.
- GPU recomendadas: no disponible. El modelo esta compilado para el runtime de Mobilint (modos `single`, `multi`, `global4`, `global8`), no para PyTorch/CUDA generico, por lo que no se puede recomendar una GPU concreta (A100, H100, RTX 4090) sin conocer el soporte del runtime.
- Compatibilidad con GPU de consumo: no disponible. El tamano reducido del artefacto sugiere que cabe en hardware modesto, pero no hay datos confirmados.
- Opciones de despliegue: runtime de Mobilint con el formato MXQv7. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no aplicables aqui).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@[0.50:0.95] COCO | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| efficientdetv2_dt (mobilint) | no disponible | no aplica | 0,45363 | Apache 2.0 | MXQv7 | Hugging Face, repo `mobilint/efficientdetv2_dt` |
| EfficientDet-D0 (referencia original) | no disponible en la informacion | no aplica | no disponible en la informacion | Apache 2.0 (repo `rwightman/efficientdet-pytorch`) | PyTorch | GitHub `rwightman/efficientdet-pytorch` |
| Otras variantes EfficientDetV2 (D1-D7) | no disponible en la informacion | no aplica | no disponible en la informacion | Apache 2.0 | PyTorch | Repo `rwightman/efficientdet-pytorch` |

La comparativa se limita a la familia de origen porque la model card no incluye referencias a otros detectores. No se dispone de datos de parametros, contexto ni mAP de las alternativas en la informacion proporcionada, por lo que no se pueden establecer comparaciones cuantitativas mas alla del mAP del modelo evaluado.

## Limitaciones y advertencias

- El artefacto distribuido es un binario compilado MXQv7 para el runtime de Mobilint; no es cargable directamente con PyTorch, ONNX Runtime ni otras herramientas estandar, lo que limita su portabilidad.
- La model card no documenta sesgos, composicion del dataset de entrenamiento ni procedencia de los datos, por lo que no se puede evaluar el riesgo de sesgo por clase, genero, etnia o contexto geografico.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion, especialmente en clases poco representadas de COCO o en condiciones de iluminacion y oclusion adversas.
- La precision (0,45363 mAP@[0.50:0.95]) es propia de un detector tiny; no es adecuada para aplicaciones que exijan alta exactitud (por ejemplo, diagnostico medico o conduccion autonoma).
- No hay informacion sobre el numero de parametros, la resolucion de entrada esperada ni el preprocesado requerido; habra que consultar el repositorio de Mobilint para obtener esos detalles antes de integrarlo en produccion.
- La licencia Apache 2.0 permite uso comercial con atribucion y sin garantias; no obstante, al tratarse de un artefacto compilado, conviene revisar los terminos del runtime de Mobilint, que pueden tener condiciones propias distintas de la licencia del modelo.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada es 2026-12-15; se trata de un artefacto de publicacion reciente y con poca validacion externa.
- No se especifica la resolucion de entrada ni el formato de las cajas de salida; habra que consultar la documentacion del runtime para interpretar correctamente las predicciones.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientdetv2_dt
- Repositorio de origen (EfficientDet PyTorch): https://github.com/rwightman/efficientdet-pytorch.git
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/efficientdetv2_dt
- Repositorio de Mobilint en GitHub: https://github.com/mobilint
