# altslate/indic-call-turn-detector-small

## Resumen

El indic-call-turn-detector-small es un clasificador de audio disenado especificamente para detectar el final de turno (end-of-turn) en llamadas telefonicas en lenguas indias. Lo desarrolla altslate y resuelve un problema concreto de los agentes de voz: distinguir si el interlocutor ha terminado de hablar o solo ha hecho una pausa a mitad de frase, a partir de los ultimos 8 segundos de audio. Es relevante porque los endpoints basados en silencio fallan sistematicamente en conversacion telefonica real, y los detectores entrenados en ingles (como smart-turn de pipecat) rinden mal en hindi, bengali, marathi, tamil, telugu y kannada.

Tecnicamente es un encoder de Whisper-base (inicializado desde openai/whisper-base) con pooling por atencion, 20,2 millones de parametros y una unica salida: la probabilidad de que el turno este completo. Mantiene la misma interfaz de entrada y salida que pipecat smart-turn (log-mel de 80x800 canales), por lo que puede sustituirlo directamente en un pipeline de pipecat. Se distribuye en ONNX, tanto en fp32 (81 MB) como en int8 (24 MB, recomendado), con licencia Apache 2.0.

El modelo esta pensado para telefonia real en India, no para voz sintetica ni para ingles. Su punto fuerte son las llamadas reales de 8 kHz del corpus IndicVoices, donde supera ampliamente a smart-turn-v3.2 en las pruebas de pausa a mitad de frase; su punto debil es el habla sintetica y el ingles, donde smart-turn es claramente superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper-base con pooling por atencion (clasificador binario) |
| Parametros totales | 20,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de 8 segundos de audio (entrada log-mel 80x800) |
| Tipos de cuantizacion | fp32 (model.onnx, 81 MB) e int8 (model-int8.onnx, 24 MB) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, model-int8.onnx) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de openai/whisper-base y anade un pooling por atencion sobre las representaciones del encoder para producir una unica probabilidad por ventana de audio. La entrada es el log-mel de Whisper de 80 canales por 800 frames (8 segundos), y la salida es `probs` (B, 1) con la probabilidad de que el turno haya terminado. La cabeza de clasificacion es ligera: el conjunto suma 20,2 M de parametros, lo que permite inferencia en CPU.

El entrenamiento usa el split TRAIN de ai4bharat/IndicVoices, con escenario de conversacion telefonica real a 8 kHz. Las etiquetas son un proxy: "completo" corresponde al final de un segmento de utterance de IndicVoices y "incompleto" a un corte en una pausa interna de 300 ms o mas con al menos 1 segundo de habla posterior. No hay etiquetado humano de finales de turno. La evaluacion se hace sobre el split VALID del mismo corpus, con un conjunto adicional de hablantes nunca vistos en entrenamiento. La cuantizacion int8 se aplico solo a las multiplicaciones de matrices para evitar el operador ConvInteger, que onnxruntime no soporta en macOS ni en navegador.

## Capacidades

- Clasificacion binaria de final de turno: dada una ventana de 8 segundos de audio telefonico, devuelve la probabilidad de que el hablante haya terminado.
- Deteccion de pausas a mitad de frase en lenguas indias: hindi, bengali, marathi, tamil, telugu y kannada, con ingles como idioma secundario y debil.
- Compatibilidad directa con pipecat smart-turn: misma firma de entrada (`input_features` B, 80, 800) y salida (`probs` B, 1), sustituible en un pipeline existente.
- Inferencia en CPU: unos 42 ms por decision con 4 hilos (fp32, ventana de 8 s, CPU ARM64 Grace) y 155 ms con 1 hilo.
- Despliegue en ONNX Runtime, incluido navegador y macOS con el fichero int8 corregido.
- No soporta tool calling, agentes, vision ni audio generativo: es exclusivamente un clasificador de audio.

## Casos de uso

- Endpointing en agentes de voz telefonicos en India: el modelo decide si el cliente ha terminado de hablar antes de que el agente responda, reduciendo cortes en conversaciones en hindi, bengali, marathi, tamil, telugu o kannada sobre lineas de 8 kHz.
- Sustitucion de smart-turn en pipelines pipecat: al compartir interfaz, se puede cambiar el detector sin reescribir el pipeline y mejorar el comportamiento en llamadas reales indias.
- Atencion al cliente automatizada multi-turno: combinado con un silencio minimo de 200-300 ms, permite gestionar dialogos donde el usuario hace pausas largas a mitad de frase sin que el agente interrumpa.
- Centros de llamada con acentos regionales: el modelo se evaluo con hablantes nunca vistos en entrenamiento y mantiene AUC de 0,871 en el subconjunto emparejado, lo que lo hace util en bases de clientes diversas.
- Barge-in controlado: la probabilidad de turno completo puede usarse para decidir cuando el agente puede empezar a hablar y cuando debe seguir escuchando si el usuario retoma.
- Despliegue en el borde o en navegador: el fichero int8 de 24 MB carga en ONNX Runtime en macOS y navegador, lo que permite endpointing local sin enviar audio a un servidor.
- Filtrado previo en pipelines de ASR: marcar segmentos como completos o incompletos antes de enviarlos a un sistema de reconocimiento de voz para evitar transcripciones truncadas.

## Benchmarks y rendimiento

Resultados sobre llamadas telefonicas reales de IndicVoices VALID, escenario de conversacion, subconjunto emparejado por longitud (920 clips, 6 idiomas):

| Prueba | Este modelo (int8) | smart-turn-v3.2 |
|---|---|---|
| Test principal, subconjunto emparejado: AUC | 0,867 | 0,589 |
| Test principal, subconjunto emparejado: cut-in al 10% de tardanza | 33% | 77% |
| Hold-out final, subconjunto emparejado (76 clips, hi/bn/mr/ta): AUC | 0,90 | 0,63 |
| Hold-out final, subconjunto emparejado: cut-in al 10% | 26% | 76% |
| Hablantes nunca vistos, subconjunto emparejado (550 de 1.355 clips): AUC | 0,871 | 0,566 |
| Hablantes nunca vistos, subconjunto emparejado: cut-in al 10% | 31% | 80% |

AUC por idioma en el test principal completo (2.210 clips, incluye el sesgo de longitud): hi 0,96, bn 0,94, mr 0,96, ta 0,94, te 0,95, kn 0,93.

Resultados en el test propio de pipecat (smart-turn-data-v3.1-test), AUC en limpio / G.711 mu-law / mu-law con ruido a 10 dB:

| Idioma | Este modelo | smart-turn-v3.2 |
|---|---|---|
| Hindi | 0,85 / 0,84 / 0,82 | 0,98 / 0,97 / 0,94 |
| Bengali | 0,76 / 0,76 / 0,76 | 0,93 / 0,90 / 0,86 |
| Marathi | 0,87 / 0,84 / 0,83 | 0,94 / 0,90 / 0,87 |
| Ingles | 0,69 / 0,69 / 0,69 | 0,99 / 0,99 / 0,97 |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU. En GPU, el consumo es minimo (24 MB en int8, 81 MB en fp32).
- GPU recomendadas: cualquiera con soporte ONNX Runtime CUDA o TensorRT; no es necesario un acelerador dedicado.
- Cabe en cualquier GPU de consumo e incluso en CPU de un solo nucleo: 155 ms por decision con 1 hilo y 42 ms con 4 hilos en ARM64 Grace.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, navegador), integracion en pipelines pipecat, ejecucion local en macOS y navegador con el fichero int8 corregido.
- Latencia: aproximadamente 42 ms por decision con 4 hilos en fp32; el fichero int8 mantiene la misma precision que fp32 en las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC en llamadas indias reales (emparejado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altslate/indic-call-turn-detector-small | 20,2 M | 8 s de audio | 0,867 | Apache 2.0 | ONNX en Hugging Face |
| pipecat-ai/smart-turn-v3.2 | no disponible | 8 s de audio | 0,589 | no disponible | Hugging Face |
| pipecat-ai/smart-turn-v3 | no disponible | 8 s de audio | no disponible en la informacion | no disponible | Hugging Face |

El modelo de altslate supera a smart-turn-v3.2 en llamadas telefonicas reales indias, pero pierde frente a el en habla sintetica, en ingles y en el test propio de pipecat. La eleccion depende del tipo de audio: telefonica real en lenguas indias frente a voz limpia o sintetica.

## Limitaciones y advertencias

- Sigue cometiendo errores: con una tasa de tardanza del 10%, deja que el agente interrumpa en aproximadamente un cuarto o un tercio de las pausas a mitad de frase. Debe combinarse con un silencio minimo de 200-300 ms y permitir que el agente se detenga si el usuario sigue hablando.
- Las etiquetas son un proxy: "completo" significa final de segmento de IndicVoices, y cerca del 15% de esos segmentos terminan en conector, posposicion o pronombre, por lo que algunas muestras "completas" son en realidad mitad de pensamiento. No hay etiquetado humano de finales de turno.
- Entrenamiento y test comparten corpus: TRAIN y VALID de IndicVoices comparten hablantes en un 20-60% por idioma. El autor mitiga esto con un conjunto de hablantes nunca vistos, donde el modelo no empeora (AUC 0,871 frente a 0,817 en hablantes conocidos), pero otros centros de llamadas, acentos y redes telefonicas pueden comportarse distinto.
- El hold-out final es pequeno (216 clips, 76 emparejados, aproximadamente mas o menos 0,1 de AUC) y no incluye telugu ni kannada.
- Debil en ingles (solo vio ingles sintetico) y en habla sintetica. Para ingles o voz limpia o sintetica, el autor recomienda smart-turn.
- Riesgo de alucinacion no aplica como tal, pero si de falsos positivos y falsos negativos en la deteccion de final de turno, con impacto directo en la experiencia de la llamada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del corpus IndicVoices (CC BY 4.0) si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-call-turn-detector-small
- Modelo base: https://huggingface.co/openai/whisper-base
- smart-turn de pipecat: https://huggingface.co/pipecat-ai/smart-turn-v3
- Dataset de test de pipecat: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.1-test
- Corpus IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
