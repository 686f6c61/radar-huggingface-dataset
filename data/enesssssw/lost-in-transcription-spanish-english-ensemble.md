# enesssssw/lost-in-transcription-spanish-english-ensemble

## Resumen

Este repositorio no contiene un modelo único, sino un conjunto de diez miembros de ensemble para reconocimiento automático del habla (ASR) en contextos de alternancia de código español-inglés (code-switching). Lo publica el equipo WAXAL (Enes Kulak y Roman ZFTurbo) como solución que obtuvo el segundo puesto en la pista Spanish-English de la competición Lost in Transcription, organizada por Mozilla Data Collective, con un WER privado de 0,0998 y público de 0,0993.

La relevancia del conjunto reside en su heterogeneidad arquitectónica: combina modelos de distinta familia y tamaño (Qwen3-Omni-30B-A3B en variante thinker, Voxtral-Small-24B, Whisper large-v3, un Conformer-CTC de NVIDIA, Qwen3-ASR-1.7B, Cohere Transcribe 2B, Parakeet Ultra 0,6B y Phi-4-multimodal-instruct) afinados exclusivamente sobre el corpus Bangor Miami, con separación de hablantes respecto a validación y sin entrenar nunca sobre el conjunto de desarrollo de la competición.

El sistema funciona como un ensemble de votación a nivel de palabra (ROVER ponderado) con pesos 20/20/16/16/16/10/8/8/8/8. Los WER individuales en desarrollo van de 0,090 (Whisper) a 0,212 (Conformer), mientras que la votación conjunta alcanza 0,075, lo que ilustra el valor de la diversidad de miembros. El repositorio ocupa 74,6 GB y no está pensado para usar un miembro aislado, sino el pipeline completo de decodificación y votación incluido en el código de la solución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble heterogéneo: Qwen3-Omni-30B-A3B (MoE, thinker), Voxtral-Small-24B (Mistral), Whisper large-v3 (transformer encoder-decoder), Conformer-CTC large, Qwen3-ASR-1.7B, Cohere Transcribe 2B, Parakeet Ultra 0,6B TDT, Phi-4-multimodal-instruct |
| Parametros totales | Suma de diez miembros; el mayor es Qwen3-Omni-30B-A3B (30B totales) y el menor Parakeet Ultra 0,6B; total del repo 74,6 GB |
| Parametros activos | 3B en el miembro Qwen3-Omni-30B-A3B (MoE); el resto son densos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ int4 (expertos de Omni), FP8 dynamic (Voxtral), bf16 (Qwen3-ASR, Cohere, Parakeet, Omni en atención), fp16 (Whisper); LoRA r16 y r32 en varios miembros |
| Idiomas soportados | es, en (con alternancia de código) |
| Licencia | Mixta por miembro (mixed-per-member): Apache-2.0 en Omni, Voxtral, Whisper, Qwen3-ASR y Cohere; NGC Terms of Use en Conformer; CC-BY-4.0 en Parakeet; MIT en Phi-4 |
| Formato de pesos | safetensors, state dict de PyTorch (Conformer), adaptadores peft/LoRA, delta.pt |

## Arquitectura y entrenamiento

El ensemble agrupa modelos de tres paradigmas distintos: encoder-decoder clásicos de ASR (Whisper large-v3, Conformer-CTC large de NVIDIA), modelos multimodales grandes adaptados a audio (Qwen3-Omni-30B-A3B, Voxtral-Small-24B, Phi-4-multimodal-instruct) y modelos ASR específicos más compactos (Qwen3-ASR-1.7B, Cohere Transcribe 2B, Parakeet Ultra 0,6B TDT). Esta diversidad es deliberada: los errores de cada familia son en buena medida independientes, lo que permite que la votación ROVER ponderada reduzca el WER muy por debajo del mejor miembro individual.

El entrenamiento se limita al corpus Bangor Miami de alternancia español-inglés, usando los pliegues A y B con separación de hablantes respecto a validación. Según el miembro, la adaptación es un fine-tune completo (Conformer, Cohere, Parakeet), una LoRA fusionada (Whisper r32, Qwen3-ASR) o un adaptador LoRA aplicado en tiempo de arranque (Omni r16 sobre atención q/k/v/o, Voxtral r16). El miembro Omni es un checkpoint híbrido con expertos en AWQ int4 y atención en bf16, sin el módulo talker/code2wav. No se documentan datos de RLHF ni DPO; la innovación técnica principal es el esquema de votación a nivel de palabra con pesos calibrados y las reglas de escritura del código de solución.

## Capacidades

- Transcripción de voz a texto en español, inglés y alternancia de código dentro de un mismo enunciado.
- Ensemble por votación ROVER ponderada a nivel de palabra, con pesos por miembro (20/20/16/16/16/10/8/8/8/8).
- Decodificación y reglas de escritura implementadas en el código de la solución (no en los pesos).
- Miembros multimodales (Qwen3-Omni, Phi-4-multimodal, Voxtral) conservan arquitecturas de audio-lenguaje, aunque aquí se usan solo para ASR.
- Soporte de adaptadores LoRA aplicados en el arranque (Omni, Voxtral) y fusionados (Whisper, Qwen3-ASR).
- No se documenta tool calling, function calling ni razonamiento multi-paso orientado a agentes.
- Capacidades multilingües limitadas a es y en según los tags del repositorio.

## Casos de uso

- Transcripción de reuniones bilingües español-inglés: el ensemble está diseñado específicamente para enunciados con alternancia de código, un escenario donde los ASR monolingües fallan con frecuencia; la votación entre diez miembros mitiga errores puntuales de cada familia.
- Subtitulado de contenido audiovisual para comunidades bilingües (por ejemplo, Miami): el WER de 0,075 en desarrollo sugiere calidad suficiente para subtítulos asistidos con revisión humana.
- Investigación en ASR code-switching: el repositorio sirve como referencia reproducible de un pipeline de ensemble multiarquitectura con separación de hablantes y pesos de votación documentados.
- Evaluación comparativa de modelos ASR: al incluir diez miembros con WER individuales conocidos (de 0,090 a 0,212), permite estudiar qué arquitecturas aportan más a un ensemble en condiciones de code-switching.
- Atención al cliente en centros bilingües: transcripción de llamadas con mezcla de idiomas para su posterior análisis o indexación, usando el pipeline completo en lugar de un miembro aislado.
- Generación de datos etiquetados: las transcripciones del ensemble pueden servir como pseudoetiquetas de alta calidad para ampliar corpus de entrenamiento en dominios con pocos datos anotados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER privado (competición) | 0,0998 |
| WER público (competición) | 0,0993 |
| WER en desarrollo, votación del ensemble | 0,075 |
| WER en desarrollo, mejor miembro individual (Whisper) | 0,090 |
| WER en desarrollo, peor miembro individual (Conformer) | 0,212 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un sistema ASR; los únicos datos son los WER de la competición y del conjunto de desarrollo.

## Requisitos de hardware

- El repositorio completo ocupa 74,6 GB; cargar todos los miembros simultáneamente requiere del orden de 80 GB de VRAM o más, por lo que una GPU de 80 GB (A100, H100) es el mínimo práctico para el pipeline completo en memoria.
- El miembro mayor, Qwen3-Omni-30B-A3B en AWQ int4 con atención bf16, ocupa 21 GB y puede ejecutarse en una RTX 4090 (24 GB) o A6000.
- Voxtral-Small-24B en FP8 dynamic requiere aproximadamente 24 GB, ajustado en una RTX 4090 y cómodo en A100/H100.
- Whisper large-v3 en fp16 ronda los 3 GB y cabe en GPUs consumer de gama media (RTX 3060 12 GB, RTX 4070).
- Qwen3-ASR-1.7B, Cohere Transcribe 2B y Parakeet Ultra 0,6B en bf16 caben en GPUs consumer de 8-12 GB.
- El Conformer-CTC large en PyTorch requiere cargar su state dict y SentencePiece mediante el port incluido; su huella es moderada pero depende del framework.
- Opciones de despliegue: el repositorio proporciona código de inferencia propio (`src/inference/download_weights.py` y scripts asociados); no se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- No se han publicado datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este ensemble (WAXAL) | 10 miembros, hasta 30B | no disponible | Ensemble ROVER code-switching es-en | Mixta por miembro | Hugging Face, 0 descargas |
| Whisper large-v3 (miembro) | ~1,55B | 30 s de audio por ventana | Encoder-decoder ASR monolingüe/multilingüe | Apache-2.0 | Abierto, ampliamente desplegado |
| Voxtral-Small-24B (miembro) | 24B | no disponible | Audio-lenguaje Mistral | Apache-2.0 | Abierto |
| Qwen3-ASR-1.7B (miembro) | 1,7B | no disponible | ASR específico | Apache-2.0 | Abierto |

No se dispone de comparativas con otros ensembles de code-switching en la información proporcionada; la referencia más directa es el propio conjunto de miembros individuales, cuyos WER en desarrollo (0,090-0,212) quedan por encima del 0,075 de la votación.

## Limitaciones y advertencias

- El ensemble está afinado exclusivamente sobre Bangor Miami; su generalización a otros dialectos, acentos o dominios no está documentada.
- Los pesos están pensados para usarse junto con el código de votación y las reglas de escritura; usar un miembro aislado degrada el rendimiento respecto al 0,075 de WER del ensemble.
- La licencia es mixta por miembro: el Conformer hereda NGC Terms of Use y el Cohere requiere aceptar los términos de su modelo base, lo que complica el uso comercial del conjunto completo.
- El corpus de entrenamiento Bangor Miami es GPL-3.0-or-later; conviene revisar las implicaciones de licencia antes de un despliegue comercial.
- Riesgo de alucinación inherente a los miembros multimodales (Qwen3-Omni, Voxtral, Phi-4), que pueden generar texto no presente en el audio en condiciones de ruido.
- No hay datos publicados sobre sesgos por género, edad o variedad dialectal.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria independiente de los resultados reportados.
- El tamaño total (74,6 GB) y la necesidad de cargar varios modelos a la vez encarecen el despliegue en producción frente a un ASR monolítico.

## Enlaces

- Hugging Face: https://huggingface.co/enesssssw/lost-in-transcription-spanish-english-ensemble
- Repositorio de código y write-up: https://github.com/enes3774/lost-in-transcription-spanish-english
- Competición Lost in Transcription: https://competitions.mozilladatacollective.com/competitions/2/lost-in-transcription-sp-en/
- Enlace de licencia: https://github.com/drivendataorg/competition-winners
- Modelo base Qwen3-Omni-30B-A3B: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Modelo base Voxtral-Small-24B (FP8): https://huggingface.co/RedHatAI/Voxtral-Small-24B-2507-FP8-dynamic
- Modelo base Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
- Modelo base Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo base Cohere Transcribe: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Modelo base Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo base Phi-4-multimodal-instruct: https://huggingface.co/microsoft/Phi-4-multimodal-instruct
