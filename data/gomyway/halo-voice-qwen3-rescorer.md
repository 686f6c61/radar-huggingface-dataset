# gomyway/halo-voice-qwen3-rescorer

## Resumen

Halo voice qwen3 rescorer es un adaptador LoRA de rango 16 entrenado sobre Qwen3-8B para realizar tareas de rescoring (reordenación de hipótesis) en un pipeline de reconocimiento automático del habla (ASR). Lo desarrolla el usuario gomyway en el contexto de la competición White Circle Halo (pista ft-hf), utilizando la herramienta de entrenamiento Halo (whitehalo 1.3.0) publicada por whitecircle. El modelo no es un ASR completo: actúa como un modelo de lenguaje de dominio que, dada una lista de hipótesis generadas por un modelo acústico congelado (denominado "ears"), selecciona la transcripción más probable.

El problema que resuelve es el de la selección de la mejor hipótesis en decodificación ASR, un paso clásico de rescoring que tradicionalmente se aborda con modelos n-grama (KenLM) o modelos neuronales de lenguaje. Aquí se sustituye por un Qwen3-8B adaptado mediante continued pretraining sobre texto del dominio LibriSpeech, escrito en el formato de las hipótesis del modelo acústico. El adaptador tiene un tamaño de repositorio de 0,4 GB y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque demuestra un uso concreto de modelos de lenguaje grandes como componentes de un pipeline de voz open source, con métricas de error publicadas en el split de desarrollo (0,0249 en habla limpia y 0,0666 en habla "other") que mejoran las del modelo acústico congelado por sí solo (0,0350 y 0,0863). No obstante, el artefacto público está pendiente de publicación según la propia model card, y la parte de generación de respuestas habladas (reply brain) no está entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de rango 16) sobre transformer decoder Qwen3-8B; el pipeline completo incluye un encoder MOSS-Audio-4B-Thinking congelado y cabezas STT/emoción |
| Parametros totales | no disponible (el adaptador LoRA no declara recuento; el modelo base Qwen3-8B tiene 8 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el entrenamiento se realizó sobre texto en inglés de LibriSpeech y VoxPopuli en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El componente entrenado es un adaptador LoRA de rango 16 aplicado sobre Qwen3-8B (checkpoint base b968826d), entrenado durante 250 pasos mediante continued pretraining con la herramienta Halo (whitehalo 1.3.0). El corpus de entrenamiento es texto del dominio LibriSpeech (OpenSLR 11, librispeech-lm-norm), normalizado a minúsculas y sin puntuación salvo apóstrofos, y reformateado en la forma de las hipótesis del modelo acústico. Se eliminaron 249 líneas que coincidían con referencias de dev/test/real-world para evitar contaminación. La selección de pesos se hizo exclusivamente sobre el split de desarrollo.

El pipeline completo, según la model card, consta de: un modelo acústico congelado ("ears") basado en el encoder de MOSS-Audio-4B-Thinking con cabezas STT y de emoción, más un modelo n-grama KenLM con tokenizador BPE (componentes congelados de VoiceEdge); el rescorer LoRA aquí descrito; y un "reply brain" separado que escribiría respuestas habladas, el cual no está entrenado y cuyas métricas aparecen en blanco. Para la evaluación se usaron VoxPopuli en test (300 muestras) y AMI SDM test (300 muestras) como slices de rescoring en condiciones reales, además de aumentación con RIRS_NOISES de OpenSLR 28. El entrenamiento del reply brain, aún no realizado, contempla SFT sobre oasst2 y LibrAI do-not-answer con salidas de un profesor Qwen3-14B autoalojado.

## Capacidades

- Rescoring de hipótesis ASR: selecciona la mejor transcripción de una lista n-best generada por el modelo acústico congelado.
- Modelado de lenguaje de dominio: continued pretraining sobre texto del dominio LibriSpeech en formato de hipótesis.
- Integración en pipeline de voz: encaja con encoder MOSS-Audio-4B-Thinking, cabezas STT/emoción y KenLM como componentes congelados.
- Evaluación de WER: el pipeline reporta tasas de error sobre habla limpia y habla "other".
- Capacidades del modelo base Qwen3-8B (generación de texto, razonamiento, código, tool calling, etiquetas think) no están verificadas para este adaptador concreto; la model card no las documenta.
- El "reply brain" para respuestas habladas no está entrenado, por lo que la generación de respuestas no está disponible.
- No se documentan capacidades multilingües ni de visión/audio más allá del pipeline ASR descrito.

## Casos de uso

- Rescoring en pipelines ASR de producción: dado un n-best de un decoder acústico, el adaptador reordena las hipótesis para reducir el WER; es adecuado porque se entrenó específicamente sobre ese formato y muestra mejoras medibles en dev (0,0249 frente a 0,0350 en habla limpia).
- Transcripción de audio de dominio restringido: para corpus de lectura o habla con vocabulario acotado (tipo LibriSpeech), el modelo de lenguaje de dominio ajusta la selección de hipótesis sin reentrenar el modelo acústico.
- Investigación en rescoring neuronal: sirve como referencia reproducible de sustitución de KenLM por un LLM adaptado en la etapa de rescoring, con artefactos y scripts de Halo.
- Evaluación comparativa de modelos acústicos: al mantener fijo el rescorer, permite medir el impacto de cambios en el encoder o en las cabezas STT sobre el WER final.
- Prototipado de asistentes de voz: como pieza intermedia de un stack que incluye encoder MOSS, STT y TTS Kokoro-82M, aunque la parte de respuesta hablada no está entrenada.
- Docencia y experimentación con PEFT: el adaptador LoRA de rango 16 y 250 pasos es un ejemplo compacto de fine-tuning de un LLM de 8B para una tarea de dominio, replicable con Halo.

## Benchmarks y rendimiento

Datos de desarrollo publicados en la model card (selección congelada antes de evaluar en held-out):

| Conjunto | WER ears 1-best | WER rescorer seleccionado |
|---|---|---|
| Habla limpia (dev) | 0,0350 | 0,0249 |
| Habla "other" (dev) | 0,0863 | 0,0666 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de held-out (VoxPopuli, AMI) aparecen truncadas en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; como referencia, el modelo base Qwen3-8B en FP16 requiere aproximadamente 16 GB, y en cuantización de 4 bits alrededor de 5-6 GB, pero el adaptador no declara requisitos propios.
- GPU recomendadas: no disponibles; para el modelo base Qwen3-8B se suelen emplear A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: previsiblemente sí con el modelo base cuantizado (RTX 4090 de 24 GB en FP16, o GPUs de 8-12 GB en 4 bits), aunque no está confirmado para este adaptador.
- Opciones de despliegue: PEFT sobre el modelo base con transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo voice qwen3 rescorer (este) | LoRA r16 sobre Qwen3-8B | no disponible | Rescoring ASR con LLM adaptado | Apache 2.0 | Artefacto público pendiente según model card |
| KenLM n-grama (VoiceEdge) | no aplica (n-grama) | no aplica | Rescoring clásico | Apache 2.0 | Congelado en el pipeline |
| whisper-large-v3-turbo | no disponible | no disponible | ASR extremo a extremo | MIT | Público (solo comparación, no incluido) |

No se dispone de datos de rendimiento comparables entre estos sistemas en la información proporcionada, salvo la mejora del rescorer frente a las "ears" congeladas en dev.

## Limitaciones y advertencias

- El artefacto público del adaptador está pendiente de publicación según la propia model card; el repositorio existe pero puede no contener los pesos finales.
- El "reply brain" no está entrenado: el sistema no genera respuestas habladas y las métricas asociadas están en blanco.
- El adaptador está entrenado sobre texto en inglés del dominio LibriSpeech; no se documenta soporte multilingüe.
- Riesgo de sobreajuste al dominio: el vocabulario y el estilo de las hipótesis de entrenamiento pueden no generalizar a otros decodificadores o dominios.
- No se han publicado resultados en held-out en la información disponible (la tabla aparece truncada), por lo que la generalización más allá de dev no está verificada.
- Dependencia de componentes congelados de VoiceEdge y MOSS-Audio-4B-Thinking con obligaciones de atribución.
- Riesgo de alucinación del modelo base Qwen3-8B si se usa fuera de la tarea de rescoring para la que se adaptó.
- Licencia Apache 2.0 permite uso comercial, pero exige conservar avisos y atribuir al modelo base y a los componentes de terceros.
- No se documentan sesgos específicos; al entrenarse sobre LibriSpeech y datos de voz, pueden heredarse sesgos de esos corpus.

## Enlaces

- Hugging Face: https://huggingface.co/gomyway/halo-voice-qwen3-rescorer
- Repositorio de entrenamiento Halo: https://github.com/whitecircle/halo
- Writeup de la competición: https://github.com/gomyway/halo/blob/voice/competition/SUBMISSION.md
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- VoiceEdge (componentes congelados): https://huggingface.co/gomyway/VoiceEdge
- MOSS-Audio-4B-Thinking: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-4B-Thinking
- Kokoro-82M (TTS candidato): https://huggingface.co/hexgrad/Kokoro-82M
- whisper-large-v3-turbo (comparación): https://huggingface.co/openai/whisper-large-v3-turbo
- LibriSpeech LM norm: https://www.openslr.org/resources/11
- VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- AMI: https://huggingface.co/datasets/edinburghcstr/ami
- VoiceBench: https://huggingface.co/datasets/hlt-lab/voicebench
