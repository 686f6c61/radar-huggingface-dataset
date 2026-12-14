# jinhwan000/cohere-transcribe-2.0-ov

## Resumen

`cohere-transcribe-2.0-ov` es una exportación a OpenVINO IR del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0`, de 2B parámetros, publicada por el usuario `jinhwan000`. El modelo original lo desarrolla Cohere Labs y aquí se redistribuye como artefacto listo para inferencia en hardware Intel (CPU y GPU Arc), sin pasar por ONNX: la conversión se hace directamente desde los módulos de PyTorch con `openvino.convert_model`.

El artefacto resuelve un problema muy concreto para quien despliega ASR en producción sobre Intel: ofrece grafos IR optimizados con variantes en fp16, fp32 e INT8, además de una variante con cabecera de marcas de tiempo a nivel de palabra (`fp32_align`). No incluye `generate` en el grafo: el IR contiene el encoder y un paso de decoder, y el bucle greedy, el procesado log-mel, el troceado a 35 s y la decodificación de tokens se ejecutan en el host con el processor de transformers (`CohereAsrV2Processor`, transformers ≥ 5.27).

Es relevante ahora porque permite ejecutar un ASR multilingüe de 2B parámetros en una GPU de consumo (Intel Arc B580 de 12 GB) con latencias medianas de 60-71 ms y un RTF de 0,040-0,045, algo que con el checkpoint PyTorch original resulta más costoso de desplegar en ese hardware. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decoder transformer de 8 capas con cross-attention; exportado a OpenVINO IR |
| Parametros totales | 2B (según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio en trozos de 35 s; encoder con 1.024 posiciones RoPE; decoder con 1.024 posiciones RoPE |
| Tipos de cuantizacion | fp16, fp32, INT8_ASYM (NNCF `compress_weights`, solo MatMul + Embedding) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`) por carpeta: `fp16/`, `fp32/`, `int8/`, `fp32_align/` |
| Vocabulario del decoder | 16.384 tokens |
| Dimension del encoder | 1.280 (salida `last_hidden_state`), 48 capas FastConformer, subsampling 8x |
| Cabezas de atencion | encoder 8 (cross-KV), decoder 4 (self-attention), head_dim 128 |
| Tamano del repo | 4,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un encoder FastConformer de 48 capas que recibe log-mel normalizados de 128 bandas `(B, T, 128)` y produce una secuencia submuestreada 8x `(B, S, 1280)`. El encoder emite además la K/V de cross-attention para las 8 capas del decoder, precalculada una sola vez. El decoder es un transformer de 8 capas que se ejecuta paso a paso con K/V de self-attention explícitas como entradas y salidas (sin estado interno), lo que facilita el bucle greedy en el host.

La exportación incorpora dos decisiones técnicas reseñables. Primero, las tablas cos/sin de RoPE (1.024 posiciones para encoder y decoder) están horneadas en fp32 para evitar que el redondeo de ángulos en f16 se convierta en error de fase. Segundo, el encoder construye su máscara de longitud sin división entera: el módulo original calcula `(L - 1) // 2 + 1` tras cada convolución stride-2, y en el plugin de CPU de OpenVINO 2026.5.1 esa cadena `Divide` + `Floor` se redondea en lugar de truncar, marcando como válido un frame de padding y alterando la decodificación en algunas entradas. La exportación sustituye esa expresión por `stride^k · j < L`.

No hay información en la model card sobre el dataset de entrenamiento, número de tokens, composición de datos ni si hubo RLHF o DPO. La variante `fp32_align` añade una cabecera de marcas de tiempo a nivel de palabra (`align.xml`) que toma `hidden_9` y `hidden_25` del encoder y emite logits CTC y de frontera de palabra; el alineamiento forzado y el refinamiento quedan en el host.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Transcripción con detección de idioma mediante el prompt del processor.
- Marcas de tiempo a nivel de palabra en la variante `fp32_align` (logits CTC y de frontera de palabra).
- Procesado de audio en trozos de 35 s con el processor `CohereAsrV2Processor`.
- Decodificación greedy completa en un script de unas 100 líneas (`example.py`).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking; es un modelo exclusivamente ASR.
- No se documenta soporte de visión ni audio más allá del propio pipeline ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en servidores Intel Xeon sin GPU: la variante fp32 en CPU reproduce las transcripciones de referencia del repositorio original, con un coste de memoria de 8,1 GB de pesos.
- Subtitulado automático con marcas de tiempo: la variante `fp32_align` emite logits de alineamiento CTC que permiten generar subtítulos sincronizados a nivel de palabra.
- Atención al cliente y análisis de llamadas multilingüe: los 14 idiomas cubiertos permiten transcribir conversaciones en centros de soporte sin cambiar de modelo.
- Despliegue en estaciones de trabajo con GPU Intel Arc B580 (12 GB): con dos buckets estáticos (1024 y 3520 frames) se obtiene un RTF de 0,040 y una latencia mediana de 66 ms, adecuado para transcripción casi en tiempo real.
- Pipelines de VAD + ASR en producción: el padding a longitudes de bucket (128, 320, 640, 1024, 2048, 3008, 3520 frames) evita la recompilación de formas dinámicas, que cuesta 0,34-0,45 s por longitud nueva en la Arc B580.
- Procesado por lotes de archivos de audio en CPU: la variante INT8 reduce el peso a 2.045 MB, útil cuando la memoria es la restricción, asumiendo que altera algunas transcripciones.
- Investigación en ASR sobre hardware Intel: el IR es independiente de la máquina que lo generó, lo que facilita reproducir experimentos en clústeres heterogéneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (WER, MMLU, etc.) en la información disponible. La model card sí incluye medidas de rendimiento de inferencia en una Intel Arc B580 (12 GB) con OpenVINO 2026.5.1, en f16:

| Esquema (f16, Arc B580) | VRAM dedicada | RTF | Latencia mediana |
|---|---|---|---|
| Padded, un modelo dinámico alimentado solo con longitudes de bucket | 5,0-5,4 GB | 0,045 | 71 ms |
| Estático, 2 buckets (1024, 3520) | 9,1-9,4 GB | 0,040 | 66 ms |
| Estático, 3 buckets (320, 1024, 3520) | 11,7-11,8 GB (al límite) | 0,053 | 60 ms |
| Estático, 1 bucket (3520) | 4,5-4,8 GB | 0,088 | 147 ms |
| Dinámico | 4,3-5,0 GB | 0,052 en segunda pasada (primera pasada 7,0 s para 78 s de audio) | 86 ms |
| Padded con `INFERENCE_PRECISION_HINT=f32` | 10,0 GB | 0,059 | 93 ms |

Las cifras de RTF y latencia corresponden a clips cortos en coreano según el fragmento disponible de la model card. La conversión del modelo requiere unos 15 GB de commit y 9,5 GB de RSS pico, y tarda aproximadamente 35 s.

## Requisitos de hardware

- VRAM estimada: 4,3-5,4 GB en f16 con modelo dinámico o un bucket; 9,1-9,4 GB con dos buckets estáticos; hasta 11,8 GB con tres buckets. En fp32, 8,1 GB de pesos y 10,0 GB con padding.
- GPU validadas: Intel Arc B580 (12 GB). No se documentan pruebas en A100, H100 ni RTX 4090.
- CPU: validado en CPU con fp32; el plugin de CPU de OpenVINO 2026.5.1 presenta el problema de redondeo de máscara descrito, ya corregido en esta exportación.
- Cabe en GPU de consumo Intel Arc; en tarjetas de 12 GB conviene elegir entre dos buckets estáticos o un modelo dinámico, porque cada modelo compilado estáticamente guarda su propia copia de los pesos (4,3-4,6 GB por bucket de encoder en f16).
- Opciones de despliegue: OpenVINO Runtime con `openvino.convert_model` y transformers ≥ 5.27 para el processor; no es una exportación de optimum-intel ni de OpenVINO GenAI. Dependencias: `openvino`, `transformers`, `torch`, `soundfile`.
- Latencia y throughput: RTF de 0,040-0,088 y latencias medianas de 60-147 ms según el esquema; primera pasada del modelo dinámico de 7,0 s para 78 s de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / troceado | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-ov (este) | 2B | audio en trozos de 35 s | 14 | apache-2.0 | OpenVINO IR |
| CohereLabs/cohere-transcribe-2.0 | 2B | audio en trozos de 35 s | 14 | no disponible en la información | PyTorch |
| cohere-transcribe-2.0-nano-ov | no disponible (versión nano) | no disponible | no disponible | no disponible | OpenVINO IR |

No se dispone de datos de benchmarks que permitan comparar la precisión de transcripción con modelos alternativos de la misma categoría. La comparación con el modelo base se limita al formato y al rendimiento en hardware Intel.

## Limitaciones y advertencias

- La variante INT8 (2.045 MB) altera algunas transcripciones respecto a fp32; la propia model card lo advierte. No es apta cuando se exige paridad con la referencia.
- En GPU no se deben alimentar longitudes arbitrarias: cada longitud nueva cuesta 0,34-0,45 s de recompilación en la Arc B580. Es obligatorio hacer padding a longitudes de bucket.
- Cada modelo compilado estáticamente duplica los pesos en VRAM (4,3-4,6 GB por bucket de encoder en f16), lo que limita el número de buckets en tarjetas de 12 GB.
- El grafo no incluye `generate`: el bucle greedy, el procesado log-mel, el troceado y la decodificación son responsabilidad del host, lo que añade latencia y complejidad de integración.
- El audio se procesa en trozos de 35 s; no se documenta comportamiento con audio más largo sin trocear.
- No hay información sobre sesgos, tasas de alucinación ni calidad por idioma; la cobertura de 14 idiomas no implica rendimiento homogéneo.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del checkpoint original de Cohere Labs.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- El problema de redondeo de máscara en el plugin de CPU afecta a exportaciones propias del módulo original; si se reexporta por cuenta propia, hay que verificar este punto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinhwan000/cohere-transcribe-2.0-ov
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Versión nano: https://huggingface.co/jinhwan000/cohere-transcribe-2.0-nano-ov
- Script de ejemplo: `example.py` incluido en el repositorio del modelo
- OpenVINO: https://docs.openvino.ai
- Transformers (processor `CohereAsrV2Processor`): https://huggingface.co/docs/transformers
