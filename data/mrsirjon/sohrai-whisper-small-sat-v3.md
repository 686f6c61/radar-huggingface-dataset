# mrsirjon/sohrai-whisper-small-sat-v3

## Resumen

Sohr.ai Whisper small para sánscrito santali (Ol Chiki) v3 es un ajuste fino del modelo openai/whisper-small (241,7 millones de parámetros) desarrollado por mrsirjon (Sirjon Murmu) para el reconocimiento automático del habla en santali, una lengua austroasiática de la familia munda hablada por unos 7,6 millones de personas en India, Bangladés y Nepal, y escrita principalmente en el alfabeto Ol Chiki. El modelo resuelve un problema de baja disponibilidad de recursos: el santali está catalogado como lengua de bajos recursos y los sistemas ASR comerciales apenas lo cubren, por lo que este ajuste ofrece transcripción directa al alfabeto Ol Chiki a partir de audio.

La relevancia del modelo es doble. Por un lado, es un ajuste fino de un Whisper small que alcanza un WER del 30,6 % en un conjunto de test de 6.460 clips con 30 hablantes nunca vistos en entrenamiento, un rendimiento razonable para una lengua de bajos recursos con un modelo de solo 244 millones de parámetros. Por otro lado, su eficiencia computacional es notable: un RTF de 0,014 en una GPU de 24 GB, aproximadamente siete veces más rápido que whisper-large-v3, lo que permite desplegarlo en servidores con CPU usando faster-whisper en int8.

El modelo se distribuye con licencia MIT, lo que facilita su uso comercial y su integración en productos de terceros. Se entrena sobre IndicVoices Santali (312 horas), IndicTTS Santali (16 horas) y Rasa Santali (44 horas), con separación estricta de hablantes entre train, dev y test. Es la tercera iteración (v3) de una familia de ajustes del autor, que también incluye una variante sobre whisper-large-v3 con mayor precisión (27,8 % de WER en test).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small de OpenAI) |
| Parámetros totales | 241.734.912 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (arquitectura Whisper) |
| Tipos de cuantización | int8 (soportado vía faster-whisper), fp16, fp32; safetensors en fp32/fp16 |
| Idiomas soportados | Santali (código ISO `sat`), transcrito en escritura Ol Chiki; se usa el token de idioma bengalí (`bengali`) como prompt |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (fine-tuning) de openai/whisper-small, un transformer encoder-decoder con 244 millones de parámetros y una ventana de entrada de 30 segundos de audio mel-espectrograma. Whisper emplea un token de idioma y un token de tarea (`transcribe` o `translate`) como prefijo de decodificación; en este caso, el autor indica que se debe usar el token de idioma `bengali` como prompt, ya que el santali no dispone de token propio en el vocabulario original de Whisper. La salida se genera en escritura Ol Chiki.

El entrenamiento parte de la versión v2 del mismo ajuste y continúa durante una época adicional incorporando el corpus Rasa Santali. Se usa AdamW con una tasa de aprendizaje de 5e-6 (la mitad de la de v2), batch efectivo de 64 y SpecAugment como aumento de datos. El checkpoint final se selecciona por el mejor WER en el conjunto de desarrollo. Los datos de entrenamiento combinan IndicVoices Santali (312 horas), IndicTTS Santali (16 horas) y Rasa Santali studio speech (44 horas), con la garantía de que train, dev y test no comparten hablantes. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado.

## Capacidades

- Reconocimiento automático del habla (ASR) en santali con salida en escritura Ol Chiki.
- Transcripción de audio de hasta 30 segundos por segmento (ventana nativa de Whisper); para audio más largo requiere segmentación previa.
- Manejo de audio en distintos dominios acústicos: habla de corpus (IndicVoices), habla sintética (IndicTTS) y habla de estudio (Rasa).
- Inferencia eficiente en CPU mediante faster-whisper con cuantización int8.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta visión, audio de entrada más allá de la transcripción, ni generación de texto libre.
- Capacidad multilingüe limitada al santali; el token de idioma bengalí se usa solo como prompt y no implica traducción al bengalí.

## Casos de uso

- Transcripción de archivos de audio de corpus lingüísticos: el modelo puede procesar grabaciones de campo en santali y generar transcripciones en Ol Chiki para proyectos de documentación y preservación lingüística, gracias a su entrenamiento sobre IndicVoices y a su WER del 30,6 % en hablantes no vistos.
- Subtitulado de vídeo y audio en santali: integrado en un pipeline de segmentación con detección de actividad de voz (VAD), el modelo permite generar subtítulos para contenido audiovisual en esta lengua, con un RTF de 0,014 que hace viable el procesamiento por lotes en una GPU de 24 GB.
- Atención al cliente y servicios públicos en zonas santalíes: despliegue en servidores con CPU usando faster-whisper int8 para transcribir llamadas o mensajes de voz en santali y derivarlos a un sistema de gestión, aprovechando que el modelo cabe en hardware modesto.
- Investigación lingüística y estudios de tokenización: el modelo sirve como base para analizar el comportamiento de Whisper sobre una lengua de bajos recursos y escritura no latina, tal como documenta el autor en su repositorio de benchmark.
- Accesibilidad para hablantes de santali: transcripción en tiempo casi real de audio a texto en Ol Chiki para personas con discapacidad auditiva o para la creación de actas y notas de reuniones en esta lengua.
- Evaluación comparativa de ASR de bajos recursos: el modelo puede usarse como referencia (baseline) en experimentos que comparen arquitecturas (Whisper, IndicConformer, SraVaani) sobre santali, dado que el autor publica intervalos de confianza y métricas CER/WER reproducibles.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, con WER/CER en porcentaje y vista de texto `norm+spelling-v1`, intervalos del 95 % obtenidos por bootstrap a nivel de hablante:

| Conjunto | WER [IC 95 %] | CER |
|---|---|---|
| `test` (6.460 clips, 30 hablantes no vistos) | 30,6 [27,6; 33,9] | 10,2 |
| `valid_seen` (validación oficial de IndicVoices, 2.304 clips) | 32,8 [30,9; 34,6] | 11,3 |
| `rasa_test` (habla de estudio) | 29,0 | No disponible |

Comparativa con otros sistemas sobre los mismos clips, según la model card (test / valid_seen):

| Modelo | WER test | WER valid_seen |
|---|---|---|
| sohrai-whisper-small-sat-v3 | 30,6 | 32,8 |
| sohrai-whisper-large-v3-sat-v1 | 27,8 | No disponible |
| IndicConformer 600M | 22,8 | 28,0 |
| SraVaani-1.0 | 25,4 | 30,3 |

Velocidad: RTF de 0,014 en una GPU de 24 GB (segundos de GPU por segundo de audio), aproximadamente siete veces más rápido que whisper-large-v3. El autor advierte de una posible contaminación en la comparativa con IndicConformer y SraVaani, documentada en su repositorio de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,5 GB de pesos más overhead de activaciones y decodificación, en torno a 1-2 GB en total; en int8 vía faster-whisper, menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el autor cita una GPU de 24 GB (por ejemplo, RTX 3090/4090 o A10G) para el RTF de 0,014. En A100/H100 el rendimiento será mayor, pero el modelo no requiere ese hardware.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso GPUs integradas con suficiente memoria compartida).
- Despliegue: transformers pipeline, faster-whisper (int8 en CPU), llama.cpp no aplica (no es un modelo de texto), Whisper de OpenAI, servidores compatibles con la API de Whisper. El autor menciona explícitamente faster-whisper int8 para CPU.
- Latencia y throughput: RTF de 0,014 en GPU de 24 GB, es decir, aproximadamente 71 segundos de audio procesados por segundo de GPU. En CPU con int8 el RTF será mayor, pero el modelo sigue siendo viable para procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER test (santali) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sohrai-whisper-small-sat-v3 | 244 M | 30 s por segmento | 30,6 | MIT | Hugging Face |
| sohrai-whisper-large-v3-sat-v1 | 1.550 M (aprox.) | 30 s por segmento | 27,8 | No disponible en la información | Hugging Face |
| IndicConformer 600M | 600 M | No disponible | 22,8 | No disponible en la información | No disponible en la información |
| SraVaani-1.0 | No disponible | No disponible | 25,4 | No disponible en la información | No disponible en la información |

El modelo small sacrifica unos 3 puntos de WER frente a la variante large-v3 del mismo autor a cambio de un modelo siete veces más rápido y mucho más ligero, lo que lo hace adecuado para despliegue en CPU y en entornos con recursos limitados. IndicConformer y SraVaani obtienen mejor WER en test, aunque el autor advierte de una posible contaminación en esa comparación y de que no se dispone de sus licencias en la información consultada.

## Limitaciones y advertencias

- El modelo es más débil en habla conversacional y en palabras ausentes del texto de entrenamiento; el WER del 30,6 % en test implica que aproximadamente una de cada tres palabras se transcribe incorrectamente en condiciones no vistas.
- La puntuación de `rasa_test` (29,0 % de WER) es en dominio: las mismas voces de estudio están presentes en el entrenamiento, por lo que no constituye evidencia de generalización a hablantes nuevos.
- Whisper puede producir texto repetido ante silencios o clips largos; se recomienda usar detección de actividad de voz (VAD) y segmentar el audio largo en fragmentos de hasta 30 segundos.
- El modelo requiere el token de idioma `bengali` como prompt, lo que puede inducir sesgos hacia fonética o vocabulario bengalí en casos ambiguos.
- Licencia MIT: permite uso comercial, pero el autor pide citar también IndicVoices, Rasa (AI4Bharat) y Whisper (Radford et al., 2023), cuyas licencias de datos pueden imponer condiciones adicionales al uso de los corpus originales.
- Riesgo de alucinación inherente a los modelos Whisper: pueden generar texto plausible no presente en el audio, especialmente con ruido o audio de baja calidad.
- Cobertura limitada a un único idioma (santali) y a una única escritura (Ol Chiki); no traduce ni transcribe otras lenguas.
- El repositorio tiene un tamaño de 1,0 GB y solo 23 descargas en el momento de la consulta, lo que indica una validación comunitaria todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrsirjon/sohrai-whisper-small-sat-v3
- Repositorio de código, benchmark y análisis: https://github.com/mrsirjon/sohrai
- Benchmark detallado: https://github.com/mrsirjon/sohrai/tree/main/results/benchmark
- Modelo base: https://huggingface.co/openai/whisper-small
- Variante large-v3 del mismo autor: https://huggingface.co/mrsirjon/sohrai-whisper-large-v3-sat-v1
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Paper de Whisper (Radford et al., 2023): https://arxiv.org/abs/2212.04356
