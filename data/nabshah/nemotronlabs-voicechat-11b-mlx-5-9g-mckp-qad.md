# nabshah/NemotronLabs-VoiceChat-11B-MLX-5.9G-MCKP-QAD

## Resumen

NemotronLabs-VoiceChat-11B-MLX-5.9G-MCKP-QAD es una cuantización mixta de precisión del modelo NVIDIA-NemotronLabs-VoiceChat-11B, publicada por el usuario nabshah. El modelo original, desarrollado por NVIDIA, resuelve el problema de la conversación de voz bidireccional en tiempo real (full-duplex speech-to-speech): escucha, transcribe, razona, responde y permite interrupciones (barge-in) y llamadas a herramientas en un único bucle de audio a audio. Esta versión cuantizada está pensada para ejecutarse de forma local en equipos Apple Silicon con 16 GB de memoria unificada, con un pico de memoria Metal declarado de 10,32 GiB.

El repositorio ocupa 11,9 GB, pero el checkpoint cuantizado resultante pesa 5,93 GB (5,53 GiB), lo que lo convierte en la variante más pequeña de la familia MLX de este modelo que mantiene un rendimiento de conversación aprovechable. La arquitectura del modelo base combina componentes Mamba con un backbone de lenguaje y módulos de audio, y el pipeline declarado es audio-to-audio. La relevancia actual reside en que permite desplegar un sistema de voz conversacional completo sin GPU de servidor, sobre un portátil Mac.

Es importante señalar que se trata de una cuantización de terceros: la autoría de la conversión corresponde a nabshah, no a NVIDIA, y todos los benchmarks declarados están marcados como no verificados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba híbrida con backbone de lenguaje y módulo de audio (modelo base nvidia/NVIDIA-NemotronLabs-VoiceChat-11B) |
| Parametros totales | 11B (según el nombre y el modelo base; el conteo no está verificado en esta tarjeta) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización mixta dirigida por sensibilidad (sensitivity-guided mixed-precision) con destilación posterior a la cuantización (QAD); nombre de checkpoint MCKP-QAD |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | openmdw-1.1 (heredada del modelo base; la ficha la marca como "other") |
| Formato de pesos | safetensors (formato MLX para Apple Silicon); tamaño del checkpoint 5,93 GB / 5,53 GiB |

## Arquitectura y entrenamiento

El modelo base NVIDIA-NemotronLabs-VoiceChat-11B es un sistema de voz conversacional full-duplex con una arquitectura que mezcla capas Mamba y un backbone de lenguaje, según las etiquetas de arquitectura declaradas en la model card. El pipeline audio-to-audio implica un encoder de audio de entrada y un vocoder o decoder de audio de salida acoplados al backbone de razonamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF, DPO u otra técnica de alineación.

La contribución principal de esta variante es la técnica de cuantización: se aplica cuantización mixta guiada por sensibilidad para asignar precisión distinta a cada capa según su impacto en la pérdida, seguida de destilación posterior a la cuantización (QAD, quantization-aware distillation) para recuperar la fidelidad del backbone de lenguaje. Como resultado, el autor declara una perplejidad WikiText-2 de 21,61 frente a 26,12 de una cuantización PTQ estándar, y un KLD frente al maestro BF16 de 0,2799 (-28,5% frente a PTQ). El autor indica que se está preparando un informe técnico con más detalle.

## Capacidades

- Conversación de voz full-duplex (speech-to-speech) en bucle audio a audio, con soporte de barge-in (interrupción del usuario mientras el modelo habla).
- Transcripción de entrada de voz y síntesis de respuestas habladas dentro del mismo modelo y sesión (VoiceChatSession de mlx-audio).
- Razonamiento conversacional y respuesta a preguntas habladas, evaluado en los conjuntos openbookqa, sd-qa, commoneval e ifeval de hlt-lab/voicebench.
- Llamadas a herramientas (tool-call) dentro del flujo de voz, según se declara en la descripción de la model card.
- Operación por tramas de audio de 80 ms con latencia de streaming medida.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión y audio-score: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente por voz en local: el modelo gestiona conversaciones habladas multi-turno con interrupciones naturales, sin salir del dispositivo, gracias a la modalidad full-duplex con barge-in.
- Asistente de voz para Mac en entornos sin conectividad: al ejecutarse en Apple Silicon con 16 GB de memoria unificada, permite asistentes conversacionales offline con latencia de streaming por tramas de 80 ms.
- Accesibilidad para personas con dificultades motoras o visuales: un asistente que escucha, comprende y responde hablando de extremo a extremo, con transcripción y síntesis en la misma sesión.
- Evaluación de pipelines de voz open source: el modelo sirve como referencia de calidad de voz cuantizada frente a alternativas (BF16, 4-bit oficial, JANG_2, GPTQ-MMLX), con métricas reproducibles en VoiceBench.
- Integración en aplicaciones de toma de decisiones por voz con llamada a herramientas: el soporte de tool-call permite que el asistente consulte funciones o datos durante la conversación (p. ej. consultar estado de pedidos o calendario).
- Prototipado de interfaces de voz para demos de investigación: con un tamaño de 5,93 GB puede cargarse en un Mac de 16 GB junto con otras herramientas de desarrollo, facilitando prototipado rápido sin costes de API.

## Benchmarks y rendimiento

Los datos siguientes están declarados por el autor y marcados como no verificados. La evaluación de comparación se realizó con mlx-audio VoiceChatSession, semilla 42, extra_decoding_seconds=2.5 y 50 preguntas habladas de hlt-lab/voicebench (25 openbookqa + 25 sd-qa).

| Modelo | Tamaño (GB / GiB) | Metal peak (GiB) | OBQA limpio | OBQA bruto | Tasa de bucle/tartamudeo | sd-qa no vacío | RMS medio | Tiempo medio (OBQA / SD-QA, H100) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| mlx-community/NemotronLabs-VoiceChat-11B-bf16 | 22,19 / 20,67 | 40,10 | 64,0% (16/25) | 64,0% | 0% (0/25) | 25/25 | 0,0095 | 18,2 s / 8,4 s |
| mlx-community/NemotronLabs-VoiceChat-11B-4bit | 9,16 / 8,54 | 11,12 | 52,0% (13/25) | 80,0% | 52% (13/25) | 25/25 | 0,0114 | 12,6 s / 6,2 s |
| roman220220/NemotronLabs-VoiceChat-11B-gptq-mlx-mixed | 6,43 / 5,99 | 8,71 | 64,0% (16/25) | 64,0% | 0% (0/25) | 25/25 | 0,0102 | 15,8 s / 5,7 s |
| Este release (6,2G Zero-2bit QAD) | 6,43 / 5,99 | 8,71 | 64,0% (16/25) | 64,0% | 0% (0/25) | 25/25 | 0,0097 | 11,0 s / 5,8 s |
| OsaurusAI/NemotronLabs-VoiceChat-11B-JANG_2 | 6,13 / 5,71 | 8,43 | 36,0% (9/25) | 36,0% | 0% (0/25) | 18/25 | 0,0218 | 15,6 s / 6,1 s |
| Este release (5,93G v2, este repositorio) | 5,93 / 5,53 | 10,32 | 52,0% (13/25) | 52,0% | 0% (0/25) | 25/25 | 0,0093 | 10,9 s / 5,7 s |

El autor advierte de que la puntuación bruta del checkpoint 4-bit oficial (80%) es un artefacto del scorer causado por bucles de repetición en el 52% de las preguntas de openbookqa; su precisión limpia real es del 52%. Con esa corrección, este release iguala la precisión limpia del 4-bit oficial con 3,23 GB menos y 0% de bucles (frente a 52% del 4-bit oficial).

Desglose extendido de 100 preguntas en VoiceBench (M1 Pro, 16 GB, 10,36 GiB pico Metal):

| Split | Preguntas | Tasa de acierto/coherencia | Audio no silencioso | RMS medio | WER de ida y vuelta (TinyASR) |
|---|---:|---:|---:|---:|---:|
| openbookqa (test) | 25 | 52,0% (13/25) | 44% | 0,0049 | 0,191 |
| sd-qa (usa) | 25 | 25/25 no vacío | 100% | 0,0093 | 0,596 |
| commoneval (test) | 25 | 68,0% (17/25) | 68% | 0,0069 | 0,649 |
| ifeval (test) | 25 | 92,0% (23/25) | 92% | 0,0073 | 0,733 |

Fidelidad del backbone de lenguaje (Salesforce/wikitext WikiText-2):

| Métrica | BF16 | PTQ estándar | Este release | Mejora |
|---|---:|---:|---:|---:|
| Perplejidad WikiText-2 | 18,89 | 26,12 | 21,61 | -4,51 PPL |
| KLD en held-out vs BF16 | 0,0000 | 0,3915 | 0,2799 | -28,5% KLD |

Latencia de streaming por tramas de 80 ms en Apple Silicon M1 Pro (200 GB/s): P50 de 121,8 ms (frente a 185,2 ms para el 4-bit oficial, según el texto disponible, que queda cortado en la model card).

Resumen de métricas del model-index: VoiceBench OpenBookQA (slice de 25 preguntas) 52,0 de precisión; WER de respuesta de ida y vuelta en OpenBookQA 0,191; perplejidad WikiText-2 del backbone LLM 21,61; KLD held-out vs maestro BF16 0,2799. Todas las métricas están marcadas como no verificadas.

## Requisitos de hardware

- Memoria: el checkpoint pesa 5,93 GB (5,53 GiB). El autor declara un pico de memoria Metal de 10,32 GiB en M1 Pro de 16 GB (el pico más alto que en el release de 6,2G, que fue de 8,71 GiB).
- GPU recomendadas: Apple Silicon con al menos 16 GB de memoria unificada (el autor confirma funcionamiento en M1 Pro 16 GB). No se proporcionan datos para GPU NVIDIA o AMD; el formato es MLX y las etiquetas declaran compatibilidad con Apple Silicon.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de 16 GB de memoria unificada. No hay datos para GPUs de consumo tipo RTX 4090 en esta ficha.
- Despliegue: librería mlx-audio (VoiceChatSession). No se indica soporte en vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: P50 de 121,8 ms por trama de 80 ms en M1 Pro con 200 GB/s de ancho de banda de memoria. Tiempos medios declarados por el autor en H100: 11,0 s por lote de OBQA y 5,7 s por SD-QA (para el release de 6,2G); en M1 Pro se declara el release de 5,93 GB como el más rápido de la comparativa (10,9 s / 5,7 s en H100).

## Comparativa con modelos similares

| Modelo | Tamaño | Precisión limpia OBQA (25 preguntas) | Tasa de bucles | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| NVIDIA-NemotronLabs-VoiceChat-11B BF16 | 22,19 GB | 64,0% | 0% | openmdw-1.1 | Repositorio mlx-community |
| mlx-community NemotronLabs-VoiceChat-11B-4bit | 9,16 GB | 52,0% | 52% | openmdw-1.1 | Repositorio mlx-community |
| OsaurusAI NemotronLabs-VoiceChat-11B-JANG_2 | 6,13 GB | 36,0% | 0% | openmdw-1.1 (heredada) | Repositorio OsaurusAI |
| roman220220 NemotronLabs-VoiceChat-11B-gptq-mlx-mixed | 6,43 GB | 64,0% | 0% | openmdw-1.1 (heredada) | Repositorio roman220220 |
| Este release (5,93G v2) | 5,93 GB | 52,0% | 0% | openmdw-1.1 (heredada) | Repositorio nabshah |

Frente al release de 6,2G Zero-2bit QAD del propio autor (64,0% limpio, 0% bucles), este release de 5,93 GB gana en tamaño (500 MB menos) pero pierde 12 puntos de precisión limpia en openbookqa y tiene un pico de Metal mayor (10,32 GiB frente a 8,71 GiB).

## Limitaciones y advertencias

- Cuantización de terceros: el autor de esta conversión es nabshah, no NVIDIA. Los benchmarks están declarados como no verificados.
- La precisión limpia en openbookqa baja de 64,0% (BF16 y release de 6,2G) a 52,0% en este release de 5,93 GB. La variante de 6,2 GB del mismo autor ofrece mejor precisión a cambio de 500 MB más.
- Tasa de bucles/tartamudeo del 0% declarada por el autor, pero el checkpoint 4-bit oficial de referencia tiene un 52% de tartamudeo; conviene validar el propio entorno de decodificación.
- El WER de ida y vuelta en sd-qa (0,596), commoneval (0,649) e ifeval (0,733) es alto según los propios datos del autor; en sd-qa el autor atribuye el WER a nombres propios en ASR y no indica fallos de razonamiento.
- El WER de OpenBookQA es 0,191 y el audio en ese split solo es no silencioso en el 44% de las respuestas (respuestas cortas de ~1 s).
- No se han proporcionado datos de sesgos, composición del dataset de entrenamiento ni idiomas soportados.
- La licencia openmdw-1.1 se hereda del modelo base; deben revisarse sus condiciones para uso comercial antes de producción.
- El texto de la model card está cortado en la sección de latencia; faltan datos completos de streaming y del resto de la ficha.
- El repositorio ocupa 11,9 GB, aunque el checkpoint cuantizado pesa 5,93 GB; hay que contar con el espacio total de descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nabshah/NemotronLabs-VoiceChat-11B-MLX-5.9G-MCKP-QAD
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B
- Dataset de benchmarks: hlt-lab/voicebench
- Librería de inferencia: mlx-audio
- Informe técnico: anunciado por el autor como próximo, no disponible todavía
- Referencias de comparativa mencionadas en la model card: mlx-community/NemotronLabs-VoiceChat-11B-bf16, mlx-community/NemotronLabs-VoiceChat-11B-4bit, roman220220/NemotronLabs-VoiceChat-11B-gptq-mlx-mixed, OsaurusAI/NemotronLabs-VoiceChat-11B-JANG_2
