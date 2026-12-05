# DiyorjonOlimjonov/smart-turn-uz-ru

## Resumen

smart-turn-uz-ru v0.1 es un modelo de clasificacion de audio especializado en deteccion de fin de turno (end-of-turn detection) para agentes de voz. Se trata de un fine-tune de pipecat-ai/smart-turn-v3, el modelo de referencia de Pipecat para decidir, a partir unicamente del audio, si un hablante ha terminado su turno o solo ha hecho una pausa. Lo desarrolla DiyorjonOlimjonov para un caso de uso concreto: un agente de voz que llama a padres en uzbek, un idioma en el que los hablantes suelen mezclar ruso (code-switching).

El problema que resuelve es tangible: el Smart Turn v3.2 original maneja bien el ruso pero falla en uzbek, clasificando la mayoria de las pausas como "turno terminado", lo que provoca que el agente interrumpa al hablante. Este fine-tune corrige ese comportamiento y mantiene el rendimiento en ruso. El modelo es pequeno (32 MB en fp32), se distribuye en formato ONNX y esta pensado para ejecutarse en CPU con baja latencia, integrandose directamente en el pipeline de Pipecat.

La relevancia actual reside en la expansion de los agentes de voz a idiomas de bajos recursos y a escenarios multilingues con code-switching, donde los modelos genericos de turn detection fallan sistematicamente. La licencia BSD-2-Clause facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para clasificacion de audio (fine-tune de smart-turn-v3, basada en features log-mel de Whisper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8 segundos de audio de entrada (80 x 800 features log-mel) |
| Tipos de cuantizacion | fp32 (recomendado) e int8 (experimental, no recomendado) |
| Idiomas soportados | uz (uzbek), ru (ruso), y code-switching uzbeko-ruso |
| Licencia | BSD-2-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Smart Turn v3.2, recuperados del ONNX fp32 de Pipecat (verificados con una diferencia maxima de 4x10^-6 respecto al original). La entrada es identica a la del modelo base: `input_features` de forma [batch, 80, 800], correspondientes a las features log-mel de Whisper de los ultimos 8 segundos de audio mono a 16 kHz, con padding de ceros por delante. La salida es una probabilidad de que el turno haya terminado. No se especifica en la informacion disponible el detalle interno de la arquitectura mas alla de que es un clasificador de audio sobre features log-mel.

El entrenamiento se realizo con el propio `train.py` de Pipecat, con learning rate 2x10^-5, 3 epocas, batch de 32, 10% de warm-up y schedule coseno, totalizando 2.775 pasos en 20 minutos sobre una GPU de Apple Silicon. El dataset consta de 32.876 clips con balance de etiquetas en los conjuntos uzbekos y un 25% de copias adicionales con efectos de linea telefonica y ruido. La composicion es: 16.769 clips uzbekos sinteticos (frases escritas para llamadas de padres de colegio, locutadas con Gapiring v1/v2 y 295 con VoiceLab); 14.405 clips de habla uzbeka real de las filas 0-5.999 del dataset de podcasts de Tashkent, cortados en silencios reales detectados con Silero VAD; y 1.702 clips rusos del split de entrenamiento de Pipecat para preservar el ruso. Una innovacion destacable es el corte en silencios reales de VAD en lugar de en timestamps de reconocedor: la version anterior perdia la ultima palabra en un 10% de los clips, ensenando etiquetas erroneas, y el cambio redujo las interrupciones en pausas reales del 31% al 19%.

## Capacidades

- Clasificacion binaria de fin de turno a partir de audio: distingue entre pausa (el hablante continua) y turno terminado (otro hablante toma la palabra).
- Deteccion de pausas intra-frase en uzbek, con una mejora del 49,7% al 81,4% de acierto respecto al modelo base.
- Manejo de code-switching uzbeko-ruso, con un 80,4% de acierto frente al 53,9% del modelo original.
- Mantenimiento del rendimiento en ruso puro (92,8% frente al 93,4% del modelo base).
- Integracion directa con Pipecat mediante `LocalSmartTurnAnalyzerV3`.
- Inferencia en CPU con baja latencia: 91 ms de mediana por decision en un hilo de CPU (Apple M-series, incluyendo extraccion de features).
- No soporta tool calling, generacion de texto ni capacidades multimodales; es exclusivamente un clasificador de audio.

## Casos de uso

- Agentes de voz para llamadas en uzbek: el modelo decide si el interlocutor ha terminado de hablar antes de que el agente responda, evitando interrupciones en conversaciones telefonicas con padres, donde el modelo base interrumpia en el 50,3% de las pausas reales.
- Atencion al cliente multilingue en Uzbekistan: al manejar code-switching uzbeko-ruso, permite agentes que atienden a usuarios que alternan idiomas dentro de la misma frase sin cortarles la palabra.
- Pipelines de voice agents con Pipecat: se integra como analizador de turno en el framework Pipecat, sustituyendo al modelo stock para mercados de habla uzbeka.
- Sistemas de transcripcion con diarizacion: la deteccion fiable de fin de turno mejora la segmentacion de hablantes en grabaciones de podcasts y llamadas.
- Telefonia con ruido de linea: el entrenamiento incluye un 25% de clips con efectos de linea telefonica y ruido, lo que lo hace adecuado para entornos telefonicos reales.
- Investigacion en turn detection para idiomas de bajos recursos: sirve como referencia de fine-tuning sobre Smart Turn v3 para otros idiomas con pocos datos.
- Despliegue en edge o servidores sin GPU: al ser un ONNX de 32 MB con inferencia en CPU a 91 ms, cabe en infraestructura modesta.

## Benchmarks y rendimiento

Resultados a umbral fijo de 0,5 (el que Pipecat fija por defecto). "Interrupts" = habla no terminada clasificada como terminada (el agente corta al hablante). AUC con intervalo bootstrap del 95%.

| Conjunto de test | Clips | Stock v3.2 (int8) | smart-turn-uz-ru v0.1 (fp32) |
|---|---|---|---|
| Podcasts reales, cortados en silencios reales | 3.373 | 68,5%, interrupts 50,3%, waits 20,7%, AUC 0,714 [0,70-0,73] | 77,3%, interrupts 18,6%, waits 25,1%, AUC 0,860 [0,85-0,87] |
| Uzbek, voces no vistas en entrenamiento | 313 | 50,8%, 78,9%, 6,2%, AUC 0,664 | 80,8%, 22,7%, 14,1%, AUC 0,912 [0,88-0,94] |
| Code-switch uzbeko-ruso | 102 | 53,9%, 75,9%, 6,8%, AUC 0,655 | 80,4%, 20,7%, 18,2%, AUC 0,915 [0,86-0,96] |
| Ruso (test de Pipecat) | 1.468 | 93,4%, 9,5%, 4,0%, AUC 0,975 | 92,8%, 8,5%, 6,0%, AUC 0,970 |

Desglose por tipo de momento en habla de podcast real:

| Momento | Clips | Stock | v0.1 |
|---|---|---|---|
| Pausa intra-frase (mismo hablante continua) | 1.227 | 49,7% | 81,4% |
| Fin de frase, mismo hablante | 1.884 | 78,9% | 74,4% |
| Fin de turno (otro hablante toma la palabra) | 262 | 82,1% | 79,0% |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es un ONNX de 32 MB en fp32 que se ejecuta en CPU.
- GPU recomendadas: no aplica; el modelo esta disenado para inferencia en CPU.
- Cabe en cualquier consumer GPU o CPU: el tamano del modelo (32 MB) es trivial para cualquier hardware.
- Opciones de despliegue: ONNX Runtime a traves de Pipecat (`LocalSmartTurnAnalyzerV3`), con descarga desde Hugging Face mediante `hf_hub_download`.
- Latencia: 91 ms de mediana por decision en un hilo de CPU (Apple M-series, incluyendo extraccion de features); la version int8 del modelo stock es de 44 ms.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Acierto uzbek (podcast real) | Acierto ruso | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| smart-turn-uz-ru v0.1 | no disponible (32 MB ONNX) | 8 s | 77,3% | 92,8% | BSD-2-Clause | Hugging Face |
| pipecat-ai/smart-turn-v3 (stock v3.2) | no disponible | 8 s | 68,5% | 93,4% | no disponible en la informacion | Hugging Face |
| smart-turn-uz-ru v0.1 int8 (experimental) | no disponible | 8 s | no recomendado (sesga hacia "terminado") | no disponible | BSD-2-Clause | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de turn detection para uzbek en la informacion proporcionada.

## Limitaciones y advertencias

- La version int8 (`smart-turn-uz-ru-v0.1-int8-experimental.onnx`) no se recomienda: desplaza las puntuaciones hacia "terminado", lo que aumenta las interrupciones.
- En frases terminadas del mismo hablante y en fines de turno reales, el modelo es ligeramente mas conservador que el stock (74,4% frente a 78,9% y 79,0% frente a 82,1%), lo que puede traducirse en esperas algo mayores.
- El modelo esta entrenado especificamente para uzbek, ruso y code-switching uzbeko-ruso; no se garantiza su comportamiento en otros idiomas.
- El entrenamiento usa datos sinteticos generados con TTS (Gapiring, VoiceLab) y podcasts de Tashkent, lo que puede introducir sesgos de dominio y de dialecto (dialecto de Tashkent).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificacion erronea en acentos o condiciones acusticas no representadas.
- La licencia BSD-2-Clause permite uso comercial con atribucion; no se especifican restricciones adicionales.
- El modelo base smart-turn-v3 tiene licencia no especificada en la informacion disponible; conviene verificar la compatibilidad antes de uso comercial.
- Al ser un modelo de 0 descargas y 0 likes, no hay validacion independiente de la comunidad sobre los resultados reportados.
- La ventana de audio es fija de 8 segundos; pausas mas largas dependen del mecanismo de cierre por silencio de Pipecat (3 s).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DiyorjonOlimjonov/smart-turn-uz-ru
- Modelo base pipecat-ai/smart-turn-v3: https://huggingface.co/pipecat-ai/smart-turn-v3
- Dataset de podcasts uzbekos: https://huggingface.co/datasets/islomov/podcasts_tashkent_dialect_youtube_uzbek_speech_dataset
- Dataset de entrenamiento de Pipecat: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
- Modelo TTS Gapiring: https://huggingface.co/islomov/gapi-uz-gapiring-v2
