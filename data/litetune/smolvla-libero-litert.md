# litetune/smolvla-libero-litert

## Resumen

SmolVLA LIBERO for LiteRT es una conversión del modelo de política robótica `lerobot/smolvla_libero` a formato LiteRT (`.tflite`), preparada por el usuario litetune. SmolVLA es un modelo visión-lenguaje-acción (VLA) compacto entrenado con LeRobot sobre el conjunto de datos LIBERO; recibe dos imágenes de cámara, el estado del robot (8 valores) y una instrucción en lenguaje natural, y devuelve una secuencia de 50 acciones de 7 valores cada una.

El repositorio distribuye el modelo en cuatro precisiones (fp32, fp16, int8 e int4) y añade tres variantes compiladas específicamente para la NPU Hexagon V75 del Qualcomm QCS8275, el procesador de la placa Arduino VENTUNO Q. Cada fichero contiene el muestreador de acciones completo como un único grafo, lo que simplifica el despliegue en dispositivos embebidos sin necesidad de un runtime de PyTorch.

La relevancia del checkpoint radica en que demuestra inferencia de políticas robóticas de extremo a extremo en hardware de bajo consumo mediante aceleración NPU. Según la model card, las versiones fp32, fp16 e int8 se probaron en el simulador LIBERO sin una pérdida clara de tasa de éxito frente a la política original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA con muestreo por flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (instruccion truncada y rellenada a 48 tokens) |
| Tipos de cuantizacion | fp32, fp16, int8, int4; variantes NPU fp16, int8 e int4 para QCS8275 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT); ficheros de normalizacion en safetensors |

## Arquitectura y entrenamiento

El modelo es una política robótica VLA derivada de `lerobot/smolvla_base`, ajustada con LeRobot sobre el conjunto LIBERO (`lerobot/smolvla_libero`) y posteriormente convertida a LiteRT. El flujo de inferencia integra dos entradas visuales de 512 x 512 píxeles normalizadas a [-1, 1], una instrucción tokenizada a 48 tokens, un vector de estado de 8 valores normalizado y un vector de ruido de forma (1, 50, 32) que actúa como punto de partida del muestreo por flow matching. La salida es un tensor que, tras desnormalizar, produce 50 acciones de 7 valores cada una.

La conversión encapsula todo el muestreador de acciones en un único grafo TFLite, con ficheros auxiliares en safetensors para las estadísticas de normalización de estado y acciones. Las variantes para QCS8275 están compiladas para ejecutarse en la NPU Hexagon V75 mediante el dispatch de Qualcomm incluido en el wheel de `ai-edge-litert`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales y estado propioceptivo.
- Comprension de instrucciones en lenguaje natural para guiar la manipulacion.
- Salida de secuencias de 50 acciones de 7 grados de libertad en una sola pasada.
- Inferencia determinista para un mismo vector de ruido.
- Ejecucion en CPU y en NPU Qualcomm QCS8275 (Hexagon V75).
- Despliegue en dispositivos embebidos con `ai-edge-litert`.

## Casos de uso

- Manipulacion de objetos en simulacion LIBERO: el modelo reproduce tareas como colocar un cuenco sobre un plato a partir de dos vistas de camara y una instruccion, adecuado para evaluar politicas antes de transferirlas a hardware.
- Robots de bajo coste con aceleracion NPU: las variantes qcs8275 permiten ejecutar la politica en la placa Arduino VENTUNO Q sin GPU dedicada, reduciendo consumo y latencia.
- Prototipado rapido en robótica educativa: el modelo compacto y las instrucciones detalladas de la model card facilitan demos de manipulacion en aula o laboratorio.
- Investigacion en politicas VLA ligeras: sirve como referencia para comparar cuantizaciones (fp32 frente a int8/int4) en terminos de tasa de exito y consumo de memoria.
- Integracion en pipelines LeRobot: las estadisticas de normalizacion en safetensors coinciden con el preprocesador de LeRobot, por lo que se puede sustituir la inferencia PyTorch por LiteRT sin reentrenar.
- Validacion de cadenas de compilacion LiteRT: útil para ingenieros que quieran reproducir el flujo de conversion y compilacion para Hexagon V75 y medir el rendimiento en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las versiones fp32, fp16 e int8 se ejecutaron en el simulador LIBERO sin una perdida clara de tasa de exito frente a la politica original, pero no se aportan cifras concretas.

## Requisitos de hardware

- Memoria de almacenamiento segun variante: fp32 1,58 GB; fp16 890 MB; int8 437 MB; int4 283 MB; qcs8275-fp16 852 MB; qcs8275-int8 772 MB; qcs8275-int4 497 MB.
- VRAM/RAM de inferencia estimada: no disponible de forma explicita; el grafo completo cabe en el espacio indicado por el tamano del fichero mas los tensores intermedios.
- GPU recomendadas: no disponible; el checkpoint esta orientado a CPU y a NPU Qualcomm QCS8275, no a GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `ai-edge-litert==2.4.1` en Python; en QCS8275 se requieren las librerias `libQnnHtp.so`, `libQnnHtpV75Stub.so`, `libQnnSystem.so`, `libQnnHtpV75Skel.so` y `libLiteRtDispatch_Qualcomm.so` configuradas via `LD_LIBRARY_PATH` y `ADSP_LIBRARY_PATH`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litetune/smolvla-libero-litert | no disponible | no disponible | TFLite (LiteRT) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_libero | no disponible | no disponible | PyTorch/LeRobot | no disponible | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | PyTorch/LeRobot | no disponible | Hugging Face |

La comparativa se limita al modelo base y al modelo preentrenado de referencia, ya que no se dispone de datos de parametros ni de rendimiento para otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo; al tratarse de una politica entrenada sobre LIBERO, su comportamiento fuera de ese dominio no esta garantizado.
- Riesgo de alucinacion de acciones: como toda politica generativa, puede producir trayectorias no validas si la observacion se sale de la distribucion de entrenamiento.
- La instruccion se trunca a 48 tokens, lo que limita la complejidad de las ordenes en lenguaje natural.
- Las imagenes se redimensionan a 512 x 512 asumiendo fotogramas cuadrados; para fotogramas no cuadrados LeRobot aplica relleno en la izquierda y arriba antes de redimensionar, y el script de ejemplo no reproduce ese relleno.
- La licencia Apache 2.0 permite uso comercial, pero el modelo preentrenado base y el conjunto LIBERO pueden tener condiciones propias que conviene revisar antes de desplegar.
- Requiere versiones concretas de `ai-edge-litert` (2.4.1) y de QAIRT (2.52) para las variantes NPU; versiones distintas pueden no cargar el dispatch.
- No se aportan cifras de tasa de exito ni de latencia; cualquier uso en produccion deberia medirse en el dispositivo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/litetune/smolvla-libero-litert
- Modelo base: https://huggingface.co/lerobot/smolvla_libero
- SmolVLA en litetune.dev: https://litetune.dev/models/robots/smolvla
- Mediciones: https://litetune.dev/measurements#a-robot-policy-smolvla-in-libero
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Sitio de litetune: https://litetune.dev
- Tokenizer asociado: HuggingFaceTB/SmolVLM2-500M-Video-Instruct
