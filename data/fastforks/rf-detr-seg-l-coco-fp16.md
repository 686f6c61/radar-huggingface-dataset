# fastforks/rf-detr-seg-l-coco-fp16

## Resumen

`fastforks/rf-detr-seg-l-coco-fp16` es una conversión a FP16 del modelo RF-DETR-Seg-L de Roboflow, un detector de objetos con segmentación de instancias basado en la arquitectura RF-DETR (Real-time Detection Transformer) entrenado sobre el conjunto COCO. Lo publica el usuario `fastforks` como artefacto derivado, no como un modelo nuevo: se han extraído los 572 tensores del checkpoint original y se ha aplicado cuantización FP16 a los pesos seleccionados, sin reentrenamiento alguno.

El interés de esta ficha es acotado pero útil: reduce el tamaño del checkpoint de 145,06 MB a 74,10 MB (el fichero plano pasa de 144,92 MB a 74,10 MB), lo que facilita su distribución y su carga en GPU con soporte CUDA FP16. La validación declarada por el autor indica que, en una NVIDIA RTX 5060 Ti, las salidas de referencia coinciden entre el checkpoint original y el convertido en dos modos de ejecución (portable y kernels).

No es un modelo de lenguaje: no genera texto ni tiene contexto, parámetros en el sentido de un LLM, ni capacidades conversacionales. Es un modelo de visión por computador para detección y segmentación, empaquetado para el ecosistema de inferencia FastForks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Seg (Real-time Detection Transformer con rama de segmentación), según el modelo upstream de Roboflow |
| Parametros totales | no disponible (el checkpoint contiene 572 tensores; no se publica el recuento de parámetros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16, con algunos tensores mantenidos en FP32 para preservar los resultados de inferencia |
| Idiomas soportados | no disponible (modelo de visión; no depende de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero plano `rf-detr-seg-l-coco-fp16.safetensors`) y checkpoint original `.pth` de Roboflow como referencia |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en transformer (DETR-like) desarrollado por Roboflow, con una variante de segmentación (`-seg-`) que añade predicción de máscaras de instancia. La variante `L` corresponde al tamaño grande de la familia y el sufijo `coco` indica que los pesos proceden del entrenamiento sobre el conjunto COCO. El modelo upstream se distribuye como checkpoint `.pth` de 145,06 MB.

Esta publicación concreta no entrena ni ajusta el modelo: extrae los 572 tensores del checkpoint fuente `rf-detr-seg-l-ft.pth` mediante el script `tools/flatten_checkpoint.py` de FastForks, verifica el SHA-256 del original, y aplica `tools/convert_fp16.py` para convertir pesos seleccionados a FP16. El resultado es un safetensors de 74,10 MB con SHA-256 esperado `432d385b00787378034d8c0a296f437e89bd1814ff463dd5e7a41648e7b728c2`. La validación del autor compara tensores materializados y salidas de referencia entre original y convertido en una RTX 5060 Ti, con 576 tensores en modo portable y 533 en modo kernels, una llamada de referencia en cada caso.

## Capacidades

- Detección de objetos sobre imágenes, con la familia de clases de COCO.
- Segmentación de instancias (máscaras por objeto), dada la variante `-seg-`.
- Inferencia en FP16 sobre CUDA, con selección automática de esta copia en descargas CUDA FP16 de FastForks.
- Ejecución en dos modos de runner: portable y kernels.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Detección y segmentación en pipelines de visión industrial: el modelo puede localizar y segmentar objetos en imágenes de línea de producción, y la versión FP16 reduce el peso del artefacto a 74,10 MB para despliegues con almacenamiento o ancho de banda limitados.
- Análisis de imágenes en aplicaciones de robótica o vehículos: la naturaleza en tiempo real de RF-DETR y la reducción de memoria de FP16 permiten integrar el modelo en bucles de percepción sobre GPU consumer.
- Etiquetado asistido de datasets: usar las máscaras y cajas predichas como preanotaciones sobre imágenes nuevas antes de revisión humana, aprovechando la salida de segmentación de instancias.
- Procesado por lotes en servidores modestos: el checkpoint de 74,10 MB cabe con holgura en GPU de gama media y permite servir peticiones de detección/segmentación sin cargar los 145 MB del original.
- Integración en aplicaciones de escritorio con CUDA FP16: FastForks selecciona automáticamente esta copia en descargas CUDA FP16, lo que simplifica el empaquetado de la aplicación.
- Reproducción y auditoría de conversiones: los scripts y el SHA-256 documentados permiten verificar que la conversión FP16 reproduce las salidas del checkpoint original en los modos portable y kernels.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validación de equivalencia funcional (tensores materializados y salidas de referencia idénticas entre original y convertido en una RTX 5060 Ti), sin métricas de precisión tipo mAP ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 74,10 MB en disco en FP16, por lo que el modelo es muy ligero y cabe en cualquier GPU con soporte CUDA FP16.
- GPU recomendadas: no se especifican; el autor valida en una NVIDIA RTX 5060 Ti.
- Cabe en GPU consumer: sí, según la validación del autor en RTX 5060 Ti.
- Opciones de despliegue: runner de FastForks (modos portable y kernels) con CUDA FP16; para precisión completa debe usarse el checkpoint original de Roboflow.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del artefacto | Licencia | Notas |
|---|---|---|---|---|
| `fastforks/rf-detr-seg-l-coco-fp16` | RF-DETR-Seg L, FP16 | 74,10 MB | Apache 2.0 | Conversión sin reentrenamiento; validada en RTX 5060 Ti |
| RF-DETR-Seg-L original (Roboflow) | RF-DETR-Seg L, precisión completa | 145,06 MB | Apache 2.0 (según la model card) | Checkpoint fuente `.pth`; referencia para máxima precisión |
| Otros detectores DETR de Roboflow | RF-DETR en otros tamanos | no disponible | según modelo | La model card advierte de que otros modelos de Roboflow pueden tener términos distintos |

No se dispone de datos de rendimiento (mAP, latencia) para establecer una comparativa cuantitativa con alternativas como YOLO u otros DETR.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo nuevo: cualquier limitación del RF-DETR-Seg-L original (clases de COCO, sesgos del dataset de entrenamiento) se hereda íntegramente.
- La cuantización FP16 puede introducir diferencias numéricas; el autor mantiene algunos tensores en FP32 para mitigarlo, pero no se publican métricas de precisión tras la conversión.
- La licencia Apache 2.0 se aplica a este artefacto derivado; la model card advierte de que otros modelos de Roboflow pueden tener términos distintos y remite a la licencia original y a los ficheros LICENSE y NOTICE.
- El repositorio tiene 0 descargas y 0 likes, y la librería `fastforks` es específica del autor: no hay evidencia de adopción ni soporte de la comunidad.
- No hay información sobre idiomas, pipeline estándar de Hugging Face ni métricas de benchmarks; la integración depende del ecosistema FastForks.
- Para precisión completa debe usarse el checkpoint original de Roboflow, no esta copia.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rf-detr-seg-l-coco-fp16
- Checkpoint original: https://repo.roboflow.com/rfdetr/rf-detr-seg-l-ft.pth
- Repositorio RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
- Índice de pesos de RF-DETR: https://raw.githubusercontent.com/roboflow/rf-detr/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/src/rfdetr/assets/model_weights.py
- Licencia original de RF-DETR: https://raw.githubusercontent.com/roboflow/rf-detr/2549a022d5f4eb60388379d60a5e425c309678d4/LICENSE
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Conversor fijado: https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py
