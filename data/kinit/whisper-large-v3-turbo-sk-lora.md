# kinit/whisper-large-v3-turbo-sk-lora

## Resumen

`kinit/whisper-large-v3-turbo-sk-lora` es un adaptador LoRA (PEFT) en eslovaco sobre el modelo base `openai/whisper-large-v3-turbo` de OpenAI, desarrollado por el equipo KInIT (Eslovaquia). Su objetivo es mejorar el reconocimiento automático de voz (ASR) en eslovaco sin degradar el rendimiento multilingüe del modelo original, un compromiso que el fine-tune completo del mismo equipo sí rompe en los idiomas distintos del eslovaco.

El adaptador se entrena sobre un corpus interno curado de habla eslovaca combinado con datasets públicos (SloPalSpeech, Common Voice 24.0, TEDxSK/JumpSK, FLEURS eslovaco y grabaciones internas de KInIT), con aumento de ruido sintético en el 75 % de los lotes. El modelo base tiene unos 809M de parámetros y arquitectura encoder-decoder Whisper con 4 capas de decoder; el adaptador añade LoRA de rango 128 sobre las capas de atención (q, k, v, out) y feed-forward (fc1, fc2) de encoder y decoder.

Es relevante porque reduce el WER en eslovaco un 60 % en Common Voice y un 64 % en el set interno respecto al base, manteniendo los otros 37 idiomas FLEURS dentro de 5 puntos de WER de media, algo que el fine-tune completo no consigue. Está listado en el catálogo SLAIH de recursos NLP eslovacos y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (4 capas de decoder) + adaptador LoRA |
| Parametros totales | ~809M (modelo base) + adaptador LoRA (rango 128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | eslovaco (`sk`) como objetivo; el modelo base soporta multilingüe (evaluado en 37 idiomas FLEURS) |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA), repo de 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 128 aplicado sobre `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de tipo Whisper con 4 capas de decoder y ~809M de parámetros. Las matrices LoRA se insertan en las proyecciones de atención (q, k, v, out) y en las capas feed-forward (fc1, fc2) tanto del encoder como del decoder.

El entrenamiento usa un corpus interno curado de habla eslovaca compilado en KInIT que combina datos públicos e internos: SloPalSpeech, grabaciones de sesiones de consejos municipales, literatura leída, Mozilla Common Voice 24.0, TEDxSK y JumpSK, FLEURS (solo eslovaco) y grabaciones internas de KInIT. Las grabaciones con datos personales se anonimizaron antes de su uso y las muestras se filtraron por calidad con un umbral basado en CER validado contra varios modelos ASR. Durante el entrenamiento, el 75 % de los lotes se aumentó en línea con ruido de fondo sintético para mejorar la robustez en condiciones reales de grabación. Para preservar los demás idiomas se emplean datos de replay de habla pública con transcripciones humanas; no se dispone de más detalle sobre volumen de tokens ni sobre el uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) en eslovaco con WER de 11,73 % en Common Voice 24.0 y 6,62 % en el set interno de KInIT.
- Transcripción multilingüe: el modelo base cubre multilingüe y el adaptador mantiene los 37 idiomas FLEURS evaluados dentro de 5 puntos de WER de media respecto al base.
- Robustez a ruido de fondo gracias al aumento sintético aplicado en el 75 % de los lotes durante el entrenamiento.
- Detección y transcripción de habla leída, conversacional y de dominio municipal (sesiones de consejos).
- Capacidad de mezclar eslovaco con otros idiomas en un mismo despliegue (el caso de uso declarado por el autor).
- No incluye tool calling, agentes ni capacidades de visión o audio más allá de ASR; es un modelo específico de transcripción.

## Casos de uso

- Transcripción de actas de consejos municipales: el modelo se entrenó con grabaciones de sesiones de consejos municipales, por lo que es adecuado para transcribir reuniones administrativas eslovacas con ruido de sala y varios hablantes.
- Subtitulado de contenido audiovisual eslovaco: permite generar transcripciones para vídeos, pódcasts o conferencias en eslovaco con un WER de dos dígitos bajos en habla leída (Common Voice) y robustez a ruido en grabaciones reales.
- Atención al cliente en eslovaco: se puede desplegar como ASR en un pipeline de voz a texto para centros de llamadas eslovacos, manteniendo la capacidad multilingüe si llegan llamadas en checo, inglés o alemán.
- Despliegue multilingüe único: si la organización necesita eslovaco y además otros idiomas fuera del grupo checo, inglés, polaco, ucraniano, húngaro y alemán, este adaptador evita la degradación severa que provoca el fine-tune completo en los 31 idiomas restantes.
- Investigación en NLP eslovaco: sirve como referencia reproducible (licencia MIT, listado en SLAIH) para experimentos de adaptación LoRA en ASR de idiomas de bajos recursos.
- Accesibilidad y documentación hablada: transcripción de literatura leída y grabaciones internas para generar texto accesible o indexable en buscadores.
- Evaluación comparativa de adaptadores: al ser un LoRA de 0,4 GB sobre un base público, permite experimentar con mezcla de adaptadores y cuantización sin reentrenar el modelo completo.

## Benchmarks y rendimiento

WER y CER (menor es mejor). Eslovaco medido en Common Voice 24.0 test (5.239 muestras, público) y en un set interno de KInIT (9.317 muestras, no público, un tercio limpio y dos tercios con ruido aumentado).

| Modelo | CV24 WER | CV24 CER | Internal WER | Internal CER |
|---|---:|---:|---:|---:|
| kinit/whisper-large-v3-turbo-sk-lora | 11,73 % | 3,24 % | 6,62 % | 3,04 % |
| kinit/whisper-large-v3-turbo-sk (full fine-tune) | 9,21 % | 2,37 % | 5,46 % | 2,66 % |
| openai/whisper-large-v3-turbo (base) | 29,23 % | 9,41 % | 18,35 % | 9,11 % |

WER en FLEURS test para otros idiomas (se pasa el idioma al modelo):

| Idioma | Base | LoRA | Full fine-tune |
|---|---:|---:|---:|
| Checo | 11,9 % | 12,1 % | 12,2 % |
| Inglés | 5,3 % | 5,8 % | 6,4 % |
| Polaco | 6,4 % | 8,1 % | 9,2 % |
| Ucraniano | 7,6 % | 9,1 % | 10,2 % |
| Húngaro | 16,8 % | 17,1 % | 16,9 % |
| Alemán | 5,0 % | 6,0 % | 6,5 % |

WER medio por grupo de idiomas (cada idioma cuenta igual):

| Grupo | Base | LoRA | Full fine-tune |
|---|---:|---:|---:|
| Los seis idiomas anteriores | 8,8 % | 9,7 % | 10,2 % |
| Otros 31 idiomas FLEURS | 17,5 % | 22,4 % | 79,5 % |
| Media macro (50/50) | 13,2 % | 16,0 % | 44,9 % |
| Cercanos a eslovaco (9 eslavos) | 12,3 % | 19,2 % | 46,9 % |
| Medios (16 indoeuropeos) | 14,6 % | 18,8 % | 58,7 % |
| Distantes (12 no indoeuropeos) | 21,1 % | 23,0 % | 97,1 % |
| Europeos (27) | 14,8 % | 18,8 % | 50,2 % |
| No europeos (10) | 19,8 % | 24,4 % | 117,2 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo del adaptador ocupa 0,4 GB; el modelo base de ~809M parámetros requiere además su propio peso (no cuantificado en la ficha).
- GPU recomendadas: no disponible. Por tamaño del base (~809M) cabe en GPUs de consumo, pero no se especifica modelo concreto en la información.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño del base lo hace plausible, pero no hay datos confirmados.
- Opciones de despliegue: no disponible (solo se indica `library_name: peft` y pipeline `automatic-speech-recognition`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER eslovaco (CV24) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kinit/whisper-large-v3-turbo-sk-lora | ~809M + LoRA | no disponible | 11,73 % | MIT | Hugging Face (49 descargas) |
| kinit/whisper-large-v3-turbo-sk (full fine-tune) | ~809M | no disponible | 9,21 % | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo (base) | ~809M | no disponible | 29,23 % | no disponible | Hugging Face |

La colección KInIT ASR incluye además los seis tamaños de Whisper y los fine-tunes de NVIDIA NeMo (Canary, Parakeet), aunque no se aportan métricas comparativas de esos modelos en la información disponible.

## Limitaciones y advertencias

- El full fine-tune `kinit/whisper-large-v3-turbo-sk` obtiene mejor WER en eslovaco (9,21 % frente a 11,73 % en CV24); si solo se necesita eslovaco o eslovaco más los seis idiomas cercanos, el adaptador no es la mejor opción.
- El adaptador degrada el rendimiento en los 31 idiomas FLEURS restantes: 22,4 % de WER medio frente a 17,5 % del base, y 19,2 % en idiomas eslavos cercanos frente a 12,3 % del base.
- El set de evaluación interno de KInIT no es público, por lo que los valores de WER en ese conjunto no son verificables externamente.
- El autor declara fuera de alcance el streaming en tiempo real sin chunking adecuado y la transcripción en contextos críticos de seguridad sin revisión humana.
- No se dispone de información sobre sesgos, riesgo de alucinación específico, ni sobre cuantización o formatos GGUF.
- La licencia MIT permite uso comercial, pero el modelo base de OpenAI tiene sus propios términos que deben revisarse antes de producción.
- Solo se han registrado 49 descargas y 1 like, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kinit/whisper-large-v3-turbo-sk-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Full fine-tune: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
- Catálogo SLAIH: https://slaih.sk/en/catalog/whisper-large-v3-turbo-sk-lora
- Colección KInIT ASR: https://huggingface.co/collections/kinit/automatic-speech-recognition
- Dataset SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Common Voice 24.0 changelog: https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/CHANGELOG.md#corpus-240
- TEDxSK y JumpSK: https://nlp.kemt.fei.tuke.sk/speech/tedx
