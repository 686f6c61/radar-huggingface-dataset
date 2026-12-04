# altslate/stream-vad-small

## Resumen

stream-vad-small es un detector de actividad de voz (VAD) en streaming desarrollado por altslate. Recibe audio mono a 16 kHz y devuelve una probabilidad de habla por cada trama de 10 ms, con un tamaño de solo 207 000 parametros (1,1 MB en ONNX, 605 KB cuantizado a int8). Su diseno prioriza la eficiencia: cero lookahead, inferencia exclusiva en CPU y una velocidad de 436 veces tiempo real con un solo hilo en ARM. La licencia es Apache-2.0.

El modelo compite directamente con Silero VAD, la referencia de facto en VAD ligero. Segun la model card, supera a Silero en ROC-AUC sobre LibriVAD en los nueve tipos de ruido y en todos los niveles de SNR entre -5 y 20 dB, con la mayor ventaja en ruido conformado por habla (0,923 frente a 0,884) y en la condicion mas dificil de -5 dB (0,840 frente a 0,817). Sin embargo, queda ligeramente por detras en audio de cine y television (AVA-Speech, 0,911 frente a 0,920).

Es relevante para pipelines de ASR, diarizacion y agentes de voz que necesitan un VAD causal, determinista y de baja latencia que quepa en cualquier dispositivo. El grafo ONNX es con estado pero puro: cada llamada recibe audio y cuatro tensores de estado, y el procesamiento por trozos produce la misma salida que procesar el fichero completo (diferencia maxima de 1e-7).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D causal (2 capas, kernel 5, 128 canales) + GRU (128) + cabeza lineal, con front end DFT de 256 puntos como convolucion |
| Parametros totales | 207 000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa audio en streaming con estado recurrente, sin lookahead |
| Tipos de cuantizacion | fp32 (1,1 MB) e int8 dinamica (605 KB) |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, ur, or, as, ne |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una red neuronal pequena y causal: un front end de DFT fija de 256 puntos implementada como convolucion con stride (sin operacion STFT, lo que facilita la exportacion a ONNX), 40 bandas log-mel y BatchNorm. Le siguen dos convoluciones 1D causales de kernel 5 con 128 canales, una GRU de 128 unidades y una cabeza lineal que emite la probabilidad de habla. No hay lookahead: la trama t depende unicamente del audio hasta el final de la trama t. Los pesos publicados son la media uniforme de 21 checkpoints (pasos 10k a 30k) de una unica ejecucion de entrenamiento.

El entrenamiento se hizo desde cero durante 30 000 pasos, con lotes de 64 ventanas de 8 segundos y AdamW con schedule one-cycle. El 70 % de las ventanas son mezclas sinteticas de habla limpia sobre ruido, musica o silencio a SNR de -5 a 20 dB, con reverberacion (30 %), filtrado telefonico y mu-law (20 %) y ganancia aleatoria; las etiquetas provienen de la energia del habla limpia. Las fuentes de habla son FLEURS (13 idiomas indios mas ingles) y MUSAN, y las de ruido y musica MUSAN y RIRS_NOISES. El 30 % restante son ventanas reales de 8 segundos del split de test de VoxConverse etiquetadas a partir de sus anotaciones de turnos de hablante, con ruido o reverberacion anadidos en la mitad de los casos.

## Capacidades

- Deteccion de actividad de voz en streaming con una probabilidad por trama de 10 ms.
- Procesamiento causal sin lookahead, apto para aplicaciones en tiempo real.
- Inferencia determinista y con estado: el procesamiento por trozos equivale al procesamiento completo del fichero.
- Funcionamiento exclusivo en CPU, sin necesidad de GPU.
- Soporte de audio a 16 kHz mono con trozos de cualquier multiplo de 160 muestras.
- Segmentacion de habla incluida en el ejemplo del repositorio mediante un segmentador con histeresis (umbral de encendido 0,5, apagado 0,35, habla minima 250 ms, silencio minimo 300 ms).
- Cobertura multilingue en el entrenamiento para 13 idiomas indios mas ingles.
- No soporta tool calling, agentes ni generacion de texto: es un modelo exclusivamente de clasificacion de audio.

## Casos de uso

- Preprocesado de ASR: eliminar silencios antes de enviar audio a un modelo de reconocimiento de voz, reduciendo coste computacional y latencia en pipelines de transcripcion.
- Diarizacion de hablantes: usar las probabilidades de habla como mascara para segmentar turnos antes de aplicar un modelo de speaker embedding, aprovechando su ROC-AUC de 0,979 en VoxConverse dev.
- Agentes de voz en tiempo real: detectar cuando el usuario empieza y termina de hablar para gestionar turnos en asistentes conversacionales, gracias a la ausencia de lookahead y a su velocidad de 436 veces tiempo real en CPU.
- Telefonia y centros de contacto: filtrar audio telefonico con banda limitada y mu-law, condiciones incluidas explicitamente en el entrenamiento.
- Dispositivos embebidos y edge computing: desplegar el modelo int8 de 605 KB en hardware con recursos limitados donde no cabe Silero u otros VAD mas pesados.
- Moderacion y analisis de reuniones: detectar presencia de habla en grabaciones largas para indexar segmentos relevantes sin procesar silencio.
- Puntuacion de calidad de audio: usar la proporcion de tramas con habla como metrica auxiliar en la validacion de datasets de voz.

## Benchmarks y rendimiento

Resultados de ROC-AUC y average precision (AP) a nivel de trama, evaluados a la resolucion nativa de 32 ms de Silero (trozos de 512 muestras) para comparar ambos modelos sobre las mismas tramas.

| Conjunto | stream-vad-small AUC | Silero AUC | stream-vad-small AP | Silero AP |
|---|---|---|---|---|
| LibriVAD (global) | 0,931 | 0,922 | 0,986 | 0,984 |
| LibriVAD babble | 0,821 | 0,809 | 0,956 | 0,953 |
| LibriVAD speech-shaped noise | 0,923 | 0,884 | 0,985 | 0,978 |
| LibriVAD SNR -5 dB | 0,840 | 0,817 | 0,958 | 0,955 |
| LibriVAD SNR 0 dB | 0,902 | 0,894 | 0,977 | 0,975 |
| LibriVAD SNR 20 dB | 0,968 | 0,963 | 0,994 | 0,993 |
| AVA-Speech (cine) | 0,911 | 0,920 | 0,927 | 0,934 |
| VoxConverse dev | 0,979 | 0,965 | 0,998 | 0,997 |

La cuantizacion int8 dinamica iguala a fp32: AVA 0,911 y LibriVAD 0,932. El autor advierte que VoxConverse dev se uso para elegir la receta de entrenamiento y el checkpoint, y que AVA y LibriVAD se emplearon para comparar cuatro recetas previas, por lo que esas dos cifras son ligeramente optimistas.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU.
- Memoria: 1,1 MB en fp32 y 605 KB en int8, mas el estado recurrente (cuatro tensores).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo, pero no se aprovecha de ella.
- Velocidad medida: 436 veces tiempo real con un solo hilo de CPU en ARM (host NVIDIA GB10), con trozos de 30 ms; Silero alcanza 504 veces tiempo real con trozos de 32 ms.
- Despliegue: ONNX Runtime (libreria onnx), con un wrapper de 40 lineas incluido en el repositorio (example.py).
- Latencia: sin lookahead, la salida de cada trama depende solo del audio hasta el final de esa trama.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano ONNX | Contexto / ventana | LibriVAD AUC | AVA AUC | Licencia |
|---|---|---|---|---|---|---|
| stream-vad-small | 207k | 1,1 MB (605 KB int8) | streaming causal, trama 10 ms | 0,931 | 0,911 | Apache-2.0 |
| Silero VAD 6.3 | no disponible | 2,2 MB | streaming causal, trama 32 ms | 0,922 | 0,920 | MIT |
| WebRTC VAD | no disponible | no disponible | tramas de 10/20/30 ms | no disponible | no disponible | BSD |

stream-vad-small es aproximadamente la mitad de grande que Silero, mas preciso en audio con ruido y ligeramente peor en audio de cine y television. Frente a WebRTC VAD, no hay datos comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Por detras de Silero en audio de cine, television y contenido con mucha musica (AVA-Speech, -0,009 AUC); para ese tipo de audio Silero sigue siendo la opcion mas segura.
- Entrenado con mezclas sinteticas de 13 idiomas indios mas ingles; el rendimiento en otros idiomas no esta documentado.
- Las cifras de AVA-Speech y LibriVAD son ligeramente optimistas porque se usaron para comparar recetas de entrenamiento antes de fijar el checkpoint final.
- La puntuacion en VoxConverse dev no es una prueba independiente: el split de test de VoxConverse se uso en entrenamiento (videos distintos).
- Los umbrales de segmentacion del ejemplo (encendido 0,5, apagado 0,35) son orientativos y deben ajustarse al caso de uso.
- Riesgo de confusion en ruido conformado por habla y en condiciones de SNR muy baja, donde el AUC cae a 0,840.
- No apto para tareas de generacion, transcripcion ni comprension semantica del audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/stream-vad-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- MUSAN: https://www.openslr.org/17/
- RIRS_NOISES: https://www.openslr.org/28/
- VoxConverse: https://github.com/joonson/voxconverse
- VoxConverse en Hugging Face: https://huggingface.co/datasets/diarizers-community/voxconverse
