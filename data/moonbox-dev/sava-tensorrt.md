# moonbox-dev/sava-TensorRT

## Resumen

SAVA (voice activity + end of turn) es un modelo de deteccion de actividad de voz y de fin de turno desarrollado originalmente por Inworld. Este repositorio, publicado por moonbox-dev, contiene los motores TensorRT del modelo base, compilados para GPUs NVIDIA RTX de la serie 30 en adelante, con el objetivo de acelerar la inferencia en tiempo real. El modelo resuelve un problema concreto en sistemas conversacionales de voz: determinar cuando una persona esta hablando y cuando ha terminado su turno, lo que permite a un asistente de voz responder con la latencia adecuada sin cortar al usuario.

Se trata de un modelo pequeno, de 25,5 millones de parametros, que procesa audio mono a 16 kHz y emite, cada 40 ms, una probabilidad de habla y una probabilidad de fin de turno. Su arquitectura combina bloques Mamba-2 con bloques de atencion, lo que le permite mantener estado entre frames y operar en streaming puro. La relevancia actual radica en su eficiencia: el motor TensorRT alcanza un factor de tiempo real de 0,043 en una RTX 3080 Laptop, frente a 0,18 del build ONNX en una sola hebra de CPU, lo que lo hace viable para despliegues de baja latencia en produccion.

El repositorio incluye unicamente la precision fp16, con pesos almacenados en fp16 pero con aritmetica en fp32, y no ofrece versiones int8. La licencia es Apache 2.0 y el modelo base es inworld/sava.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: bloques Mamba-2 (SSM) y bloques de atencion, con front end mel y mezclador de frames |
| Parametros totales | 25,5 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de atencion de 512 frames (estado de streaming, no contexto de texto) |
| Tipos de cuantizacion | fp16 (pesos en fp16, aritmetica en fp32); no hay int8 |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | TensorRT engine (`step.engine`), compatible con TensorRT 10.x desde 10.13 |

## Arquitectura y entrenamiento

El modelo es un detector de voz y de fin de turno en streaming. La entrada es una trama de 40 ms de audio PCM mono a 16 kHz (640 muestras float32 en el rango [-1, 1]). El motor TensorRT recibe ademas un estado de stream compuesto por 19 tensores: el contexto de muestras del front end mel, el frame anterior del mezclador, las colas de convolucion y los estados SSM de los tres bloques Mamba-2, las ventanas de clave y valor de 512 frames y los contadores de posicion de los cuatro bloques de atencion, y la probabilidad de habla previa junto con el contador de frames. La salida son tres logits: `lookahead` (logit de habla de la trama tres frames atras), `speech` (logit de habla en tiempo real) y `turn` (logits de fin de turno en horizontes de 0, 200, 400 y 800 ms), mas el estado siguiente.

El repositorio no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles. La innovacion tecnica del repositorio es la compilacion a TensorRT con compatibilidad de hardware (Ampere y posteriores: RTX 30, 40 y 50) y de version (cualquier TensorRT 10.x desde 10.13 mediante su runtime ligero), lo que evita recompilar por GPU. El motor mantiene el estado del stream en la GPU entre pasos, con dos conjuntos de buffers por stream que se leen de uno y se escriben en el otro en cada frame.

## Capacidades

- Deteccion de actividad de voz (VAD) en tiempo real, con una probabilidad de habla por cada trama de 40 ms.
- Deteccion de fin de turno (end-of-turn) con cuatro horizontes temporales: 0, 200, 400 y 800 ms.
- Procesamiento en streaming puro: acepta chunks de cualquier tamano y mantiene el estado entre llamadas mediante `push` y `flush`.
- Salida de logits de habla con lookahead de tres frames para anticipar la decision.
- Inferencia de baja latencia en GPU con estado persistente en memoria de video.
- No incluye tool calling, function calling, agentes, vision, audio generativo ni capacidades multilingues de texto; es exclusivamente un detector de voz y turno.

## Casos de uso

- Asistentes de voz conversacionales: el modelo determina cuando el usuario ha terminado de hablar para que el asistente responda sin cortar ni esperar de mas, usando los horizontes de 0 a 800 ms para ajustar la sensibilidad.
- Atencion al cliente telefonica automatizada: integrado en un pipeline de telefonia VoIP, detecta actividad de voz y fin de turno en llamadas en tiempo real, reduciendo el tiempo de espera percibido por el cliente.
- Sistemas de transcripcion en directo: segmenta el audio en turnos de habla antes de enviarlo a un motor de reconocimiento de voz, evitando transcribir silencios y mejorando la puntuacion.
- Agentes de voz con interrupcion (barge-in): permite que el asistente detecte cuando el usuario empieza a hablar mientras el bot responde, gracias a la probabilidad de habla por frame y al lookahead.
- Moderacion y analisis de reuniones: procesa el audio de una reunion en streaming para marcar turnos de palabra y silencios, con un coste computacional bajo (RTF 0,043 en RTX 3080 Laptop).
- Despliegue en dispositivos con GPU consumer: al caber en GPUs RTX 30, 40 y 50 series y requerir solo TensorRT y Polygraphy (sin PyTorch), se puede embeber en estaciones de trabajo o equipos de borde con GPU.
- Investigacion en interaccion humano-maquina: sirve como modulo de segmentacion de turnos en estudios de dialogo hablado, al ofrecer probabilidades calibradas y estado de streaming reproducible.

## Benchmarks y rendimiento

Los datos de benchmark publicados en la model card comparan el motor TensorRT fp16 con el build ONNX fp16 y con la sesion original en fp32 sobre CPU. La evaluacion usa 20 conversaciones sinteticas, 904 segundos y 22.667 frames, transmitidos con los mismos pushes en cada build. La puntuacion compara la probabilidad de habla y de fin de turno por frame y las decisiones con umbral 0,5.

| Build | Diferencia maxima de probabilidad | Decisiones cambiadas | Factor de tiempo real |
|---|---|---|---|
| ONNX fp16 en una hebra de CPU | 1,6e-3 vs el original | 1 de 45.334 vs el original | 0,18 |
| ONNX fp16 en CUDA | no disponible | no disponible | 0,21 |
| TensorRT fp16 | 9e-6 vs el build ONNX (1,6e-3 vs el original) | 0 vs el build ONNX (1 vs el original) | 0,043 |

La medicion de tiempos se realizo en una RTX 3080 Laptop GPU, con el bucle de streaming completo en Python, frame a frame. El criterio de aceptacion fijado antes de la primera ejecucion era no superar el 0,01 % de decisiones distintas respecto al build ONNX.

## Requisitos de hardware

- VRAM estimada para inferencia: el motor ocupa 151,3 MB en disco; en memoria de video el consumo es bajo, aunque no se especifica la VRAM exacta en la model card.
- GPU compatibles: arquitectura Ampere o posterior, es decir, RTX 30, 40 y 50 series; tambien GPUs de datacenter Ampere o mas recientes por compatibilidad de hardware.
- Cabe en GPU consumer: si, en cualquier RTX 30 series o superior.
- Opciones de despliegue: TensorRT 10.x desde 10.13 mediante `tensorrt-cu12` o `tensorrt-lean-cu12`, con Polygraphy y numpy; el runner `trt_runner.py` no depende de PyTorch. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: factor de tiempo real de 0,043 en RTX 3080 Laptop con el bucle completo en Python, lo que equivale a procesar audio unas 23 veces mas rapido que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAVA TensorRT (este repositorio) | 25,5 M | VAD + fin de turno en streaming | TensorRT engine | Apache 2.0 | Hugging Face |
| inworld/sava (modelo base) | 25,5 M | VAD + fin de turno en streaming | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Build ONNX fp16 de SAVA | 25,5 M | VAD + fin de turno en streaming | ONNX | Apache 2.0 | Incluido como referencia en la model card |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ofrece precision fp16; no hay version int8 porque TensorRT requiere activaciones calibradas para int8.
- El motor esta compilado para arquitecturas Ampere y posteriores; no funciona en GPUs anteriores (Turing, Pascal).
- La compatibilidad de version exige TensorRT 10.x desde 10.13; versiones anteriores no son compatibles.
- El modelo esta pensado exclusivamente para audio mono a 16 kHz; no procesa otros formatos ni tareas de texto.
- No se documentan sesgos del modelo base ni tasas de error en dominios ruidosos o con acentos, por lo que no estan disponibles.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero las probabilidades de habla y turno pueden ser erroneas en audio con ruido de fondo o habla superpuesta; la model card no reporta metricas de precision o recall.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE incluidos en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-03, por lo que su madurez en produccion no esta contrastada.
- No se especifican los idiomas soportados; al ser un detector acustico, el rendimiento puede variar segun el idioma y el estilo de habla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/sava-TensorRT
- Modelo base: https://huggingface.co/inworld/sava
