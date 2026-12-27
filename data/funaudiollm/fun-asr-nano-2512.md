# FunAudioLLM/Fun-ASR-Nano-2512

## Resumen
Fun-ASR-Nano-2512 es un modelo de reconocimiento automático del habla (ASR) end-to-end de 800 millones de parametros desarrollado por FunAudioLLM dentro del ecosistema de codigo abierto FunASR. Resuelve la transcripcion de audio en chino, ingles y japones, con una cobertura especialmente amplia del chino: 7 grupos dialectales (wu, cantonés, min, hakka, gan, xiang y jin) y 26 acentos regionales, ademas de reconocimiento de letras de canciones y de rap. El checkpoint se publico en diciembre de 2025 y se actualiza de forma continua; la version disponible incluye 6,1 GB de pesos en el repositorio de Hugging Face.

Su relevancia actual radica en que ofrece una alternativa abierta a Whisper con soporte nativo de streaming, hotwords, deteccion de actividad de voz y puntuacion, con licencia Apache 2.0 y despliegue tanto en GPU como en CPU (incluida una compilacion GGUF para llama.cpp). Frente al checkpoint hermano Fun-ASR-MLT-Nano-2512, que cubre 31 idiomas, este checkpoint se centra en una cobertura mas profunda de los dialectos y acentos del chino asiatico oriental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo end-to-end de reconocimiento del habla; libreria funasr) |
| Parametros totales | 800M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; existe una version GGUF para llama.cpp |
| Idiomas soportados | Chino (con 7 dialectos y 26 acentos regionales), ingles, japones, cantonés; la etiqueta del repositorio lista ademas coreano, vietnamita, indonesio, tailandes, malayo, tagalo, arabe, hindi y multilingue, pero la model card indica que el conjunto completo de 31 idiomas corresponde al checkpoint Fun-ASR-MLT-Nano-2512 |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del repositorio de 6,1 GB (formato nativo de FunASR); version GGUF disponible en Fun-ASR-Nano-GGUF |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del checkpoint, solo indica que se trata de un modelo de reconocimiento del habla end-to-end integrado en la libreria FunASR, con soporte para streaming, hotwords y reconocimiento de idioma. La documentacion del ecosistema menciona que Nano fue entrenado con decenas de millones de horas de audio ("tens of millions of hours"), lo que supone una diferencia sustancial frente al checkpoint MLT-Nano (cientos de miles de horas) y sugiere un enfasis en datos chinos con fuerte variabilidad dialectal y de acento.

No se ha publicado informacion sobre la composicion exacta del dataset, si hubo alineamiento por refuerzo (RLHF/DPO) o tecnicas de decodificacion especulativa. El repositorio declara el dataset como "custom" y enlaza al paper arXiv 2509.12508 en las etiquetas, que presumiblemente documenta los detalles de entrenamiento.

## Capacidades
- Transcripcion de voz a texto end-to-end en chino, ingles, japones y cantonés.
- Cobertura de 7 grupos dialectales chinos y 26 acentos regionales.
- Reconocimiento de letras de canciones y de habla rapida (rap).
- Decodificacion en streaming y transcripcion en tiempo real.
- Soporte de hotwords (listas de palabras clave) para sesgar el reconocimiento hacia dominios concretos.
- Deteccion de actividad de voz (VAD), puntuacion y diarizacion de hablantes integrados dentro de la herramienta FunASR.
- Despliegue via vLLM y llama.cpp (GGUF en CPU sin Python).
- Reconocimiento de palabras y eventos emocionales y sonoros del ecosistema FunASR (a traves de otros componentes del toolkit).

## Casos de uso
- Transcripcion de reuniones en chino con hablantes de mu san distintos dialectos: los 26 acentos regionales y 7 grupos dialectales permiten transcribir auditios donde Whisper pierde contenido al cambiar de region.
- Subtitulado de contenido audiovisual en streaming: la decodificacion en tiempo real y el modelo de 800M lo hacen adecuado para subtitulos en vivo con baja latencia.
- Atencion al cliente en call centers chinos: combina VAD, puntuacion y diarizacion del toolkit para procesar llamadas multi-turno sin postprocesado adicional.
- Procesamiento de contenido musical: reconocimiento de letras de canciones y rap es una capacidad rara en modelos ASR generalistas.
- Investigacion y analisis de corpus en ciencias sociales: transcripcion masiva de entrevistas con hablantes dialectales, con soporte de hotwords para terminologia especifica.
- Despliegue en edge o sin GPU: la version GGUF permite ejecutar transcripcion en CPU en equipos sin aceleracion, lo que facilita escenarios de privacidad donde el audio no sale del dispositivo.
- Generacion de datos para entrenamiento de modelos de voz en japones o ingles con acentos regionales: el checkpoint cubre acentos de esos idiomas y puede usarse como pseudo-etiquetador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El model-index del repositorio declara nombres de modelo pero sin entradas de resultados, y la model card no incluye tablas comparativas numericas (WER, CER, etc.).

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 800M de parametros, los pesos en precision de entrenamiento rondan los 1,6 GB (fp16) y con cuantizacion a 8 bits o 4 bits se reduce aproximadamente a 0,8 GB o 0,4 GB, aunque la model card no publica cifras concretas.
- GPU recomendadas: no especificadas en la model card. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia ser suficiente para inferencia, pero no hay datos oficiales.
- Tamano del repositorio: 6,1 GB, lo que incluye pesos y artefactos asociados.
- Opciones de despliegue: funasr (libreria oficial), vLLM (segun las etiquetas del repositorio), llama.cpp mediante GGUF en CPU sin Python.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512 | 800M | zh, en, ja, yue (+ dialectos y acentos), 31 idiomas solo en MLT-Nano | No disponible | Apache 2.0 | Streaming, hotwords, GGUF CPU |
| Fun-ASR-MLT-Nano-2512 | 800M | 31 idiomas (incluidos ko, vi, ar, hi) | No disponible | Apache 2.0 | Checkpoint hermano para cobertura multilingue amplia; entrenado con menos horas (cientos de miles) |
| Whisper (OpenAI) | 0,039M a 1,55B segun variante | ~99 idiomas | 30 s de audio por ventana | MIT | No publica cobertura dialectal china especifica ni streaming nativo; no es comparable en dialectos chinos |
| SenseVoiceSmall | No disponible | zh, yue, en, ja, ko | No disponible | MIT (segun repositorio) | Modelo mas pequeño del mismo ecosistema FunASR; la model card lo invoca como referencia |

No se dispone de datos de rendimiento (WER/CER) para realizar una comparativa cuantitativa fiable.

## Limitaciones y advertencias
- La model card aclara que el argumento de idioma guia la transcripcion pero no cambia el checkpoint: usar un idioma fuera de zh/en/ja/yue con este checkpoint no lo convierte en un modelo multilingue completo.
- El ruso queda explicitamente fuera de las listas de idiomas publicadas para ambos checkpoints.
- Para el conjunto completo de 31 idiomas (coreano, griego, etc.) hay que cargar Fun-ASR-MLT-Nano-2512, no este checkpoint.
- El cobertura de acentos regionales de ingles y japones esta declarada pero no cuantificada; el numero concreto de acentos solo se especifica para chino (26).
- Riesgo de alucinacion en audio con ruido o solapamiento de hablantes no evaluado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones de peso, pero conviene verificar la licencia de los datos de entrenamiento dado que el dataset figura como "custom".
- No hay datos publicados de rendimiento en benchmarks, por lo que la calidad real frente a Whisper o SenseVoice no puede verificarse con cifras.
- La model card recomienda un ejemplo en CPU como alternativa si falla el espacio de demostracion, lo que sugiere inestabilidad puntual de las demos alojadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Version GGUF: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-GGUF
- ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-Nano-2512
- ModelScope Studio: https://modelscope.cn/studios/FunAudioLLM/Fun-ASR-Nano
- Repositorio GitHub de Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Repositorio GitHub de FunASR: https://github.com/modelscope/FunASR
- SenseVoice: https://github.com/QwenAudio/SenseVoice
- FunClip: https://github.com/modelscope/FunClip
- Documentacion y guias de despliegue: https://www.funasr.com/en/docs/
- Guia de despliegue con llama.cpp: https://www.funasr.com/en/blog/funasr-llama-cpp-whisper-cpp-alternative.html
- Paper arXiv: https://arxiv.org/abs/2509.12508
- Demo web (ingles): https://funaudiollm-fun-asr-nano.hf.space/?demo=nano-en
- Demo web (mandarin): https://funaudiollm-fun-asr-nano.hf.space/?demo=nano-zh
- Demo web (cantonés): https://funaudiollm-fun-asr-nano.hf.space/?demo=nano-yue
- Demo web (japones): https://funaudiollm-fun-asr-nano.hf.space/?demo=nano-ja
- Checkpoint multilingue hermano: https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Coleccion Fun-ASR: https://huggingface.co/collections/FunAudioLLM/fun-asr-6b300d7f4f5cdcc24f0ede59
