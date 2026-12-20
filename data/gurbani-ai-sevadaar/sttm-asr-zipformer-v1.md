# Gurbani-AI-sevadaar/sttm-asr-zipformer-v1

## Resumen

sttm-asr-zipformer-v1 es un modelo de reconocimiento automático del habla (ASR) en streaming para Gurbani en escritura Gurmukhi, desarrollado por Gurbani-AI-sevadaar. Cubre tres dominios concretos: kirtan (canto devocional), sehaj path (lectura pausada de las escrituras) y nitnem (recitaciones diarias). El modelo está pensado para transcripción en directo: emite palabras mientras se reproduce el audio con menos de un segundo de latencia y está optimizado para ejecutarse en un teléfono.

Arquitectura Zipformer de tamano medio (65 millones de parametros) con cabeza RNN-T podada y cabeza auxiliar CTC, entrenada desde cero con icefall (k2-fsa). Es causal, con chunk de 32 frames (0,64 s) y contexto izquierdo de 256 frames. El vocabulario es de caracteres Gurmukhi individuales (62 caracteres, 66 tokens) en Unicode NFD, con nukta separada.

Su relevancia radica en que es uno de los pocos modelos ASR de Gurbani disenados explicitamente para streaming real, con pesos publicados en ONNX int8 (71 MB en total) que caben en movil, y con resultados comparados frente a modelos de la misma categoria que decodifican clips completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (medium), RNN-T podado con cabeza auxiliar CTC, causal |
| Parametros totales | 65 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana causal: chunk de 32 frames (0,64 s), contexto izquierdo de 256 frames |
| Tipos de cuantizacion | int8 (pesos de 8 bits en capas MatMul) y fp32 |
| Idiomas soportados | Punjabi (pa), en escritura Gurmukhi |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch state_dict (.pt), sentencepiece (.model) |
| Frecuencia de muestreo | 16 kHz mono, feature_dim 80 |
| Vocabulario | 62 caracteres Gurmukhi, 66 tokens, Unicode NFD |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer implementada en icefall (k2-fsa), con codificador causal que procesa chunks de 32 frames (0,64 s) y mantiene un contexto izquierdo de 256 frames. La cabeza de decodificacion es un RNN-T podado acompanado de una cabeza CTC auxiliar. El decodificador de streaming usa modified beam search con 4 haces y blank penalty de 1,0, sin modelo de lenguaje externo.

El entrenamiento se realizo desde cero con icefall sobre un conjunto de datasets propios y de terceros: gurbani-kirtan-v4-sgpc, gurbani-kirtan-v4-mixed, gurbani-kirtan-v3, gurbani-kirtan-v2, gurbani-sehaj-path-v3-pangati, gurbani-sehajpath-v2, gurbani-nitnem-bani-v4 y baniguru/speech_data_recordings. Los pesos publicados son la media de las epocas 12 a 15; los checkpoints por epoca estan disponibles en el repositorio gurbani-zipformer-v1-checkpoints. El blank penalty y el rango de epocas a promediar se seleccionaron sobre el split de desarrollo, y el conjunto de test se evaluo una sola vez.

## Capacidades

- Reconocimiento automatico del habla en streaming para Gurbani en Gurmukhi, con latencia inferior a 1 segundo.
- Transcripcion en tres dominios especificos: kirtan (canto), sehaj path (lectura pausada) y nitnem (recitaciones diarias).
- Decodificacion causal por chunks de 0,64 s, apta para alimentar audio en tiempo real desde microfono.
- Vocabulario a nivel de caracteres Gurmukhi (62 caracteres, 66 tokens) en Unicode NFD.
- Dos cabezas de decodificacion: RNN-T podada (principal) y CTC (auxiliar).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- No dispone de capacidades de vision, audio generativo ni modo de pensamiento (etiquetas think).

## Casos de uso

- Subtitulado en directo de sesiones de kirtan: el modelo procesa el audio en chunks de 0,64 s y emite texto Gurmukhi con menos de 1 s de retraso, adecuado para retransmisiones en directo donde no se puede esperar a decodificar el clip completo.
- Aplicacion movil de transcripcion de nitnem: los pesos int8 ocupan 71 MB en total y el modelo consume aproximadamente 35 ms de CPU por segundo de audio en un solo hilo, por lo que cabe y funciona en un telefono que comparte nucleos con la aplicacion.
- Asistente de lectura de sehaj path: con un WER de 12,8 % en el conjunto de test de sehaj path, el modelo puede seguir la lectura del usuario y alinear el texto con las escrituras para resaltar la pangati en curso.
- Archivado y busqueda de grabaciones de kirtan: transcripcion por lotes de grabaciones largas (el conjunto de evaluacion incluye clips de hasta 30 s y la evaluacion vocalcut cubre clips largos) para indexar y buscar por texto en un catalogo.
- Deteccion y seguimiento de recitaciones en dispositivos de bajo consumo: al ser causal y trabajar por chunks, se puede integrar en un pipeline de audio continuo sin bufferizar clips completos, reduciendo memoria y latencia.
- Integracion en servicios de sherpa-onnx ya existentes: el modelo se carga con `OnlineRecognizer.from_transducer` y los ficheros `tokens.txt` y los tres ONNX (encoder, decoder, joiner), lo que facilita sustituir o anadir un modelo Gurmukhi a un stack de ASR en produccion.
- Evaluacion comparativa de ASR para Gurbani: sirve como referencia de streaming frente a modelos que decodifican clips completos (conformer v5, SraVaani v6), con metricas WER/CER publicadas por dominio.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (gurbani-asr-v4-eval), decodificacion en streaming (chunk 32, contexto izquierdo 256), modified beam search 4, blank penalty 1,0, sin modelo de lenguaje. WER / CER en %.

| Test set | Clips | PyTorch (icefall) | int8 ONNX (sherpa-onnx) |
|---|---|---|---|
| Kirtan | 249 | 21,3 / 13,7 | 22,3 / 14,7 |
| Sehaj path | 453 | 12,8 / 7,0 | 13,6 / 7,7 |
| Nitnem | 1.975 | 0,96 / 0,60 | 0,89 / 0,59 |
| Kirtan, todos los clips de gurbani-kirtan-eval-vocalcut (incluidos largos) | 260 | 20,6 / 13,4 | 21,5 / 14,2 |

Split de desarrollo (misma decodificacion, PyTorch): kirtan 21,2 / 16,3; sehaj path 7,3 / 3,9; nitnem 0,94 / 0,55.

Comparativa con otros modelos Gurbani sobre las mismas grabaciones de test (WER / CER en %). Los otros dos modelos decodifican el clip completo, no en directo.

| Test set | Zipformer v1 (streaming, < 1 s) | sttm-asr-conformer-v5 RNNT (clip completo) | SraVaani v6 int8 (clip completo) |
|---|---|---|---|
| Kirtan | 21,3 / 13,7 | 34,0 / 20,8 | 26,0 / 14,9 |
| Sehaj path | 12,8 / 7,0 | 20,2 / 7,3 | 7,3 / 4,1 |
| Nitnem | 0,96 / 0,60 | 0,37 / 0,32 | 21,0 / 8,6 |

Notas de la comparativa: v5 y SraVaani v6 se evaluaron sobre 255 clips de kirtan (version anterior del mismo conjunto); SraVaani v6 solo sobre los primeros 500 clips de nitnem. La decodificacion de clips completos es mas facil que el streaming: v5 en modo en directo (ventanas de 2,5 s) obtiene entre 45 y 50 % WER en kirtan. SraVaani v6 es claramente mejor en sehaj path; Zipformer v1 es mejor en kirtan y nitnem.

Velocidad (tres modelos int8 en la misma CPU AMD EPYC Genoa, 120 clips de test, 15,4 min de audio, mejor de dos pasadas; "x tiempo real" = segundos de audio procesados por segundo):

| Modelo (int8) | 1 hilo | 4 hilos | Decodificacion |
|---|---|---|---|
| Zipformer v1 | 28x tiempo real (35 ms por segundo de audio) | 31x | streaming, beam search 4 |
| SraVaani v6 | 30x (33 ms) | 66x | clip completo, greedy CTC |
| sttm-asr-conformer-v5 (CTC) | 26x (39 ms) | 48x | clip completo, greedy CTC |

En un solo hilo los tres son aproximadamente igual de rapidos. En uso en directo la diferencia crece: el Zipformer procesa cada segundo de audio una sola vez, mientras que los modelos de clip completo deben redecodificar una ventana deslizante (v5 recomienda decodificar los ultimos 12-13 s cada segundo), lo que supone unas 12 veces mas trabajo por segundo de audio en directo (aproximadamente 0,4-0,5 s de un nucleo por segundo frente a 0,035 s del Zipformer).

## Requisitos de hardware

- VRAM/RAM para inferencia: 71 MB en int8 (encoder, decoder y joiner) y 262 MB en fp32.
- GPU: no disponible; el modelo esta orientado a CPU y a ejecucion en sherpa-onnx. No se publican requisitos de GPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU de movil, dado su tamano reducido.
- Despliegue: sherpa-onnx (OnlineRecognizer.from_transducer), con ficheros `tokens.txt` y los tres ONNX (encoder, decoder, joiner). El repo incluye tambien pesos PyTorch (`gurbani-zipformer-v1.pt`) para icefall.
- Latencia: inferior a 1 segundo en streaming; chunk de 0,64 s.
- Throughput medido: 28x tiempo real con 1 hilo y 31x con 4 hilos (AMD EPYC Genoa, int8); 35 ms de CPU por segundo de audio en un hilo.
- Escalado: el Zipformer gana poco con mas hilos porque trabaja sobre chunks de 0,64 s, demasiado pequenos para repartir entre nucleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | Kirtan WER | Sehaj path WER | Nitnem WER | Licencia |
|---|---|---|---|---|---|---|
| Zipformer v1 (este) | 65 M | Streaming, chunk 0,64 s, contexto izq. 256 frames | 21,3 | 12,8 | 0,96 | Apache 2.0 |
| sttm-asr-conformer-v5 | no disponible | Clip completo (RNNT) | 34,0 | 20,2 | 0,37 | no disponible |
| SraVaani v6 int8 | no disponible | Clip completo | 26,0 | 7,3 | 21,0 | no disponible |

Zipformer v1 es el unico de los tres disenado para streaming real; los otros dos decodifican el clip entero y, en modo en directo, el conformer v5 empeora hasta 45-50 % WER en kirtan. SraVaani v6 es mejor en sehaj path y el conformer v5 en nitnem. En velocidad de un solo hilo los tres son comparables; en uso en directo el Zipformer requiere aproximadamente 12 veces menos computo por segundo de audio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta; al ser un modelo ASR con vocabulario cerrado de caracteres Gurmukhi, el riesgo se manifiesta como sustituciones o inserciones de caracteres, no como contenido inventado de otro tipo.
- Limitaciones de dominio: el rendimiento cae notablemente en kirtan (WER 21,3 %) frente a nitnem (0,96 %), probablemente por la presencia de musica y canto; en sehaj path el WER es 12,8 %.
- Limitacion de idioma: solo punjabi en Gurmukhi; no cubre otros idiomas ni otras escrituras.
- Contexto limitado: ventana causal de 0,64 s con 256 frames de contexto izquierdo; no aprovecha contexto global del clip como los modelos de decodificacion completa.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantia; no se documentan restricciones adicionales.
- Caveats para produccion: los resultados de test se obtuvieron con blank penalty 1,0 y beam search 4 sin modelo de lenguaje; el blank penalty y las epocas promediadas se ajustaron en dev, por lo que puede haber un ligero sobreajuste a esa configuracion. Los pesos publicados son la media de las epocas 12 a 15.
- Comparativa con caveats: v5 y SraVaani v6 se evaluaron sobre un subconjunto (255 clips de kirtan, primeros 500 de nitnem), no sobre el conjunto completo, por lo que las cifras no son estrictamente equivalentes.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-zipformer-v1
- Checkpoints por epoca: https://huggingface.co/Gurbani-AI-sevadaar-lab/gurbani-zipformer-v1-checkpoints
- Modelo comparable sttm-asr-conformer-v5: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v5
- Modelo comparable SraVaani v6 int8: https://huggingface.co/jssaluja/sggs-asr-sravaani-v6-onnx
- Dataset de evaluacion: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-asr-v4-eval
- Dataset de evaluacion vocalcut: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-kirtan-eval-vocalcut
- icefall (k2-fsa): https://github.com/k2-fsa/icefall
