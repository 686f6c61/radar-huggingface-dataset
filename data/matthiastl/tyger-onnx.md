# matthiastl/tyger-onnx

## Resumen

TYGER es el modelo de turn-taking de NineNineSix para agentes de voz: escucha simultáneamente al interlocutor y a la reproducción del propio agente, y decide cuándo el usuario ha terminado de hablar (endpoint), cuándo está interrumpiendo (barge-in) y cuándo encaja un "mm-hm" (backchannel). El modelo original se distribuye como un fichero PyTorch de 2,6 GB en fp32 que requiere GPU. Este repositorio, `matthiastl/tyger-onnx`, es una conversión no oficial a ONNX de 8 bits del subconjunto que toma esas decisiones, ejecutable con ONNX Runtime y numpy sobre CPU.

La conversión conserva únicamente las 15 primeras capas del encoder Nemotron (de 24) que consume el turn-taker, más el propio turn-taker (una GRU de 3 capas y anchura 768). El resultado son dos ficheros ONNX —`l15.int8.onnx` de 386 MB y `turn_taker.onnx` de 56 MB— que reproducen las decisiones del original en al menos el 99,6 % de las tramas de 80 ms sobre una muestra de 28 llamadas telefónicas de CallHome English.

Es relevante ahora porque permite integrar detección de turno full-duplex en agentes de voz desplegados en infraestructura sin GPU, con un consumo de memoria inferior a 0,5 GB y latencias por debajo de los 120 ms por salto de 320 ms en CPU de escritorio. El modelo no transcribe: solo clasifica el estado de la conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Nemotron truncado a 15 capas + turn-taker GRU de 3 capas (anchura 768) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana deslizante de 8 s de audio por flujo, re-codificada cada 320 ms |
| Tipos de cuantizacion | int8 (encoder, `l15.int8.onnx`); fp32 (turn-taker, `turn_taker.onnx`) |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | ONNX (`.onnx`) + `mel_filters.npy`; runtime Python en numpy |

## Arquitectura y entrenamiento

El pipeline replica el motor de `tyger-s2s`: cada 320 ms se toman 5.120 muestras nuevas de audio a 16 kHz mono de dos flujos independientes (voz del usuario y reproducción del agente), se calculan log-mels con el filtro mel de Nemotron (`mel_filters.npy`) y se re-codifican los últimos 8 s de cada flujo. El encoder truncado produce una salida `[1, frames/8, 1024]` a una trama por 80 ms; las 4 tramas más recientes de la capa 15 alimentan la GRU turn-taker, que emite probabilidades por trama para endpoint, barge-in y backchannel. Las reglas de turno y los umbrales por defecto (endpoint 0,91; barge-in 0,5; backchannel 0,4) provienen de `vendor/tyger_s2s/`, sin modificar, con licencia Apache-2.0.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF/DPO). La model card indica que la calidad de las decisiones de TYGER se mide en la ficha del modelo original, no en esta conversión. La validación de esta versión se hizo contra el original (fp32 PyTorch con transformers 5.23), no contra la verdad de referencia, sobre 28 llamadas de CallHome English: 56 minutos y 42.000 tramas en modo escucha, y 14 minutos y 10.416 tramas en modo habla con solapamiento de voces.

## Capacidades

- Clasificación de estado de turno full-duplex a resolución de 80 ms sobre dos flujos de audio simultáneos.
- Detección de fin de turno (endpoint) con umbral configurable, por defecto 0,91.
- Detección de barge-in (interrupción del usuario mientras el agente habla) con umbral por defecto 0,5.
- Detección de backchannel ("mm-hm") con umbral por defecto 0,4.
- Emisión de eventos `ENDPOINT`, `BARGE`, `BACKCHANNEL` y `FRAME` con probabilidades por trama.
- Gestión de estado por conversación: una instancia `Tyger` por cada conversación.
- No incluye reconocimiento de voz: la transcripción del audio de cada evento `ENDPOINT` debe hacerse con un ASR externo.
- Solo inglés.

## Casos de uso

- Agentes de voz en atención al cliente sobre CPU: el modelo decide cuándo el cliente ha terminado de hablar para disparar la respuesta del agente, sin necesidad de GPU en el servidor de turn-taking, con menos de 0,5 GB de memoria.
- Telefonía IP y centralitas virtuales: integración en el pipeline de audio de una llamada SIP para emitir eventos de endpoint y barge-in en tiempo real, dado que trabaja con tramas de 80 ms y saltos de 320 ms.
- Interrupción natural del agente (barge-in): al detectar que el usuario empieza a hablar mientras el agente reproduce audio, el sistema puede detener la reproducción en el siguiente salto de 320 ms en lugar de esperar al final del mensaje.
- Conversacionalidad con backchannel: emitir "mm-hm" o asentimientos en los puntos donde el modelo lo considera adecuado, mejorando la sensación de escucha activa sin interrumpir al usuario.
- Despliegue en edge o en contenedores sin GPU: con ONNX Runtime y numpy como únicas dependencias, el modelo cabe en entornos con CPU compartida; para iPhone existe la conversión CoreML separada.
- Transcripción por turnos en pipelines híbridos: usar los eventos `ENDPOINT` para segmentar el audio del usuario y enviar cada segmento a un ASR externo, reduciendo el número de peticiones al motor de reconocimiento.
- Evaluación y monitorización de calidad de agentes: registrar las probabilidades por trama (`FRAME`) para analizar solapamientos, latencias de respuesta y falsos cortes en conversaciones reales.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K); el modelo es de clasificación de audio y la validación se centra en la equivalencia con el original. Datos de equivalencia sobre 28 llamadas de CallHome English:

| Decision | Tramas que difieren | Sobre las tramas donde alguna dispara |
|---|---:|---:|
| Endpoint (p ≥ 0,91), escucha | 0,06 % | 5,2 % |
| Backchannel (p ≥ 0,40), escucha | 0,34 % | 3,1 % |
| Backchannel (p ≥ 0,80), escucha | 0,01 % | 10,5 % |
| Barge-in (p ≥ 0,50), habla | 0,18 % | 5,1 % |
| Barge-in (p ≥ 0,93), habla | 0,03 % | 15,0 % |
| Estado de turno (más probable de 4), escucha | 0,00 % | — |
| Estado de turno (más probable de 4), habla | 0,23 % | — |

En eventos con las reglas de `tyger-s2s` y umbrales por defecto, 85 de los 91 eventos de fin de turno del original caen en la misma trama (dentro de 80 ms); los 6 restantes también se disparan, con desviaciones de 160 a 400 ms.

Rendimiento medido en un Apple M4 Max, por salto de 320 ms (p90): 271 ms en 1 hilo y 118 ms en 4 hilos, frente a 272 ms y 678 ms del original. En la CPU de un iPhone 17 Pro el modelo se queda por detrás en ambas ejecuciones de 10 minutos.

## Requisitos de hardware

- VRAM: no aplica; es una conversión para CPU. Memoria en RAM estimada por debajo de 0,5 GB para los pesos (386 MB + 56 MB) más el estado de la ventana de 8 s.
- GPU recomendadas: no disponibles en la información; el modelo está pensado para CPU con ONNX Runtime.
- GPU de consumo: no aplica; no se documenta ejecución en GPU para esta conversión.
- Despliegue: ONNX Runtime + numpy. Dependencias mínimas (`numpy`, `onnxruntime`); no requiere PyTorch ni transformers.
- Latencia: 271 ms por salto de 320 ms en 1 hilo y 118 ms en 4 hilos en Apple M4 Max (p90). No se garantiza tiempo real en CPU de iPhone 17 Pro.
- Alternativa móvil: `matthiastl/tyger-coreml` para iPhone.

## Comparativa con modelos similares

| Modelo | Formato y tamaño | Ejecución | Turn-taking | Transcripción | Licencia |
|---|---|---|---|---|---|
| `matthiastl/tyger-onnx` (este) | ONNX int8, 442 MB | CPU, ONNX Runtime + numpy | Sí, equivalencia ≥ 99,6 % con el original | No | OpenMDW-1.1 |
| `nineninesix/tyger` (original) | safetensors fp32, 2,6 GB | GPU (PyTorch, transformers ≥ 5.13) | Sí | Sí (Nemotron completo, 24 capas + decoder) | no disponible en la información |
| `matthiastl/tyger-coreml` | CoreML | CPU de iPhone | Sí (conversión del mismo subconjunto) | No | no disponible en la información |

No se dispone de datos sobre otros modelos de turn-taking comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por NineNineSix ni por NVIDIA.
- No transcribe: solo contiene las 15 primeras capas del encoder; la transcripción debe hacerse con un ASR externo sobre el audio de cada evento `ENDPOINT`.
- Solo inglés; no se documenta soporte multilingüe.
- La validación es de equivalencia con el original, no de calidad absoluta: mide cuánto se parece al modelo de referencia, no si las decisiones son correctas en términos absolutos.
- Desviaciones en eventos: 6 de los 91 eventos de fin de turno se disparan con 160 a 400 ms de diferencia respecto al original.
- Rendimiento insuficiente en CPU de iPhone 17 Pro según la propia model card; para iOS se recomienda la conversión CoreML.
- Licencia OpenMDW-1.1: conviene revisar `LICENSE.md` y `NOTICE.md` antes de uso comercial, ya que se trata de un modelo derivado con componentes de terceros (reglas de `tyger-s2s` bajo Apache-2.0).
- Riesgo de falsos positivos o negativos en endpoint y barge-in según el umbral elegido; los umbrales son configurables y deben ajustarse al dominio de despliegue.
- No se publican datos de sesgo, robustez ante ruido o acentos distintos del corpus de validación (CallHome English).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matthiastl/tyger-onnx
- Modelo base: https://huggingface.co/nineninesix/tyger
- Conversión CoreML para iPhone: https://huggingface.co/matthiastl/tyger-coreml
- Repositorio tyger-s2s: https://github.com/nineninesix-ai/tyger-s2s
