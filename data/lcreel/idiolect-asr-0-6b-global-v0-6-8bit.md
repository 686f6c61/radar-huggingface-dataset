# lCREEl/idiolect-asr-0.6b-global-v0.6-8bit

## Resumen

Idiolect-ASR 0.6B Global v0.6 es un modelo de reconocimiento automatico del habla (ASR) multilingue para coreano, ingles, japones y chino, desarrollado por el usuario lCREEl como un ajuste fino del modelo Qwen3-ASR-0.6B de Alibaba. El modelo parte de la base arquitectonica de Qwen3-ASR y aplica LoRA con rango 24 sobre el decodificador manteniendo congelada la torre de audio, entrenado sobre 23.822 muestras reales y sinteticas durante 2 epocas con aumento de forma de onda. El resultado se distribuye cuantizado a 8 bits en formato MLX, con un tamano de 959,6 MB.

La propuesta del modelo es el dictado limpio en una sola pasada: elimina muletillas, resuelve auto-correcciones del hablante, aplica normalizacion de formato inverso (ITN) para numeros y unidades, y anade puntuacion, todo ello entre los cuatro idiomas soportados. Ademas incorpora tres mecanismos poco habituales en ASR: un modo de RAG acustico con vocabulario personalizado resistente a distractores foneticos (hard negatives), continuidad de contexto entre dos turnos para resolver homofonos, y un modo de estilo adaptado a aplicaciones de chat que preserva expresiones coloquiales como la risa escrita.

El modelo tiene 782 millones de parametros reales segun los pesos safetensors, aunque el nombre comercial indica 0,6B. Es relevante para desarrolladores que trabajan en entornos Apple Silicon, ya que la libreria MLX esta optimizada para chips M-series, y para quienes necesitan un ASR ligero multilingue con personalizacion de vocabulario sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (base Qwen3-ASR), torre de audio congelada, LoRA r=24 en el decodificador |
| Parametros totales | 782.426.112 (segun safetensors); el nombre comercial indica 0,6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit (959,6 MB); no se documentan otras variantes |
| Idiomas soportados | Coreano, ingles, japones, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-ASR-0.6B, un sistema ASR de tipo encoder-decoder con una torre de audio que procesa la senal acustica y un decodificador de lenguaje que genera la transcripcion. En este ajuste fino, la torre de audio permanece congelada y solo se entrena un adaptador LoRA de rango 24 sobre el decodificador, lo que reduce drasticamente el coste de entrenamiento y preserva las capacidades acusticas del modelo base. El entrenamiento utilizo 23.822 muestras reales y sinteticas durante 2 epocas con aumento de forma de onda (waveform augmentation) para mejorar la robustez frente a variaciones de grabacion.

Los pesos finales se cuantizaron a 8 bits en formato MLX, lo que reduce el repositorio a 1,0 GB y permite ejecucion en hardware Apple Silicon. La model card reporta mejoras sustanciales frente al modelo base: en KsponSpeech (coreano espontaneo real) el error baja de 0,2740 a 0,1536 (-44%), y en el conjunto de disfluencias en ingles de 0,1457 a 0,0456 (-69%). En los conjuntos FLEURS reales de los cuatro idiomas los errores se situan entre 0,0398 (ingles) y 0,0755 (japones), sin bucles de repeticion. No se documentan detalles sobre la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones de decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en una sola pasada para coreano, ingles, japones y chino.
- Dictado limpio: eliminacion de muletillas, resolucion de auto-correcciones y aplicacion de puntuacion.
- Normalizacion de formato inverso (ITN): conversion de numeros y unidades habladas a su forma escrita.
- RAG acustico con vocabulario personalizado mediante el parametro `vocab=`: utiliza terminos personalizados foneticamente coincidentes e ignora distractores irrelevantes (91,7% de acierto en la evaluacion de hard negatives).
- Continuidad de contexto de dos turnos mediante el parametro `ctx=`: resuelve homofonos y contexto continuado a partir de la locucion anterior (0,0000 de error en la evaluacion de dos turnos retenida).
- Estilo adaptado a la aplicacion mediante `style=casual`: preserva expresiones coloquiales naturales (por ejemplo, risa escrita) en aplicaciones de chat mientras mantiene limpio el texto formal.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Dictado de notas de reunion multilingues: el modelo transcribe en una sola pasada conversaciones en coreano, ingles, japones o chino, aplicando puntuacion y normalizando numeros y unidades, lo que reduce el postprocesado manual.
- Subtitulado de contenido audiovisual: con errores de entre 0,0398 y 0,0755 en los conjuntos FLEURS reales y sin bucles de repeticion, es adecuado para generar subtitulos en los cuatro idiomas con revision humana ligera.
- Asistentes de voz en aplicaciones de chat: el modo `style=casual` permite conservar risas y expresiones coloquiales en mensajes de chat sin ensuciar el texto formal, util para plataformas de mensajeria con entrada por voz.
- Transcripcion con vocabulario de dominio: el parametro `vocab=` permite introducir terminos tecnicos, nombres propios o jerga de un sector y resistir distractores foneticos, con un 91,7% de acierto en la evaluacion de hard negatives; aplicable a transcripcion medica, legal o de ingenieria.
- Desambiguacion de homofonos en conversaciones: el parametro `ctx=` mantiene el contexto del turno anterior, lo que resulta util en sistemas de dictado por turnos o en interfaces conversacionales donde la locucion previa condiciona la interpretacion.
- Prototipado en Apple Silicon: al estar en formato MLX 8-bit con 959,6 MB, se puede ejecutar en portatiles Mac con chip M-series para pruebas locales de ASR sin depender de GPU dedicada.
- Limpieza de transcripciones espontaneas: la mejora del 44% en KsponSpeech y del 69% en disfluencias en ingles lo hace apropiado para procesar audio espontaneo (entrevistas, podcasts) donde el habla natural incluye correcciones y muletillas.

## Benchmarks y rendimiento

| Conjunto | Modelo base Qwen3-ASR-0.6B | Idiolect-ASR v0.6 | Mejora |
|---|---|---|---|
| ksponspeech_ko (coreano espontaneo real) | 0,2740 | 0,1536 | -44% |
| ko_fleurs_v06_eval | No disponible | 0,0400 | No disponible |
| ja_fleurs_real_eval | No disponible | 0,0755 | No disponible |
| zh_fleurs_real_eval | No disponible | 0,0473 | No disponible |
| en_fleurs_real_eval | No disponible | 0,0398 | No disponible |
| disfluency_en | 0,1457 | 0,0456 | -69% |
| Hard-negative RAG eval (acierto) | No disponible | 91,7% | No disponible |
| 2-turn context eval (error) | No disponible | 0,0000 | No disponible |
| Unseen `vocab=` hit rate (KO-EN / EN / JA / ZH) | No disponible | 100% / 100% / 100% / 100% | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los datos anteriores corresponden a metricas de error de transcripcion (tasa de error de palabra) y evaluaciones especificas del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado a 8 bits con 959,6 MB de pesos, el modelo requiere aproximadamente 1 GB de memoria para los pesos, mas el overhead del runtime MLX.
- GPU recomendadas: el formato MLX esta optimizado para Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se documenta soporte para GPU NVIDIA o AMD en esta distribucion.
- Cabe en GPU consumer: si, en cualquier Mac con chip M-series; en el ecosistema Apple es un modelo de gama baja en requisitos.
- Opciones de despliegue: libreria MLX (mlx-lm / mlx para audio); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Idiolect-ASR 0.6B Global v0.6 | 782 M (nominal 0,6B) | No disponible | KO, EN, JA, ZH | Apache 2.0 | MLX 8-bit |
| Qwen3-ASR-0.6B (base) | 0,6B | No disponible | Multilingue (segun modelo base) | No disponible en la informacion | Safetensors |
| Whisper large-v3 (referencia de categoria) | 1,55B | 30 s de audio | Multilingue | MIT | Safetensors, GGUF, etc. |

La comparativa con Whisper large-v3 se incluye como referencia de categoria, pero no se dispone de datos de rendimiento comparables en la informacion proporcionada. Frente a su modelo base, Idiolect-ASR mejora la tasa de error en coreano espontaneo y disfluencias en ingles, y anade mecanismos de vocabulario personalizado y contexto de dos turnos que el modelo base no documenta.

## Limitaciones y advertencias

- Solo cubre cuatro idiomas (coreano, ingles, japones y chino); no se documenta soporte para castellano ni otras lenguas.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay pesos en safetensors estandar, GGUF ni otras variantes documentadas.
- El modelo se ha ajustado con LoRA sobre un decodificador congelado en la torre de audio; puede heredar sesgos acusticos y linguisticos del modelo base Qwen3-ASR-0.6B.
- Riesgo de alucinacion y de bucles de repeticion: la model card reporta cero bucles en los conjuntos evaluados, pero no se garantiza en audio fuera de distribucion.
- Las metricas de rendimiento (91,7% en RAG, 0,0000 en contexto de dos turnos) provienen de evaluaciones del propio autor y no han sido verificadas de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR-0.6B puede tener condiciones adicionales que conviene revisar antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan limitaciones especificas de longitud de audio ni de contexto maximo, lo que dificulta planificar su uso en grabaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/lCREEl/idiolect-asr-0.6b-global-v0.6-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
