# cagataydev/whisper-large-v3-turkish-general-mlx-4bit

## Resumen

`cagataydev/whisper-large-v3-turkish-general-mlx-4bit` es una versión cuantizada a 4 bits del modelo de reconocimiento automático de voz `turkmedstt/whisper-large-v3-turkish-general`, un ajuste fino en turco de Whisper large v3 de OpenAI. El autor de la cuantización es el usuario de Hugging Face `cagataydev`, y el resultado está empaquetado en formato MLX para su ejecución en hardware de Apple (chips de la serie M), con un tamaño de repositorio de 0,9 GB (878 MB según la model card). El modelo base original fue desarrollado por turkmedstt y está especializado exclusivamente en turco.

La relevancia de esta ficha radica en que permite desplegar un sistema de transcripción de alta calidad en dispositivos Apple, incluidos iPhone y iPad vía mlx-audio, sin necesidad de GPU dedicada ni de conexión a servicios en la nube. Al tratarse de una cuantización 4-bit de un modelo de aproximadamente 1.550 millones de parámetros (arquitectura encoder-decoder transformer de Whisper large v3), el compromiso entre precisión y huella de memoria es el eje central de su evaluación.

La model card reporta tasas de error por palabra (WER) muy competitivas en turco (5,2 % en FLEURS) y una degradación notable en inglés (35,9 % en Common Voice 17), lo que confirma que el ajuste fino del modelo base prioriza el turco. La licencia Apache 2.0 se hereda del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large v3), cuantizado a 4 bits para MLX |
| Parametros totales | no disponible (la model card no los declara; el recuento de parametros del Hub no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper large v3: 30 s por segmento, no confirmado en la model card) |
| Tipos de cuantizacion | 4 bits (esta version); existe variante 8 bits del mismo autor |
| Idiomas soportados | Turco (tr); el modelo esta ajustado solo en turco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 4 bits del checkpoint `turkmedstt/whisper-large-v3-turkish-general`, que a su vez es un ajuste fino de Whisper large v3 de OpenAI sobre datos en turco. La arquitectura subyacente es la de Whisper large v3: un transformer encoder-decoder con atención multitesta diseñado para transcripción y traducción de voz. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; únicamente menciona que el modelo base se ajustó solo en turco y que Common Voice figura entre sus datos de entrenamiento.

La innovación técnica de esta versión concreta es la conversión a MLX y la cuantización a 4 bits, que reduce el peso a 878 MB y habilita la inferencia en hardware de Apple mediante `mlx-audio`. El autor documenta una comparación directa con su variante de 8 bits (1645 MB), mostrando que la pérdida de precisión por bajar a 4 bits es marginal en las pruebas realizadas.

## Capacidades

- Reconocimiento automático de voz (ASR) en turco, con detección automática del idioma de entrada.
- Transcripción de audio limpio con alta precisión (WER de 5,2 % en FLEURS turco).
- Manejo razonable de audio de YouTube y conversacional (WER de 7,0 % en MediaSpeech).
- Inferencia en dispositivos Apple (iOS, macOS) mediante la libreria `mlx-audio`.
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM de instrucciones).
- No soporta razonamiento multi-paso ni capacidades de agente.
- Capacidad multilingüe limitada: solo turco de forma fiable; el inglés se degrada severamente.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y entrevistas en turco en un Mac: el modelo procesa audio de forma local con MLX y evita enviar datos sensibles a la nube, adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeos de YouTube en turco: el WER de 7,0 % en MediaSpeech indica un rendimiento aceptable para generar subtítulos automáticos con revisión humana posterior.
- Dictado por voz en aplicaciones iOS: al pesar 878 MB y ejecutarse con mlx-audio, puede integrarse en apps de iPhone/iPad para transcripción offline.
- Atención al cliente con transcripción de llamadas: útil para generar actas o resúmenes de conversaciones telefónicas en turco, aunque el WER de 33,2 % en audio ruidoso exige un paso de limpieza o verificación.
- Investigación en lingüística computacional del turco: permite transcribir corpus de audio de forma local y reproducible en hardware de consumo.
- Prototipado rápido de pipelines ASR en macOS: la API de `mlx_audio.stt.load` facilita pruebas sin infraestructura de GPU dedicada.
- Transcripción de frases cortas y comandos de voz: el WER de 3,8 % en Common Voice 17 turco lo hace apto para asistentes de voz con enunciados breves.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, medidos con mlx-audio 0.6.10 sobre los primeros 100 clips de cada conjunto de test de FLEURS (audio limpio de frases leídas), con idioma detectado por el modelo, ignorando mayúsculas y puntuación. La métrica es la tasa de palabras erróneas (WER, menor es mejor).

| Version | Turco | Ingles |
|---|---|---|
| 8-bit | 5,1 % | 6,0 % |
| 4-bit (esta version) | 5,2 % | 5,7 % |

| Tipo de grabacion (esta version 4-bit) | Turco | Ingles |
|---|---|---|
| Frases leidas (FLEURS, 100 clips) | 5,2 % | 5,7 % |
| Frases cortas (Common Voice 17, 200 turco / 150 ingles) | 3,8 % | 35,9 % |
| YouTube (MediaSpeech, 150) | 7,0 % | - |
| Reuniones (AMI, 150) | - | 30,1 % |
| Sala ruidosa (FLEURS con eco, ruido y voces simulados, 100) | 33,2 % | 32,3 % |

El autor advierte que, con 100 clips, las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de MMLU, HumanEval ni GSM8K (no aplican a un modelo ASR).

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 878 MB para los pesos en 4 bits, más overhead de activaciones y decodificación; la model card no detalla el consumo total en ejecución.
- GPU recomendadas: hardware Apple con chip de la serie M (M1 o superior) por el uso de MLX; no está diseñado para GPU NVIDIA.
- Compatibilidad con GPU de consumo: sí, en cualquier Mac con chip Apple Silicon; también en iPhone/iPad vía mlx-audio.
- Opciones de despliegue: libreria `mlx-audio` (API `mlx_audio.stt.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-large-v3-turkish-general-mlx-4bit (este) | no disponible | no disponible | Turco | Apache 2.0 | MLX safetensors 4-bit |
| whisper-large-v3-turkish-general-mlx-8bit | no disponible | no disponible | Turco | Apache 2.0 | MLX safetensors 8-bit |
| turkmedstt/whisper-large-v3-turkish-general (base) | no disponible | no disponible | Turco | Apache 2.0 | safetensors |
| Whisper large v3 (OpenAI, original) | no disponible | no disponible | Multilingue | MIT (segun el modelo original de OpenAI; no confirmado en esta ficha) | safetensors |

La comparación de rendimiento entre la variante 4-bit y 8-bit está en la tabla de benchmarks (5,2 % frente a 5,1 % en FLEURS turco). No se dispone de datos de benchmarks del modelo base sin cuantizar ni del Whisper large v3 original en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado solo en turco; el inglés se degrada claramente (35,9 % de WER en Common Voice 17 frente a 3,8 % en turco). Para uso multilingüe debe emplearse Whisper large v3 original.
- El rendimiento cae de forma severa en audio ruidoso: 33,2 % de WER en FLEURS con eco, ruido y voces simulados.
- El WER de 3,8 % en Common Voice 17 puede ser optimista, ya que Common Voice forma parte de los datos de entrenamiento del modelo base, según advierte el propio autor.
- Riesgo de alucinación en transcripciones: como todo modelo ASR generativo, puede producir texto plausible no presente en el audio, especialmente en segmentos silenciosos o ruidosos.
- Los resultados con 100 clips tienen margen de error de aproximadamente un punto porcentual, por lo que las diferencias entre 4-bit y 8-bit no son concluyentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan los términos del modelo original de turkmedstt; conviene verificar la licencia del checkpoint base antes de producción.
- Dependencia del ecosistema Apple: la cuantización MLX no es portable a GPU NVIDIA ni a frameworks como PyTorch o TensorFlow sin conversión.
- No se dispone de información sobre sesgos demográficos, acentos regionales del turco ni variedades dialectales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/whisper-large-v3-turkish-general-mlx-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/cagataydev/whisper-large-v3-turkish-general-mlx-8bit
- Modelo base: https://huggingface.co/turkmedstt/whisper-large-v3-turkish-general
- Libreria mlx-audio: no disponible (no se proporciona URL en la model card)
