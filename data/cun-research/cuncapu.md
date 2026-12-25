# cun-research/CunCAPU

## Resumen

CunCAPU es un conjunto de modelos ligeros de la organizacion cun-research especializados en restaurar signos de puntuacion y mayusculas en texto vietnamita que carece de ellos. El problema que resuelve es habitual en salidas de reconocimiento automatico del habla, chats, subtitulos o cualquier texto generado en minusculas: el modelo anade la marca de puntuacion tras cada silaba y decide su capitalizacion. La version actual es la v1.3.0 y se distribuye en formato ONNX cuantizado a INT8.

La arquitectura no es un transformer, sino una red convolucional temporal dilatada (TCN) con embeddings de silaba y una pequena CNN de caracteres, con dos cabezas de salida. Existen tres variantes: lite (3,25 M de parametros), base (10,24 M) y max (18,93 M), todas con el mismo vocabulario. El modelo se entrena por destilacion de tres encoders ajustados para la tarea y funciona en CPU sin conexion, con implementaciones en Rust para Windows, Android, WebAssembly y Python.

Su relevancia radica en la eficiencia: segun el autor, es entre 11 y 44 veces mas pequeno que viBERT-CAPU y entre 72 y 208 veces mas rapido en CPU, con una precision conjunta de 0,9816 en el conjunto de evaluacion reservado. El repositorio ocupa 0,1 GB y la licencia es CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional temporal dilatada (TCN) con embedding de silaba y CNN de caracteres; dos cabezas (marca de puntuacion y capitalizacion) |
| Parametros totales | 10.244.643 (base); 3.248.899 (lite); 18.928.675 (max) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX cuantizado) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (INT8); implementaciones en Rust para Windows, Android, WebAssembly y paquete Python |

## Arquitectura y entrenamiento

CunCAPU emplea una red convolucional temporal dilatada con embedding de silaba y una pequena CNN de caracteres. Las tres variantes comparten vocabulario: base con hidden 288, embedding 160, 12 bloques y dilataciones de 1 a 32; lite con hidden 128, embedding 80, 10 bloques y dilataciones de 1 a 32; max con hidden 512, embedding 160, 12 bloques y dilataciones de 1 a 32. La salida se divide en dos tareas: la marca de puntuacion posterior a cada silaba y su capitalizacion.

El entrenamiento se realizo por destilacion desde tres encoders ajustados para la tarea (dragonSwing/vibert-capu, dragonSwing/xlm-roberta-capu y jhu-clsp/mmBERT-base), de modo que el estudiante aprende de la media de sus salidas. Solo el tercero fue entrenado con saltos de linea, lo que explica las mejoras de la v1.3.0 en poemas, dialogos, listas, encabezados y texto con saltos arbitrarios. Los datos de entrenamiento proceden de Wikipedia en vietnamita (CC BY-SA), texto web de FineWeb-2 vietnamita (ODC-By) y una pequena proporcion de chat y preguntas sinteticas generadas con modelos de lenguaje Apache-2.0. Se eliminaron las filas de entrenamiento que compartian ocho palabras consecutivas con un conjunto de test.

## Capacidades

- Restauracion de signos de puntuacion en texto vietnamita sin puntuar.
- Restauracion de mayusculas (capitalizacion) tras cada silaba.
- Clasificacion de tokens (pipeline token-classification) con dos etiquetas por silaba: marca y caja.
- Ejecucion offline en CPU, sin dependencias externas en la implementacion Rust.
- Distribucion multiplataforma: programa y DLL para Windows, libreria Android, WebAssembly y paquete Python.
- Manejo de saltos de linea arbitrarios, poemas, dialogos, listas y encabezados (mejorado en v1.3.0).
- Entrada sin diacriticos: el modelo tolera texto tecleado sin signos diacriticos (con cierta perdida de precision).
- No dispone de tool calling, agentes, vision ni audio.

## Casos de uso

- Postprocesado de salidas de ASR: el texto reconocido por voz suele carecer de puntuacion y mayusculas; CunCAPU lo restaura en CPU y sin conexion, lo que permite integrarlo en el propio dispositivo.
- Subtitulado automatico: los subtitulos generados en minusculas se puntuan y capitalizan por linea, con el manejo de saltos de linea arbitrarios de la v1.3.0.
- Normalizacion de chats y mensajes: conversaciones de mensajeria sin puntuar se pasan por el modelo para producir texto legible antes de almacenarlo o mostrarlo.
- Preparacion de corpus para entrenamiento: texto web en minusculas (FineWeb-2) se puntua y capitaliza para construir datasets de mayor calidad.
- Procesado en movil: la variante lite (3,25 M de parametros, ONNX INT8) cabe en Android y puede ejecutarse en dispositivos de gama baja.
- Edicion editorial de poemas y canciones: la v1.3.0 mejora el rendimiento en poemas (F1 de puntuacion 0,520 frente a 0,200 en v1.2.0) y en versos con forma de canciones (0,530 frente a 0,194).
- Transcripcion de entrevistas y dialogos: el modelo distingue un hablante por linea y coloca la puntuacion correspondiente (F1 de 0,738 en dialogos con un hablante por linea).

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card):

| Metrica | Valor |
|---|---|
| Precision conjunta de puntuacion y caja, conjunto reservado | 0,9816 |
| Exactitud manual (25 frases) | 0,88 |
| Precisión conjunta en Wikipedia 1 | 0,9329 |
| Precisión conjunta en Wikipedia 2 | 0,9202 |

Comparativa entre variantes (fichero ONNX INT8):

| Fichero | Tamano | Manual, exacta | Reservado, acc conjunta | Wikipedia 1, acc conjunta | Wikipedia 2, acc conjunta |
|---|---:|---:|---:|---:|---:|
| `cun-capu.onnx` (base) | 10,43 MB | 0,88 | 0,9816 | 0,9329 | 0,9202 |
| `cun-capu-lite.onnx` | 3,36 MB | 0,84 | 0,9772 | 0,9234 | 0,9078 |
| `cun-capu-max.onnx` | 19,20 MB | 0,88 | 0,9815 | 0,9333 | 0,9216 |

Segun el autor, viBERT-CAPU (basado en BERT) es entre 11 y 44 veces mas grande que base y entre 72 y 208 veces mas lento en CPU. El F1 de coma en parrafos web es 0,651 para base, 0,652 para max y 0,631 para viBERT-CAPU. La variante lite es 3,1 veces mas pequena y 3,2 veces mas rapida que base.

## Requisitos de hardware

- Inferencia en CPU: disenado para ejecutarse en CPU sin GPU; la implementacion Rust no requiere librerias externas.
- VRAM estimada: no aplica (ejecucion en CPU); los ficheros ONNX INT8 ocupan 3,36 MB (lite), 10,43 MB (base) y 19,20 MB (max).
- GPU recomendadas: ninguna requerida; no se publican requisitos de GPU.
- Cabe en consumer GPU: si, aunque el uso previsto es CPU; el tamano de los pesos permite ejecucion en cualquier GPU consumer.
- Opciones de despliegue: ONNX Runtime, programa y DLL para Windows, libreria Android, WebAssembly, paquete Python y codigo Rust en el repositorio de GitHub.
- Latencia y throughput: no se publican valores absolutos; solo relaciones relativas (lite 3,2 veces mas rapida que base; base entre 72 y 208 veces mas rapida que viBERT-CAPU en CPU, 1 hilo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CunCAPU base | 10,24 M | no disponible | Acc conjunta reservado 0,9816; F1 coma web 0,651 | CC BY-SA 4.0 | ONNX en HF; Rust en GitHub |
| viBERT-CAPU (dragonSwing) | 11-44 veces mayor que base | no disponible | F1 coma web 0,631; 72-208 veces mas lento en CPU | CC BY-SA 4.0 | HF |
| xlm-roberta-capu (dragonSwing) | no disponible | no disponible | no disponible | CC BY-SA 4.0 | HF |
| mmBERT-base (jhu-clsp) | no disponible | no disponible | no disponible | MIT | HF |

## Limitaciones y advertencias

- Solo cubre vietnamita; no es multilingue.
- La licencia CC BY-SA 4.0 impone atribucion y compartir bajo la misma licencia; revisar implicaciones para uso comercial en productos derivados.
- Los datos de evaluacion reservados fueron etiquetados por viBERT-CAPU, no verificados manualmente; el autor los declara como no verificados.
- En el conjunto dificil, el rendimiento cae notablemente en poemas (word acc 0,885, F1 de puntuacion 0,520) y versos con forma de canciones (word acc 0,857, F1 0,530).
- El texto tecleado sin diacriticos reduce la precision (word acc 0,921, F1 0,654 en base).
- Los cambios de v1.2.0 a v1.3.0 empeoran ligeramente algunas metricas, como la precision en parrafos de ensayos (de 0,941 a 0,935) o las lineas arbitrarias en la llamada por defecto (F1 de 0,703 a 0,666).
- El modelo no genera texto ni razona; solo etiqueta tokens, por lo que su uso fuera de la restauracion de puntuacion y caja no esta respaldado.
- No se publican datos sobre sesgos linguisticos ni sobre el comportamiento con jerga o dialectos.

## Enlaces

- Hugging Face: https://huggingface.co/cun-research/CunCAPU
- GitHub: https://github.com/cun-research/CunCAPU
- Releases (Windows, Android, WebAssembly, Python): https://github.com/cun-research/CunCAPU/releases
- Modelo base: https://huggingface.co/dragonSwing/vibert-capu
- Modelo base: https://huggingface.co/dragonSwing/xlm-roberta-capu
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- arXiv (referenciado en tags): https://arxiv.org/abs/2509.06888
