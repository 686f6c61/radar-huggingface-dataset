# esacodeorg/reco-peul

## Resumen

reco-peul es un modelo de reconocimiento automatico del habla (ASR) especializado en fula (fulfulde, pulaar, peul), una lengua hablada en Africa Occidental y Central. Lo desarrolla esacode, organizacion centrada en IA para lenguas africanas, y se publico en noviembre de 2026.

El modelo parte de w2v-BERT 2.0 de Meta (licencia MIT) y se ha ajustado con una cabeza CTC sobre la parte fula del corpus Google WAXAL: 23.881 frases transcritas y 124,4 horas de audio. El resultado es un modelo de 2,4 GB en el repositorio que alcanza un 36,4 % de WER y un 9,2 % de CER en decodificacion greedy sobre 852 frases de 23 hablantes nunca vistos durante el entrenamiento.

Su relevancia radica en que cubre una lengua de bajos recursos con una licencia permisiva (CC-BY 4.0) y un rendimiento declarado superior al de Meta omniASR CTC 1B (35,1 % frente a 55,6 % de WER en el banco de pruebas de 150 frases del autor), lo que facilita la integracion en aplicaciones de transcripcion y traduccion para fula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 (transformer de auto-supervision para audio) con cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada a 16 kHz mono) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF declaradas) |
| Idiomas soportados | fula (fulfulde, pulaar, peul; codigo ff) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (subcarpeta ful/modele) |

## Arquitectura y entrenamiento

El modelo se construye sobre facebook/w2v-bert-2.0, un encoder de audio basado en transformer preentrenado con auto-supervision, al que se le anade una cabeza de clasificacion CTC para reconocimiento del habla. Se ha ajustado durante 10 epocas en bf16, conservando la mejor epoca segun la perdida de validacion (37,9 % de WER en validacion).

Los datos de entrenamiento proceden de la parte fula de Google WAXAL (CC-BY 4.0): 23.881 frases transcritas, 124,4 horas de descripciones de imagenes habladas. La particion entre entrenamiento, validacion y test es disjunta por hablante (speaker-disjoint), de modo que ningun hablante aparece en mas de una particion. La ortografia de las transcripciones varia entre transcriptores. El repositorio incluye ademas un modelo de lenguaje KenLM 3-gram (`lm/ful3.bin`), no usado por defecto, y ficheros de evaluacion, logs de entrenamiento y sumas de comprobacion sha256.

## Capacidades

- Reconocimiento automatico del habla para fula (fulfulde, pulaar, peul) a partir de audio de 16 kHz mono.
- Decodificacion CTC greedy, recomendada por el autor, con 36,4 % de WER y 9,2 % de CER en el test speaker-disjoint.
- Decodificacion con modelo de lenguaje KenLM 3-gram opcional (38,4 % de WER, 10,0 % de CER).
- Integracion nativa con transformers 5.x mediante `Wav2Vec2BertForCTC` y `Wav2Vec2BertProcessor`.
- No se declaran capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de descripciones de imagenes y corpus de habla fula: el modelo esta entrenado precisamente con ese dominio (WAXAL), por lo que es adecuado para digitalizar y anotar audio de describidores de imagenes y material similar.
- Aplicaciones moviles de traduccion y aprendizaje de lenguas africanas: esacode lo integra en su app para mas de 40 lenguas africanas; el modelo permite convertir voz en texto fula como paso previo a la traduccion.
- Subtitulacion y documentacion de entrevistas en fula: sobre audio limpio de 16 kHz mono, la decodificacion greedy produce texto legible con un 9,2 % de caracteres erroneos, util para transcripciones revisables.
- Investigacion en lenguas de bajos recursos: sirve como linea base reproducible (particion speaker-disjoint, metricas WER/CER, licencia CC-BY) para comparar experimentos con fula.
- Sistemas de atencion por voz en fula: el modelo puede alimentar un pipeline de STT conectado a un traductor o a un sistema de respuesta, siempre que el dominio de audio sea cercano al de entrenamiento.
- Generacion de datos para otros modelos de fula: su salida puede usarse como pseudo-etiquetado preliminar de audio no anotado, seguido de revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Evaluacion | WER | CER |
|---|---|---|
| WAXAL Fula, test speaker-disjoint por esacode (852 frases, 4,5 h, 23 hablantes), decoding greedy | 36,4 % | 9,2 % |
| Misma evaluacion con modelo de lenguaje 3-gram | 38,4 % | 10,0 % |
| Validacion (mejor epoca) | 37,9 % | no disponible |
| Banco de pruebas de 150 frases no vistas, esacode reco-peul | 35,1 % | no disponible |
| Banco de pruebas de 150 frases no vistas, Meta omniASR CTC 1B | 55,6 % | no disponible |

## Requisitos de hardware

- El repositorio ocupa 2,4 GB en safetensors; el numero de parametros no se declara, pero el modelo base w2v-BERT 2.0 es de escala grande, por lo que se recomienda GPU con al menos 16 GB de VRAM para inferencia en bf16/fp16.
- GPU recomendadas: A100, H100 o similar para procesar lotes; una RTX 4090 o RTX 3090 puede ejecutar inferencia en fp16 si el modelo cabe en memoria (dato de parametros no disponible para confirmarlo).
- En CPU es posible pero lento; no se publican cifras de latencia ni throughput.
- Opciones de despliegue: transformers 5.x, PyTorch y soundfile (segun el quick start de la model card). No se declaran recetas para vLLM, llama.cpp, Ollama ni TGI, dado que no hay pesos GGUF.
- El modelo de lenguaje KenLM opcional requiere recursos adicionales para decodificacion con LM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (banco esacode 150 frases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esacode reco-peul | no disponible | no disponible (audio 16 kHz) | 35,1 % | CC-BY 4.0 | Hugging Face |
| Meta omniASR CTC 1B | 1B | no disponible | 55,6 % | no disponible en la informacion | no disponible en la informacion |
| facebook/w2v-bert-2.0 (base) | no disponible en la informacion | no disponible | no disponible (no es ASR de fula) | MIT | Hugging Face |
| Meta omniASR CTC 1B | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los datos de Meta omniASR CTC 1B proceden de la comparativa declarada por el autor; no se dispone de la licencia ni del acceso de ese modelo en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento se basa en descripciones de imagenes habladas: conversaciones, audio con ruido y otros dialectos de fula se transcribiran con menos precision.
- La ortografia refleja las convenciones de los transcriptores de WAXAL y no esta completamente estandarizada; la mayoria de los errores de palabra son variantes de escritura (vocales largas, palabras separadas o unidas), no palabras mal oidas.
- Riesgo de alucinacion no cuantificado, pero propio de un decodificador CTC sobre audio fuera de dominio.
- Requiere audio de 16 kHz mono; otras frecuencias o canales pueden degradar la salida si no se remuestrean.
- Los resultados de benchmark estan declarados por el autor y marcados como no verificados en el model-index.
- Uso comercial permitido bajo CC-BY 4.0, con obligacion de atribuir a esacode y a Google WAXAL, fuente de los datos.
- La decodificacion con KenLM 3-gram empeora el WER y el CER respecto a la decodificacion greedy en la evaluacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esacodeorg/reco-peul
- Modelo base w2v-BERT 2.0: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset Google WAXAL: https://huggingface.co/datasets/google/WaxalNLP
- Web de esacode: https://esacode.org
- Modelos relacionados: https://huggingface.co/esacodeorg/reco-fon, https://huggingface.co/esacodeorg/reco-ewe, https://huggingface.co/esacodeorg/trad-fon
- GitHub: https://github.com/esacodeorg
- LinkedIn: https://www.linkedin.com/company/esacodeorg
- TikTok: https://www.tiktok.com/@esacodeorg
- Contacto: contact@esacode.org
