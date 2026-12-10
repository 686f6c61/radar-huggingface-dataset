# altslate/stream-vad-small

## Resumen

stream-vad-small es un detector de actividad de voz (VAD) en streaming desarrollado por altslate. Recibe audio mono a 16 kHz y emite una probabilidad de voz por cada trama de 10 ms, con cero lookahead y pensado para ejecutarse exclusivamente en CPU. Es un modelo diminuto: 207 000 parametros y un grafo ONNX de 1,1 MB (605 KB en cuantizacion int8), lo que lo hace adecuado para entornos con recursos muy limitados, dispositivos embebidos o pipelines de audio de alta concurrencia.

El problema que aborda es la deteccion de voz robusta en condiciones de ruido. Frente a la referencia de facto de la categoria (Silero VAD 6.3), el autor reporta mejor ROC-AUC en el conjunto LibriVAD sintetico en las nueve categorias de ruido y en todos los niveles de SNR entre -5 y 20 dB, con la mayor ventaja en ruido conformado por voz y en condiciones de SNR muy baja. En audio real de cine y television (AVA-Speech), en cambio, queda 0,009 puntos de AUC por detras de Silero.

La relevancia actual reside en su coste: 1,1 MB de pesos, inferencia a 436 veces tiempo real en un solo hilo de CPU (arquitectura ARM, host NVIDIA GB10) y un grafo ONNX con estado puro que produce resultados identicos tanto en streaming por trozos como procesando el fichero completo. Esta pensado para segmentacion de voz previa a ASR, diarizacion o sistemas de turnos de palabra en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN causal 1-D (2 capas, kernel 5, 128 canales) + GRU (128) + cabeza lineal; front-end DFT de 256 puntos como convolucion, 40 bandas log-mel |
| Parametros totales | 207 000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa audio en ventanas de cualquier multiplo de 160 muestras (trama de 10 ms), tipicamente chunks de 480 muestras (30 ms) |
| Tipos de cuantizacion | fp32 (ONNX, 1,1 MB) e int8 dinamica (ONNX, 605 KB) |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, ur, or, as, ne |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo con estado) |

## Arquitectura y entrenamiento

El modelo es una red neuronal pequena y causal: un front-end que implementa una DFT fija de 256 puntos como convolucion con stride (evitando el operador STFT para que el grafo exporte limpiamente a ONNX), seguido de 40 bandas log-mel y BatchNorm. Despues hay dos convoluciones 1-D causales de kernel 5 con 128 canales, una GRU de 128 unidades y una cabeza lineal que emite la probabilidad por trama. No hay lookahead: la trama t depende unicamente del audio hasta el final de la trama t. Los pesos finales son la media uniforme de 21 checkpoints (pasos 10k a 30k) de un unico entrenamiento.

El entrenamiento se hizo desde cero durante 30 000 pasos con AdamW y un ciclo one-cycle, con lotes de 64 ventanas de 8 segundos. El 70 % de las ventanas son mezclas sinteticas: voz limpia sobre lechos de ruido, musica o silencio a SNR de -5 a 20 dB, con reverb (30 %), band-limiting telefonico y mu-law (20 %) y ganancia aleatoria; las etiquetas provienen de la energia de la voz limpia (pausas menores de 200 ms rellenadas). La voz procede de FLEURS (13 idiomas indios mas ingles) y MUSAN; el ruido y la musica de MUSAN y RIRS_NOISES. El grafo ONNX es con estado pero puro: cada llamada recibe audio y cuatro tensores de estado y devuelve probabilidades y el nuevo estado, de modo que el procesamiento por trozos coincide con el procesamiento completo del fichero (diferencia maxima de 1e-7).

## Capacidades

- Deteccion de actividad de voz en streaming con probabilidad por trama de 10 ms y cero lookahead.
- Segmentacion de voz mediante un segmentador por histeresis incluido en `example.py` (umbral on 0,5 / off 0,35, voz minima 250 ms, silencio minimo 300 ms, configurables).
- Inferencia exclusiva en CPU, sin GPU, con un solo hilo.
- Procesamiento por chunks de cualquier multiplo de 160 muestras, con resultados equivalentes al procesamiento offline.
- Cobertura multilingue de voz para 14 idiomas (ingles y 13 idiomas del subcontinente indio).
- Robustez especifica frente a ruido sintetico (babble, ciudad, domestico, naturaleza, oficina, publico, calle, transporte y ruido conformado por voz) y niveles de SNR bajos.
- No incluye reconocimiento de voz, transcripcion, diarizacion ni tool calling: es exclusivamente un detector binario de voz.

## Casos de uso

- Segmentacion previa a ASR: el modelo marca que tramas contienen voz para recortar silencio antes de enviar audio a un sistema de reconocimiento, reduciendo coste de computo y latencia en pipelines de transcripcion.
- Deteccion de turnos de palabra en asistentes de voz: con chunks de 30 ms y cero lookahead, permite activar la captura solo cuando el usuario habla, util en dispositivos con CPU limitada.
- Filtrado de audio en llamadas y reuniones: descarta segmentos sin voz antes de codificar o almacenar, ahorrando ancho de banda y espacio, gracias a su coste de 1,1 MB y 436x tiempo real.
- Preprocesado en dispositivos embebidos: su tamano (207k parametros, 605 KB en int8) y ejecucion en CPU lo hacen viable en hardware sin acelerador, como gateways de telefonia o sistemas de grabacion.
- Diarizacion y analitica de audio: combinado con modelos de speaker embedding, la salida de VAD delimita regiones de habla para posteriores etapas de identificacion de hablante en debates o noticias.
- Monitorizacion de calidad en centros de llamadas: detectar presencia o ausencia de voz en grabaciones para auditar silencios, cortes o problemas de captura a gran escala con bajo coste por hora de audio.
- Entornos con ruido industrial o de calle: al superar a Silero en LibriVAD en las nueve categorias de ruido y en SNR de -5 dB, es adecuado para captura en exteriores o oficinas ruidosas.

## Benchmarks y rendimiento

Todas las cifras son ROC-AUC y average precision (AP) a nivel de trama, evaluadas a la resolucion nativa de Silero (32 ms, chunks de 512 muestras) para comparar ambos modelos sobre las mismas tramas.

| Conjunto | stream-vad-small AUC | Silero AUC | stream-vad-small AP | Silero AP |
|---|---|---|---|---|
| LibriVAD (todas las condiciones) | 0,931 | 0,922 | 0,986 | 0,984 |
| LibriVAD, ruido babble | 0,821 | 0,809 | 0,956 | 0,953 |
| LibriVAD, ruido conformado por voz | 0,923 | 0,884 | 0,985 | 0,978 |
| LibriVAD, SNR -5 dB | 0,840 | 0,817 | 0,958 | 0,955 |
| LibriVAD, SNR 20 dB | 0,968 | 0,963 | 0,994 | 0,993 |
| AVA-Speech (audio de cine) | 0,911 | 0,920 | 0,927 | 0,934 |
| VoxConverse dev (debates y noticias) | 0,979 | 0,965 | 0,998 | 0,997 |

| Metrica | stream-vad-small | Silero VAD 6.3 |
|---|---|---|
| Tamano ONNX | 1,1 MB (int8 605 KB) | 2,2 MB |
| Velocidad, 1 hilo CPU (ARM, host NVIDIA GB10) | 436x tiempo real (chunks de 30 ms) | 504x tiempo real (chunks de 32 ms) |

La cuantizacion int8 dinamica iguala a fp32 en precision (AVA 0,911; LibriVAD 0,932). Advertencia del autor: VoxConverse dev se uso para elegir la receta de entrenamiento y el checkpoint, y antes de disponer de el se compararon cuatro recetas sobre AVA y LibriVAD, por lo que esas dos cifras son ligeramente optimistas. El conjunto de test de VoxConverse se uso en entrenamiento (videos distintos), por lo que su resultado debe leerse como dev, no como test independiente.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU y no requiere GPU.
- GPU recomendadas: no aplica. Se ejecuta en CPU con onnxruntime.
- Cabe en cualquier CPU moderna; con 1,1 MB de pesos (605 KB en int8) el consumo de memoria es minimo y puede convivir con otros procesos.
- Despliegue: onnxruntime (Python u otros bindings), con `example.py` como wrapper de 40 lineas y `config.json` para umbrales y formas de estado. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput: 436x tiempo real en un solo hilo de CPU (ARM, host NVIDIA GB10) con chunks de 30 ms. No se publican cifras de latencia por chunk.
- Restriccion relevante: el fichero int8 usa el operador `ConvInteger`, no disponible en onnxruntime para macOS ni en el navegador; solo carga en Linux. En el resto de plataformas debe usarse el fichero fp32 de 1,1 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano ONNX | Enfoque | ROC-AUC LibriVAD | ROC-AUC AVA-Speech | Licencia |
|---|---|---|---|---|---|---|
| stream-vad-small | 207 000 | 1,1 MB (int8 605 KB) | CNN + GRU causal, CPU | 0,931 | 0,911 | Apache-2.0 |
| Silero VAD 6.3 | No disponible | 2,2 MB | Red recurrente, CPU | 0,922 | 0,920 | MIT (segun el proyecto Silero) |
| WebRTC VAD | No disponible | No disponible | Algoritmo clasico GMM | No disponible | No disponible | BSD (segun el proyecto WebRTC) |

La comparacion directa disponible en la model card es con Silero VAD 6.3: stream-vad-small gana en ruido sintetico y en audio de debates (VoxConverse), mientras que Silero es mejor en audio de cine y television (AVA-Speech) y algo mas rapido (504x frente a 436x tiempo real). No se han publicado comparaciones con otros detectores en la informacion disponible.

## Limitaciones y advertencias

- Peor rendimiento que Silero en audio real de cine, television y contenido con mucha musica (AVA-Speech: 0,911 frente a 0,920 de AUC); el autor recomienda Silero si el audio es mayoritariamente de ese tipo.
- El resultado en VoxConverse dev esta sesgado: se uso para seleccionar la receta y el checkpoint, y el split de test de VoxConverse se incluyo en el entrenamiento.
- Las cifras de AVA-Speech y LibriVAD son ligeramente optimistas porque se usaron para comparar cuatro recetas de entrenamiento previas.
- El fichero int8 solo funciona en Linux por el operador `ConvInteger`; en macOS y navegador hay que usar fp32.
- No se documentan sesgos especificos; al ser un detector binario de voz, su comportamiento depende de la distribucion de idiomas y ruidos de entrenamiento (FLEURS en 13 idiomas indios mas ingles, MUSAN y RIRS_NOISES), por lo que el rendimiento fuera de esas condiciones no esta medido.
- Los umbrales del segmentador (on 0,5 / off 0,35, voz minima 250 ms, silencio minimo 300 ms) son valores por defecto y deben ajustarse al caso de uso; no hay guia publicada sobre su calibracion.
- No realiza reconocimiento de voz, diarizacion ni clasificacion de hablantes; es unicamente un detector de actividad.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrece ninguna garantia de rendimiento en dominios distintos a los evaluados.
- Modelo con muy poca traccion (12 descargas, 0 likes en el momento de la consulta) y publicado recientemente; no hay validacion independiente de sus resultados.

## Enlaces

- Hugging Face: https://huggingface.co/altslate/stream-vad-small
- Silero VAD (modelo de comparacion): https://github.com/snakers4/silero-vad
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset MUSAN: https://www.openslr.org/17/
- Dataset RIRS_NOISES: https://www.openslr.org/28/
- onnxruntime: https://onnxruntime.ai/
