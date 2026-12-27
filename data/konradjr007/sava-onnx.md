# konradjr007/sava-ONNX

## Resumen

SAVA ONNX es la exportacion a formato ONNX del modelo SAVA (Semantic Audio-Voice-Activity) de Inworld AI, un detector semantico de actividad de voz y de fin de turno (end-of-turn) disenado para funcionar en streaming. El modelo original tiene 25,5 millones de parametros y esta pensado para sistemas de voz conversacionales, donde saber no solo si hay voz sino si el hablante ha terminado su turno resulta critico para reducir latencia en agentes de voz.

Este repositorio, publicado por el usuario konradjr007, ofrece una exportacion ONNX optimizada para inferencia frame a frame: cada paso procesa una ventana de 40 ms (640 muestras a 16 kHz) con caches recurrentes y KV explicitas, en dos variantes (FP32 e INT8). Es relevante porque permite desplegar un VAD semantico de ultima generacion en entornos sin PyTorch, como CPU, moviles o runtimes en Rust (rten), con un peso de 28,6 MB en la version de 8 bits.

La version INT8 mantiene el espectrograma, los filtros mel y la primera proyeccion en FP32 para preservar el estado recurrente del Mamba, un compromiso deliberado que evita la degradacion que sufren las capas de espacio de estados al cuantizar. No se trata de un lanzamiento oficial de Inworld AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state-space model) con capas recurrentes y caches KV; exportada como grafo ONNX en streaming de 40 ms |
| Parametros totales | 25,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto de texto; ventana de procesamiento de 40 ms (640 muestras a 16 kHz) con 120 ms de lookahead |
| Tipos de cuantizacion | FP32 y INT8 (dinamica, per channel, solo MatMul con `quantize_dynamic`) |
| Idiomas soportados | no disponibles (validado con voz sintetica en ingles; otros idiomas no medidos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` FP32, 98 MB; `onnx/model_int8.onnx` INT8, 28,6 MB) + `state_spec.json` |

## Arquitectura y entrenamiento

El modelo base SAVA de Inworld AI emplea una arquitectura basada en Mamba (state-space model), lo que le permite mantener estado recurrente entre frames sin necesidad de atencion completa sobre una ventana larga. La exportacion ONNX expone ese estado como 19 tensores de cache inicializados a cero (`state_out_0..18`), de modo que cada llamada procesa un frame de 40 ms y devuelve: probabilidad de voz en el frame actual (`speech`), probabilidad con 120 ms de lookahead (`lookahead`), probabilidades de fin de turno por horizonte (`turn`) y el estado actualizado.

El proceso de exportacion se realizo desde el checkpoint oficial de PyTorch. Se descarto la cuantizacion de pesos en 4 bits (deriva media de 0,133 en voz) y 8 bits completa (0,249) porque degradaba las capas Mamba; en su lugar, la variante INT8 aplica `quantize_dynamic` solo en MatMul, manteniendo en FP32 el espectrograma, los filtros mel y la primera proyeccion. La conversion a FP16 fallo en ONNX Runtime por un error de tipos en una operacion Einsum, por lo que se volvio a FP32. No se dispone de datos sobre el dataset de entrenamiento original, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Deteccion de actividad de voz (VAD) en tiempo real con probabilidad por frame de 40 ms.
- VAD semantico con lookahead de 120 ms, que mejora la deteccion en fronteras de voz.
- Deteccion de fin de turno (end-of-turn) por multiples horizontes temporales, util para agentes de voz.
- Inferencia streaming con estado persistente entre frames mediante caches recurrentes y KV.
- Funcionamiento en CPU puro con ONNX Runtime, sin necesidad de GPU ni PyTorch.
- Compatibilidad con el runtime en Rust rten 0.28 (segun la model card).
- No dispone de capacidades de generacion de texto, vision, tool calling ni agentes: es un modelo discriminativo de audio.

## Casos de uso

- Agentes de voz conversacionales: el modelo decide si el usuario ha terminado de hablar combinando probabilidad de voz y fin de turno, lo que permite cerrar el turno antes que un VAD energetico y reducir la latencia percibida.
- Transcripcion automatica (ASR) con segmentacion: filtrar silencios y ruido antes de enviar audio a un ASR reduce computo y evita transcripciones vacias.
- Barge-in en asistentes: detectar voz del usuario mientras el asistente habla (con caches de estado en streaming) para interrumpir la reproduccion de forma fiable.
- Despliegue en dispositivos edge o moviles: la version INT8 de 28,6 MB se ejecuta en CPU con ONNX Runtime o rten, lo que permite integrarla en clientes sin GPU.
- Telefonia y call centers: procesar audio a 16 kHz frame a frame para segmentar llamadas, separar intervenciones y detectar silencios prolongados en servidores CPU.
- Pipelines de audio en backend sin PyTorch: al ser un grafo ONNX autocontenido con especificacion de estado (`state_spec.json`), se integra en servicios en C++, Rust o Python con `onnxruntime`.
- Filtrado de ruido y audio sintetico: la model card reporta pruebas con ruido blanco a 20 dB y 5 dB y a un vigesimo de volumen, aptas para preprocesado en entornos ruidosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es un detector de audio y no se aplican esas metricas. La model card incluye, no obstante, verificaciones numericas frente a la referencia FP32 de PyTorch:

| Prueba | Resultado |
|---|---|
| 25 frames consecutivos de 40 ms (1,0 s), CPU, frame a frame | Diferencia media absoluta: speech=0,000000, lookahead=0,000000, turn=0,000000; sin NaN/Inf |
| INT8 frente a FP32 (11,4 s de voz sintetica en ingles, limpia, ruido blanco 20 dB y 5 dB, volumen 1/20) | Mismo si/no de voz en todos los frames; gap medio <= 0,003 (lookahead) y <= 0,009 (turn); gap maximo 0,08 y 0,12 |
| Velocidad | INT8 aprox. la mitad de tiempo que FP32 en PC |
| Exportacion FP16 | Fallida (error de tipos en Einsum); no usable |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo esta pensado para CPU via ONNX Runtime. En GPU, el consumo seria minimo (<1 GB) por el tamano de 25,5 M de parametros.
- GPU recomendadas: no disponibles ni necesarias; cualquier CPU moderna es suficiente.
- Cabe en consumer GPU: si, aunque su uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), rten 0.28 (Rust) y cualquier runtime compatible con ONNX que soporte los 19 tensores de estado.
- Latencia y throughput: la model card indica que la variante INT8 tarda aproximadamente la mitad que FP32 en PC, pero no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar con alternativas concretas. Como referencia de la misma tarea, se puede mencionar el modelo base `inworld/sava` en PyTorch (mismos 25,5 M de parametros, licencia Apache 2.0), del que esta es una exportacion ONNX. Otros VAD clasicos (Silero VAD, WebRTC VAD) no son semanticos ni predicen fin de turno, por lo que la comparacion directa no es homogenea y no se dispone de numeros de benchmarks publicados.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Inworld AI; es una exportacion de terceros (konradjr007), por lo que no cuenta con soporte oficial.
- Las pruebas se realizaron sobre voz sintetica en ingles; no se han medido grabaciones reales, otros idiomas ni audio telefonico.
- No se recomienda la cuantizacion completa a 8 bits ni 4 bits: la model card reporta deriva media de 0,249 y 0,133 en voz, respectivamente.
- La conversion a FP16 falla en ONNX Runtime por incompatibilidad de tipos en Einsum.
- El modelo no genera texto y no debe confundirse con un detector de intencion ni con un ASR; solo emite probabilidades de voz y fin de turno.
- Riesgo de alucinacion no aplicable en sentido generativo, pero existen falsos positivos/negativos en entornos de ruido extremo no evaluados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el peso de pesos original pertenecen a Inworld AI; se recomienda revisar condiciones de la fuente original.
- La tarea de deteccion de fin de turno puede comportarse de forma distinta en dominios no representados en el entrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/konradjr007/sava-ONNX
- Modelo base: https://huggingface.co/inworld/sava
- Repositorio GitHub de SAVA: https://github.com/inworld-ai/sava
- Runtime rten (Rust): https://github.com/robertknight/rten
