# litetune/smolvla-libero-litert

## Resumen

SmolVLA para LiteRT es una conversión del modelo de visión-lenguaje-acción (VLA) `lerobot/smolvla_libero`, una política robótica entrenada con LeRobot a partir de `lerobot/smolvla_base` sobre el conjunto de datos `lerobot/libero`. El modelo recibe dos imágenes de cámara, el estado del robot (8 valores) y una instrucción en lenguaje natural, y devuelve las siguientes 50 acciones (7 valores cada una). Esta ficha describe específicamente el checkpoint `litetune/smolvla-libero-litert`, mantenido por litetune, que empaqueta la política completa (incluido el muestreador de acciones) como grafos `.tflite` en varias precisiones.

La relevancia de esta versión radica en el despliegue: además de los formatos fp32, fp16, int8 e int4 para CPU/LiteRT, incluye compilaciones para la NPU del Qualcomm QCS8275 (Hexagon V75), el procesador de la placa Arduino VENTUNO Q. Según la model card, las variantes fp32, fp16 e int8 se probaron en el simulador LIBERO sin pérdida clara de tasa de éxito frente a la política original. El repositorio ocupa 5,3 GB e incluye los ficheros de normalización necesarios para preprocesar y desnormalizar entradas y salidas.

No se dispone de información sobre el número de parámetros del modelo original ni sobre los idiomas soportados más allá del inglés en las instrucciones de ejemplo; estos datos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en SmolVLA, empaquetada como grafo único de LiteRT/TFLite; detalles internos de la política no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la instrucción de lenguaje se tokeniza a 48 tokens en el ejemplo de inferencia) |
| Tipos de cuantización | fp32, fp16, int8, int4; además variantes compiladas para NPU QCS8275 en fp16, int8 e int4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.tflite` (LiteRT), con ficheros auxiliares `.safetensors` para normalización |

Tamaños por variante según la model card: fp32 1,58 GB; fp16 890 MB; int8 437 MB; int4 283 MB; qcs8275-fp16 852 MB; qcs8275-int8 772 MB; qcs8275-int4 497 MB.

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo de visión-lenguaje-acción compacto (SmolVLA) entrenado mediante LeRobot. La política base `lerobot/smolvla_libero` se obtuvo afinando `lerobot/smolvla_base` sobre el conjunto de datos `lerobot/libero`. La entrada comprende dos imágenes de cámara (redimensionadas a 512×512 y escaladas a [-1, 1]), un vector de estado de 8 valores (normalizado con media y desviación estándar del conjunto de datos y rellenado hasta 32) y una instrucción de lenguaje tokenizada con salto de línea final y rellenada a 48 tokens. La salida son 50 acciones de 7 valores cada una, desnormalizadas con los parámetros del conjunto de datos.

El muestreo de acciones emplea flow matching: se pasa un tensor de ruido de forma `(1, 50, 32)` como punto de partida, de modo que el mismo ruido produce las mismas acciones. Cada fichero `.tflite` contiene el muestreador de acciones completo como un solo grafo. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del conjunto de datos ni el uso de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas: dado un par de imágenes, el estado del robot y una instrucción en lenguaje natural, produce 50 acciones consecutivas de 7 valores.
- Control de robots manipuladores en el entorno LIBERO (tareas de manipulación).
- Condicionamiento por lenguaje natural (instrucciones como "put the bowl on the plate").
- Condicionamiento multimodal: dos cámaras más vector de estado.
- Inferencia determinista respecto al tensor de ruido (flow matching).
- Ejecución en dispositivo: soporte de LiteRT en CPU y compilación para NPU Qualcomm QCS8275 (Hexagon V75).
- No se indica soporte de tool calling, agentes, visión general, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Control de un brazo robótico en tareas de manipulación LIBERO: el modelo consume dos imágenes de cámara y el estado articular para emitir 50 acciones por inferencia, adecuado para políticas de imitación en entornos de investigación.
- Despliegue en robótica de borde con la placa Arduino VENTUNO Q: las variantes `qcs8275-*` están compiladas para la NPU Hexagon V75 del QCS8275, lo que permite ejecutar la política sin GPU externa.
- Evaluación en simulador LIBERO: las variantes fp32, fp16 e int8 se validaron en el simulador sin pérdida clara de tasa de éxito, por lo que sirven para reproducir experimentos de la política original con menor huella de memoria.
- Prototipado rápido en CPU: la variante int4 (283 MB) permite cargar la política completa en equipos sin acelerador dedicado para pruebas de integración y depuración de pipelines de preprocesado.
- Investigación en políticas VLA cuantizadas: el repositorio ofrece cuatro precisiones del mismo modelo, útil para estudiar el impacto de la cuantización en tareas de control.
- Integración en pipelines LeRobot: los ficheros de normalización incluidos (`policy_preprocessor_step_5_normalizer_processor.safetensors` y `policy_postprocessor_step_0_unnormalizer_processor.safetensors`) permiten alinear el preprocesado con el de LeRobot para marcos cuadrados como los de LIBERO (256×256).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica cualitativamente que las variantes fp32, fp16 e int8 se ejecutaron en el simulador LIBERO "sin pérdida clara de tasa de éxito" frente a la política original; no se aportan cifras.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente el tamaño del fichero seleccionado (fp32 1,58 GB; fp16 890 MB; int8 437 MB; int4 283 MB), más el consumo del intérprete LiteRT y de los tensores de entrada/salida.
- GPU recomendadas: no se indican GPU en la información disponible; el despliegue documentado es en CPU (LiteRT) y en NPU Qualcomm QCS8275 (Hexagon V75).
- Cabe en GPU de consumo: no disponible (no se documenta despliegue en GPU).
- Opciones de despliegue: `ai-edge-litert==2.4.1` (intérprete para CPU), `CompiledModel` con acelerador Qualcomm para la NPU QCS8275, y las librerías QAIRT 2.52 (`libQnnHtp.so`, `libQnnHtpV75Stub.so`, `libQnnSystem.so`, `libQnnHtpV75Skel.so`) más `libLiteRtDispatch_Qualcomm.so` del wheel de ai-edge-litert.
- Latencia y throughput: no disponibles. La model card describe la variante `qcs8275-fp16` como "la más rápida" en la NPU QCS8275, sin cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litetune/smolvla-libero-litert | Política VLA en LiteRT/TFLite | 283 MB–1,58 GB según precisión | no disponible | apache-2.0 | Hugging Face |
| lerobot/smolvla_libero | Política VLA original (modelo base) | no disponible | no disponible | no disponible en la información | Hugging Face |
| lerobot/smolvla_base | Modelo base SmolVLA | no disponible | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre `lerobot/libero`; su generalización fuera de ese entorno y de tareas de manipulación similares no está documentada.
- Las instrucciones de lenguaje se tokenizan con el tokenizador de `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` y se truncan a 48 tokens; instrucciones más largas se truncarán.
- El preprocesado de imágenes asume marcos cuadrados (redimensionado directo a 512×512); para marcos no cuadrados, LeRobot rellena a la izquierda y arriba antes de redimensionar, y la model card no detalla cómo replicar exactamente ese relleno en la inferencia manual.
- La inferencia es determinista respecto al tensor de ruido; para muestreo estocástico habría que variar el ruido explícitamente.
- El despliegue en NPU QCS8275 requiere montar manualmente cinco librerías propietarias de Qualcomm (QAIRT 2.52) y configurar `LD_LIBRARY_PATH` y `ADSP_LIBRARY_PATH`, lo que añade complejidad operativa y dependencias de licencias de terceros.
- No se aportan cifras de tasa de éxito ni de latencia; la afirmación de "sin pérdida clara" es cualitativa.
- Licencia Apache 2.0 para este repositorio; las licencias del modelo base y del conjunto de datos deben verificarse por separado antes de uso comercial.
- Riesgo de alucinación en el sentido de acciones no válidas o fuera de distribución no está evaluado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/smolvla-libero-litert
- Modelo base: https://huggingface.co/lerobot/smolvla_libero
- Página de SmolVLA en litetune.dev: https://litetune.dev/models/robots/smolvla
- Proyecto litetune en GitHub: https://github.com/DenisovAV/litetune
- Sitio de litetune: https://litetune.dev
