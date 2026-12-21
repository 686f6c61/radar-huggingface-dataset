# Gurbani-AI-sevadaar/sttm-asr-conformer-v4

## Resumen

Gurbani ASR v4 es un modelo de reconocimiento automatico del habla (ASR) especializado en Gurbani escrito en Gurmukhi, es decir, transcripciones de kirtan, sehaj path y nitnem banis. Lo desarrolla Gurbani-AI-sevadaar como un fine-tune de su propio sttm-asr-conformer-v3, que a su vez parte de ai4bharat/indicconformer_stt_pa_hybrid_ctc_rnnt_large. La arquitectura es un encoder Conformer de 120 millones de parametros con dos cabezas de decodificacion: CTC y RNNT.

El modelo resuelve un nicho muy concreto: la transcripcion de audio religioso sij en punjabi, donde los modelos ASR genericos tienen un rendimiento bajo por el vocabulario, la pronunciacion cantada y la escritura Gurmukhi. Se distribuye en formato NeMo (.nemo) con ambas cabezas y como exportacion ONNX de la cabeza CTC (fp32 e int8), lo que facilita su integracion en pipelines ligeros.

Es relevante ahora porque la propia model card avisa de que existe una version posterior, sttm-asr-conformer-v5, con mejor WER (44,5 % CTC y 34,0 % RNNT en kirtan frente a 51,8 % y 43,7 % de v4), compatible como reemplazo directo al usar los mismos tokens e inputs ONNX. Aun asi, v4 sigue siendo una referencia documentada con resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con cabezas CTC y RNNT (modelo hibrido EncDecHybridRNNTCTCBPEModel) |
| Parametros totales | 120 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clips de audio de hasta 30 s en entrenamiento y evaluacion) |
| Tipos de cuantizacion | fp32 y int8 (exportacion ONNX de la cabeza CTC); el .nemo se distribuye sin cuantizar |
| Idiomas soportados | punjabi (pa), escritura Gurmukhi |
| Licencia | Apache 2.0 |
| Formato de pesos | .nemo (modelo completo con ambas cabezas), ONNX (cabeza CTC, fp32 e int8), tokens.txt (256 tokens punjabi + blank) |

## Arquitectura y entrenamiento

El modelo es un Conformer hibrido con dos cabezas de salida: CTC y RNNT. La exportacion ONNX solo incluye la cabeza CTC, con 257 clases de salida (256 tokens punjabi mas blank) y entrada de caracteristicas log-mel de 80 bins (audio_signal y length), identica a la exportacion onnx-pa-only de v3, por lo que es un reemplazo directo.

El entrenamiento se realizo sobre clips "buenos" de hasta 30 s: 413 h de kirtan (v3 + v2), 217 h de sehaj path (v3 pangati + v2) y 255 h de nitnem. Se excluyeron 5.298 clips de kirtan marcados por una segunda escucha (cortes dentro de una palabra cantada o encabezados cantados ausentes en la etiqueta). Los lotes se muestrearon al 55 % kirtan, 30 % sehaj path y 15 % nitnem por numero de clips. Se entrenaron 45.000 pasos con AdamW, learning rate pico de 1e-4, 2.000 pasos de warm-up, decaimiento coseno, weight decay 0,001, perdida RNNT + 0,5 x perdida CTC, SpecAugment y precision mixta, en una RTX 5090 durante 3 h 42 min. Se reservaron seis grabaciones para dev y test.

## Capacidades

- Reconocimiento automatico del habla en punjabi (Gurmukhi) para audio de kirtan, sehaj path y nitnem banis.
- Decodificacion con dos estrategias: CTC (mas rapida, disponible en ONNX) y RNNT (mas precisa, solo en el .nemo).
- Entrada de audio a 16 kHz mono con caracteristicas log-mel de 80 bins.
- Salida de logprobs sobre 257 clases (blank al final) en la exportacion ONNX.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene capacidades de vision, audio generativo ni traduccion.
- Multilingue: no, solo punjabi.

## Casos de uso

- Transcripcion de kirtan grabado: el modelo convierte grabaciones de cantos sij en texto Gurmukhi; es el caso de uso principal, aunque con WER alto (51,8 % CTC, 43,7 % RNNT en el test de kirtan), por lo que es mas adecuado como borrador o para indexacion aproximada que para transcripcion final.
- Transcripcion de sehaj path: con WER de 27,1 % (CTC) y 22,7 % (RNNT), es util para generar transcripciones asistidas de lecturas del Guru Granth Sahib en sesiones de 30 s o menos.
- Procesado de nitnem banis: en el test de nitnem alcanza 5,6 % WER (CTC) y 1,6 % (RNNT), aunque la model card advierte que casi todo el entrenamiento de nitnem es Sukhmani Sahib, por lo que el rendimiento en banis no vistas es incierto.
- Integracion en aplicaciones moviles o edge via ONNX int8: el archivo int8 ocupa menos y puede ejecutarse en CPU, a costa de precision (51,9 % WER frente a 40,8 % en fp32 sobre 120 clips de test).
- Indexacion y busqueda de archivos de audio religiosos: transcribir automaticamente bibliotecas de kirtan para habilitar busqueda por texto en Gurmukhi, aceptando el ruido del WER como trade-off.
- Herramientas de subtitulado asistido: generar subtitulos preliminares en Gurmukhi para videos de kirtan o sehaj path que luego un revisor humano corrige.
- Investigacion en ASR de bajo recurso: servir como punto de partida (fine-tune) para otras variantes linguisticas o dominios religiosos con datos limitados, dado que la licencia Apache 2.0 lo permite.

## Benchmarks y rendimiento

Resultados en el split de test de gurbani-asr-v4-eval (tres grabaciones no vistas en entrenamiento), decodificacion greedy sin modelo de lenguaje, WER / CER en %:

| Test set | v3 CTC | v4 CTC | v3 RNNT | v4 RNNT |
|---|---|---|---|---|
| Kirtan (255 clips) | 62,0 / 27,0 | 51,8 / 22,5 | 57,2 / 32,6 | 43,7 / 27,6 |
| Sehaj path (453 clips) | 33,1 / 11,8 | 27,1 / 8,9 | 28,1 / 12,6 | 22,7 / 8,0 |
| Nitnem (1.975 clips) | 69,1 / 35,6 | 5,6 / 1,8 | 60,3 / 44,7 | 1,6 / 0,8 |

Comprobacion ONNX sobre 120 clips de test (60 sehaj path, 60 kirtan): v3 fp32 47,7 % WER, v4 fp32 40,8 %, v4 int8 51,9 %.

La model card advierte que el test de nitnem es Sukhmani Sahib, como casi todo el audio de entrenamiento de nitnem (otras grabaciones, mismo texto), por lo que esa cifra dice menos sobre banis no vistas. El test de kirtan es una sola grabacion de aproximadamente una hora.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 120 M de parametros, la huella en fp32 ronda los 0,5 GB de pesos, y en int8 aproximadamente 0,12 GB, mas overhead de runtime.
- GPU recomendadas: el entrenamiento se hizo en una RTX 5090; para inferencia basta una GPU consumer de gama media o incluso CPU con ONNX.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM libre para la version fp32; la version int8 reduce aun mas el requisito.
- Opciones de despliegue: NVIDIA NeMo (EncDecHybridRNNTCTCBPEModel.restore_from sobre el .nemo), runtime ONNX (onnxruntime u otros) para la cabeza CTC, y despliegue en edge con el archivo int8.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER kirtan (RNNT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sttm-asr-conformer-v4 (este) | 120 M | clips hasta 30 s | 43,7 % | Apache 2.0 | Hugging Face (NeMo + ONNX) |
| sttm-asr-conformer-v3 | no disponible (misma familia) | clips hasta 30 s | 57,2 % | Apache 2.0 | Hugging Face |
| sttm-asr-conformer-v5 | no disponible | no disponible | 34,0 % | no disponible en la informacion | Hugging Face (reemplazo directo de v4) |
| ai4bharat/indicconformer_stt_pa_hybrid_ctc_rnnt_large | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

La comparativa con modelos ASR genericos de punjabi no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Kirtan sigue siendo el caso mas dificil: aproximadamente la mitad de las palabras son erroneas con la cabeza CTC (51,8 % WER).
- Entrenado y evaluado solo con clips de hasta 30 s; audios mas largos requieren segmentacion previa.
- La cabeza CTC es la que contienen los archivos ONNX; la RNNT es mejor pero solo esta en el archivo .nemo.
- La version int8 pierde precision de forma notable (51,9 % WER frente a 40,8 % en fp32 en el test ONNX); usar fp32 cuando la precision importe.
- El resultado de nitnem (5,6 % CTC / 1,6 % RNNT) esta sesgado porque casi todo el audio de entrenamiento y test es Sukhmani Sahib; no extrapolar a otras banis.
- El test de kirtan es una unica grabacion de una hora, por lo que la varianza de la evaluacion es alta.
- Existe una version posterior (v5) con mejor rendimiento; la model card recomienda usarla como reemplazo directo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (ai4bharat/indicconformer) tiene su propia licencia que conviene verificar antes de produccion.
- Riesgo de alucinacion en ASR: el modelo puede producir transcripciones plausibles pero incorrectas en audio ruidoso o cantado, especialmente en kirtan.
- Solo punjabi: no soporta otros idiomas ni traduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v4
- Modelo base v3: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v3
- Version posterior v5: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v5
- Modelo base original: ai4bharat/indicconformer_stt_pa_hybrid_ctc_rnnt_large (en Hugging Face)
- Dataset de evaluacion: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-asr-v4-eval
- Flags de segunda escucha en kirtan: https://huggingface.co/datasets/Gurbani-AI-sevadaar-lab/gurbani-kirtan-second-listen-flags
- Datasets de entrenamiento: Gurbani-AI-sevadaar/gurbani-kirtan-v3, gurbani-kirtan-v2, gurbani-sehaj-path-v3-pangati, gurbani-sehajpath-v2, gurbani-nitnem-bani-v4 (en Hugging Face)
