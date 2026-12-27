# extended-body/link-1

## Resumen

link-1 es un modelo de deteccion de palabras clave (keyword spotting / wake word) desarrollado por extended-body, orientado a la escucha continua en streaming de dos comandos hablados en ingles: "link" y "stop". Con 9,8 millones de parametros, procesa audio mono a 16 kHz en bloques de 50 ms (800 muestras) y emite una respuesta tras cada bloque sin lookahead, lo que lo hace apto para control en tiempo real.

El caso de uso original es el interruptor de voz de un brazo robotico manejado con la mano a traves de una webcam: decir "link" activa el brazo y decir "stop" lo repliega. La logica de disparo es asimetrica por diseno: "stop" se activa en cuanto se oye, incluso dentro de una frase, con un umbral mas sensible cuando el brazo esta en movimiento; "link" solo se activa 0,4 s despues de la palabra y unicamente si no hay otra palabra alrededor.

El modelo se entreno desde cero exclusivamente con voz sintetica y tanto el codigo como los pesos se distribuyen bajo licencia MIT. Su relevancia actual radica en que ofrece una alternativa de 9,8 M de parametros frente a aproximaciones basadas en modelos ASR de cientos de millones de parametros (Distil-Whisper, 756 M), con un coste de computo de 34 ms de un nucleo de CPU por segundo de audio en un Apple M5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal causal en streaming: frontend mel + stem convolucional + 10 bloques de codificador (convolucion causal, atencion con ventana y feed-forward con compuerta) + cabeza CTC de palabras clave |
| Parametros totales | 9.838.764 (9.828.228 en inferencia; el resto corresponde a la cabeza fonetica de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de atencion de 8, 8, 16, 16 y 32 frames (0,4 s a 1,6 s); procesamiento por bloques de 50 ms |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (modulo PyTorch; el paquete incluye codigo Python) |

## Arquitectura y entrenamiento

link-1 es una red causal disenada para inferencia en streaming bloque a bloque. El frontend (256 parametros) aplica una ventana de 25 ms cada 12,5 ms, calcula la magnitud de la FFT, extrae 64 bandas mel entre 80 y 7600 Hz y aplica una normalizacion de sonoridad por banda con una memoria aprendida de 1 s. El stem (unos 300 k parametros) usa dos convoluciones causales 3x3 con stride 2 en tiempo y frecuencia, lo que reduce la senal a 20 frames por segundo con 256 canales. Sobre esa representacion se apilan 10 bloques de codificador (9,53 M parametros) formados por convolucion causal, atencion con ventana y feed-forward con compuerta, con ventanas crecientes de 8, 8, 16, 16 y 32 frames. Tras el bloque 5 se inserta una cabeza fonetica auxiliar (10,5 k parametros) con CTC sobre 39 fonemas, usada solo en entrenamiento. La cabeza final de palabras clave (1,3 k parametros) aplica CTC sobre el conjunto {blank, other, link, stop} a 20 frames por segundo y alimenta reglas de comando sin parametros que deciden el disparo.

El entrenamiento se realizo desde cero con datos sinteticos unicamente (voz sintetica generada con Qwen3-TTS, en habitaciones y ruido simulados). No se documenta en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO. Los textos del entrenamiento y de la evaluacion fueron verificados con Distil-Whisper, descartando las emisiones mal transcritas. El modelo incluye ademas un procedimiento de ajuste fino con unos 6 minutos de grabacion personal para adaptar los comandos a la voz del usuario.

## Capacidades

- Deteccion en streaming de dos comandos de voz en ingles: "link" y "stop", con decision tras cada bloque de 50 ms y sin lookahead.
- Reglas de activacion diferenciadas: "stop" dispara ante cualquier aparicion (sola o en frase, como maximo una vez por segundo) y con umbral mas sensible cuando el sistema esta en estado activo; "link" exige ausencia de palabras circundantes y un retardo de 0,4 s.
- Rechazo de palabras paronimas ("top", "stock", "blink") y de habla cotidiana sin comando.
- Resistencia al ruido ambiente, con entrenamiento y evaluacion hasta 0 dB de relacion senal-ruido y -5 dB en una decima parte de los clips.
- Ignorancia deliberada de los pitidos de confirmacion del controlador del brazo robotico.
- Entrada: audio mono float32 a 16 kHz en bloques de 800 muestras o multiplos.
- Ajuste fino opcional con datos personales mediante los scripts incluidos (`record_personal_data.py`, `finetune.py`, `push_to_hub.py`).
- No dispone de generacion de texto, razonamiento, codigo, vision ni tool calling; su salida es una puntuacion logits por clase para cada bloque de 50 ms.

## Casos de uso

- Interruptor de voz para robotica: activar y retirar un brazo robotico con "link" y "stop", con comportamiento fail-safe al priorizar la deteccion de "stop" cuando el actuador esta en movimiento.
- Parada de emergencia por voz en maquinaria: la regla de "stop" con sensibilidad aumentada en estado activo y deteccion dentro de frases permite usarlo como capa de seguridad redundante junto a un pulsador fisico.
- Automatizacion del hogar con wake word dedicada: ejecutar macros con "link" y detenerlas con "stop", aprovechando los 17 falsos positivos por hora en estado activo y 15,5 en reposo documentados en el banco sintetico.
- Integracion en dispositivos embebidos: 9,8 M de parametros y 34 ms de un nucleo de CPU por segundo de audio en Apple M5 permiten ejecutar la deteccion en local sin GPU ni conexion de red.
- Sustitucion de un pipeline ASR + busqueda de palabras: frente a Distil-Whisper, reduce el coste de computo y la tasa de comandos perdidos ("link" perdido 3,2 % frente a 75,4 % con Distil-Whisper en streaming) en las condiciones simuladas del banco.
- Personalizacion por usuario en aplicaciones de accesibilidad: el flujo de ajuste fino con unos 6 minutos de grabacion adapta el modelo a voces o acentos que el entrenamiento sintetico no cubre.
- Filtro previo en asistentes conversacionales: usar link-1 como detector de activacion de baja latencia y delegar la transcripcion y comprension completa en un ASR de mayor tamano solo cuando se detecta el comando.

## Benchmarks y rendimiento

Evaluacion sobre 14.000 clips sinteticos de 6 s (uno de los hablantes sinteticos no visto en entrenamiento, en habitaciones y ruido simulados), 4.000 con "stop" (mitad en frase), 2.000 con "link" solo, 2.000 con "link" en frase y 6.002 sin comando (10 horas: paronimos, habla cotidiana y ausencia de voz).

| Metrica | Clips | link-1 | Distil-Whisper, en streaming | Distil-Whisper, clips completos |
|---|---|---|---|---|
| "stop" perdido, brazo activo | 4.000 | 1,0 % | 14,7 % | 18,1 % |
| "stop" perdido, brazo en reposo | 4.000 | 3,3 % | 25,4 % | 28,9 % |
| "link" perdido | 1.998 | 3,2 % | 75,4 % | 71,3 % |
| "link" en frase aceptado (falso positivo) | 2.000 | 2,9 % | 0,4 % | 0,0 % |
| Falsos "stop" por hora, brazo activo | 6.002 (10 h) | 17,0 | 19,6 | 8,3 |
| Falsos comandos por hora, brazo en reposo | 6.002 (10 h) | 15,5 | 7,5 | 4,0 |
| Error balanceado (media de seis tasas de error) | 14.000 | 0,026 | 0,200 | 0,201 |
| Parametros | | 9,8 M | 756 M | 756 M |
| Computo por segundo de audio (Apple M5) | | 34 ms de un nucleo de CPU | unos 105 ms de GPU | no disponible |

El autor advierte que estas cifras corresponden a voces sinteticas en habitaciones simuladas, las condiciones para las que link-1 fue entrenado y que Distil-Whisper nunca vio, por lo que la comparacion favorece a link-1; la unica metrica donde Distil-Whisper mejora claramente es la tasa de falsos positivos por hora. Ninguno de los dos ha sido evaluado sobre grabaciones de personas reales, y los umbrales de las reglas de comando son puntos de partida sin ajustar con voces reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el numero de parametros (9,8 M) y su naturaleza convolucional, el modelo es compatible con ejecucion en CPU, aunque el dato no se documenta.
- GPU recomendadas: no se especifican modelos concretos; la medicion publicada usa un Apple M5 (CPU), con 34 ms de un nucleo por segundo de audio.
- GPU de consumo: no disponible.
- Opciones de despliegue: modulo PyTorch con pesos safetensors cargados mediante `loadModel("link-1")` y la utilidad `listenForCommands`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decision tras cada bloque de 50 ms sin lookahead; el comando "link" se confirma 0,4 s despues de la palabra. Coste de computo de 34 ms de un nucleo de CPU por segundo de audio en Apple M5 (el modelo consume aproximadamente el 3,4 % de un nucleo en tiempo real).
- Entrada de audio: 16 kHz, mono, float32, en bloques de 800 muestras o multiplos; el ejemplo de la model card usa `sounddevice` con `blocksize=800`.
- Requisitos de software: Python 3.12 o superior; dependencias torch, numpy y safetensors, mas sounddevice para microfono.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | "stop" perdido (brazo activo) | "link" perdido | Error balanceado |
|---|---|---|---|---|---|---|
| link-1 | 9,8 M | Deteccion en streaming, CTC sobre {blank, other, link, stop} | MIT | 1,0 % | 3,2 % | 0,026 |
| Distil-Whisper (streamed) | 756 M | ASR general + reglas de busqueda | no disponible en la informacion | 14,7 % | 75,4 % | 0,200 |
| Distil-Whisper (clips completos) | 756 M | ASR general + reglas de busqueda | no disponible en la informacion | 18,1 % | 71,3 % | 0,201 |

No se documentan otras alternativas comparables en la informacion disponible (por ejemplo, librerias de wake word como Porcupine o openWakeWord), por lo que no se incluyen cifras de las mismas.

## Limitaciones y advertencias

- Entrenado exclusivamente con voz sintetica: el autor recomienda ajuste fino con unos 6 minutos de grabacion personal si el modelo falla con la voz del usuario; se esperan cifras distintas con personas reales.
- Solo reconoce dos comandos ("link" y "stop") y solo en ingles; no es un ASR general ni soporta otros comandos sin reentrenamiento.
- Tasa de falsos positivos relevante: 17,0 falsos "stop" por hora con el brazo activo y 15,5 falsos comandos por hora en reposo en el banco sintetico; con audio real la cifra puede variar.
- Los umbrales de las reglas de comando (`link1/commands.py`) son puntos de partida no ajustados con voces reales, por lo que requieren calibracion antes de produccion.
- Dependencia de las condiciones acusticas del entrenamiento: la evaluacion usa habitaciones y ruido simulados hasta 0 dB de SNR, sin resultados publicados en entornos reales.
- La latencia de "link" es de 0,4 s por diseno; no es apto para activacion instantanea.
- La cabeza fonetica CTC (39 fonemas) se usa solo en entrenamiento y no interviene en la inferencia.
- Requiere Python 3.12 o superior, lo que puede limitar su integracion en entornos con versiones anteriores.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; el autor no ofrece garantia de aptitud para aplicaciones de seguridad.
- No se han documentado sesgos de genero, edad o acento mas alla de la limitacion de dominio sintetico del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/extended-body/link-1
- No se han encontrado en la informacion disponible otros enlaces (paper, blog, repositorio o demo) distintos de la pagina del modelo.
