# navox-ai/FireRedASR2-AED

## Resumen

FireRedASR2-AED es el componente de reconocimiento automático del habla (ASR) del sistema FireRedASR2S, una suite industrial todo-en-uno desarrollada por el equipo FireRedTeam (publicada en el espacio navox-ai en Hugging Face). El sistema integra cuatro modulos en un unico pipeline: ASR, deteccion de actividad de voz (VAD), identificacion de idioma hablado (LID) y prediccion de puntuacion (Punc). FireRedASR2-AED corresponde a la variante basada en arquitectura AED (Attention-based Encoder-Decoder), frente a la variante FireRedASR2-LLM publicada por separado.

El modelo resuelve la transcripcion de voz y canto en mandarin, dialectos y acentos chinos, ingles y situaciones de code-switching, con un rendimiento cercano al estado del arte en benchmarks publicos de mandarin (3,05 % CER medio) y dialectos chinos (11,67 % CER medio). Su relevancia radica en combinar precision industrial con una licencia permisiva (Apache 2.0) y un peso de repositorio contenido (4,7 GB), lo que facilita su despliegue en entornos de produccion.

La informacion disponible no detalla el numero de parametros, la longitud de contexto ni la composicion exacta del dataset de entrenamiento; estos datos se marcan como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basado en atencion (AED) para ASR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), chino mandarin (zh), dialectos y acentos chinos, code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 4,7 GB) |

## Arquitectura y entrenamiento

FireRedASR2-AED emplea una arquitectura AED (Attention-based Encoder-Decoder), un esquema clasico en sistemas ASR industriales que combina un codificador acustico con un decodificador autorregresivo basado en atencion. Forma parte del sistema FireRedASR2S, que orquesta en un unico pipeline los modulos FireRedASR2 (ASR), FireRedVAD (deteccion de voz, 0,6 M de parametros, con soporte de streaming y etiquetas multiples para voz, canto y musica), FireRedLID (identificacion de idioma hablado para mas de 100 idiomas y mas de 20 dialectos chinos) y FireRedPunc (prediccion de puntuacion estilo BERT para chino e ingles).

La informacion proporcionada no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se publica junto a su informe tecnico (arXiv:2603.10420) y su codigo de inferencia en el repositorio oficial de GitHub.

## Capacidades

- Transcripcion de voz y canto en mandarin, dialectos y acentos chinos, ingles y code-switching.
- Reconocimiento automatico del habla (ASR) de extremo a extremo con decodificacion basada en atencion.
- Integracion en un pipeline todo-en-uno con deteccion de actividad de voz (VAD) para segmentar audio.
- Identificacion de idioma hablado (LID) para mas de 100 idiomas y mas de 20 dialectos chinos (a traves del modulo FireRedLID del sistema).
- Prediccion de puntuacion en chino e ingles (modulo FireRedPunc).
- Procesamiento de audio de entrada en formato 16 kHz, 16 bits, mono PCM.
- API de Python para integracion programatica (`FireRedAsr2System.process`).

## Casos de uso

- Transcripcion de reuniones y actas: el pipeline acepta audio PCM de 16 kHz y devuelve texto con puntuacion gracias a FireRedPunc, lo que permite generar actas legibles de reuniones en mandarin o ingles sin postprocesado adicional.
- Subtitulado automatico de video: la combinacion de VAD (para segmentar silencios) y ASR permite generar subtitulos sincronizados en contenido con habla y musica, incluyendo casos de code-switching chino-ingles.
- Atencion al cliente en centros de llamadas: el modelo transcribe conversaciones multi-turno en mandarin y dialectos, y el modulo LID identifica el idioma del interlocutor para enrutar la llamada al agente adecuado.
- Transcripcion de contenido musical y karaoke: FireRedVAD soporta etiquetas de canto y musica, y FireRedASR2 transcribe canto, lo que habilita la generacion de letras sincronizadas.
- Analitica de audio a gran escala: con licencia Apache 2.0 y un repositorio de 4,7 GB, el sistema puede desplegarse en infraestructura propia para procesar grandes volumenes de audio sin costes de API de terceros.
- Investigacion en dialectologia y linguistica: los benchmarks publicados sobre 19 conjuntos de dialectos y acentos chinos permiten usar el modelo como referencia para estudiar variedades linguisticas y evaluar otros sistemas ASR.
- Accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en entornos donde se habla chino mandarin o ingles.

## Benchmarks y rendimiento

Resultados publicados en la model card (CER medio, menor es mejor):

| Modelo | Mandarin (CER medio %) | Dialectos (CER medio %) |
|---|---|---|
| FireRedASR2-LLM | 2,89 | 11,55 |
| FireRedASR2-AED | 3,05 | 11,67 |
| Doubao-ASR | 3,69 | 15,39 |
| Qwen3-ASR | 3,76 | 11,85 |

Los datos de mandarin corresponden a 4 benchmarks publicos; los de dialectos, a 19 benchmarks publicos de dialectos y acentos chinos. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K (no aplicables a un modelo ASR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de pesos ocupa 4,7 GB, por lo que en precision completa se requiere al menos ese volumen de memoria, mas el overhead del runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del repositorio, una GPU consumer con 8-12 GB de VRAM podria ser suficiente en principio, aunque no se confirma.
- Cabe en GPU consumer: probablemente si, segun el tamano del repositorio, pero no confirmado por el autor.
- Opciones de despliegue: el autor proporciona codigo de inferencia en el repositorio oficial de GitHub (paquete `fireredasr2s`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Mandarin (CER %) | Dialectos (CER %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FireRedASR2-AED | ASR AED | 3,05 | 11,67 | Apache 2.0 | Hugging Face + GitHub |
| FireRedASR2-LLM | ASR basado en LLM | 2,89 | 11,55 | no disponible | Hugging Face |
| Doubao-ASR | ASR comercial | 3,69 | 15,39 | no disponible | no disponible |
| Qwen3-ASR | ASR | 3,76 | 11,85 | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks publicados se centran en mandarin, dialectos chinos e ingles; el rendimiento en otros idiomas no esta documentado.
- No se detallan sesgos conocidos ni el impacto diferencial por acento, genero o edad.
- Riesgo de alucinacion inherente a los modelos generativos de secuencias: el decodificador autorregresivo puede producir texto plausible no presente en el audio, especialmente con ruido o audio de baja calidad.
- La longitud de contexto y el maximo de audio procesable por llamada no estan especificados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del repositorio y del informe tecnico para confirmar el alcance.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio pertenece a un espacio (navox-ai) distinto del equipo original (FireRedTeam); conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- No se especifican requisitos de formato de audio mas alla de 16 kHz, 16 bits, mono PCM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/navox-ai/FireRedASR2-AED
- Repositorio oficial de codigo: https://github.com/FireRedTeam/FireRedASR2S
- Informe tecnico (arXiv): https://arxiv.org/abs/2603.10420
- Paper en Hugging Face: https://huggingface.co/papers/2603.10420
- Modelos del equipo FireRedTeam: https://huggingface.co/FireRedTeam
- Blog del equipo: https://fireredteam.github.io/demos/firered_asr/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/FireRedTeam/FireRedASR
- Modelo FireRedASR2-LLM: https://huggingface.co/FireRedTeam/FireRedASR2-LLM
