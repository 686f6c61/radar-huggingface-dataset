# KoljaB/backchannel-cue-32m

## Resumen

Backchannel Cue 32M es un clasificador de texto de muy pequeno tamano desarrollado por KoljaB, orientado a asistentes de voz. Su funcion es decidir, a partir de la transcripcion parcial de lo que dice el usuario, si un oyente humano emitiria una senal de escucha (un "backchannel", del tipo "mhm", "ya", "oh no") y con que formulacion. Resuelve un problema concreto de interaccion conversacional: los asistentes de voz suelen permanecer en silencio hasta que el usuario termina, lo que resulta artificial, mientras que las personas intercalan micro-respuestas mientras escuchan.

El modelo no genera texto de forma generativa ni procesa audio: recibe palabras de la transcripcion y cinco contadores temporales, y devuelve una probabilidad de intervencion, puntuaciones por tipo de reaccion, un estado de animo del texto y la formulacion concreta entre 61 clases. Se apoya en el encoder Ettin de 32M parametros del JHU CLSP y se distribuye en formato ONNX, con inferencia de unos 5 ms en texto corto y 12 ms en 40 palabras sobre un solo hilo de CPU.

Su relevancia practica esta en que permite anadir comportamiento de escucha a un asistente sin invocar un LLM en cada pausa, con un coste computacional minimo y una latencia compatible con la conversacion en tiempo real. Es un modelo especializado y de alcance limitado: solo ingles, solo texto y pensado como pieza de una politica mayor que el desarrollador debe implementar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base: jhu-clsp/ettin-encoder-32m), exportado a ONNX |
| Parametros totales | 32M (modelo base); el repositorio ocupa 129 MB en float32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la model card recomienda usar las ultimas 30 palabras del turno actual |
| Tipos de cuantizacion | No disponible (el repositorio publicado es ONNX float32) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin de 32M parametros (MIT) del JHU CLSP, un transformer encoder de tipo BERT, y se exporta a ONNX para inferencia ligera. La entrada combina el texto del turno actual del usuario con cinco caracteristicas numericas derivadas de la temporalidad: numero de palabras del turno, segundos desde la ultima senal emitida, palabras desde la ultima senal, senales emitidas en el turno y un quinto contador calculado por el script de ejemplo. La salida es multi-cabeza: probabilidad de intervencion (gate), puntuaciones por tipo de reaccion, clasificacion de estado de animo (neutral, bad, good, funny), una de 61 formulaciones y una puntuacion de pregunta de eco.

El entrenamiento combina dos fuentes. Por un lado, unas 295.000 pausas de conversaciones reales, el 63% procedentes de Open Yap 1K y el 37% de transcripciones Switchboard (MS-State), que ensenan cuando responde la gente y con que palabras. Por otro, etiquetas de profesor sobre unas 7.100 pausas y 18.400 frases escritas, generadas por un modelo Qwen local y por modelos GPT-5.4 de OpenAI, que aportan las reacciones adecuadas, el estado de animo y los ecos a partir solo de las palabras visibles. Los modelos de OpenAI nunca vieron texto de Open Yap. El repositorio contiene unicamente pesos, sin datos de entrenamiento.

## Capacidades

- Clasificacion de la idoneidad de una senal de escucha en una pausa concreta, con probabilidad de intervencion (gate).
- Puntuacion por tipo de reaccion: continuer, receipt, agree, surprise, wow, sympathy, praise, laugh y echo.
- Clasificacion del estado de animo del texto en neutral, bad, good o funny.
- Seleccion de la formulacion concreta entre 61 clases ("mhm", "oh no", "right", etc.).
- Generacion de preguntas de eco ("About what?" tras "I wanted to tell you about") cuando la frase queda suspendida.
- Inferencia en CPU en milisegundos, apta para llamarse en cada pausa sin LLM.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso; es exclusivamente un clasificador de texto en ingles.

## Casos de uso

- Asistentes de voz con escucha activa: llamar al modelo en cada pausa del usuario (unos 0,45 s despues) y reproducir una senal pre-renderizada si el gate supera el umbral, evitando el silencio prolongado tipico de los asistentes actuales.
- Atencion al cliente por voz: intercalar "mhm" o "entiendo" mientras el cliente explica un problema largo, mejorando la percepcion de escucha sin interrumpir el turno.
- Sistemas de dictado y transcripcion en vivo: usar la senal como realimentacion conversacional mientras el usuario habla, sin coste de un LLM.
- Agentes conversacionales con control de turnos: integrar el gate en la logica de deteccion de fin de turno para decidir si conviene intervenir o dejar hablar.
- Investigacion en interaccion humano-maquina: estudiar el efecto de las senales de escucha en la percepcion del usuario, con un modelo barato y reproducible en CPU.
- Prototipado rapido de asistentes: al ser un ONNX de 129 MB y ejecutarse en un hilo de CPU, permite iterar politicas de interaccion sin infraestructura GPU.
- Moderacion de tono en respuestas: usar la salida de mood para bloquear reacciones alegres (laugh, praise, wow) cuando el texto se clasifica como bad por encima de 0,3.

## Benchmarks y rendimiento

| Comprobacion | Resultado |
|---|---|
| Gate AUC, pausas de corpus reservado | 0,733 |
| Gate AUC, turnos cortos con texto del turno actual | 0,714 (Switchboard 0,76; Open Yap 0,61) |
| Precision de mood, conjunto de desarrollo escrito | 86% |
| Frases tristes nuevas | 12 de 12 leidas como bad, 0 risas |
| Ecos con umbral 0,7, conjunto escrito a mano | 14 de 14 buenos disparados, 2 de 12 malos disparados |
| Mismos ecos con errores sinteticos de transcripcion | 99% de buenos disparados, 30% de malos disparados |

El propio autor advierte que los conjuntos escritos a mano son pequenos y que algunos se usaron durante el ajuste, por lo que estas cifras deben tomarse como aproximadas.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU.
- Memoria: repositorio de 129 MB en ONNX float32; el proceso necesita ademas onnxruntime, tokenizers y numpy.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y dispositivos embebidos.
- Despliegue: onnxruntime (libreria oficial del repositorio); el ejemplo usa huggingface_hub para descargar pesos y tokenizers para el preprocesado.
- Latencia: aproximadamente 5 ms en texto corto y 12 ms en 40 palabras sobre un solo hilo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Backchannel Cue 32M | 32M | No disponible (ultimas 30 palabras) | Clasificacion de senales de escucha | MIT | Hugging Face, ONNX |
| Ettin Encoder 32M | 32M | No disponible | Encoder generico de texto | MIT | Hugging Face |
| Clasificadores de dialog act (genericos) | Variable | Variable | Clasificacion de actos de habla | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas especificas de clasificacion de backchannels en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en ingles.
- No detecta humor a partir del texto, por lo que rara vez se rie de historias divertidas.
- Solo lee palabras: el tono de voz y la entonacion le son invisibles.
- El gate es debil por si solo; cabe esperar senales mal colocadas.
- Con entrada limitada al turno actual olvida turnos anteriores, de modo que una mala noticia previa no impide una senal alegre.
- Las preguntas de eco pierden fiabilidad con transcripciones ruidosas, y "Like what?" puede dispararse tras un "like" de relleno.
- Las puntuaciones son bajas en general; la politica recomendada exige umbrales calibrados (0,09 a fin de clausula, 0,018 a mitad de frase) y reglas de espaciado (minimo 6 segundos entre senales, maximo unas 4 por minuto).
- Se ha probado en conversaciones simuladas y por una sola persona, no en un estudio con usuarios.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KoljaB/backchannel-cue-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- GitHub del autor: https://github.com/KoljaB/
- Perfil en X: https://x.com/LonLigrin
- Canal de YouTube: https://www.youtube.com/@Linguflex
- Discord: https://discord.com/invite/f556hqRjpv
- Dataset Open Yap 1K: https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k
