# fastforks/rf-detr-m-coco-fp16

## Resumen

`fastforks/rf-detr-m-coco-fp16` es una conversion a FP16 de los pesos RF-DETR-M (variante medium entrenada sobre COCO) desarrollados por Roboflow. RF-DETR es un detector de objetos basado en arquitectura transformer (DETR, Detection Transformer) con backbone preentrenado, disenado para deteccion en tiempo real con precision competitiva frente a detectores YOLO. Este repositorio no aporta un modelo nuevo: FastForks extrae los 509 tensores del checkpoint original `checkpoint_best_regular.pth`, los aplana en un unico fichero safetensors y convierte selectivamente los pesos a FP16, reduciendo el tamano de 134,81 MB (modelo plano original) a 68,66 MB.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversion para el runtime FastForks, no de un lanzamiento de modelo. La licencia Apache 2.0 se hereda de los pesos RF-DETR-M designados como Apache en el listado de Roboflow. No hay datos de parametros, contexto, idiomas ni benchmarks en la informacion disponible, y el pipeline de Hugging Face no esta declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion de objetos (RF-DETR, familia DETR) con backbone preentrenado |
| Parametros totales | no disponible (el checkpoint contiene 509 tensores; no se declara el recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (con algunos tensores mantenidos en FP32 para preservar resultados de inferencia); no se declaran otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision; no tiene capacidades linguisticas) |
| Licencia | Apache 2.0 (heredada de los pesos RF-DETR-M designados como Apache por Roboflow) |
| Formato de pesos | safetensors (fichero plano `rf-detr-m-coco-fp16.safetensors`) |

Otros datos del repositorio: tamano del repo 0,1 GB, creado y actualizado el 2026-12-17, 0 descargas y 0 likes. SHA-256 esperado del fichero convertido: `eabb3a587259dbcbbc6142a4fccc7a7dee8727143619de64c0ed12e71ca142b0`.

## Arquitectura y entrenamiento

El modelo subyacente es RF-DETR en su variante medium entrenada sobre COCO, un detector de objetos de la familia DETR (Detection Transformer) desarrollado por Roboflow. Los detectores DETR formulan la deteccion como un problema de prediccion de conjuntos mediante un transformer sobre caracteristicas extraidas por un backbone, lo que elimina la necesidad de anclas y de supresion no maxima (NMS) en la etapa de post-procesado. No se dispone en la informacion proporcionada de detalles sobre el backbone concreto, el numero de capas, la resolucion de entrada ni la composicion del dataset de entrenamiento mas alla de que es COCO.

El proceso de este repositorio es exclusivamente de conversion: FastForks extrae los 509 tensores del checkpoint original, los aplana en un safetensors y convierte a FP16 los tensores seleccionados, manteniendo algunos en FP32 para no degradar la inferencia. No hubo reentrenamiento. La validacion se realizo en una NVIDIA RTX 5060 Ti comparando los tensores materializados y las salidas de referencia entre el fichero original y el convertido, con resultados identicos en dos modos: `portable` (513 tensores, 1 llamada de referencia) y `kernels` (465 tensores, 1 llamada de referencia).

## Capacidades

- Deteccion de objetos sobre imagenes (clases COCO), con salida de cajas delimitadoras y etiquetas de clase.
- Inferencia en modo FP16 en CUDA a traves del runtime FastForks; una descarga CUDA FP16 nueva selecciona automaticamente esta copia.
- Modos de ejecucion `portable` y `kernels` dentro de FastForks, ambos validados con salidas identicas respecto al checkpoint original.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni capacidades multilingues: es un detector puro.
- No se declara soporte de segmentacion, pose, seguimiento ni deteccion abierta de vocabulario en la informacion disponible.

## Casos de uso

- Deteccion de objetos en pipelines de vision por computador en produccion: el modelo puede sustituir al checkpoint FP32 original en despliegues CUDA FP16 de FastForks, reduciendo el peso del fichero de 134,81 MB a 68,66 MB sin cambios en las salidas verificadas.
- Prototipado rapido en GPU de consumo: al caber en una RTX 5060 Ti con FP16 y ocupar menos de 70 MB de pesos, es adecuado para pruebas locales de deteccion sobre imagenes COCO antes de escalar a variantes mayores.
- Integracion en aplicaciones de conteo y localizacion de objetos: al ser un detector DETR sobre COCO, sirve para tareas de inventario visual, analisis de escenas o filtrado de imagenes en servidores con recursos limitados.
- Validacion de conversiones y reproducibilidad: el repositorio incluye el SHA-256 esperado y los scripts de conversion, por lo que puede usarse como referencia para auditar que una conversion FP16 de RF-DETR-M preserva la inferencia.
- Despliegue en entornos con restricciones de almacenamiento: el fichero plano de 68,66 MB facilita distribuir el detector en contenedores o dispositivos con cuotas de disco ajustadas.
- Base para comparativas de precision entre FP16 y FP32: al mantenerse algunos tensores en FP32, permite medir el impacto real de la cuantizacion en un detector DETR concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de equivalencia funcional: en una RTX 5060 Ti, los modos CUDA FP16 `portable` (513 tensores) y `kernels` (465 tensores) produjeron tensores materializados y salidas de referencia identicos entre el checkpoint original y el convertido. No se aportan metricas de precision (mAP), latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 68,66 MB en FP16, por lo que el consumo de VRAM vendra dominado por las activaciones y el backbone, no por los pesos.
- GPU recomendadas: el autor valida en una NVIDIA RTX 5060 Ti; no se declaran otras GPU recomendadas.
- Cabe en GPU de consumo: si, al menos en RTX 5060 Ti segun la validacion del autor; no se especifican otros modelos de consumo.
- Opciones de despliegue: runtime FastForks (modos `portable` y `kernels`, CUDA FP16). No se declara soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de parametros, contexto, rendimiento ni disponibilidad de modelos comparables (por ejemplo, otras variantes de RF-DETR o detectores YOLO), por lo que la comparativa no esta disponible. Lo unico contrastable es el propio checkpoint original de RF-DETR-M COCO frente a esta conversion: mismo modelo, mismo numero de tensores (509), con el fichero plano pasando de 134,81 MB a 68,66 MB y salidas de inferencia identicas en la validacion del autor.

## Limitaciones y advertencias

- Es una conversion de pesos, no un modelo nuevo: cualquier limitacion del RF-DETR-M original en COCO se hereda integramente.
- Solo detecta las clases de COCO; no hay deteccion de vocabulario abierto ni clases personalizadas sin reentrenamiento.
- La licencia Apache 2.0 aplica a los pesos RF-DETR-M designados como Apache por Roboflow; otros modelos de Roboflow pueden tener terminos distintos, segun advierte la propia model card.
- El uso requiere una version de FastForks que liste este fichero en la model card; para precision completa debe usarse el checkpoint original.
- Algunos tensores se mantienen en FP32, por lo que el fichero no es FP16 puro y el ahorro de memoria es parcial respecto a una conversion completa.
- No hay datos publicados de mAP, latencia ni throughput, ni de sesgos del detector; la validacion se limita a una unica GPU y a dos modos de ejecucion.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-17: no hay evidencia de adopcion ni de mantenimiento continuado.
- No se declara pipeline de Hugging Face ni idiomas, lo que complica su descubrimiento e integracion automatica en herramientas estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/rf-detr-m-coco-fp16
- Checkpoint original de RF-DETR-M COCO: https://repo.roboflow.com/rfdetr/medium_coco/checkpoint_best_regular.pth
- Repositorio RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
- README de RF-DETR (seccion de licencia): https://github.com/roboflow/rf-detr/blob/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/README.md#license
- Indice de pesos de RF-DETR: https://raw.githubusercontent.com/roboflow/rf-detr/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/src/rfdetr/assets/model_weights.py
- Licencia original de RF-DETR: https://raw.githubusercontent.com/roboflow/rf-detr/2549a022d5f4eb60388379d60a5e425c309678d4/LICENSE
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Script de conversion fijado: https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py
