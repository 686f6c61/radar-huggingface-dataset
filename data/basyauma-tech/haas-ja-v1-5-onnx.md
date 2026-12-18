# basyauma-tech/Haas-ja-v1.5-onnx

## Resumen

Haas-ja-v1.5-onnx es una conversión no oficial a formato ONNX del modelo de reconocimiento automático de habla en japonés Haas-ja-v1.5, desarrollado originalmente por Third Intelligence y convertido por 合同会社馬車馬テクノロジーズ (basyauma-tech). El modelo está diseñado para transcripción offline de audio japonés en CPU mediante ONNX Runtime, sin necesidad de GPU.

La arquitectura subyacente es FastConformer con decodificación TDT (Token-and-Duration Transducer), un enfoque de ASR que combina la eficiencia de los transductores con la capacidad de modelar duraciones variables por token. La conversión ofrece dos variantes: fp32 (2.492,02 MB) e int8 con cuantización dinámica (627,72 MB), con tasas de error de caracteres (CER) en FLEURS de 3,32% y 3,63% respectivamente.

Su relevancia radica en que permite desplegar un ASR japonés de alta precisión en entornos sin GPU, con un consumo de memoria de 1,42 GB en int8 y velocidades de 74-80 RTFx en CPU Apple M5 Max, lo que lo hace apto para transcripción por lotes y aplicaciones de borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificación TDT (Token-and-Duration Transducer) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 (bf16 original convertido a float32) e int8 (cuantización dinámica de ONNX Runtime en encoder y decoder) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, decoders, `preprocessor.npz`, `tokenizer.model`) |
| Tamaño del repositorio | 3,1 GB |
| Variantes disponibles | fp32 (2.492,02 MB) e int8 (627,72 MB) |
| Librería | ONNX / ONNX Runtime |
| Modelo base | third-intelligence/Haas-ja-v1.5 |

## Arquitectura y entrenamiento

El modelo original Haas-ja-v1.5 emplea una arquitectura FastConformer, una variante optimizada del Conformer que reduce la complejidad computacional mediante downsampling de secuencias, combinada con un decodificador TDT (Token-and-Duration Transducer). TDT es una extensión de RNN-T que predice conjuntamente el token emitido y su duración, lo que permite saltar múltiples frames en una sola predicción y acelera la decodificación frente a los transductores clásicos.

La conversión a ONNX mantiene la fidelidad funcional del modelo original: según la model card, las transcripciones del fp32 coincidieron en 800 de 800 casos con la implementación oficial (Haas-ASR, NeMo, CPU, float32) sobre los primeros 200 ejemplos de FLEURS y JVNV en ambos estilos de salida. La variante int8 aplica cuantización dinámica de ONNX Runtime al encoder y al decoder, con una degradación de 0,32 puntos porcentuales de CER en FLEURS respecto a fp32. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático de habla en japonés con transcripción offline.
- Dos estilos de transcripción configurables mediante `--mode`: `verbatim` (incluye vacilaciones y correcciones del hablante) e `intended` (elimina esas disfluencias).
- Salida con marcas de tiempo por token mediante `--json --timestamps`.
- Ejecución en CPU con ONNX Runtime, sin requerir GPU.
- Procesamiento por lotes con throughput medido de 74-80 RTFx.
- Soporte de cuantización int8 para reducir el consumo de memoria a 1,42 GB.
- No dispone de capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en japonés: el modelo procesa audio a 74-80 veces la velocidad real en CPU, lo que permite transcribir una hora de audio en menos de un minuto en un Apple M5 Max con 4-12 hilos.
- Subtitulado y generación de actas: la salida con marcas de tiempo por token (`--json --timestamps`) facilita la alineación con vídeo y la creación de subtítulos sincronizados.
- Atención al cliente con grabaciones: el modo `intended` elimina vacilaciones y repeticiones, produciendo transcripciones limpias aptas para análisis de calidad o búsqueda en bases de conocimiento.
- Investigación lingüística y análisis de corpus orales: el modo `verbatim` conserva las disfluencias, útil para estudios de habla espontánea y análisis de patrones conversacionales.
- Despliegue en dispositivos de borde sin GPU: la variante int8 (627,72 MB, 1,42 GB de RSS pico) cabe en equipos con recursos limitados y permite transcripción local sin enviar audio a la nube.
- Pipelines de accesibilidad: integración en aplicaciones de transcripción en tiempo real o diferida para personas con discapacidad auditiva, aprovechando la ejecución en CPU para no competir con otros procesos que usen GPU.
- Archivado y digitalización de contenido audiovisual japonés: procesamiento por lotes de grandes volúmenes de audio con bajo coste de infraestructura al no requerir aceleradores.

## Benchmarks y rendimiento

Evaluación con asr-ja-bench v1.1 sobre FLEURS (650 enunciados japoneses) y JVNV (1.375 enunciados), decodificación greedy con batch 1 y modo `verbatim`, puntuado con jacer 1.2.0:

| Formato | Dataset | Errores / caracteres de referencia | strict CER | flex CER | kana CER | strict CER v1.0 |
|---|---|---:|---:|---:|---:|---:|
| ONNX fp32 | FLEURS | 1.084 / 32.668 | 3,32% | 2,66% | 2,24% | 3,69% |
| ONNX fp32 | JVNV | 2.018 / 48.475 | 4,16% | 2,95% | 2,20% | 4,52% |
| ONNX int8 | FLEURS | 1.187 / 32.668 | 3,63% | 2,99% | 2,48% | 4,05% |
| ONNX int8 | JVNV | 2.100 / 48.475 | 4,33% | 3,12% | 2,37% | 4,43% |

Comparación de estilos de salida (`verbatim` vs `intended`):

| Formato | Dataset | `verbatim` | `intended` |
|---|---|---:|---:|
| ONNX fp32 | FLEURS | 3,32% | 3,28% |
| ONNX fp32 | JVNV | 4,16% | 4,36% |
| ONNX int8 | FLEURS | 3,63% | 3,65% |
| ONNX int8 | JVNV | 4,33% | 4,50% |

Rendimiento y memoria medidos en Apple M5 Max (128 GB), macOS 27.2, Python 3.12.15, ONNX Runtime 1.31.1, sobre los 647 enunciados restantes de FLEURS (8.473,62 segundos de audio):

| Formato | Hilos | RTFx total | RTFx mediana | RSS pico |
|---|---:|---:|---:|---:|
| ONNX fp32 | 4 | 74,8 | 74,8 | 3,21 GB |
| ONNX fp32 | 12 | 57,9 | 58,6 | 3,24 GB |
| ONNX int8 | 4 | 74,4 | 75,4 | 1,42 GB |
| ONNX int8 | 12 | 79,7 | 79,6 | 1,46 GB |

## Requisitos de hardware

- VRAM estimada: no aplica en el caso base, ya que el modelo está diseñado para ejecución en CPU. El consumo de memoria RAM es de 3,21-3,24 GB en fp32 y 1,42-1,46 GB en int8 (RSS pico medido).
- GPU recomendadas: no disponible; el modelo está optimizado para CPU con ONNX Runtime. No se han publicado mediciones en GPU.
- Cabe en consumer GPU: no aplica como requisito, pero por tamaño (627 MB en int8) podría cargarse en cualquier GPU con más de 1 GB de VRAM si se usara un backend compatible con ONNX.
- Opciones de despliegue: ONNX Runtime (CPU), con el paquete `haas-ja-local[onnx]` instalable desde el repositorio de GitHub del autor. Requiere Python 3.12 y Git.
- Latencia y throughput: 74,8 RTFx en fp32 con 4 hilos y 79,7 RTFx en int8 con 12 hilos (Apple M5 Max). El fp32 rinde mejor con 4 hilos que con 12; el int8 escala mejor con más hilos. Los resultados en int8 pueden variar según el conjunto de instrucciones de la CPU.
- Entorno recomendado: Linux o macOS con CPU compatible con ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | FLEURS CER | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Haas-ja-v1.5-onnx fp32 | ONNX | 2.492,02 MB | 3,32% | Apache 2.0 | Hugging Face (basyauma-tech) |
| Haas-ja-v1.5-onnx int8 | ONNX | 627,72 MB | 3,63% | Apache 2.0 | Hugging Face (basyauma-tech) |
| Haas-ja-v1.5-mlx bf16 | MLX | 1.232,12 MB | 3,32% | Apache 2.0 | Hugging Face (basyauma-tech) |
| Haas-ja-v1.5-mlx 8bit | MLX | 728,18 MB | 3,37% | Apache 2.0 | Hugging Face (basyauma-tech) |
| Haas-ja-v1.5-lite | no disponible | menor que las anteriores | no disponible (condiciones distintas) | Apache 2.0 | Hugging Face (basyauma-tech) |

Las variantes MLX están orientadas a Apple Silicon con el framework MLX, mientras que las ONNX están orientadas a CPU con ONNX Runtime. La variante lite reduce aún más el tamaño, pero su evaluación emplea el WAV distribuido de Google FLEURS y beam width 6, por lo que no es directamente comparable con la tabla anterior. No se dispone de comparación con modelos ASR japoneses de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no está entrenado para otros idiomas.
- Es una conversión no oficial: el autor original del modelo es Third Intelligence, y basyauma-tech solo realiza la conversión a ONNX.
- La cuantización int8 degrada la precisión en 0,32 puntos de CER en FLEURS respecto a fp32 (3,63% frente a 3,32%).
- El rendimiento en int8 depende del conjunto de instrucciones de la CPU; los resultados pueden variar entre procesadores.
- Las mediciones de velocidad se realizaron únicamente en Apple M5 Max; no hay datos de rendimiento en CPUs x86 ni en GPUs.
- La conversión de JVNV a 16 kHz se hizo con FFmpeg 9.0.2 en lugar de la versión 7.1 especificada por el benchmark, lo que puede introducir diferencias menores en la forma de onda.
- Los valores publicados del modelo original corresponden a asr-ja-bench v2.0 y no son directamente comparables con los de esta ficha (v1.1).
- Riesgo de alucinación en segmentos de audio con ruido, silencios largos o habla solapada: no se han publicado análisis específicos de este fenómeno.
- No se han publicado datos sobre sesgos del modelo ni sobre su comportamiento en variedades dialectales del japonés.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversión no oficial conviene verificar los términos del modelo base original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-onnx
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Variante MLX bf16: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx
- Variante MLX 8bit: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx-8bit
- Variante lite: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-lite
- Repositorio de inferencia: https://github.com/basyauma-tech/haas-ja-local
- Documentación de verificación: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-12-18-haas-ja-v1.5.md
- Dataset de evaluación asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Evaluación onnx-fp32: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-onnx/blob/main/evaluation/onnx-fp32.json
- Evaluación onnx-int8: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-onnx/blob/main/evaluation/onnx-int8.json
