# gomyway/halo-voice-qwen3-8b-brain

## Resumen

Halo voice qwen3-8b brain es un adaptador LoRA de rango 16 entrenado sobre Qwen/Qwen3-8B y publicado por el usuario gomyway bajo el paraguas de la competicion White Circle Halo (track ft-hf). El artefacto no es un modelo de lenguaje completo, sino un componente de un pipeline de voz: concretamente, un *rescorer* que recibe la lista de hipotesis (n-best) generada por un modelo de reconocimiento de voz congelado (denominado "ears" en la model card) y selecciona la transcripcion mas probable. El modelo base Qwen3-8B aporta la capacidad de modelado de lenguaje necesaria para puntuar esas hipotesis.

La relevancia de esta ficha es acotada: se trata de un checkpoint experimental de competicion, con cero descargas y cero likes en el momento de la consulta, cuyo peso principal (el adaptador LoRA) ocupa unos 0,1 GB. La model card menciona ademas un "reply brain" (el componente que genera respuestas habladas) que, segun el autor, aun no ha sido entrenado y cuyas metricas estan en blanco. Por tanto, el artefacto publico debe evaluarse unicamente como rescorer de ASR, no como un asistente de voz completo.

Arquitectonicamente hereda todo de Qwen3-8B (transformer denso de 8 mil millones de parametros) y anade el adaptador PEFT. El entrenamiento se realizo con la herramienta Halo (whitehalo 1.3.0) mediante preentrenamiento continuado sobre texto del dominio LibriSpeech reescrito en la forma de hipotesis de los ears, con seleccion de pesos exclusivamente sobre el split de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA de rango 16 |
| Parametros totales | 8 mil millones (modelo base); el adaptador LoRA es una fraccion (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye como adaptador safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible (el entrenamiento del rescorer usa texto en ingles de LibriSpeech) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer denso de 8 mil millones de parametros. Sobre el se entrena un adaptador LoRA de rango 16 durante 250 pasos mediante preentrenamiento continuado (continued pretraining) con la herramienta Halo (whitehalo 1.3.0). El objetivo del entrenamiento es que el modelo aprenda a puntuar listas n-best de hipotesis de ASR: los datos de entrenamiento son texto del dominio LibriSpeech (shards 0-3 de train-clean-100) reescrito en la forma de hipotesis que producen los ears, de modo que el modelo aprende a asignar mayor probabilidad a la transcripcion correcta frente a las alternativas erroneas. Los pesos del rescorer se seleccionaron unicamente sobre el split de desarrollo.

El texto de entrenamiento del modelo de lenguaje de dominio proviene de OpenSLR 11 (librispeech-lm-norm), con las lineas identicas a cualquier referencia congelada de dev/test/real-world eliminadas (249 lineas), en minusculas y sin puntuacion salvo apostrofes. El checkpoint seleccionado es `runs/lm-sft/qwen3-8b-librispeech-v2-r7/checkpoint-250`, sobre Qwen3-8B en la revision `b968826d`. Los "ears" (encoder MOSS-Audio-4B-Thinking, cabezas STT y de emocion, filtros mel, modelo KenLM y tokenizer BPE) son componentes congelados de VoiceEdge y no se entrenan en este artefacto.

## Capacidades

- Puntuacion y reordenacion (rescoring) de listas n-best de hipotesis de ASR: selecciona la mejor transcripcion entre las candidatas generadas por un modelo de voz congelado.
- Modelado de lenguaje de dominio LibriSpeech en ingles (texto en minusculas, sin puntuacion salvo apostrofes).
- Integracion como adaptador PEFT sobre Qwen3-8B, por lo que hereda las capacidades del base si se carga junto a el (generacion de texto, razonamiento, codigo), aunque el adaptador esta especializado en la tarea de rescoring.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio nativo ni modo thinking especifico para este adaptador.
- El "reply brain" (generacion de respuestas habladas) no esta entrenado en este artefacto; sus metricas no estan disponibles.

## Casos de uso

- Reordenacion de transcripciones en un pipeline de ASR: dado un n-best de 8 hipotesis generado por los ears, el rescorer puntua cada candidata y devuelve la de mayor probabilidad, reduciendo la tasa de error de palabra (WER) respecto al 1-best.
- Mejora de subtitulado automatico en ingles: aplicado sobre la salida de un sistema de reconocimiento de voz, permite corregir transcripciones en dominios acusticos limpios (dev clean WER 0,0249 frente a 0,0350 del 1-best).
- Reconocimiento en condiciones de ruido o campo lejano: el rescorer tambien mejora en el split "other" (0,0666 frente a 0,0863), por lo que es util en grabaciones no ideales.
- Investigacion en rescoring con modelos de lenguaje: sirve como referencia reproducible de un adaptador LoRA de rango 16 entrenado con Halo para comparar tecnicas de reordenacion.
- Prototipado de sistemas de voz en competiciones o entornos de evaluacion: el artefacto es ligero (0,1 GB) y se puede cargar sobre el base Qwen3-8B para experimentar con la seleccion de hipotesis.
- Evaluacion de pipelines ASR sobre VoxPopuli (ingles) y AMI SDM (campo lejano): la model card documenta slices de evaluacion reales de 300 muestras sobre estos conjuntos.

## Benchmarks y rendimiento

La model card proporciona cifras de WER en el split de desarrollo para el rescorer seleccionado:

| Conjunto | Ears 1-best WER | Rescorer seleccionado (WER) |
|---|---|---|
| Dev clean | 0,0350 | 0,0249 |
| Dev other | 0,0863 | 0,0666 |

No se han publicado en la informacion disponible resultados completos del stack de 8-best ni metricas de los conjuntos de evaluacion reales (VoxPopuli, AMI SDM, VoiceBench), ya que la tabla de la model card aparece truncada. Las cifras del "reply brain" estan en blanco porque ese componente no esta entrenado.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base Qwen3-8B debe cargarse aparte.
- VRAM estimada para inferencia del base en precision completa (bf16): en torno a 16 GB solo para pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits, el base ronda los 8-9 GB de VRAM; en 4 bits, en torno a 5-6 GB, lo que permite ejecucion en GPU de consumo como RTX 3090, RTX 4090 o RTX 4080.
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S; para desarrollo, RTX 4090 (24 GB) es suficiente en bf16.
- Opciones de despliegue: carga del adaptador PEFT sobre el base con transformers, o conversion a GGUF para llama.cpp/Ollama si se fusiona el adaptador; vLLM y TGI admiten adaptadores LoRA sobre el base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo voice qwen3-8b brain (este) | 8B base + LoRA r16 | no disponible | Rescoring ASR | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B | 8B | no disponible | LLM general | Apache 2.0 | Hugging Face |
| whisper-large-v3-turbo | no disponible | no disponible | ASR | MIT | Usado solo como comparacion, no se distribuye |
| VoiceEdge (ears congelados) | basado en MOSS-Audio-4B-Thinking | no disponible | ASR + emocion | Apache 2.0 | gomyway/VoiceEdge |

La comparativa con alternativas de rescoring especificas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint experimental de competicion, con cero descargas y cero likes; no hay evidencia de uso en produccion.
- El adaptador esta especializado en rescoring de ASR en ingles (dominio LibriSpeech); no debe esperarse buen rendimiento fuera de ese dominio o en otros idiomas.
- El "reply brain" no esta entrenado: el artefacto no genera respuestas habladas ni funciona como asistente de voz completo.
- Los ears, el modelo KenLM y el tokenizer BPE son componentes congelados de VoiceEdge y no forman parte del adaptador; su disponibilidad y versiones deben gestionarse por separado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero heredados del base Qwen3-8B.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion, pero exige conservar los archivos de licencia y aviso y nombrar el modelo base; los datos de entrenamiento (LibriSpeech, OpenSLR 11, VoxPopuli, AMI) requieren atribucion segun sus licencias (CC BY 4.0, CC0).
- La tabla de evaluacion de la model card esta truncada, por lo que no se pueden verificar los resultados del stack completo de 8-best ni de los conjuntos reales.
- El repositorio tiene un tamano de 0,1 GB y fue creado y actualizado el 2026-12-04; la madurez del artefacto es baja.

## Enlaces

- Hugging Face: https://huggingface.co/gomyway/halo-voice-qwen3-8b-brain
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup de la competicion: https://github.com/gomyway/halo/blob/voice/competition/SUBMISSION.md
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- VoiceEdge (ears congelados): https://huggingface.co/gomyway/VoiceEdge
- MOSS-Audio-4B-Thinking: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-4B-Thinking
- Kokoro-82M (TTS candidato): https://huggingface.co/hexgrad/Kokoro-82M
- LibriSpeech: https://www.openslr.org/12
- OpenSLR 11 (librispeech-lm-norm): https://www.openslr.org/resources/11
- VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- AMI: https://huggingface.co/datasets/edinburghcstr/ami
- VoiceBench: https://huggingface.co/datasets/hlt-lab/voicebench
