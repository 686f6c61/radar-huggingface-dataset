# naiss-se/snabbast-tillsammans-16l

## Resumen

Snabbast Tillsammans 16L es un modelo de reconocimiento automático del habla (ASR) especializado en sueco, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) como parte de la familia Tillsammans. Se construye a partir de KBLab/kb-whisper-large: congela el codificador acústico de 32 capas y poda el decodificador a la mitad (de 32 a 16 capas), inicializándolo desde capas equiespaciadas [0, 2, 4, ..., 30] y destilándolo mediante divergencia KL de logits suaves con codificador compartido en línea.

El modelo resuelve el problema de latencia en inferencia ASR monolínea (bs=1) para sueco: ofrece 2,0 veces menos latencia que el kb-whisper-large de 32 capas y 43,6–63,2 veces RTFx en una H100, con un WER de 3,926 % en Klang Dialects (frente al 12,604 % de whisper-large-v3-turbo). Está pensado para despliegues de baja latencia y menor VRAM, no para cargas por lotes en servidor.

Con 1.123.712.000 parámetros totales, licencia Apache 2.0 estricta y pesos tanto en formato transformers como en CTranslate2 (faster-whisper), es relevante ahora por su equilibrio velocidad-calidad en dialectos suecos y por su licencia completamente abierta, a diferencia de alternativas con restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (encoder de 32 capas congelado, decoder podado a 16 capas) |
| Parametros totales | 1.123.712.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por clip, segun convencion Whisper) |
| Tipos de cuantizacion | int8_float16 (CTranslate2), fp16, bfloat16 |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y CTranslate2 en `ct2_fp16/` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper estándar (encoder-decoder transformer con atención, sin innovaciones tipo SSM ni atención lineal). La innovación clave es la destilación con poda del decodificador: se parte de KBLab/kb-whisper-large (revision="strict"), se congela el encoder acústico sueco de 32 capas y se reduce el decodificador de 32 a 16 capas, inicializadas desde las capas pares del original. El entrenamiento usa destilación en línea con codificador compartido y divergencia KL sobre logits suaves: pérdida 0,85·KL(T=2,0) + 0,15·CE, alcanzando KL final de 0,161, usando los IDs de token exactos generados por el profesor.

Los datos de destilación son 252,4 horas de habla sueca con licencia abierta: KTH/nst (CC0-1.0) y KBLab/rixvox-v2 (CC-BY 4.0). No se menciona RLHF ni DPO. La mezcla de destilación está ponderada hacia discurso parlamentario y lectura de los años 90, lo que explica que el WER en FLEURS (7,589 %) quede por detrás del modelo de 32 capas (4,815 %). El modelo se evaluó únicamente en FLEURS y Klang Dialects.

## Capacidades

- Transcripción de voz a texto en sueco, con manejo de audio de formato largo mediante VAD y procesamiento por lotes.
- Inferencia de baja latencia en clips individuales (bs=1), con 43,6–63,2× RTFx en H100.
- Procesamiento por lotes para grabaciones largas (263,9× RTFx con Silero VAD y bs=32 en H100).
- Mejor rendimiento en dialectos suecos que whisper-large-v3-turbo (3,926 % frente a 12,604 % WER en Klang Dialects).
- Compatibilidad con `faster-whisper` (CTranslate2) y con el pipeline `transformers`.
- Soporte de cuantización int8_float16 para despliegues con menor VRAM.
- No soporta tool calling, agentes, visión, audio de entrada más allá de ASR ni capacidades multilingües (solo sueco).

## Casos de uso

- Transcripción de podcasts y grabaciones largas: con `BatchedInferencePipeline`, VAD y batch_size=32 se procesa una hora de audio en 13,6 s en H100, adecuado para pipelines de generación de subtítulos y actas.
- Subtitulado en directo de baja latencia: en modo bs=1 ofrece 2,0× menos latencia que kb-whisper-large, útil para aplicaciones interactivas o asistencia en tiempo real donde el retardo importa más que el WER absoluto.
- Transcripción de audio dialectal sueco: su WER de 3,926 % en Klang Dialects lo hace adecuado para contenido con acentos regionales donde whisper-large-v3-turbo falla (12,604 %).
- Despliegue en GPUs de menor VRAM: al tener el decodificador a la mitad y pesos int8_float16, encaja en entornos con memoria limitada para transcripción monolínea.
- Archivado y accesibilidad de contenido parlamentario o de lectura: entrenado sobre KTH/nst y rixvox-v2, rinde bien en discurso formal y lectura de los 90.
- Integración en pipelines de subtitulado con `faster-whisper`: la carpeta `ct2_fp16/` permite arrancar directamente con CTranslate2 sin conversión adicional.
- Preprocesado de datos de voz para otros modelos: transcripción rápida de corpus suecos a gran escala en entornos de investigación con H100.

## Benchmarks y rendimiento

Datos de la model card (NVIDIA H100, NAISS Berzelius):

| Modelo | Capas decoder | Tiempo por 1 hora | RTFx H100 (bs=1 / VAD 30m) | FLEURS sv_se WER (CER) | Klang Dialects WER (CER) |
|---|---|---|---|---|---|
| naiss-se/tillsammans (32L) | 32L | 17,6 s | 24–28× / 204,5× | 4,815 % / 4,977 % | 2,288 % / 2,427 % |
| snabbast-tillsammans-16l (este) | 16L | 13,6 s | 44–63× / 263,9× | 7,589 % (2,526 %) | 3,926 % (1,379 %) |
| snabbast-tillsammans-8l | 8L | 11,1 s | 63–71× / 323,7× | 10,149 % (3,285 %) | 6,278 % (2,041 %) |
| openai/whisper-large-v3-turbo | 4L | 10,6 s | 67–79× / 340,0× | 8,778 % (2,561 %) | 12,604 % (4,456 %) |
| KlangAI/pianissimo-sv (0.6B FastConformer-TDT) | TDT | 5,0 s | 710–737× | 6,498 % (2,303 %) | 4,892 % (1,737 %) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1,12 mil millones de parámetros, en bfloat16 ronda los 2,2 GB de pesos, y en int8_float16 aproximadamente 1,1–1,5 GB, más memoria de activaciones y VAD.
- GPU recomendadas: NVIDIA H100 (referencia de benchmarks); cualquier GPU con suficiente VRAM para el modelo en bf16 o int8.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: `faster-whisper` (CTranslate2, carpeta `ct2_fp16/`), pipeline `transformers` con `torch_dtype=torch.bfloat16`, y por tanto compatible con ecosistemas basados en CTranslate2.
- Latencia y throughput: 13,6 s por hora de audio en H100 con VAD y bs=32 (263,9× RTFx); 43,6–63,2× RTFx en bs=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER Klang Dialects | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snabbast-tillsammans-16l | 1,12B | 30 s por clip | 3,926 % | Apache 2.0 | Hugging Face |
| naiss-se/tillsammans | no disponible | 30 s por clip | 2,288 % | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | 30 s por clip | 12,604 % | no disponible en la información | Hugging Face |
| KlangAI/pianissimo-sv | 0,6B | no disponible | 4,892 % | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- En cargas por lotes en servidor H100 queda por debajo de la frontera empírica velocidad-calidad de naiss-se/tillsammans (32L, 20,8 s/hora, 3,70 % WER medio) y de KlangAI/pianissimo-sv (6,4 s/hora, 5,70 % WER medio).
- Evaluado solo en FLEURS y Klang Dialects; no se ha evaluado en Common Voice 22, EuroSpeech-SV ni SweMedASR clínico.
- La mezcla de destilación está ponderada hacia discurso parlamentario y lectura de los 90, lo que penaliza el WER en FLEURS (7,589 % frente a 4,815 % del modelo de 32 capas).
- Solo soporta sueco; no es multilingüe.
- Riesgo de alucinación y errores en audio con ruido, solapamiento de hablantes o dominios no representados en el corpus de destilación.
- Sesgos potenciales derivados del corpus (discurso parlamentario y lectura de los 90), con posible menor cobertura de habla espontánea moderna o jerga.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets subyacentes (KTH/nst CC0-1.0, KBLab/rixvox-v2 CC-BY 4.0) si se redistribuyen datos derivados.
- El uso de `condition_on_previous_text=False` y beam_size=5 se recomienda en la model card; otros ajustes pueden degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/snabbast-tillsammans-16l
- Colección Tillsammans: https://huggingface.co/collections/naiss-se/tillsammans-swedish-speech-recognition-6b15f0404e5f1f493787fd24
- Modelo base: https://huggingface.co/KBLab/kb-whisper-large
- Modelo hermano 32L: https://huggingface.co/naiss-se/tillsammans
- Modelo hermano 8L: https://huggingface.co/naiss-se/snabbast-tillsammans-8l
- Informe técnico: https://huggingface.co/naiss-se/tillsammans/blob/main/paper/tillsammans_paper.pdf
- Dataset KTH/nst: https://huggingface.co/datasets/KTH/nst
- Dataset KBLab/rixvox-v2: https://huggingface.co/datasets/KBLab/rixvox-v2
