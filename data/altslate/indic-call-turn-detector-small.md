# altslate/indic-call-turn-detector-small

## Resumen

Indic call turn detector (small) es un clasificador de audio disenado para determinar si un interlocutor ha terminado de hablar o solo ha hecho una pausa a mitad de frase, a partir de los ultimos 8 segundos de audio. Lo desarrolla altslate y esta especificamente orientado a llamadas telefonicas reales en lenguas indias (hindi, bengali, marathi, tamil, telugu y kannada), ademas de ingles. Resuelve el problema del *endpointing* en agentes de voz: decidir cuando el agente debe tomar la palabra sin interrumpir al usuario.

El modelo se construye sobre el encoder de `openai/whisper-base` con un pooling por atencion, totalizando 20,2 millones de parametros, y se distribuye en formato ONNX (int8 de 21 MB y fp32 de 81 MB). Su interfaz es identica a la de pipecat smart-turn: recibe `input_features` (B, 80, 800) en log-mel de Whisper y devuelve `probs` (B, 1), la probabilidad de que el turno haya concluido, por lo que puede sustituir a smart-turn en un pipeline de pipecat.

Es relevante porque los detectores de turno genericos funcionan mal en llamadas telefonicas indias reales: en su conjunto de prueba emparejado por longitud, este modelo alcanza AUC 0,867 frente a 0,589 de smart-turn-v3.2, y reduce la tasa de interrupcion indebida del 77 % al 33 % con una tasa de tardanza del 10 %. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper-base con pooling por atencion (clasificador binario de turno) |
| Parametros totales | 20,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 8 segundos (80 x 800 log-mel) |
| Tipos de cuantizacion | int8 (`model-int8.onnx`, 21 MB) y fp32 (`model.onnx`, 81 MB) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de `openai/whisper-base`, inicializado desde esos pesos, y anade un pooling por atencion sobre las representaciones del encoder para producir una unica probabilidad de fin de turno. La entrada es una ventana de 8 segundos de audio a 16 kHz convertida a log-mel de 80 canales con `WhisperFeatureExtractor`; la salida es un escalar en [0, 1]. No es un modelo generativo ni un MoE: es un clasificador binario de audio.

El entrenamiento usa llamadas reales del split TRAIN de `ai4bharat/IndicVoices` (escenario "Conversation", CC BY 4.0), 23 shards por idioma en 6 lenguas, generando 83 000 clips en pares: cada enunciado pausado aparece como clip completo y como clip cortado en una pausa interna. Ambos se recortan exactamente en el punto final mas 50-300 ms del ruido de fondo propio del clip, y a la mitad de los clips se les elimina una parte aleatoria del inicio. Se complementa con datos sinteticos de `ai4bharat/indic-p...` (referencia truncada en la model card). No se documenta RLHF ni DPO, al no ser un modelo generativo.

## Capacidades

- Deteccion de fin de turno (*end-of-turn*) y *endpointing* sobre los ultimos 8 segundos de audio.
- Clasificacion binaria: probabilidad de que el hablante haya terminado frente a una pausa a mitad de frase.
- Funcionamiento en llamadas telefonicas reales a 8 kHz en hindi, bengali, marathi, tamil, telugu y kannada.
- Interfaz compatible con pipecat smart-turn (`input_features` -> `probs`), sustituible en pipelines existentes.
- Inferencia en CPU: aproximadamente 42 ms por decision con 4 hilos (fp32, ventana de 8 s, CPU ARM64 Grace) y 155 ms con 1 hilo.
- Soporte de ingles limitado (solo entreno con ingles sintetico).
- No soporta tool calling, agentes ni generacion de texto: es exclusivamente un clasificador de audio.

## Casos de uso

- Endpointing en agentes de voz telefonicos en India: se invoca cuando el VAD detecta una pausa; si la probabilidad supera el umbral (0,5 como punto de partida), el agente responde. Adecuado por su entrenamiento con llamadas reales de 8 kHz.
- Sustitucion de smart-turn en pipelines de pipecat: al compartir entrada y salida, se puede cambiar el modelo sin reescribir el pipeline y mejorar la deteccion en lenguas indias.
- Atencion al cliente automatizada multilingue: gestiona conversaciones en seis lenguas indias con menos interrupciones indebidas (33 % frente a 77 % de smart-turn en el conjunto emparejado).
- Reduccion de falsos cortes en sistemas de IVR: combinado con un silencio minimo de 200-300 ms, evita que el agente hable durante pausas a mitad de frase.
- Despliegue en edge o CPU: el modelo int8 de 21 MB y ~42 ms por decision permite ejecutarlo en servidores sin GPU en centros de llamadas.
- Filtrado previo en transcripcion de llamadas: marcar segmentos de habla completos antes de enviar audio a un ASR, reduciendo costes de computo.
- Prototipado rapido con ONNX Runtime: integracion ligera en servicios Python existentes sin infraestructura de GPU.

## Benchmarks y rendimiento

Resultados en llamadas telefonicas indias reales (IndicVoices VALID, escenario "Conversation"), subconjunto emparejado por longitud:

| test | este modelo (int8) | smart-turn-v3.2 |
|---|---|---|
| Test principal, subconjunto emparejado (920 clips, 6 idiomas): AUC | 0,867 | 0,589 |
| Test principal, subconjunto emparejado: cut-in @ 10 % tarde | 33 % | 77 % |
| Hold-out final, subconjunto emparejado (76 clips, hi/bn/mr/ta): AUC | 0,90 | 0,63 |
| Hold-out final, subconjunto emparejado: cut-in @ 10 % tarde | 26 % | 76 % |

AUC por idioma en el test principal completo (2 210 clips, incluye la senal de longitud): hi 0,96; bn 0,94; mr 0,96; ta 0,94; te 0,95; kn 0,93. En el hold-out final completo: smart-turn hi 0,64; bn 0,77; mr 0,63; ta 0,44; este modelo 0,96; 0,96; 0,95; 0,96.

En el test propio de pipecat (`smart-turn-data-v3.1-test`), AUC limpio / G.711 mu-law / mu-law + ruido a 10 dB:

| idioma | este modelo | smart-turn-v3.2 |
|---|---|---|
| Hindi | 0,85 / 0,84 / 0,82 | 0,98 / 0,97 / 0,94 |
| Bengali | 0,76 / 0,76 / 0,76 | 0,93 / 0,90 / 0,86 |
| Marathi | 0,87 / 0,84 / 0,83 | 0,94 / 0,90 / 0,87 |
| Ingles | 0,69 / 0,69 / 0,69 | 0,99 / 0,99 / 0,97 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa 21 MB y el fp32 81 MB.
- GPU recomendadas: no necesarias; cualquier GPU sirve para batching, pero el diseno es para CPU.
- Cabe en cualquier equipo consumer: el int8 de 21 MB se ejecuta en CPU sin problema.
- Opciones de despliegue: ONNX Runtime (recomendado), integrable en pipelines de pipecat; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador ONNX).
- Latencia: aproximadamente 42 ms por decision con 4 hilos (fp32, ventana de 8 s, CPU ARM64 Grace) y 155 ms con 1 hilo. No se documenta throughput.

## Comparativa con modelos similares

| modelo | parametros | contexto | AUC (llamadas indias, emparejado) | licencia | disponibilidad |
|---|---|---|---|---|---|
| este modelo (indic-call-turn-detector-small) | 20,2 M | ventana de 8 s | 0,867 | Apache 2.0 | Hugging Face (ONNX) |
| pipecat-ai/smart-turn-v3.2 | no disponible | ventana de 8 s | 0,589 | no disponible en la informacion | Hugging Face |
| pipecat-ai/smart-turn-v3 | no disponible | ventana de 8 s | no disponible | no disponible en la informacion | Hugging Face |

La comparativa se limita a smart-turn, la referencia directa por interfaz y tarea. En el test propio de pipecat, smart-turn supera a este modelo en habla limpia o sintetica y en ingles; este modelo es superior en llamadas telefonicas indias reales.

## Limitaciones y advertencias

- Sigue cometiendo errores: con una tasa de tardanza del 10 %, permite que el agente interrumpa en aproximadamente un cuarto a un tercio de las pausas a mitad de frase. Conviene combinarlo con un silencio minimo de 200-300 ms.
- Las etiquetas son un proxy: "completo" significa fin de un segmento de IndicVoices, y cerca del 15 % terminan en conector, posposicion o pronombre (en una muestra de hindi), por lo que algunos clips "completos" son en realidad mitad de idea. No hay etiquetas humanas de fin de turno.
- Mismo corpus para entrenamiento y test: se uso IndicVoices TRAIN para entrenar y VALID para probar, sin verificar que los hablantes sean disjuntos. Otros centros de llamadas, acentos y redes telefonicas pueden comportarse distinto.
- La eleccion entre recetas se hizo sobre el test principal; el hold-out final es pequeno (216 clips, 76 emparejados, aproximadamente ±0,1 AUC) y no incluye telugu ni kannada.
- Debil en ingles (solo vio ingles sintetico) y en habla sintetica o leida: para esos casos se recomienda smart-turn.
- Riesgo de alucinacion no aplicable (no es generativo), pero si de falsos positivos y negativos en la deteccion de turno.
- Licencia Apache 2.0 permite uso comercial; el dataset IndicVoices es CC BY 4.0 y requiere atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-call-turn-detector-small
- Modelo base: https://huggingface.co/openai/whisper-base
- Smart-turn v3 (referencia de interfaz): https://huggingface.co/pipecat-ai/smart-turn-v3
- Dataset de test de pipecat: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.1-test
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
