# mrsirjon/sohrai-whisper-large-v3-sat-v1

## Resumen

Sohr.ai Whisper large-v3 para santali es un ajuste fino completo de openai/whisper-large-v3 orientado al reconocimiento automatico del habla (ASR) en lengua santali, escrita en el alfabeto ol chiki. Lo desarrolla Sirjon Murmu (usuario mrsirjon) dentro del proyecto Sohr.ai, y resuelve un problema concreto: Whisper no dispone de token de idioma para el santali, por lo que el modelo se condiciona con el token del bengali para forzar la transcripcion en ol chiki.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper large-v3, con 1.543.490.560 parametros totales (1,54 mil millones) y una ventana de audio de 30 segundos por segmento a 16 kHz mono. Se ha entrenado sobre IndicVoices Santali (AI4Bharat), con 187.817 clips, 311,6 horas y 803 hablantes tras filtrado, y particiones sin solapamiento de hablantes entre entrenamiento, desarrollo y prueba.

Su relevancia actual es doble: por un lado, ofrece un sistema ASR funcional para una lengua de bajos recursos con alfabeto propio (ol chiki) y licencia MIT; por otro, documenta hallazgos tecnicos transferibles, como el coste de tokenizacion del ol chiki (aproximadamente 3 tokens por caracter por falta de merges en el tokenizer de Whisper) y el efecto de un proxy latin reversible que reduce las etiquetas 5,7 veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana nativa de Whisper); contexto textual derivado de la decodificacion, no disponible como valor independiente |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors, inferencia de referencia en float16 |
| Idiomas soportados | santali (sat), salida en escritura ol chiki; condicionamiento con token de bengali |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,2 GB |
| Muestreo de entrada | 16 kHz mono |
| Decodificacion recomendada | greedy (beam search con LM n-grama no aporta; peso de LM elegido = 0) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3 sin modificaciones estructurales: un encoder que procesa espectrogramas mel de 30 segundos y un decoder autorregresivo que genera tokens de transcripcion con tokens especiales de idioma y tarea. El ajuste es completo (full fine-tuning), no basado en adaptadores, durante 3 epocas con AdamW, learning rate 5e-6, 500 pasos de warm-up, batch efectivo de 64, precision bf16 y SpecAugment como aumento de datos; el checkpoint final se selecciona por WER de desarrollo.

Los datos proceden de IndicVoices Santali (AI4Bharat, CC BY 4.0), con 187.817 clips, 311,6 horas y 803 hablantes tras filtrado, y particiones disjuntas por hablante. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre transcripciones. Como innovacion destacable, el autor documenta un estudio de tokenizacion: el tokenizer de Whisper carece de merges para ol chiki, de modo que cada caracter cuesta unos 3 tokens, y un proxy latin reversible uno a uno reduce las etiquetas 5,7 veces; en un experimento controlado con Whisper-small (E8), entrenar con el proxy mejoro significativamente el WER en hablantes no vistos (31,8 % frente a 32,4 %; intervalo pareado del 95 % [0,13, 0,94] puntos). Este modelo se entreno con ol chiki nativo y hay previsto un large-v3 entrenado con proxy. Congelar las capas mas bajas del encoder (E9) no tuvo efecto.

## Capacidades

- Transcripcion de voz a texto en santali con salida en escritura ol chiki.
- Procesamiento de audio de 16 kHz mono en segmentos de hasta 30 segundos.
- Decodificacion greedy estable; el autor reporta que beam search con modelo de lenguaje n-grama no mejora los resultados.
- Manejo de hablantes no vistos en entrenamiento (evaluacion con 30 hablantes nunca vistos en el conjunto de prueba).
- No dispone de token de idioma santali: requiere condicionar con `language="bengali"` y `task="transcribe"`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento; es un modelo puramente ASR.
- Capacidad multilingue limitada al par de condicionamiento bengali/santali; no se reporta soporte funcional para otras lenguas.

## Casos de uso

- Transcripcion de archivo oral en santali: digitalizacion de grabaciones de campo, entrevistas y material etnografico con salida directa en ol chiki, aprovechando que el modelo fue ajustado especificamente sobre 311,6 horas de habla santali.
- Subtitulado de contenido audiovisual en santali: generacion de subtitulos para videos educativos o divulgativos, segmentando el audio en tramos de 30 segundos y aplicando deteccion de actividad de voz para evitar repeticiones en silencios.
- Preservacion linguistica y corpus: produccion de transcripciones a escala para construir corpus escritos en ol chiki, un alfabeto con estandarizacion ortografica incompleta, usando las reglas de escritura documentadas por el autor.
- Investigacion en ASR de bajos recursos: linea base reproducible con benchmark publicado, intervalos de confianza por bootstrap a nivel de hablante y comparativa con IndicConformer, SraVaani, Bodhan Indic-Transcribe y Shruti Santali.
- Estudio de tokenizacion multilingue: el modelo y su repositorio sirven para analizar el impacto del tokenizer de Whisper en alfabetos sin merges y para validar la tecnica del proxy latin reversible.
- Accesibilidad en servicios publicos locales: transcripcion de atenciones o comunicaciones orales en santali para su registro textual, con revision humana dado el WER del 27,8 % en hablantes no vistos.
- Integracion en pipelines de documentacion linguistica: uso via `transformers` con `WhisperForConditionalGeneration` y `WhisperProcessor`, en float16 sobre GPU, con posibilidad de procesamiento por lotes de clips cortos.

## Benchmarks y rendimiento

Resultados del autor, WER/CER en porcentaje, vista de texto `norm+spelling-v1`, intervalos del 95 % por bootstrap a nivel de hablante.

| Conjunto | Clips | Hablantes | WER [IC 95 %] | CER |
|---|---|---|---|---|
| `test` (hablantes nunca vistos en entrenamiento) | 6.460 | 30 | 27,8 [25,2, 30,5] | 8,8 |
| `valid_seen` (validacion oficial de IndicVoices) | 2.304 | 289 | 29,9 [28,3, 31,6] | 9,8 |

Comparativa con otros sistemas santali sobre los mismos clips y el mismo scorer:

| Sistema | WER `test` | WER `valid_seen` | RTF |
|---|---|---|---|
| IndicConformer 600M (AI4Bharat) | 22,8 | 28,0 | 0,144 |
| SraVaani-1.0 (IISc / ARTPARK) | 25,4 | 30,3 | 0,007 |
| Este modelo | 27,8 | 29,9 | 0,105 |
| Whisper small v3 (del mismo autor) | 30,6 | 32,8 | 0,014 |

En el subconjunto que todos los sistemas pudieron procesar, este modelo (25,5 / 27,3) queda a la par de Bodhan Indic-Transcribe (26,4 / 28,1) y por delante de Shruti Santali (31,2 / 38,5). RTF = segundos de GPU por segundo de audio. El autor advierte de una cautela de contaminacion: los hablantes de `test` provienen del split de entrenamiento de IndicVoices, por lo que otros sistemas entrenados con IndicVoices pueden verse favorecidos; en `valid_seen` la ventaja en palabras no vistas practicamente desaparece (recall de palabras no vistas 13,8 % frente a 13,4 %).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Con 1,54 mil millones de parametros, la inferencia en float16 requiere del orden de 3 GB solo para pesos, mas activaciones y buffers de audio; en float32 se duplica aproximadamente.
- GPU recomendadas: el autor reporta RTF de 0,105 (segundos de GPU por segundo de audio) en su entorno de evaluacion, sin especificar el modelo de GPU.
- GPU de consumo: por tamano, el modelo es apto para GPUs de consumo con al menos 8 GB de VRAM en float16; no se confirma en la informacion disponible.
- Opciones de despliegue: `transformers` con `WhisperForConditionalGeneration` y `WhisperProcessor` (ejemplo oficial en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: RTF 0,105 en el benchmark del autor; el modelo es mas lento que SraVaani-1.0 (0,007) y Whisper small v3 (0,014) y algo mas rapido que IndicConformer 600M (0,144).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER `test` (santali) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Whisper large-v3 sat) | 1,54 mil millones | 30 s por segmento | 27,8 | MIT | Hugging Face |
| IndicConformer 600M (AI4Bharat) | 600 millones | no disponible | 22,8 | no disponible en la informacion | no disponible en la informacion |
| SraVaani-1.0 (IISc / ARTPARK) | no disponible | no disponible | 25,4 | no disponible en la informacion | no disponible en la informacion |
| Whisper small v3 sat (mismo autor) | no disponible (Whisper small) | 30 s por segmento | 30,6 | MIT | Hugging Face |

## Limitaciones y advertencias

- Rendimiento mas debil en habla conversacional: 38,0 % WER en el conjunto de prueba.
- Peor desempeno en palabras ausentes del texto de entrenamiento; el recall de palabras no vistas es del 13,8 %.
- Cautela de contaminacion del benchmark: los hablantes de `test` provienen del split de entrenamiento de IndicVoices, lo que puede favorecer a sistemas entrenados con ese corpus; el conjunto de prueba de campo grabado por hablantes nativos y no visto por ningun sistema esta en preparacion.
- Whisper puede generar texto repetido ante silencios o clips muy largos; se recomienda deteccion de actividad de voz y segmentacion del audio.
- La ortografia ol chiki no esta completamente estandarizada; las puntuaciones emplean reglas de escritura documentadas y pueden no ser directamente comparables con otras convenciones.
- Ausencia de token de idioma santali: es obligatorio condicionar con el token de bengali, lo que puede introducir sesgos hacia fonetica o vocabulario bengali.
- Licencia MIT permite uso comercial, pero el corpus base IndicVoices se distribuye bajo CC BY 4.0 y requiere atribucion; deben citarse tambien Whisper (Radford et al., 2023) e IndicVoices (Javed et al., Findings of ACL 2024).
- El modelo tiene un volumen de uso muy bajo (11 descargas, 0 likes en el momento de la consulta) y una unica version publicada; no hay validacion independiente de los resultados.
- No se documentan sesgos demograficos especificos mas alla de la distribucion de hablantes de IndicVoices.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrsirjon/sohrai-whisper-large-v3-sat-v1
- Repositorio de codigo, benchmark y analisis: https://github.com/mrsirjon/sohrai
- Tablas completas del benchmark: https://github.com/mrsirjon/sohrai/tree/main/results/benchmark
- Modelo relacionado Whisper small v3 para santali: https://huggingface.co/mrsirjon/sohrai-whisper-small-sat-v3
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
