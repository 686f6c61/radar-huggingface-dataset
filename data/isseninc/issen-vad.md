# isseninc/issen-vad

## Resumen

ISSEN VAD v1.1 es un modelo de deteccion de actividad de voz (VAD, voice activity detection) en streaming, con cero lookahead, desarrollado por isseninc y publicado bajo licencia Apache-2.0. Se construye sobre el modelo base `inworld/sava` (arquitectura Mamba2) y se distribuye como grafos ONNX para ejecucion con `onnxruntime` y `numpy`, sin dependencia de PyTorch. Su proposito es segmentar voz frente a silencio y ruido en tiempo real, con una latencia de salida de 0 ms y un coste de computo muy bajo.

El modelo procesa audio mono a 16 kHz en tramas de 40 ms (640 muestras) y devuelve una probabilidad de voz en el rango [0, 1]. El artefacto principal, `issen-vad.onnx`, ocupa 18,6 MB en cuantizacion dinamica QInt8 y mantiene un estado de 528 KB por flujo activo, lo que lo hace apto para despliegue en CPU y en entornos con muchos flujos concurrentes. Se incluye tambien una variante FP32 de 71,3 MB con batch dinamico y offsets de cache por flujo.

Su relevancia actual radica en el rendimiento en escenarios dificiles: segun la model card, obtiene la mayor precision global entre los VAD en streaming de cero lookahead con pesos abiertos, superando a Silero VAD v6.2.1, FireRedVAD Stream, Inworld SAVA, FunASR FSMN-VAD, TEN-VAD y WebRTC VAD en cinco benchmarks publicos retenidos, con especial mejora en residual echo posterior a AEC y en separacion de double-talk y cross-talk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (derivada de `inworld/sava`), causal con cero lookahead |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica como ventana de texto; estado recurrente de 528 KB por flujo activo y tramas de 40 ms (640 muestras a 16 kHz) |
| Tipos de cuantizacion | QInt8 dinamica (`issen-vad.onnx`, 18,6 MB) y FP32 (`issen-vad-fp32.onnx`, 71,3 MB) |
| Idiomas soportados | en, es, fr, de, pt, it, ar, ja, ko, zh, hi, ru, tr, vi, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ejecucion con `onnxruntime` + `numpy`, sin PyTorch) |

## Arquitectura y entrenamiento

El modelo se basa en `inworld/sava`, un modelo de deteccion de actividad de voz construido sobre Mamba2, una arquitectura de espacio de estados (SSM) con seleccion selectiva de estados. A diferencia de los transformers con atencion cuadratica, Mamba2 mantiene un estado recurrente compacto que permite procesar audio en streaming de forma causal: cada trama de 40 ms se evalua con la informacion acumulada hasta ese instante y se emite la probabilidad inmediatamente, sin lookahead. El estado por flujo activo es de 528 KB, un 4,2x menor que el del SAVA original, lo que reduce el coste de memoria en despliegues con muchas sesiones simultaneas.

La model card no detalla el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos no estan disponibles. Si se documentan mejoras de la version v1.1 respecto a v1.0: reduccion de falsos disparos en residual echo posterior a AEC de un 55,7% a un 9,35% (6x menos), mejora de la separacion de double-talk sobre residual AEC (ROC-AUC de 0,8197 a 0,8319 en QInt8 y 0,8375 en FP32) y de cross-talk entre hablante principal y ruido de fondo (ROC-AUC de 0,9453 a 0,9502). La variante FP32 admite batch dinamico con offsets de cache por flujo (`a3_off`/`vad_off`) y una diferencia maxima absoluta inferior a 1e-7 respecto a la referencia.

## Capacidades

- Deteccion de actividad de voz en streaming en tiempo real, con salida de probabilidad por trama de 40 ms y cero lookahead.
- Procesamiento causal apto para pipelines de audio en vivo (telefonia, VoIP, asistentes de voz, transcripcion en directo).
- Robustez documentada frente a condiciones acusticas degradadas: ruido rosa y blanco a 0 dB, reverberacion de 0,4 s y 0,8 s, far-field con RT60 de 0,6 s, audio Bluetooth HFP a 8 kHz, filtro paso bajo a 3,4 kHz y filtro paso banda abrupto de 300 a 3400 Hz.
- Rechazo de audio no vocal: 98,0% de clips limpios en ESC-50 con solo un 0,30% de falsos positivos (QInt8), y 90,5% en la categoria de sonidos humanos no vocales.
- Separacion de double-talk y cross-talk sobre residual echo posterior a AEC, relevante en sistemas de cancelacion de eco.
- Estabilidad de estado ante prefijos de 15 s de silencio, ruido o zumbido de 60 Hz (AUC de 0,9738 en la prueba de deriva).
- Ejecucion en CPU con `onnxruntime` y `numpy`, sin dependencia de PyTorch.
- Soporte multilingue declarado en 14 idiomas, aunque la tarea es acustica y no depende del idioma del contenido.
- Soporte de batch dinamico en la variante FP32 para procesar multiples flujos en paralelo.

## Casos de uso

- Telefonia y VoIP en produccion: el modelo puede segmentar voz y silencio en llamadas en tiempo real con 0 ms de lookahead y un coste de 0,55 ms por trama de 40 ms en CPU, lo que permite ejecutar deteccion de voz en el mismo servidor de senalizacion sin GPU dedicada.
- Asistentes de voz y wake-word: al ser causal y de baja latencia, puede alimentar la etapa de activacion de un asistente para decidir cuando abrir el microfono y cuando cerrarlo, reduciendo consumo y falsos disparos en entornos ruidosos.
- Transcripcion automatica de reuniones (far-field): su AUC de 0,9309 y F1 de 0,837 en AMI `sdm` lo hacen adecuado para segmentar habla en salas de conferencia con microfono distante antes de pasar el audio a un ASR.
- Pipelines de cancelacion de eco (AEC): con un 9,35% de falsos positivos en residual echo posterior a AEC y ROC-AUC de 0,8319 en double-talk, puede integrarse como etapa de post-procesado para evitar que el residual de eco dispare la deteccion de voz.
- Procesamiento de medios y subtitulado: en clips de pelicula con musica y efectos de sonido intensos (AVA-Speech, AUC de 0,9244) puede segmentar las regiones con voz para alinear subtitulos o generar transcripciones.
- Filtrado de audio no vocal en datasets: con un 98,0% de clips limpios en ESC-50, sirve para descartar grabaciones sin voz antes de entrenar modelos de ASR o de habla, reduciendo coste de etiquetado.
- Despliegue masivo en CPU: con 528 KB de estado por flujo y 0,18 ms por flujo a batch 32 en FP32, es viable ejecutar cientos de sesiones concurrentes en un solo nodo para plataformas de atencion al cliente.

## Benchmarks y rendimiento

Los resultados siguientes provienen de la model card y se evaluan sobre una rejilla comun de tramas de 40 ms (640 muestras) en cinco benchmarks publicos retenidos, deduplicados respecto a los datos de entrenamiento.

| Metrica | ISSEN VAD v1.1 QInt8 | ISSEN VAD v1.1 FP32 | Silero VAD v6.2.1 (referencia citada) |
|---|---|---|---|
| 4-Suite Grand AUC | 0,9438 | 0,9442 | no disponible |
| Multi-Domain PR-AUC | 0,9732 | no disponible | no disponible |
| Precision @ 90% Recall | 91,5% | no disponible | 85,4% (6,1 pts menos) |
| 14-Condition Acoustic Stress (AUC) | 0,9549 | no disponible | no disponible |
| VoxConverse `test` (AUC) | 0,9651 | no disponible | no disponible |
| AMI `sdm` (AUC / F1) | 0,9309 / 0,837 | no disponible | no disponible |
| AVA-Speech (AUC) | 0,9244 | no disponible | no disponible |
| ESC-50 Clean (FP) | 98,0% (0,30%) | 98,3% | no disponible |
| Human Non-Speech | 90,5% | 95,2% | no disponible |
| Hard BP 300-3400 Hz (AUC) | 0,9456 | no disponible | no disponible |
| 15 s Drift (AUC) | 0,9738 | no disponible | no disponible |
| Post-AEC Echo FP | 9,35% | no disponible | 47,1% |
| Double-Talk AUC sobre residual AEC | 0,8319 | 0,8375 | 0,7585 |
| Cross-Talk AUC | 0,9502 | no disponible | no disponible |
| Latencia CPU 1 hilo por trama 40 ms (Apple M5) | 0,55 ms | no disponible | no disponible |
| Latencia CPU 1 hilo por trama 40 ms (Intel Xeon Granite Rapids) | 1,09 ms | no disponible | no disponible |
| Throughput a batch 32 | no disponible | 0,18 ms/flujo | no disponible |

La model card indica que el modelo obtiene la mayor precision global entre los VAD en streaming de cero lookahead con pesos abiertos, por delante de Silero VAD v6.2.1, FireRedVAD Stream, Inworld SAVA, FunASR FSMN-VAD, TEN-VAD y WebRTC VAD. Los datos completos de esos competidores no se incluyen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el artefacto QInt8, que se ejecuta en CPU con `onnxruntime`; el grafo ocupa 18,6 MB en disco y el estado 528 KB por flujo activo.
- Memoria para la variante FP32: grafo de 71,3 MB en disco, con estado por flujo equivalente; el consumo de RAM depende del batch y del numero de flujos concurrentes.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo esta optimizado para CPU.
- Cabe en GPU consumer: no disponible como dato explicito; al ser un grafo ONNX de 18,6 MB (QInt8) o 71,3 MB (FP32), es tecnicamente viable en cualquier GPU con soporte de `onnxruntime`, pero no se documentan pruebas.
- Opciones de despliegue: `onnxruntime` con `numpy` (unica libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de audio de este tipo.
- Latencia y throughput: 0,55 ms p50 por trama de 40 ms en Apple M5 con 1 hilo (QInt8, batch 1), 1,09 ms en Intel Xeon Granite Rapids con 1 hilo, y 0,18 ms por flujo a batch 32 en FP32. El lookahead es de 0 ms.

## Comparativa con modelos similares

| Modelo | Licencia | Tamano en disco | Estado por flujo | Lookahead | 4-Suite Grand AUC | Post-AEC Echo FP | Double-Talk AUC | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| ISSEN VAD v1.1 (QInt8) | Apache-2.0 | 18,6 MB | 528 KB | 0 ms | 0,9438 | 9,35% | 0,8319 | Hugging Face, ONNX |
| Inworld SAVA (base) | no disponible | no disponible | 4,2x mayor que ISSEN | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Silero VAD v6.2.1 | no disponible | no disponible | no disponible | no disponible | no disponible | 47,1% | 0,7585 | no disponible |
| FireRedVAD Stream | no disponible | no disponible | no disponible | streaming | no disponible | no disponible | no disponible | no disponible |
| FunASR FSMN-VAD | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| TEN-VAD | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| WebRTC VAD | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de los competidores distintos de Silero no se detallan en la informacion proporcionada; la model card solo afirma que ISSEN VAD v1.1 queda por delante de todos ellos en precision global.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un detector acustico de voz, el riesgo principal es el sesgo hacia caracteristicas acusticas presentes en los datos de entrenamiento, cuyo detalle no se publica.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en condiciones acusticas no cubiertas por los benchmarks; la tasa de falsos positivos en residual echo posterior a AEC es del 9,35%, no cero.
- El modelo esta disenado para audio mono a 16 kHz en tramas de 40 ms; no se documenta comportamiento con otras frecuencias de muestreo, canales multiples o tramas de distinta duracion.
- La lista de idiomas soportados es declarativa y no se acompana de metricas por idioma; el rendimiento puede variar segun el idioma y el acento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `inworld/sava` tiene su propia licencia, que no se detalla en la informacion disponible y conviene verificar antes de un despliegue comercial.
- El artefacto QInt8 esta limitado a batch 1 y un solo flujo por grafo; para batch dinamico y offsets de cache por flujo hay que usar la variante FP32.
- La model card no especifica el numero de parametros ni los datos de entrenamiento, lo que dificulta auditar el origen de los datos y el posible sesgo.
- El repositorio tiene 0 descargas y 7 likes en el momento de la consulta; es un modelo reciente y con poca validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isseninc/issen-vad
- Modelo base Inworld SAVA: https://huggingface.co/inworld/sava
- Pesos v1.0 (tag de git): https://huggingface.co/isseninc/issen-vad/tree/v1.0
- Artefacto QInt8: https://huggingface.co/isseninc/issen-vad/blob/main/issen-vad.onnx
- Artefacto FP32: https://huggingface.co/isseninc/issen-vad/blob/main/issen-vad-fp32.onnx
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
