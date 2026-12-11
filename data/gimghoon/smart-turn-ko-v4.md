# gimghoon/smart-turn-ko-v4

## Resumen

Smart Turn KO v4 es un modelo de deteccion de fin de turno (end-of-turn detection) para conversaciones de voz en coreano, desarrollado por el usuario gimghoon. Se trata de un ajuste fino (fine-tuning) del modelo pipecat-ai/smart-turn-v3, que a su vez es la version 3.2 de la familia Smart Turn de Pipecat. El modelo resuelve un problema concreto en sistemas de voz interactivos: determinar si el hablante ha terminado su turno o simplemente ha hecho una pausa, lo que permite a los agentes de voz responder con una latencia natural en lugar de esperar un silencio fijo.

Tecnicamente, el modelo recibe 8 segundos de audio a 16 kHz representados como caracteristicas Whisper de 80x800 y devuelve una probabilidad de que el hablante haya terminado. Es un reemplazo directo (drop-in replacement) de smart-turn-v3.2, con la misma interfaz de entrada y salida. El modelo se distribuye en formato ONNX y esta especializado exclusivamente en coreano, con licencia BSD-2-Clause.

Su relevancia radica en que aborda el ajuste de turnos en un idioma concreto (coreano) mediante datos sinteticos generados con clonacion de voz, un enfoque poco habitual que permite entrenar sin publicar audio real. El modelo se creo para participar en el leaderboard de end-of-turn en coreano del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de pipecat-ai/smart-turn-v3, basada en caracteristicas Whisper 80x800) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8 segundos de audio a 16 kHz (entrada fija) |
| Tipos de cuantizacion | No disponible (distribucion en ONNX) |
| Idiomas soportados | Coreano (ko) |
| Licencia | BSD-2-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de pipecat-ai/smart-turn-v3 (version 3.2) y conserva su interfaz: entrada de 8 segundos de audio a 16 kHz convertidos en caracteristicas Whisper de dimension 80x800, y salida de una probabilidad escalar de fin de turno. No se detalla en la informacion disponible la arquitectura interna exacta (capas, atencion, tamano del transformer subyacente).

El entrenamiento se realizo exclusivamente con datos sinteticos: 1.465 guiones de llamadas telefonicas en coreano escritos por Gemini, sembrados a partir de dialogos KLUE-WoS (CC BY-SA 4.0), y leidos mediante clonacion de voz con Qwen3-TTS-12Hz-1.7B-Base. Tras control de calidad con Whisper se obtuvieron 2.268 turnos de entrenamiento. Las pausas dentro del turno (hold) y tras el turno (eot) se rellenaron con ruido de sala, y algunos turnos se limitaron en banda para simular calidad telefonica. El audio no se publica porque clona voces reales. El entrenamiento consistio en 3 epocas con learning rate 2e-5 y un peso de destilacion de 0.3 hacia el Smart Turn original, con etiquetas tomadas a 0.1, 0.2 y 0.3 segundos dentro de cada pausa. El checkpoint se selecciono por el menor Lat@5% en la validacion coreana de LiveKit eot-bench (377 turnos).

## Capacidades

- Deteccion de fin de turno (end-of-turn) en conversaciones de voz en coreano.
- Deteccion de actividad de voz (voice-activity-detection) como pipeline declarado.
- Salida de probabilidad calibrada de que el hablante ha terminado su turno.
- Reemplazo directo de smart-turn-v3.2 sin cambios en la interfaz de entrada/salida.
- Manejo de audio con ruido de sala y calidad telefonica (band-limited) gracias al entrenamiento con esas condiciones.
- No soporta generacion de texto, codigo, matematicas, vision ni tool calling; es un modelo discriminativo especializado.

## Casos de uso

- Agentes de voz en coreano: el modelo permite decidir en tiempo real si el usuario ha terminado de hablar, reduciendo la latencia de respuesta frente a esperar un silencio fijo de varios segundos.
- Atencion al cliente telefonica automatizada: al distinguir pausas internas (hold) de fin de turno (eot), el agente evita interrumpir al cliente en frases con pausas naturales.
- Integracion en pipelines de Pipecat: al ser drop-in replacement de smart-turn-v3.2, se puede sustituir el modelo ingles por la version coreana sin reescribir el codigo de integracion.
- Sistemas de transcripcion en vivo: segmentar el audio por turnos antes de enviar a un ASR, mejorando la precision de la transcripcion en coreano.
- Evaluacion de calidad de dialogos: usar la probabilidad de fin de turno como metrica auxiliar para analizar conversaciones grabadas.
- Voicebots para telefonos con audio de baja calidad: el entrenamiento con audio band-limited permite operar en escenarios de telefonia real.
- Investigacion en deteccion de turnos multilingue: sirve como referencia de adaptacion de un modelo ingles a otro idioma mediante datos sinteticos.

## Benchmarks y rendimiento

| Metrica | Smart Turn KO v4 | Smart Turn v3.2 |
|---|---|---|
| Lat@5% (validacion coreana, 377 turnos) | 691 ms | 734 ms |
| AUC (validacion coreana) | 0.878 | 0.842 |

El autor advierte que estas cifras son optimistas porque el mismo conjunto de validacion se uso para seleccionar el checkpoint. La comparacion justa es el conjunto de test etiquetado por IA del leaderboard (gimghoon/ko-eot-bench-test), cuyos resultados no se detallan en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al ser un modelo de deteccion de turnos de tamano reducido y formato ONNX, se espera que quepa en CPU y en GPUs de gama baja, pero no se confirman cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente si, dado el reducido tamano del repo (0.0 GB) y el formato ONNX, aunque no se confirma.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); integracion con Pipecat al ser compatible con smart-turn-v3.2.
- Latencia y throughput: no disponibles; el modelo procesa ventanas fijas de 8 segundos de audio.

## Comparativa con modelos similares

| Modelo | Idioma | Entrada | Licencia | Formato | Lat@5% (validacion coreana) |
|---|---|---|---|---|---|
| Smart Turn KO v4 | Coreano | 8 s audio 16 kHz, features Whisper 80x800 | BSD-2-Clause | ONNX | 691 ms |
| Smart Turn v3.2 | Ingles (original) | 8 s audio 16 kHz, features Whisper 80x800 | BSD-2-Clause | ONNX | 734 ms |
| Otros modelos de deteccion de turno | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especializado exclusivamente en coreano; no se garantiza su rendimiento en otros idiomas.
- Entrenado solo con datos sinteticos generados por TTS y clonacion de voz, lo que puede introducir un sesgo hacia las caracteristicas acusticas del sintetizador y no reflejar toda la variabilidad del habla real.
- El audio de entrenamiento no se publica porque clona voces reales, lo que limita la reproducibilidad y la auditoria del dataset.
- Las metricas de validacion son optimistas por seleccion de checkpoint sobre el mismo conjunto; la comparacion justa requiere el conjunto de test del leaderboard.
- Riesgo de falsos positivos o negativos en condiciones acusticas muy distintas a las de entrenamiento (ruido de sala, telefonia).
- Licencia BSD-2-Clause: permite uso comercial con atribucion y sin garantias; conviene revisar los terminos exactos antes de produccion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/gimghoon/smart-turn-ko-v4
- Modelo base: https://huggingface.co/pipecat-ai/smart-turn-v3
- Leaderboard de end-of-turn en coreano: https://github.com/gimghoon/speech_leaderboard
- Conjunto de test: https://huggingface.co/gimghoon/ko-eot-bench-test
- KLUE-WoS (dataset semilla, CC BY-SA 4.0): no disponible en la informacion proporcionada
- Qwen3-TTS-12Hz-1.7B-Base: no disponible en la informacion proporcionada
- LiveKit eot-bench: no disponible en la informacion proporcionada
