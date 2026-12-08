# kaptionai/cohere-transcribe-2-web

## Resumen

Cohere Transcribe 2.0 Web es una exportación ONNX del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 (2B parámetros) de Cohere / Cohere Labs, realizada por Kaption para su ejecución en navegador mediante ONNX Runtime Web con aceleración WebGPU. El modelo original es un sistema ASR multilingüe (14 idiomas) con licencia Apache 2.0, y esta versión lo reempaqueta en dos variantes cuantizadas a 4 bits (`q4/` y `q4g/`) con un contrato de grafo específico pensado para inferencia en cliente.

La relevancia de esta ficha radica en que demuestra un patrón de despliegue poco habitual: transcripción de audio de hasta 35 segundos por pasada directamente en el navegador, sin servidor, con un peso total de repositorio de 1,5 GB y archivos individuales por debajo de 2 GiB. Kaption lo publica como alojamiento de investigación para su evaluación ASR on-device; ninguna versión pública de su producto descarga todavía estos archivos.

Se trata de una conversión, no de un modelo nuevo: la autoría intelectual del modelo base corresponde a Cohere / Cohere Labs, y Kaption declara explícitamente que no está avalado por Cohere. La exportación elimina las cabezas de marcas de tiempo por palabra y aplica cuantización de pesos a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ASR); 8 capas de decoder, 4 cabezas key/value, dimensión de cabeza 128 |
| Parametros totales | 2B (modelo base Cohere Transcribe 2.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de hasta 35 s por pasada; decoder limitado a 512 tokens de salida |
| Tipos de cuantizacion | 4 bits: `q4/` (pesos a 4 bits) y `q4g/` (`q4/` más embedding de tokens a 4 bits); existe export de 8 bits no alojado en el repo |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 (igual que el modelo base) |
| Formato de pesos | ONNX (ONNX Runtime Web, WebGPU); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de tipo transformer con 2B parámetros. La exportación de Kaption descompone la inferencia en dos grafos: `encoder.onnx`, que recibe las características log-mel (`input_features` float32 `[1, frames, 128]`) y devuelve las claves y valores de cross-attention de cada una de las 8 capas del decoder (`cross_key.{0..7}` y `cross_value.{0..7}`, float32 `[1, 8, positions, 128]`); y `decoder.onnx`, que implementa un paso de decodificación con caché key/value (`past_key.{0..7}` / `past_value.{0..7}`, float32 `[1, 4, past, 128]`) y produce `logits` float32 `[1, tokens, 16384]` junto con las claves y valores presentes para realimentar en el siguiente paso.

El frontend de características es el original del modelo: 16 kHz, 128 bins mel, n_fft 512, hop 160, preénfasis 0.97 y normalización por banda (definido en `processor_config.json`). La decodificación es greedy argmax sobre la última posición hasta el token EOS (id 3), con un máximo de 512 tokens, usando un prompt fijo definido en `cohere.json` (`[13764, 7, 4, 5, 221 (verbatim) o 222 (clean), token de idioma o 21 (idioma desconocido)]`). No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO; tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción de audio de hasta 35 segundos por pasada.
- Dos modos de salida seleccionables mediante el prompt: verbatim (token 221) y clean (token 222).
- Detección de idioma automática o forzado de idioma mediante token específico (21 para idioma desconocido).
- Decodificación greedy con caché key/value, adecuada para inferencia paso a paso en cliente.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU.
- No incluye cabezas de marcas de tiempo por palabra (eliminadas en la exportación).
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo thinking.

## Casos de uso

- Transcripción en el navegador sin servidor: el modelo procesa audio de hasta 35 s por pasada directamente en el cliente con WebGPU, lo que permite ofrecer dictado o subtitulado en aplicaciones web sin enviar audio a infraestructura propia y sin coste de inferencia en servidor.
- Evaluación on-device de calidad ASR: Kaption usa esta exportación como banco de pruebas para medir WER y comportamiento en clips multilingües (inglés, español, portugués) y en clips sin habla, comparando variantes de cuantización.
- Prototipos de subtitulado multilingüe: con 14 idiomas y detección automática, sirve para generar subtítulos en demos y herramientas internas donde el audio se segmenta en fragmentos de menos de 35 s.
- Aplicaciones de privacidad estricta: al ejecutarse en el dispositivo, el audio no abandona el navegador, lo que encaja en escenarios con requisitos de residencia de datos o sectores regulados.
- Investigación sobre cuantización extrema: las variantes `q4/` y `q4g/` permiten estudiar el impacto de pesos a 4 bits y de embeddings cuantizados en un ASR de 2B, con una diferencia de WER de 1,96 frente a 1,90 del export de 8 bits.
- Herramientas de accesibilidad offline-first: transcripción de notas de voz o reuniones cortas en aplicaciones web que funcionan sin conexión una vez cargados los archivos, siempre que el hardware lo permita.
- Integración en pipelines de evaluación ASR: el contrato de grafo explícito (entradas y salidas documentadas) facilita conectar la exportación a arneses de test automatizados con ONNX Runtime.

## Benchmarks y rendimiento

Mediciones de Kaption con ONNX Runtime en CPU, decodificación greedy, modo verbatim y detección automática de idioma, sobre 61 clips en inglés, español y portugués (WER con trato justo de números) y 36 clips sin habla:

| Variante | Tamano | WER | Salidas vacias (de 61) | Clips sin habla con texto |
|---|---:|---:|---:|---:|
| Export de 8 bits (no alojado) | 2.353 MB | 1,90 | no disponible | no disponible |
| `q4/` | 1.405 MB | 1,96 | no disponible | no disponible |
| `q4g/` | 1.349 MB | 1,96 | 0 | 0 |

Referencia comparativa de Kaption: el modelo Nano obtiene 5,36 en los mismos clips, con un ruido de aproximadamente ±0,4 puntos. En rendimiento de ejecución, Kaption midió en un portátil con Intel UHD 620 (WebGPU, Chrome) un RTF de 0,77 y un pico de memoria del navegador de 8,5 GB.

## Requisitos de hardware

- VRAM o memoria: el pico medido en navegador es de 8,5 GB en un Intel UHD 620; en GPU dedicada la memoria requerida será menor, pero no se dispone de cifras concretas.
- GPU recomendadas: no disponible en la información proporcionada; el requisito es soporte de WebGPU en el navegador.
- Compatibilidad con GPU de consumo: no confirmada; el RTF de 0,77 medido en gráfica integrada indica que el modelo funciona pero no es apto para máquinas pequeñas, según el propio autor.
- Opciones de despliegue: ONNX Runtime Web con WebGPU en navegador; también es posible ejecutarlo con ONNX Runtime nativo en CPU, que es el entorno usado para las mediciones de calidad.
- Latencia y throughput: RTF 0,77 en Intel UHD 620 con WebGPU (Chrome), es decir, aproximadamente 0,77 segundos de cómputo por segundo de audio en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Web (`q4/`, `q4g/`) | 2B | 35 s de audio por pasada | 14 | Apache 2.0 | ONNX (WebGPU) | WER 1,96 en 61 clips; export de Kaption |
| Cohere Transcribe 2.0 (base) | 2B | no disponible | 14 | Apache 2.0 | safetensors (presumible, no confirmado) | Modelo original de Cohere Labs; incluye cabezas de marcas de tiempo por palabra |
| Cohere Transcribe 2.0 Nano Web | no disponible | no disponible | no disponible | Apache 2.0 | ONNX (WebGPU) | WER 5,36 en los mismos 61 clips según Kaption; misma estructura de grafo |

No se dispone de datos de benchmarks del modelo base original en la información proporcionada, por lo que la comparación de rendimiento se limita a las mediciones de Kaption entre variantes.

## Limitaciones y advertencias

- Modelo de investigación: Kaption indica que ninguna versión pública de su producto descarga estos archivos todavía; no debe tratarse como un componente estable de producción.
- No apto para máquinas pequeñas: el pico de 8,5 GB de memoria en navegador y el RTF de 0,77 en gráfica integrada limitan su uso a equipos con WebGPU razonablemente capaz.
- Audio limitado a 35 segundos por pasada; los audios más largos requieren segmentación externa.
- Se han eliminado las cabezas de marcas de tiempo por palabra, por lo que no se pueden generar timestamps a nivel de palabra con esta exportación.
- La decodificación es greedy con un máximo de 512 tokens; no se documentan estrategias de muestreo alternativas.
- Riesgo de alucinación en clips sin habla: en la medición de Kaption, la variante `q4g/` produjo 0 salidas con texto en 36 clips sin habla, pero no se aportan datos equivalentes para `q4/` ni para el export de 8 bits.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero el aviso NOTICE obliga a declarar las modificaciones realizadas por Kaption; el modelo no está avalado por Cohere ni por Cohere Labs.
- Conversión no oficial: cualquier incidencia de calidad debe atribuirse a la exportación de Kaption, no al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaptionai/cohere-transcribe-2-web
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revisión concreta del modelo base usada en la conversión: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/48365bd792a8542f8a833ee468c261106a9dc80d
- Export Nano del mismo autor: https://huggingface.co/kaptionai/cohere-transcribe-2-nano-web
