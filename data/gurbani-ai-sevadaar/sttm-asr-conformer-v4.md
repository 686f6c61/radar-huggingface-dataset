# Gurbani-AI-sevadaar/sttm-asr-conformer-v4

## Resumen

Gurbani ASR v4 es un modelo de reconocimiento automatico del habla (ASR) especializado en Gurbani escrito en Gurmukhi, desarrollado por Gurbani-AI-sevadaar. Se trata de un fine-tune de `sttm-asr-conformer-v3`, que a su vez deriva de `ai4bharat/indicconformer_stt_pa_hybrid_ctc_rnnt_large`. El modelo cubre tres dominios concretos: kirtan (canto devotional), sehaj path (lectura pausada de las escrituras) y nitnem banis (oraciones diarias).

La arquitectura es un encoder Conformer de 120 millones de parametros con dos cabezas de decodificacion: CTC y RNNT. El modelo se distribuye en formato NeMo (`.nemo`) con ambas cabezas y como exportaciones ONNX de la cabeza CTC en fp32 e int8. La licencia es Apache 2.0 y el unico idioma soportado es punjabi (`pa`).

Su relevancia radica en que aborda un nicho muy especifico con datos propios y mediciones publicadas: reduce el WER del modelo base en los tres dominios, con mejoras especialmente marcadas en nitnem (de 60,3 % a 1,6 % en RNNT) y mejoras moderadas en kirtan y sehaj path. El modelo esta pensado para integrarse en pipelines de transcripcion de audio religioso en punjabi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con cabezas CTC y RNNT |
| Parametros totales | 120 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clips de audio de hasta 30 s) |
| Tipos de cuantizacion | fp32 y int8 (exportaciones ONNX de la cabeza CTC) |
| Idiomas soportados | punjabi (`pa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.nemo` (NeMo) y ONNX (`indicconformer-pa-ctc.onnx`) |

## Arquitectura y entrenamiento

El modelo es un IndicConformer de 120 M de parametros con un encoder Conformer y dos cabezas de salida: CTC y RNNT. La cabeza RNNT ofrece mejor precision pero solo esta disponible en el fichero `.nemo`; las exportaciones ONNX contienen unicamente la cabeza CTC. El vocabulario consta de 256 tokens punjabi mas el token blank (257 clases en total), identico al de la version v3, lo que permite usar los ONNX como reemplazo directo.

El entrenamiento se realizo sobre clips de hasta 30 s, con datos de kirtan (413 h, combinando v3 y v2), sehaj path (217 h) y nitnem (255 h). Se excluyeron 5.298 clips de kirtan marcados en una segunda escucha por cortes dentro de palabras cantadas o encabezados cantados ausentes en la etiqueta. Los lotes se muestrearon al 55 % kirtan, 30 % sehaj path y 15 % nitnem. Se entrenaron 45.000 pasos con AdamW, learning rate pico de 1e-4, 2.000 pasos de warm-up, decaimiento coseno, weight decay de 0,001, perdida RNNT + 0,5 x perdida CTC, SpecAugment y precision mixta, en una unica RTX 5090 durante 3 h 42 min. Se reservaron seis grabaciones para dev y test.

## Capacidades

- Reconocimiento automatico del habla en punjabi (Gurmukhi) para audio de kirtan, sehaj path y nitnem banis.
- Decodificacion greedy con dos estrategias: CTC y RNNT (RNNT con mejor precision).
- Entrada de audio mono a 16 kHz; caracteristicas log-mel de 80 bins en las exportaciones ONNX.
- Salida de texto en Gurmukhi con vocabulario de 256 tokens punjabi mas blank.
- No soporta tool calling, agentes, vision, audio generativo ni modo de razonamiento.
- No es multilingue: solo punjabi.

## Casos de uso

- Transcripcion de grabaciones de kirtan: el modelo convierte canto devotional en texto Gurmukhi, aunque con la advertencia de que kirtan es el dominio mas dificil (WER de 43,7 % en RNNT y 51,8 % en CTC sobre el test).
- Transcripcion de sehaj path: lectura pausada de las escrituras con WER de 22,7 % en RNNT y 27,1 % en CTC, adecuado para generar subtitulos o indices de texto.
- Transcripcion de nitnem banis: con WER de 1,6 % en RNNT sobre Sukhmani Sahib, util para digitalizar oraciones diarias y verificar recitaciones.
- Integracion en pipelines de audio con ONNX: la exportacion fp32 de la cabeza CTC permite desplegar inferencia sin NeMo, con un WER de 40,8 % en la comprobacion de 120 clips (frente a 47,7 % de v3 fp32).
- Herramientas de busqueda y alineacion de texto Gurbani: transcribir clips de hasta 30 s para indexar grabaciones y localizar pasajes.
- Sistemas de apoyo a la lectura: transcripcion en tiempo casi real de recitaciones para comprobar correspondencia con el texto esperado.
- Evaluacion comparativa de modelos ASR en punjabi religioso: el modelo sirve como referencia con metricas publicadas de WER y CER en tres dominios.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado de `gurbani-asr-v4-eval`, decodificacion greedy sin modelo de lenguaje, WER / CER en %:

| Test set | v3 CTC | v4 CTC | v3 RNNT | v4 RNNT |
|---|---|---|---|---|
| Kirtan (255 clips) | 62,0 / 27,0 | 51,8 / 22,5 | 57,2 / 32,6 | 43,7 / 27,6 |
| Sehaj path (453 clips) | 33,1 / 11,8 | 27,1 / 8,9 | 28,1 / 12,6 | 22,7 / 8,0 |
| Nitnem (1.975 clips) | 69,1 / 35,6 | 5,6 / 1,8 | 60,3 / 44,7 | 1,6 / 0,8 |

Comprobacion ONNX sobre 120 clips de test (60 sehaj path, 60 kirtan): v3 fp32 47,7 % WER, v4 fp32 40,8 %, v4 int8 51,9 %.

Advertencia del autor: la grabacion de test de nitnem es Sukhmani Sahib, igual que casi todo el audio de entrenamiento de nitnem (otras grabaciones, mismo texto), por lo que esa cifra dice menos sobre banis no vistas. El test de kirtan es una unica grabacion de aproximadamente una hora.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 120 M de parametros, el modelo es pequeno y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no especificadas; el entrenamiento se realizo en una RTX 5090, lo que indica que la inferencia es viable en GPUs consumer.
- Cabe en GPU consumer: si, por el tamano del modelo (120 M de parametros).
- Opciones de despliegue: NVIDIA NeMo (`EncDecHybridRNNTCTCBPEModel.restore_from`) para el `.nemo`; runtime ONNX para las exportaciones fp32 e int8.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gurbani ASR v4 | 120 M | clips hasta 30 s | WER 43,7 % kirtan (RNNT), 22,7 % sehaj path, 1,6 % nitnem | Apache 2.0 | Hugging Face (NeMo y ONNX) |
| Gurbani ASR v3 | 120 M | clips hasta 30 s | WER 57,2 % kirtan (RNNT), 28,1 % sehaj path, 60,3 % nitnem | Apache 2.0 | Hugging Face |
| IndicConformer STT pa hybrid CTC/RNNT large (ai4bharat) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |

## Limitaciones y advertencias

- Kirtan sigue siendo el dominio mas dificil: aproximadamente la mitad de las palabras son incorrectas en la cabeza CTC (51,8 % WER).
- Entrenado y evaluado con clips de hasta 30 s; no se garantiza comportamiento con audios mas largos sin segmentacion previa.
- La cabeza RNNT, que es la mas precisa, solo esta en el fichero `.nemo`; las exportaciones ONNX contienen unicamente la cabeza CTC.
- La version int8 del ONNX es claramente menos precisa (51,9 % WER frente a 40,8 % en fp32); usar fp32 cuando importe la precision.
- La cifra de nitnem (1,6 % WER) esta sesgada porque el test es Sukhmani Sahib, practicamente el mismo texto que el entrenamiento; no extrapolar a otras banis.
- El test de kirtan procede de una unica grabacion de aproximadamente una hora, por lo que la varianza entre grabaciones no esta caracterizada.
- Solo soporta punjabi; no es multilingue.
- Riesgo de alucinacion y sesgos: no se han documentado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v4
- Modelo base v3: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v3
- Dataset de evaluacion: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-asr-v4-eval
- Flags de segunda escucha de kirtan: https://huggingface.co/datasets/Gurbani-AI-sevadaar-lab/gurbani-kirtan-second-listen-flags
- Modelo original IndicConformer pa: `ai4bharat/indicconformer_stt_pa_hybrid_ctc_rnnt_large` (referenciado en la model card)
