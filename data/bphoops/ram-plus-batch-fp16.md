# BPHoops/ram-plus-batch-fp16

## Resumen

RAM++ (Recognize Anything Plus) es un modelo de etiquetado de imagenes (image tagging) basado en un backbone Swin-L a resolucion 384x384, capaz de predecir hasta 4.585 etiquetas por imagen. Esta ficha describe una exportacion ONNX en fp16 con batch dinamico publicada por el usuario BPHoops, derivada del modelo original `xinyu1205/recognize-anything-plus-model`. No se trata de un modelo nuevo: los pesos, la lista de etiquetas y los umbrales son los de RAM++ original; solo cambian la forma del tensor de entrada y la precision.

La exportacion anade un eje de batch variable (`[N, 3, 384, 384]`) y pesos en fp16 manteniendo la entrada y la salida en float32, de modo que el codigo escrito para un export fp32 de foto unica solo necesita cambiar el nombre del fichero. El modelo resuelve el problema de etiquetado abierto de imagenes (open-set tagging) con una sola pasada, sin deteccion de objetos explicita, y resulta relevante para pipelines de vision en produccion que necesitan procesar lotes de imagenes con latencia controlada en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin-L (transformer jerarquico con ventanas desplazadas) con cabeza de tagging multi-etiqueta, exportado a ONNX |
| Parametros totales | no disponible (pesos originales `ram_plus_swin_large_14m.pth`, 3.010.210.801 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 384x384, batch N variable) |
| Tipos de cuantizacion | fp16 (este repo); existe tambien un export fp32 y un export int8 de terceros (`anakhiu/ram-plus-onnx-int8`) |
| Idiomas soportados | no disponible (etiquetas en ingles segun la lista RAM++ de 4.585 terminos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`ram_fp16_dyn.onnx`, 926.004.138 bytes, SHA-256 `287a2e25ee284c7d9356f11108c719f560877fb335df044f86b2cb97886ffbc2`) |

## Arquitectura y entrenamiento

El modelo subyacente es RAM++ (Recognize Anything Plus), un modelo de etiquetado de imagenes de tipo vision transformer con backbone Swin-L a 384x384 que produce logits independientes para cada una de las 4.585 etiquetas. La exportacion sustituye el bucle Python por foto de la implementacion original por un `einsum` batcheado (misma aritmetica) y parchea `window_reverse`, que calculaba el batch con `int(...)` y congelaba el tamano de batch en el grafo exportado, usando `-1` para el eje de batch.

La exportacion se realizo con PyTorch 2.13, `torch.onnx.export(..., dynamo=False)`, opset 17 y eje de batch dinamico en entrada y salida. La conversion a fp16 se hizo con `onnxconverter_common` 1.16.0 (`float16.convert_float_to_float16`, `keep_io_types=True`), con un ajuste adicional en un nodo `Cast` (`/tagging_head/Cast`). No se dispone de informacion sobre el entrenamiento original de RAM++ (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Etiquetado de imagenes multi-etiqueta: devuelve 4.585 logits por imagen, uno por etiqueta; la conversion a etiquetas se hace con `sigmoid` y umbrales por etiqueta del proyecto RAM++ original.
- Procesamiento por lotes con batch dinamico (N variable), medido en N = 1, 2, 4, 8 y con memoria comprobada hasta 16.
- Inferencia en GPU via DirectML (onnxruntime-directml) y en CPU via el proveedor CPU de ONNX Runtime.
- No incluye capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision generativa: es un clasificador/etiquetador puro.
- No se documentan capacidades multilingues; las etiquetas son las 4.585 palabras de `ram_tag_list.txt` del proyecto RAM++.

## Casos de uso

- Etiquetado automatico de bibliotecas de fotos: procesar lotes de 8 imagenes con un modelo fp16 en una GPU de consumo reduce el coste por foto a 53,8 ms en una RTX 2070 SUPER, util para indexar y buscar por contenido en catalogos grandes.
- Moderacion de contenido visual: aplicar `sigmoid` sobre los logits y comparar con los umbrales por etiqueta para filtrar categorias sensibles en un pipeline de subida de imagenes.
- Enriquecimiento de metadatos para e-commerce: generar etiquetas de producto (colores, objetos, escenas) a partir de la foto para mejorar la busqueda y las recomendaciones.
- Clasificacion previa en pipelines de vision: usar las etiquetas como filtro barato antes de modelos mas costosos de deteccion o segmentacion, aprovechando que una sola pasada cubre 4.585 categorias.
- Analisis de conjuntos de datos de imagenes: etiquetar lotes grandes offline para auditar la composicion del dataset o detectar clases infrarepresentadas.
- Despliegue en Windows con DirectML: integrar el ONNX en aplicaciones de escritorio sin CUDA, usando `DmlExecutionProvider` con el grafo de optimizacion basico de ONNX Runtime.
- Procesamiento en servidor con CPU como alternativa: aunque este fichero fp16 es mas lento en CPU (1.538 ms por foto a batch 1 con 4 hilos), sigue siendo una opcion para entornos sin GPU donde la precision fp16 no sea critica.

## Benchmarks y rendimiento

Rendimiento medido en un PC con NVIDIA RTX 2070 SUPER, DirectML, onnxruntime-directml 1.24.4 y `ORT_ENABLE_BASIC` (milisegundos por foto, media de 12 llamadas tras 3 de calentamiento, 3 ejecuciones):

| Batch | fp16 (este fichero) | Export fp32 | Export int8 de foto unica (`anakhiu/ram-plus-onnx-int8`) |
|---|---|---|---|
| 1 | 61,6 | 107,8 | 117,6 |
| 2 | 97,3 | 140,5 | n/a |
| 4 | 68,2 | 105,6 | n/a |
| 8 | 53,8 | 90,5 | n/a |

En CPU (4 hilos, batch 1): 1.538 ms por foto para este fp16, frente a 1.138 ms del export fp32 y 1.124 ms del int8.

Precision frente al modelo PyTorch original en fp32 (200 fotos variadas, 200 fotos evaluadas en CPU salvo indicacion):

| Comprobacion | Resultado |
|---|---|
| fp16 vs PyTorch original, 200 fotos, batch 8 | diferencia maxima de logit 0,108, media 0,0004; 99,97 % de etiquetas conservadas (peor foto 94,4 %), 0,01 etiquetas extra por foto |
| 40 fotos, batches 1 y 8 | 100 % de etiquetas identicas a PyTorch, ninguna anadida |
| Misma foto sola y dentro de un lote (batch 8 vs batch 1) | diferencia maxima de logit 7,8e-3; ninguna etiqueta cambia |
| Misma foto en distintas posiciones del lote | dispersion maxima de logit 0,001 |
| Lote de fotos extremas (mas oscura, mas brillante, mas plana, mas contrastada) vs cada una sola | diferencia maxima de logit 7,8e-3 |
| fp16 vs fp32 en DirectML, 16 fotos | 99,1 % de etiquetas conservadas, 0,06 etiquetas extra por foto, batch 1 y 8 identicos |
| fp16 vs export int8 de foto unica | 96,57 % de las etiquetas del int8 conservadas, unas 1,15 etiquetas extra por foto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; las metricas anteriores son comparativas frente al modelo original.

## Requisitos de hardware

- VRAM estimada: unos 900 MB para los pesos mas unos 200 MB por foto en el lote (1,1 GB a batch 1, 2,6 GB a batch 8, 4,2 GB a batch 16). Las cifras para tarjetas mas pequenas se calcularon, no se probaron.
- GPU recomendadas: RTX 2070 SUPER (medida real con DirectML). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, con al menos ~1,1 GB de VRAM libre para batch 1 y ~2,6 GB para batch 8.
- Opciones de despliegue: ONNX Runtime con `DmlExecutionProvider` (Windows/DirectML) o `CPUExecutionProvider`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision ONNX de este tipo).
- Latencia y throughput: 61,6 ms/foto a batch 1 y 53,8 ms/foto a batch 8 en RTX 2070 SUPER con DirectML. El autor recomienda usar batch 1 o batch 8: batch 2 es mucho mas lento por foto (97,3 ms) y batch 4 es mas lento que batch 1 (68,2 ms).
- Advertencia de CPU: en CPU este fichero fp16 es mas lento que el fp32 (1.538 vs 1.138 ms por foto a batch 1 con 4 hilos); no debe usarse como fallback en maquinas sin GPU util.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Etiquetas | Licencia | Formato | Rendimiento (RTX 2070 SUPER, DirectML) |
|---|---|---|---|---|---|---|
| RAM++ fp16 batch dinamico (este repo) | no disponible (pesos originales 3,01 GB) | 384x384, batch N | 4.585 | Apache 2.0 | ONNX fp16 | 61,6 ms/foto (batch 1), 53,8 ms/foto (batch 8) |
| RAM++ export fp32 | no disponible | 384x384, batch fijo | 4.585 | Apache 2.0 | ONNX fp32 | 107,8 ms/foto (batch 1), 90,5 ms/foto (batch 8) |
| RAM++ int8 de foto unica (`anakhiu/ram-plus-onnx-int8`) | no disponible | 384x384, batch 1 | 4.585 | no disponible | ONNX int8 | 117,6 ms/foto (batch 1) |
| RAM++ original en PyTorch (`xinyu1205/recognize-anything-plus-model`) | no disponible | 384x384 | 4.585 | Apache 2.0 | PyTorch `.pth` | no disponible en esta informacion |

## Limitaciones y advertencias

- El fichero no incluye `ram_tag_list.txt` (4.585 palabras en el orden de salida) ni `ram_tag_list_threshold.txt`; hay que tomarlos sin cambios del proyecto RAM++ original.
- La salida son logits crudos: sin `sigmoid` ni umbrales aplicados. Un umbral de 1 o mas desactiva esa etiqueta.
- El preprocesado debe ser exactamente el documentado (redimensionar a 384x384 sin recorte ni letterbox con muestreo bilineal, `x = pixel / 255`, normalizacion con media `[0.485, 0.456, 0.406]` y desviacion `[0.229, 0.224, 0.225]`); otro tipo de resize, como uno con antialiasing, cambia ligeramente los logits y su efecto sobre las etiquetas no se midio.
- En CPU el fp16 es mas lento que el fp32; no usarlo como alternativa en equipos sin GPU.
- Al sustituir un export int8 por este fichero hay que esperar aproximadamente una etiqueta cambiada por foto, sobre todo etiquetas cercanas a su umbral (el int8 de terceros ya difiere del modelo original: el fp32 tambien conserva el 96,57 % de sus etiquetas).
- El rendimiento de batch 2 y batch 4 es peor por foto que el de batch 1; usar batch 1 o batch 8.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del export int8 de terceros si se combinan.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BPHoops/ram-plus-batch-fp16
- Modelo base: https://huggingface.co/xinyu1205/recognize-anything-plus-model
- Codigo original RAM++: https://github.com/xinyu1205/recognize-anything (commit `7cb804a8609e9f4b1a50b7f31436d2df40bb9481`)
- Export int8 de referencia: https://huggingface.co/anakhiu/ram-plus-onnx-int8
