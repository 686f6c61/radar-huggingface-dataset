# aikexue170/rewrite3-27b-q3km

## Resumen

rewrite3-27b-q3km es una cuantización GGUF en formato Q3_K_M del modelo rewrite3-27B, un modelo de 27.320.697.856 parámetros (unos 27,3 mil millones) derivado de Qwen/Qwen3.8-27B y especializado en la reescritura de novelas web en chino. Lo publica el usuario aikexue170 en Hugging Face, y su propósito declarado es convertir borradores degradados por texto generado por IA en prosa fluida, con estilo de autor propio y sin copiar literalmente el original.

El modelo se apoya en un esquema de puntuación externo llamado JEV (un clasificador jevnovel3 de 0,8B que asigna a cada frase una probabilidad de ser texto de baja calidad o "sabor a IA") y en un modo de razonamiento específico para la tarea de reescritura. Además, incorpora una cabeza MTP (multi-token prediction) ya integrada en los pesos GGUF para acelerar la decodificación especulativa. El repositorio ocupa 27,4 GB, la licencia es Apache 2.0 y el único idioma declarado es el chino (`zh`).

Su relevancia actual es acotada pero clara: cubre un nicho concreto (edición y reescritura de ficción china) con un formato de 13,7 GB que cabe en tarjetas de 16 GB, algo que no ocurre con las variantes Q4_K_M o superiores del mismo modelo. No obstante, el propio autor advierte de que esta cuantización Q3_K_M aún no ha sido evaluada con el conjunto de seis prompts de referencia, por lo que su rendimiento frente a IQ4_XS, FP8 o NVFP4 no está medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B) con cabeza MTP integrada |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha del modelo; el ejemplo de despliegue usa `-c 16384` |
| Tipos de cuantizacion | Q3_K_M GGUF (este repositorio); el proyecto publica tambien BF16, Q8_0, FP8 W8A8, NVFP4 W4A4, IQ4_XS y Q4_K_M |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en las variantes BF16, FP8 y NVFP4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27,3 mil millones de parámetros, y se ajusta para la tarea de reescritura de novelas web en chino. El autor describe tres componentes diferenciales: un "cadena de pensamiento" especializada en reescritura para mejorar la generalización, un discriminador externo (el puntuador JEV, jevnovel3 de 0,8B) que guía la calidad del texto reescrito, y una cabeza MTP afinada para aumentar los tokens por segundo mediante decodificación especulativa.

La cabeza MTP está incrustada en el propio archivo GGUF bajo las claves `blk.32.nextn.*`, de modo que no requiere un modelo borrador separado: llama.cpp puede usarla con `--spec-type draft-mtp --spec-draft-n-max 3`. La cuantización Q3_K_M se generó con la técnica imatrix (según las etiquetas del repositorio) y el repositorio se etiqueta como `compressed-tensors`, lo que sugiere un pipeline de compresión compatible con ese formato. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto en chino orientada a reescritura de ficción: reescribe borradores con "sabor a IA" en prosa más natural y con estilo personal.
- Modo de razonamiento específico para la tarea de reescritura (etiquetas think), pensado para mejorar la generalización entre distintos textos de entrada.
- Control de la fidelidad al original: el proyecto fija como restricción dura no copiar más de 15 caracteres consecutivos del texto fuente.
- Decodificación especulativa mediante cabeza MTP integrada, que acelera la generación en llama.cpp.
- Integración con un backend externo (bei-leng/rewrite) que aporta localización de texto (`locate`), puntuación por frases con JEVnovel, interfaz web de reescritura, conexión con SillyTavern y una API HTTP.
- Capacidad conversacional básica (etiqueta `conversational` en el repositorio).
- No se declaran capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- Reescritura de capítulos de novelas web: el modelo toma un capítulo generado o asistido por IA y lo reescribe reduciendo la probabilidad JEV por frase (objetivo por debajo de 0,08–0,12), manteniendo la trama y evitando copiar fragmentos literales del original.
- Edición editorial automatizada en pipelines de publicación: integrado en el backend bei-leng/rewrite, permite procesar lotes de capítulos con localización automática del cuerpo de texto y puntuación por frases antes de la publicación.
- Asistencia a autores en herramientas de escritura: conexión con SillyTavern para reescribir pasajes dentro de un flujo conversacional, donde el autor aporta el borrador y el modelo devuelve una versión con estilo más humano.
- Servicio de API de reescritura: el backend expone un puerto HTTP que permite ofrecer reescritura de texto chino como servicio a otras aplicaciones, con el modelo cargado en llama.cpp y decodificación especulativa MTP para reducir latencia.
- Despliegue local en equipos con GPU de 16 GB: al ocupar 13,7 GB de pesos, es la variante del proyecto pensada para tarjetas de 16 GB con margen para KV cache a 8k de contexto, según la tabla comparativa del autor.
- Filtrado y mejora de contenido generado: usar el puntuador JEVnovel como métrica de control de calidad en un pipeline que reescribe y vuelve a puntuar hasta alcanzar un umbral de "limpieza" definido.
- Experimentación académica sobre detección y mitigación de "sabor a IA" en texto chino: el par modelo + discriminador JEV permite estudiar la relación entre estrategias de reescritura y métricas de similitud con el original (脱稿度, longitud de copia máxima).

## Benchmarks y rendimiento

El autor publica una comparativa de seis prompts de referencia para tres formatos (FP8, IQ4_XS y NVFP4), pero **no incluye la cuantización Q3_K_M de este repositorio**, que queda pendiente de evaluar. Los datos disponibles son:

| Formato | JEV medio (menor mejor) | 脱稿度 (mayor mejor) | Copia maxima (caracteres) | Copia total | Longitud del texto | Muestras demasiado largas | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

Notas del propio autor: el JEV es la probabilidad por frase de texto de baja calidad según jevnovel3 0,8B (por debajo de 0,08 se considera limpio; 0,08–0,12 es el rango normal de reescritura; por encima de 0,2 es "sabor a IA" reconocible). La métrica 脱稿度 mide la proporción de ventanas de 5 caracteres que no aparecen en el original. El orden de preferencia declarado es FP8 > IQ4_XS > NVFP4. BF16 se considera la referencia de calidad, pero no se evaluó en este conjunto. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos de este repositorio: 13,7 GB (12,8 GiB) en Q3_K_M, según la model card.
- VRAM estimada: algo más de 13,7 GB para los pesos; con contexto de 8k y KV cache en bf16, el autor indica que la variante IQ4_XS (14,4 GB) cabe en tarjetas de 16 GB, y Q3_K_M se presenta como la opción "con margen" para 16 GB. Para 16k de contexto (valor usado en el ejemplo de llama-server) hará falta más VRAM o cuantizar el KV cache.
- GPU recomendadas: no se especifican modelos concretos. Por tamaño, encaja en GPUs de 16 GB (por ejemplo, RTX 4080/4090 de 16/24 GB) y en GPUs de datacenter (A100 40/80 GB, H100) con holgura. La variante NVFP4 requiere GPU Blackwell según el autor.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con contexto moderado; Q4_K_M (17,0 GB) no cabe en 16 GB según el autor.
- Opciones de despliegue: llama.cpp (nightly b12374 o superior) con `--spec-type draft-mtp --spec-draft-n-max 3`; vLLM para las variantes BF16, FP8 y NVFP4; el backend bei-leng/rewrite para la capa de aplicación.
- Latencia y throughput: no se publican tokens por segundo. Como referencia, en la comparativa de seis prompts el IQ4_XS tardó 41 s de media frente a 71 s de FP8, con la decodificación especulativa activada y KV cache en bf16. No hay datos de latencia para Q3_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-27b-q3km (este) | 27,3B | no disponible (ejemplo a 16k) | Reescritura de novela china, GGUF Q3_K_M, 13,7 GB | Apache 2.0 | Hugging Face (aikexue170) |
| rewrite3-27b-iq4xs | 27,3B | no disponible | Misma familia, GGUF IQ4_XS, 14,4 GB, medido con JEV 0,0982 | Apache 2.0 | Hugging Face (beileng) y ModelScope |
| rewrite3-27b-fp8 | 27,3B | no disponible | Misma familia, FP8 W8A8, 35,9 GB, mejor JEV medido (0,0966) | Apache 2.0 | Hugging Face (beileng) y ModelScope |
| Qwen/Qwen3.8-27B | 27,3B | no disponible | Modelo base generalista en chino | Apache 2.0 (según el repositorio derivado) | Hugging Face |

La comparación más directa es con las otras cuantizaciones de la misma familia rewrite3-27B: Q3_K_M es la más pequeña del conjunto publicado (13,7 GB), por debajo de IQ4_XS (14,4 GB) y muy lejos de FP8 (35,9 GB) y BF16 (54,7 GB), pero a costa de no tener métricas JEV publicadas todavía. Frente al modelo base Qwen/Qwen3.8-27B, la diferencia es de especialización: rewrite3 añade el ajuste para reescritura, el modo de razonamiento específico y la cabeza MTP. No se dispone de comparativas con otros modelos de reescritura de terceros.

## Limitaciones y advertencias

- Solo soporta chino (`zh`); no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La cuantización Q3_K_M no ha sido evaluada con el conjunto de referencia del autor; se desconoce su degradación de calidad frente a IQ4_XS o FP8.
- Riesgo de "alargar" el texto: el autor señala que el modelo a veces "añade material para compensar longitud" (muestras demasiado largas), y recomienda fijar la longitud en el prompt si es un problema.
- Riesgo de copia literal del original: aunque la restricción del proyecto es no superar 15 caracteres consecutivos copiados, en la comparativa publicada la copia máxima medida llega a 25–31 caracteres en IQ4_XS y FP8, por lo que la restricción no es absoluta.
- Dependencia de un backend y de un prompt de sistema concretos: el autor advierte de que cada versión del modelo requiere su propio prompt de sistema y que el backend bei-leng/rewrite está pensado para esta familia.
- Requiere llama.cpp nightly b12374 o superior para aprovechar la cabeza MTP; versiones anteriores no la usarán.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.8-27B, ya que la ficha no detalla términos adicionales.
- Sesgos: no se documentan sesgos específicos; al estar entrenado sobre novelas web chinas, es previsible que herede sesgos y convenciones de ese corpus.
- El repositorio tiene 564 descargas y 0 likes en el momento de la consulta, y la model card está parcialmente truncada en la información disponible (la tabla de versiones se corta en la fila de Q3_K_M).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aikexue170/rewrite3-27b-q3km
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Variante BF16: https://huggingface.co/beileng/rewrite3-27b-bf16
- Variante Q8_0: https://huggingface.co/beileng/rewrite3-27b-q8_0
- Variante FP8: https://huggingface.co/beileng/rewrite3-27b-fp8
- Variante NVFP4: https://huggingface.co/beileng/rewrite3-27b-nvfp4
- Variante IQ4_XS: https://huggingface.co/beileng/rewrite3-27b-iq4xs
- Variante Q4_K_M: https://huggingface.co/beileng/rewrite3-27b-q4km
- Variante Q3_K_M (autor original): https://huggingface.co/beileng/rewrite3-27b-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
