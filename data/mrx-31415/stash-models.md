# mrx-31415/stash-models

## Resumen

`mrx-31415/stash-models` es un repositorio de artefactos ONNX que alimentan los plugins Stash Curator y Auto Seek (con su plugin Auto Cover) para la aplicacion de gestion de bibliotecas multimedia Stash. No es un modelo de lenguaje generativo: agrupa varios modelos de extraccion de caracteristicas visuales y segmentacion de imagenes, empaquetados en ONNX para su descarga bajo demanda y verificacion por SHA-256 en cada uso.

El artefacto principal de similitud visual, `curator-visual-pecore-t-224-v1.onnx`, es un export ONNX del image tower de PE-Core-T16-384 de Meta (via `timm/PE-Core-T-16-384`) con pesos sin modificar, reescalado a 224 px y con el preprocesado y el pooling integrados en el grafo. Adicionalmente, el subdirectorio `auto-cover/` contiene un selector de portada derivado de CLIP ViT-B/16 de LAION-2B con cabezas adicionales (scorers de portada, detector de caras y re-ranker de preferencia), un modelo de segmentacion de personas DeepLabV3-MobileNetV3-Large de torchvision, y un pipeline de grading de color sin red neuronal.

Su relevancia es acotada pero clara: demuestra un patron de distribucion reproducible (archivos pequenos, licencias por archivo, hashes fijos, modelos base reconocibles) para funcionalidades de vision por computador dentro de una aplicacion de escritorio, evitando obligar al usuario a descargar frameworks completos de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PE-Core-T16-384 (image tower ViT) para similitud visual; CLIP ViT-B/16 con cabezas de tarea para seleccion de portada; DeepLabV3-MobileNetV3-Large para segmentacion; pipeline deterministico para grading |
| Parametros totales | No disponible de forma agregada; el artefacto PE-Core ocupa 27.065.251 bytes en ONNX float32; CLIP picker 217.138.116 bytes en fp16; DeepLabV3 22.130.725 bytes en fp16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los artefactos se distribuyen en float32 (PE-Core) y fp16 con calculo en float32 (CLIP y DeepLabV3) |
| Idiomas soportados | No disponible (entradas de imagen) |
| Licencia | Por archivo: Apache-2.0 (PE-Core), MIT (picker OpenCLIP), BSD 3-Clause (torchvision DeepLabV3); licencia del repositorio marcada como `other` con `per-file` |
| Formato de pesos | ONNX (opset 17 para PE-Core), con pesos fp16/fp32 |

## Arquitectura y entrenamiento

El componente de similitud visual exporta el image tower de PE-Core-T16-384 sin cambios de pesos, sustituyendo la entrada nativa de 384 px por 224 px mediante `set_input_size`. El grafo ONNX incorpora el preprocesado completo: redimensionado bilineal a 224x224, normalizacion a `[-1, 1]`, extraccion de embedding, normalizacion L2, media de los N fotogramas y segunda normalizacion L2. La salida es un vector de 512 dimensiones por escena, y la similitud entre escenas se calcula con producto escalar. El autor indica que a 224 px el resultado coincide igual de bien con juicios humanos de "se parecen" que a 384 px nativo, con aproximadamente una cuarta parte del tiempo de inferencia. El export se verifico con una coincidencia de coseno de 1.0000 frente al modelo PyTorch en fotogramas reales.

El selector de portada (`auto-cover-v3.onnx`) parte del image tower de CLIP ViT-B/16 entrenado en LAION-2B y lo divide en dos ramas a partir del bloque 8: la rama original alimenta cinco scorers de portada entrenados con semillas distintas, y una copia ajustada como scorer de rostro produce la salida `face`. El re-ranker `pref` es una regresion logistica sobre el embedding de la rama de portada, ajustada con marcas humanas de portada buena o mala. Todos estos ajustes se entrenaron con fotogramas de una biblioteca privada no distribuida. El modelo de personas emplea DeepLabV3-MobileNetV3-Large de torchvision sin cambios de pesos, con matrices de redimensionado suministradas por el plugin para evitar aritmetica de formas en el grafo.

## Capacidades

- Extraccion de embeddings de imagen L2-normalizados (512 dimensiones) a partir de N fotogramas, con pooling de media integrado en el grafo.
- Similitud visual entre escenas mediante producto escalar de los vectores resultantes.
- Seleccion de portada por escena: puntuaciones de cinco scorers, estadisticas de pixeles (58 valores), rango de valores para descartar negros y fundidos, calidad de rostro y puntuacion de preferencia.
- Segmentacion por pixel de probabilidad de persona.
- Deteccion de nitidez mediante varianza del laplaciano sobre una copia en gris de 640 px de ancho, restringida a la region de persona dilatada.
- Grading de color deterministico (niveles y balance de blancos descritos en la model card, con texto parcialmente truncado).
- Ejecucion en ONNX Runtime 1.17 o superior, sin dependencia de PyTorch en tiempo de ejecucion.
- Verificacion de integridad por SHA-256 y fijado a un commit concreto del repositorio.

## Casos de uso

- Deduplicacion y agrupacion de escenas visualmente parecidas en una biblioteca de medios: el vector de 512 dimensiones por escena y el producto escalar como metrica permiten construir un indice vectorial o un grafo de vecinos proximos.
- Eliminacion de escenas repetidas o casi identicas: utiles tras reorganizar carpetas o al importar contenido duplicado desde distintas fuentes.
- Seleccion automatica de portada en un gestor multimedia: el picker puntua cada fotograma candidato combinando apariencia, posicion temporal y calidad de rostro, y descarta fundidos a negro mediante la salida de rango.
- Mejora de la portada elegida: el plugin sustituye el fotograma por un vecino dentro de 1,5 segundos que sea el mismo momento y tenga mayor nitidez, segun la varianza del laplaciano.
- Aplicacion de grading coherente por escena: las 58 estadisticas de pixeles y el mapa de personas alimentan un pipeline de niveles y balance de blancos, evitando lavar la piel o sobreexponer en tomas con sujeto.
- Deteccion de escenas con presencia humana: el mapa de probabilidad por pixel permite filtrar o priorizar contenido por sujeto, y marca el caso de menos de 5 % de persona como frame sin sujeto para adaptar la nitidez y el grading.
- Integracion en plugins de terceros con distribucion bajo demanda: el patron de archivos pequenos con hash fijo simplifica empaquetar y actualizar funcionalidades de vision sin esperar a una release de la aplicacion anfitriona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad es la coincidencia de coseno de 1.0000 entre el ONNX exportado y el modelo PyTorch en fotogramas reales, y la observacion cualitativa de que 224 px iguala a 384 px en acuerdo con juicios humanos sobre fotogramas de 160 px de ancho, con aproximadamente un cuarto del tiempo de ejecucion.

## Requisitos de hardware

- VRAM estimada para el componente de similitud visual: en torno a 0,1-0,3 GB con el artefacto de 27 MB en float32, segun resolucion de lote y numero de fotogramas (N).
- VRAM estimada para el selector de portada: en torno a 0,6-1,2 GB con 217 MB de pesos fp16 y lotes de N fotogramas a 448x448; consume mas con N grande.
- VRAM estimada para segmentacion de personas: menos de 0,5 GB con 22 MB de pesos fp16 y lotes a resolucion de video.
- Compatibilidad con GPU de consumo: si, todos caben en tarjetas con 4-8 GB como RTX 3060, RTX 4060 o superiores; tambien en GPU integradas modernas y en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime 1.17 o superior, en CPU (Execution Providers CPU) o GPU (CUDA, TensorRT, DirectML segun plataforma); los plugins se encargan de la descarga, verificacion SHA-256 y ejecucion.
- Latencia y throughput: no hay cifras publicadas; el autor afirma que el modo de 224 px tarda aproximadamente una cuarta parte que el de 384 px en fotogramas de sprite de 160 px. No se proporcionan valores absolutos.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Distribucion |
|---|---|---|---|---|---|
| `curator-visual-pecore-t-224-v1.onnx` (este repo) | PE-Core-T16-384 image tower | `[N, h, w, 3]` uint8 RGB | vector de 512, L2-normalizado | Apache-2.0 | 27 MB ONNX float32, opset 17 |
| `facebook/PE-Core-T16-384` | Modelo base completo | Imagen 384x384 | Embeddings | Apache-2.0 | Pesos PyTorch, requiere open_clip |
| CLIP ViT-B/16 (LAION-2B) | CLIP completo | Imagen 224/384 | Embeddings | MIT | Pesos PyTorch, variedad de formatos |
| `auto-cover-v3.onnx` (este repo) | CLIP ViT-B/16 + cabezas | `[N, 448, 448, 3]` + posicion temporal | 5 scorers, stats, rango, rostro, preferencia | MIT | 217 MB ONNX fp16 |

Frente al modelo base PE-Core, el artefacto del repositorio elimina la dependencia de open_clip y PyTorch, reduce el coste de inferencia al 224 px y precalcula el pooling; a cambio, pierde la arquitectura de texto (pues solo se exporta el image tower) y la resolucion nativa. Frente a un CLIP ViT-B/16 generico, el selector de portada anade cabezas especializadas y salidas auxiliares que CLIP estandar no ofrece, pero con un modelo entrenado en un corpus privado no reproducible.

## Limitaciones y advertencias

- Licencias mixtas por archivo: el repositorio marca `other` con `per-file`; antes de uso comercial hay que revisar cada licencia individual (Apache-2.0, MIT, BSD 3-Clause) y el texto integro de atribuciones en el README.
- El picker y sus cabezas se entrenaron con material de una biblioteca privada que no se distribuye, por lo que el rendimiento fuera de ese dominio no esta garantizado ni documentado.
- Los modelos son de vision: no procesan texto ni tienen comportamiento multilingue; la similitud depende de la calidad de los fotogramas de entrada.
- El componente visual fue validado en fotogramas de sprite de 160 px, no en imagenes de alta resolucion; el comportamiento en otros formatos no se reporta.
- El modelo de personas usa DeepLabV3 entrenado en COCO/VOC; puede fallar en posturas no habituales, oclusiones, iluminacion extrema o dominios visuales alejados de esos datasets.
- La salida de rostro mide claridad, tamano y frontalidad, no identidad; no debe interpretarse como reconocimiento facial.
- El grading descrito no es una red neuronal: su calidad depende de las 58 estadisticas y del mapa de personas; su comportamiento en escenas complejas no esta cuantificado.
- El README esta parcialmente truncado en la seccion de grading y en otras areas relevantes, por lo que algunos detalles tecnicos de esos artefactos quedan sin documentar en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue actualizado por ultima vez el 24 de diciembre de 2026; su uso en produccion depende de que los plugins fijen cada archivo por SHA-256 a un commit concreto.
- Riesgo de cambios o retirada de archivos: las integraciones deben depender de hashes y commits fijos, no de la rama principal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrx-31415/stash-models
- Modelo base PE-Core-T16-384: https://huggingface.co/facebook/PE-Core-T16-384
- Version timm del modelo base: https://huggingface.co/timm/PE-Core-T-16-384
- Stash: https://github.com/stashapp/stash
- Stash Curator: https://github.com/mrx-31415/stash-curator
- Auto Seek: https://github.com/mrx-31415/stash-auto-seek
- Documentacion de DeepLabV3 en torchvision: https://pytorch.org/vision/stable/models/deeplabv3.html
