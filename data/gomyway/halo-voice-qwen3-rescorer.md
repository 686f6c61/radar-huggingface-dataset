# gomyway/halo-voice-qwen3-rescorer

## Resumen

Halo Voice Qwen3 Rescorer es un adaptador LoRA (PEFT) entrenado sobre Qwen/Qwen3-8B y Qwen/Qwen3-32B para la tarea de re-scoring de hipotesis ASR (reconocimiento automatico del habla). El modelo actua como un "rescorer": dado un conjunto de transcripciones candidatas generadas por un modelo acustico congelado ("ears"), selecciona la transcripcion mas probable, mejorando la tasa de error de palabra (WER) respecto al sistema base. Lo desarrolla el usuario gomyway en el contexto de la competicion White Circle Halo (track ft-hf).

El adaptador se entrena mediante preentrenamiento continuado sobre texto de dominio LibriSpeech escrito en el formato de hipotesis del sistema acustico, con un LoRA de rango 16 y 250 pasos. El resultado publicado reporta un WER de 0,0245 en test-clean y 0,0649 en test-other de LibriSpeech, frente a 0,0254 y 0,0692 del sistema de referencia VoiceEdge. Es relevante porque demuestra una via de bajo coste (adaptador pequeno sobre un LLM existente) para reducir errores de transcripcion en produccion sin reentrenar el modelo acustico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3 (base Qwen/Qwen3-8B y Qwen/Qwen3-32B) |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre modelo base de 8B/32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre LibriSpeech, corpus en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El componente entrenado es un adaptador LoRA de rango 16 aplicado sobre Qwen/Qwen3-8B (checkpoint b968826d), entrenado durante 250 pasos con la herramienta Halo (whitehalo 1.3.0) mediante preentrenamiento continuado sobre texto de dominio LibriSpeech escrito en la forma de las hipotesis generadas por el sistema acustico. Los pesos del rescorer se seleccionaron unicamente sobre el split de desarrollo. Existe tambien una variante fusionada con Qwen3-32B (referida como "locked Qwen3-32B-250 + Qwen3-8B v2 fusion") para la evaluacion final.

El sistema completo combina este rescorer con "ears" congelados (encoder MOSS-Audio-4B-Thinking, cabezas STT y de emocion de VoiceEdge, y un modelo de lenguaje n-grama KenLM con tokenizador BPE). El rescorer no entrena los ears: solo puntua y selecciona entre las hipotesis del n-best. La normalizacion de texto para la evaluacion usa Whisper EnglishTextNormalizer (normalizador "matched") y un normalizador basico mas estricto. Los datos de entrenamiento incluyen LibriSpeech train-clean-100 (shards 0-3) y OpenSLR 11 librispeech-lm-norm. La evaluacion real-world usa VoxPopuli en test, AMI SDM test y ruido/reverberacion de OpenSLR 28 RIRS_NOISES.

## Capacidades

- Re-scoring de hipotesis ASR: selecciona la mejor transcripcion de una lista n-best generada por un modelo acustico.
- Modelado de lenguaje de dominio: preentrenado sobre texto de dominio LibriSpeech.
- Integracion con pipeline ASR existente: funciona como etapa de post-procesado sobre hipsotesis congeladas.
- Evaluacion multilingue: no disponible (entrenado sobre corpus en ingles).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio o thinking mode: no disponible en este adaptador (el encoder de audio pertenece a los ears congelados, no al adaptador).

## Casos de uso

- Mejora de transcripcion en produccion: el rescorer se inserta como etapa final de un pipeline ASR y selecciona la hipotesis mas probable entre el n-best, reduciendo el WER sin reentrenar el modelo acustico. Es adecuado porque su entrenamiento esta especificamente orientado a esta tarea y reporta mejoras medibles frente al sistema base.
- Reconocimiento de voz en dominio especifico: al haberse entrenado sobre texto de dominio LibriSpeech, puede ajustarse a corpus con vocabulario y estilo similares (lectura de libros, audiolibros) para reducir errores de transcripcion en ese dominio.
- Evaluacion y comparacion de sistemas ASR: permite puntuar y seleccionar hipotesis de distintos modelos acusticos, util en benchmarks internos y en la seleccion de proveedores.
- Post-procesado de transcripciones en entornos ruidosos: la evaluacion incluye slices de VoxPopuli, AMI SDM (campo lejano) y ruido/reverberacion de OpenSLR 28, lo que lo hace aplicable a escenarios de audio real con condiciones adversas.
- Investigacion en re-scoring con LLM: sirve como referencia reproducible (adaptador LoRA pequeno, 0,4 GB) para estudiar como un LLM puede mejorar un sistema ASR congelado.
- Integracion en sistemas de voz conversacional: como componente de seleccion de transcripcion antes de pasar el texto a un "reply brain" o modulo de dialogo, aunque el cerebro de respuesta no esta entrenado en este artefacto.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Referencia |
|---|---|---|---|
| LibriSpeech test-clean (normalizador matched) | WER | 0,0245 | VoiceEdge publicado: 0,0254 |
| LibriSpeech test-other (normalizador matched) | WER | 0,0649 | VoiceEdge publicado: 0,0692 |
| LibriSpeech test-clean (normalizador basico) | WER | 0,0257 | no disponible |
| LibriSpeech test-other (normalizador basico) | WER | 0,0667 | no disponible |
| Dev clean (rescorer seleccionado) | Tasa de error | 0,0249 | ears congelados: 0,0350 |
| Dev other (rescorer seleccionado) | Tasa de error | 0,0666 | ears congelados: 0,0863 |
| Real-world ratio vs ears 1-best (matched, clean) | Ratio | 0,9325 | no disponible |
| Real-world ratio vs ears 1-best (matched, augmented) | Ratio | 0,9523 | no disponible |

Los resultados de held-out se calcularon en una pasada sobre 2620 utterances de test-clean y 2939 de test-other de LibriSpeech, con la fusion bloqueada Qwen3-32B-250 + Qwen3-8B v2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el adaptador ocupa 0,4 GB, pero requiere cargar el modelo base Qwen3-8B (o Qwen3-32B en la variante fusionada).
- GPU recomendadas: no disponible. Para el modelo base Qwen3-8B se necesitan GPUs con capacidad suficiente para un modelo de 8B (por ejemplo, A100, H100 o RTX 4090 con cuantizacion); para la variante de 32B, GPUs de mayor VRAM.
- Cabe en consumer GPU: no disponible de forma explicita; el adaptador en si es pequeno, pero la inferencia depende del modelo base.
- Opciones de despliegue: no disponible (el artefacto es un adaptador PEFT; el despliegue depende del framework usado con el modelo base, como vLLM, TGI o llama.cpp con el modelo base convertido).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER LibriSpeech) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Voice Qwen3 Rescorer (este) | LoRA r16 sobre Qwen3-8B/32B | no disponible | test-clean 0,0245 / test-other 0,0649 | Apache 2.0 | Hugging Face (adaptador) |
| VoiceEdge (referencia) | no disponible | no disponible | test-clean 0,0254 / test-other 0,0692 | Apache 2.0 | gomyway/VoiceEdge |
| whisper-large-v3-turbo | no disponible | no disponible | no disponible (solo comparacion) | MIT | OpenAI |

No se dispone de mas modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador es especifico para re-scoring ASR sobre hipotesis en formato de los ears de VoiceEdge; no es un modelo de proposito general.
- Entrenado sobre corpus en ingles (LibriSpeech); el soporte multilingue no esta disponible.
- El "reply brain" (modulo de respuestas habladas) no esta entrenado; los numeros asociados estan vacios.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible; al ser un re-scorer sobre hipotesis cerradas, el riesgo es menor que en generacion libre, pero no hay datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion, pero exige conservar licencia y avisos y nombrar el modelo base; ademas hay obligaciones de atribucion a VoiceEdge, OpenMOSS y otros componentes.
- El artefacto publico del adaptador esta pendiente segun la model card ("public artifact pending").
- Los resultados de evaluacion dependen del normalizador usado (matched vs basico); hay que tenerlo en cuenta al comparar cifras.
- La variante fusionada con Qwen3-32B requiere mas recursos que la de 8B.

## Enlaces

- Hugging Face: https://huggingface.co/gomyway/halo-voice-qwen3-rescorer
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup de la competicion: https://github.com/gomyway/halo/blob/voice/competition/SUBMISSION.md
- VoiceEdge: https://huggingface.co/gomyway/VoiceEdge
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- MOSS-Audio-4B-Thinking: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-4B-Thinking
- LibriSpeech: https://www.openslr.org/12
- VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- AMI: https://huggingface.co/datasets/edinburghcstr/ami
- VoiceBench: https://huggingface.co/datasets/hlt-lab/voicebench
