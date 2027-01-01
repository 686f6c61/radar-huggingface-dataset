# Eatgoodman/anigallery-haruka-models

## Resumen

Ani Gallery — Haruka-Tagger Mobile NPU Accelerated Weights es un paquete de pesos derivados para despliegue en NPU de dispositivos moviles del modelo Haruka-Tagger, un clasificador de imagenes de anime con 98.782 etiquetas. Lo publica el usuario Eatgoodman en Hugging Face bajo licencia Apache 2.0, derivado del modelo original `Smashinfries/haruka-tagger-onnx-mobile` (commit `d53af495a46bcda0c3b044aee36f631f3f680bcf`).

El repositorio no contiene el modelo original, sino conversiones optimizadas para dos plataformas de aceleracion movil: un grafo ONNX FP16 estatico con `batch=1` para Qualcomm Snapdragon QNN HTP (via `onnxruntime-android-qnn`) y un par de ficheros TFLite para MediaTek Dimensity con la columna vertebral en W8A16 (LiteRT NeuroPilot) y la cabeza de 98.782 clases en INT8 dinamico por canal.

Su relevancia ahora es practica: demuestra como empaquetar un tagger de anime de ~100-200 millones de parametros para ejecucion local en movil con aceleracion NPU, un caso de uso creciente en aplicaciones de galeria y etiquetado offline sin depender de la nube. El repo ocupa 0,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificacion de imagenes multiclase (detalles de capas no disponibles); entrada RGB 448x448 con letterbox blanco y preprocesado ImageNet |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (ONNX QNN); W8A16 en backbone + INT8 dinamico por canal en cabeza (TFLite MediaTek) |
| Idiomas soportados | No disponible (las etiquetas son tags de anime, principalmente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`haruka-tagger-fp16-qnn.onnx`), TFLite/LiteRT (`haruka-tagger-w8a16-mtk-backbone.tflite`, `haruka-tagger-dyni8-head.tflite`), vocabulario `tags.json` |

Ficheros incluidos y SHA-256 canonico:

| Fichero | Plataforma objetivo | Bytes | SHA-256 |
|---|---|---:|---|
| `haruka-tagger-fp16-qnn.onnx` | Snapdragon QNN HTP (ARM64) | 405.103.039 | `e9ab2aed64e4174045e2153e302799316851bd8ccc23e15430bc994bdb6f64ab` |
| `haruka-tagger-w8a16-mtk-backbone.tflite` | MediaTek Dimensity NPU (LiteRT) | 100.722.016 | `5969fb256870bcfba42a237a4e6496640a70269cdbbc729c73f40143cdcc5915` |
| `haruka-tagger-dyni8-head.tflite` | MediaTek Dimensity CPU Head (LiteRT) | 115.377.960 | `2f9fc7c5980db9fb4928dbe37ca04d1436e67a66f96fccfe40d2161e96ec79f7` |
| `tags.json` | Vocabulario compartido de 98.782 etiquetas | 5.484.926 | `4e418c21c54a3fa8617e749fe0bc9c247f715be383a4e7ea926e34c5c705c97a` |

## Arquitectura y entrenamiento

La model card describe el modelo como un tagger de imagenes de anime con 98.782 etiquetas y preprocesado RGB 448x448 con letterbox blanco y normalizacion ImageNet. No se detalla la arquitectura interna (tipo de backbone, numero de capas, parametros), ni los datos de entrenamiento, ni si hubo tecnicas de ajuste como RLHF/DPO (no aplica en un clasificador).

Las modificaciones respecto al modelo original son de despliegue: el grafo ONNX se ha plegado a `batch=1` estatico y precision FP16 para QNN HTP, y la variante MediaTek se ha dividido en dos piezas, un backbone W8A16 para la NPU Dimensity (NeuroPilot via LiteRT) y una cabeza de clasificacion de 98.782 clases cuantizada a INT8 dinamico por canal ejecutada en CPU. Esta division permite que la mayor parte de los FLOPs corran en NPU mientras la proyeccion final, mas sensible a la cuantizacion y de gran salida, se mantiene en CPU con precision dinamica.

## Capacidades

- Clasificacion multietiqueta de imagenes de anime con un vocabulario de 98.782 tags.
- Etiquetado de personajes, rasgos visuales, escenarios y estilo propio del dominio anime/manga.
- Inferencia local en dispositivo movil con aceleracion NPU (Qualcomm Snapdragon QNN HTP y MediaTek Dimensity NeuroPilot).
- Ejecucion en CPU para la cabeza de clasificacion en la variante MediaTek.
- Entrada de imagen RGB 448x448 con letterbox blanco y normalizacion ImageNet.
- Calculo de scores por etiqueta frente a `tags.json` para post-procesado con umbral.
- No dispone de generacion de texto, tool calling, agentes, vision-lenguaje ni capacidades multilingues conversacionales.

## Casos de uso

- Galerias de imagenes locales en Android: el tagger permite indexar y buscar automaticamente la biblioteca de imagenes de anime del usuario en el propio dispositivo, sin subir fotos a la nube, gracias a los ficheros QNN/TFLite preparados para NPU.
- Etiquetado offline en aplicaciones de coleccionismo: para usuarios que catalogan ilustraciones, figuretas o fanart, el modelo asigna los 98.782 tags y la app ofrece filtros por personaje, estilo o escenario sin conexion.
- Filtrado y moderacion de contenido en apps UGC de tematica anime: la salida por etiqueta permite aplicar politicas de bloqueo o aviso en funcion de los tags detectados con umbral configurable.
- Busqueda semantica basada en etiquetas: combinando los scores del tagger con un indice invertido, la app puede responder consultas tipo "imagenes con X personaje y fondo de playa" sin necesidad de un encoder multimodal pesado.
- Clasificacion por lotes en Raspberry Pi o placas ARM: el fichero ONNX en FP16 puede ejecutarse en CPU ARM con `onnxruntime` cuando no hay NPU, como paso previo a la integracion en movil.
- Pipeline de investigacion sobre datasets de anime: el vocabulario `tags.json` y el modelo sirven para autoanotar grandes corpus de imagenes y estudiar la distribucion de tags antes de entrenar modelos propios.
- Integracion en apps de recomendacion: los tags del tagger alimentan un sistema de puntuacion de afinidad por usuario y generan recomendaciones visuales dentro de la propia galeria.
- Pruebas de portabilidad de NPU: como ejemplo de empaquetado dual ONNX-QNN y LiteRT para comparar rendimiento entre Snapdragon y MediaTek en condiciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero ONNX QNN ocupa 405 MB en FP16 y los dos ficheros TFLite suman unos 216 MB, por lo que el modelo cabe holgadamente en la memoria de un smartphone moderno (4-8 GB de RAM/NPU compartida).
- GPU/NPU recomendadas: Qualcomm Snapdragon con QNN HTP (uso de `onnxruntime-android-qnn`) y MediaTek Dimensity con NeuroPilot (via LiteRT). En servidor, cualquier CPU ARM64 o x86 con `onnxruntime` puede ejecutar el grafo FP16, aunque sin la aceleracion especifica.
- Cabida en GPU consumer: si, el modelo es de tamano reducido y puede ejecutarse en GPUs consumer (RTX 3060 o superiores) para pruebas, aunque no esta optimizado para CUDA.
- Opciones de despliegue: `onnxruntime-android-qnn` en Android para Snapdragon, LiteRT (antes TFLite) en Android para MediaTek, y `onnxruntime` en Python/CPU para pruebas de escritorio.
- Latencia y throughput estimados: no disponibles; dependen del SoC concreto y del runtime NPU. En un Snapdragon de gama alta con QNN HTP se espera inferencia por imagen de decenas de milisegundos, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ani Gallery — Haruka-Tagger Mobile NPU Accelerated Weights | No disponible | Imagen 448x448 | Apache 2.0 | Hugging Face (Eatgoodman) | Pesos derivados para NPU movil, 98.782 tags |
| Haruka-Tagger (`Smashinfries/haruka-tagger-onnx-mobile`) | No disponible | Imagen 448x448 | Apache 2.0 | Hugging Face | Modelo original upstream |
| Otros taggers de anime tipo WD14 (no confirmado en la busqueda) | No disponible | Imagen | No disponible | No disponible | No se dispone de datos comparables verificados |

No se han encontrado comparativas cuantitativas publicadas entre este paquete y otros taggers de anime en la informacion disponible.

## Limitaciones y advertencias

- Modelo de dominio especifico: etiqueta imagenes de anime; su rendimiento fuera de ese dominio no esta documentado.
- No se han publicado resultados de evaluacion (mAP, F1, precision@k) en la model card ni en la informacion disponible; la calidad de las etiquetas no es verificable a priori.
- Los pesos FP16/W8A16/INT8 introducen cuantizacion: la cabeza INT8 dinamica en MediaTek y el grafo FP16 en QNN pueden degradar ligeramente la precision frente a FP32, pero no hay datos publicados del impacto.
- El uso de `tags.json` y el umbral de score queda a criterio del integrador; sin un umbral calibrado los resultados pueden contener etiquetas esporadicas.
- Posibles sesgos en el vocabulario de 98.782 tags (predominio de ciertos personajes, series o estilos); no se ha documentado el conjunto de entrenamiento.
- Licencia Apache 2.0 permisiva, incluido uso comercial, pero se recomienda verificar los derechos de las imagenes de entrenamiento originales del modelo upstream, no documentados.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta: no cuenta con validacion de la comunidad.
- El autor Eatgoodman publica pesos derivados de un tercero; para produccion es recomendable contrastar los SHA-256 publicados y obtener el modelo upstream directamente en caso de necesitar la version sin conversiones.

## Enlaces

- Hugging Face: https://huggingface.co/Eatgoodman/anigallery-haruka-models
- Modelo upstream: https://huggingface.co/Smashinfries/haruka-tagger-onnx-mobile
- Commit upstream: `d53af495a46bcda0c3b044aee36f631f3f680bcf`
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
