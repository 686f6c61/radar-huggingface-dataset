# DCTR/FlashRobo-27B

## Resumen

FlashRobo-27B es un checkpoint de investigación publicado por DCTR que convierte un modelo de lenguaje y visión (VLM) en una política de robot directamente, sin cabezales de acción adicionales. Se obtiene mediante post-entrenamiento sobre mit-han-lab/Qwen3.8-27B-PEAR, un modelo de la familia Qwen3.8 con arquitectura transformer híbrida (atención lineal y atención completa) y 27.356 millones de parámetros en BF16. El objetivo es que el modelo razone en tiempo real y emita acciones de robot en el formato del framework PEAR, reduciendo el coste de generación sin sacrificar tasa de éxito.

La propuesta central es la eficiencia: según la model card, FlashRobo-27B iguala o mejora la tasa de éxito de su modelo base en los cuatro benchmarks PEAR consumiendo de media 0,66 veces los tokens generados. En LIBERO pasa de 68,3 a 73,1 por ciento de éxito con presupuesto de 64K tokens, y en RoboDojo de 52,1 a 66,2 por ciento, con reducciones de tokens por episodio de entre el 30 y el 45 por ciento. Es relevante porque demuestra que el razonamiento largo en políticas robóticas puede comprimirse mediante post-entrenamiento específico, abaratando la inferencia en bucles de control.

El modelo se distribuye con licencia Apache 2.0, contexto de hasta 262K tokens y soporte de entrada imagen-texto. Incluye artefactos complementarios: una versión cuantizada NVFP4 y un drafter de predicción multi-token (DFlash2) para decodificación especulativa. Es un checkpoint de investigación, entrenado y evaluado únicamente en simulación, por lo que su uso en robots reales no está validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrida (atención lineal y atención completa), Qwen3_5ForConditionalGeneration |
| Parametros totales | 27.356.728.560 (27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | BF16 (checkpoint principal); NVFP4 disponible en DCTR/FlashRobo-27B-NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido que combina capas de atención lineal con capas de atención completa, bajo la clase Qwen3_5ForConditionalGeneration de la familia Qwen3.8. El modelo parte de mit-han-lab/Qwen3.8-27B-PEAR y se post-entrena para producir razonamiento y acciones de robot en el formato de PEAR, con el objetivo de acortar las cadenas de razonamiento sin perder capacidad de decisión. La model card remite a la receta de post-entrenamiento publicada en el repositorio (directorio 1_post_training) para los detalles de datos y fases de entrenamiento; no se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La innovación destacable no está en la arquitectura sino en el pipeline de inferencia: el modelo se sirve con SGLang y admite decodificación especulativa mediante el drafter DFlash2 (longitud de aceptación 4,06), además de un megakernel con tensor parallelism 2 sobre 2× B300 y el checkpoint NVFP4. Según la model card, este conjunto alcanza más de 1.000 tokens por segundo en una petición única hasta 16K de contexto y entre 803 y 880 tokens por segundo de extremo a extremo en los cuatro benchmarks, 1,7 veces SGLang con el mismo drafter. En LIBERO, la decisión mediana (primer token más razonamiento) tarda 0,73 segundos, y el razonamiento por decisión es unas 14 veces más corto que en Qwen3.8-27B-PEAR sin aceleración.

## Capacidades

- Razonamiento encarnado (embodied reasoning): genera cadenas de razonamiento y acciones de robot en el formato de PEAR a partir de observaciones visuales y texto.
- Entrada multimodal imagen-texto con salida de texto, orientada a la toma de decisiones secuencial en entornos simulados.
- Control de robots en tareas de manipulación: los benchmarks cubren LIBERO, LIBERO-Pro, RoboDojo y RoboLab, este último con brazo Franka y pinza Robotiq en otro simulador.
- Razonamiento multi-paso dentro de un episodio, con presupuestos de generación configurables de 64K y 128K tokens por episodio.
- Contexto largo de hasta 262K tokens, útil para historiales de observaciones y instrucciones extensas.
- Decodificación especulativa compatible mediante el drafter DFlash2 para acelerar la generación multi-token.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: el modelo produce razonamiento explícito antes de la acción, con etiquetas think en la generación.

## Casos de uso

- Investigación en políticas robóticas basadas en VLM: usar el modelo como política de referencia en los entornos PEAR para comparar recetas de post-entrenamiento, aprovechando que la card publica scripts de evaluación y listas de episodios.
- Manipulación en simulador con LIBERO: desplegar el modelo en tareas de manipulación de LIBERO y LIBERO-Pro para medir tasa de éxito con presupuestos de 64K o 128K tokens, donde reporta 73,1 y 62,8 por ciento respectivamente a 64K.
- Evaluación de generalización a tareas no vistas: emplear LIBERO-Pro y RoboLab, que contienen tareas no vistas y un brazo distinto (Franka con pinza Robotiq), para estudiar la transferencia del razonamiento encarnado.
- Servicio de inferencia de baja latencia: montar SGLang con el drafter DFlash2 y el checkpoint NVFP4 sobre 2× B300 para obtener más de 1.000 tokens por segundo en peticiones de hasta 16K de contexto, adecuado para bucles de control que exigen respuestas subsegundo.
- Estudio de eficiencia de razonamiento: comparar el número de tokens por episodio frente al modelo base (por ejemplo, 17,3K frente a 25,9K en LIBERO a 64K) para analizar el compromiso entre profundidad de razonamiento y coste computacional.
- Base para post-entrenamiento propio: partir del checkpoint y de la receta publicada en 1_post_training para adaptar la política a nuevos entornos o formatos de acción manteniendo la licencia Apache 2.0.
- Aceleración con decodificación especulativa: integrar el drafter DFlash2 en pipelines existentes de SGLang para reducir la latencia de generación en despliegues de investigación.

## Benchmarks y rendimiento

Resultados de tasa de éxito (porcentaje) y tokens medios generados por episodio, con presupuestos de 64K y 128K tokens por episodio. Tanto Qwen3.8-27B-PEAR como FlashRobo-27B son ejecuciones propias del equipo.

| Benchmark | Episodios (PEAR / propios) | Éxito 64K (PEAR → FlashRobo) | Éxito 128K (PEAR → FlashRobo) | Tokens/episodio 64K | Tokens/episodio 128K |
|---|---|---|---|---|---|
| LIBERO | 2.000 / 4.000 | 68,3 → 73,1 (+4,8) | 71,6 → 74,3 (+2,7) | 25,9K → 17,3K | 38,5K → 22,2K |
| LIBERO-Pro | 1.600 / 3.200 | 57,9 → 62,8 (+4,9) | 62,6 → 63,6 (+1,0) | 30,3K → 20,9K | 45,8K → 26,3K |
| RoboDojo | 328 / 328 | 52,1 → 66,2 (+14,1) | 71,3 → 69,5 (−1,8) | 38,7K → 25,0K | 52,1K → 28,9K |
| RoboLab | 120 / 240 | 20,0 → 27,9 (+7,9) | 31,7 → 33,3 (+1,6) | 49,2K → 38,9K | 89,0K → 66,3K |

LIBERO y RoboDojo son los benchmarks de entrenamiento (episodios de evaluación disjuntos); LIBERO-Pro incluye tareas no vistas; RoboLab evalúa tareas no vistas en un brazo Franka con pinza Robotiq en otro simulador. La diferencia en RoboDojo a 128K está dentro del ruido según la model card.

Rendimiento de velocidad con DFlash2 (longitud de aceptación 4,06) y megakernel TP2 sobre 2× B300 con el checkpoint NVFP4: más de 1.000 tokens por segundo en petición única hasta 16K de contexto; 803–880 tokens por segundo de extremo a extremo en los cuatro benchmarks; 1,7 veces SGLang con el mismo drafter; decisión mediana de 0,73 segundos en LIBERO.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos (27.356 millones de parámetros a 2 bytes), más memoria para caché KV y activaciones; el repositorio ocupa 55,7 GB.
- VRAM estimada con el checkpoint NVFP4: no disponible con precisión en la información proporcionada; la card indica que el despliegue de referencia usa 2× B300 con tensor parallelism 2.
- GPU recomendadas: B300 (configuración de referencia con TP2), y por tamaño, GPUs de 80 GB o más (A100 80GB, H100 80GB) para BF16; en consumer GPU no cabe en BF16 en una sola tarjeta de 24 GB.
- Consumer GPU: no disponible para BF16 en una única RTX 4090; requeriría cuantización adicional no publicada o reparto multi-GPU.
- Opciones de despliegue: SGLang (recomendado, con backend de atención fa3, mamba-ssm-dtype float32 y decodificación especulativa DFLASH); no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: más de 1.000 tokens por segundo en petición única hasta 16K de contexto; 803–880 tokens por segundo de extremo a extremo en benchmarks; decisión mediana de 0,73 segundos en LIBERO con la configuración acelerada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito LIBERO 64K | Tokens/episodio LIBERO 64K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FlashRobo-27B | 27B | 262K | 73,1 % | 17,3K | Apache 2.0 | Hugging Face (DCTR) |
| Qwen3.8-27B-PEAR | 27B | No disponible | 68,3 % | 25,9K | Apache 2.0 (modelo base) | Hugging Face (mit-han-lab) |
| FlashRobo-27B-NVFP4 | 27B | 262K | No disponible | No disponible | Apache 2.0 | Hugging Face (DCTR) |

La comparación principal es con el modelo base Qwen3.8-27B-PEAR, del que FlashRobo-27B mejora la tasa de éxito y reduce los tokens generados en los cuatro benchmarks. No se dispone en la información proporcionada de comparaciones con otras políticas robóticas basadas en VLM de tamaño similar.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en simulación (LIBERO, RoboDojo, LIBERO-Pro y RoboLab); el comportamiento en robots reales no está probado.
- Es un checkpoint de investigación, no un producto listo para producción.
- Las limitaciones del modelo base Qwen3.8-27B-PEAR aplican sin cambios.
- La diferencia de RoboDojo a 128K (69,5 frente a 71,3) está dentro del ruido según la propia model card.
- Riesgo de alucinación y sesgos: no documentados de forma específica en la información disponible; se heredan los del modelo base.
- Idiomas soportados no especificados; el uso previsto es en inglés técnico dentro de los entornos PEAR.
- La licencia Apache 2.0 permite uso comercial, pero la falta de validación en hardware real desaconseja su despliegue en aplicaciones físicas sin evaluación adicional.
- El rendimiento de velocidad reportado depende de hardware específico (2× B300), del checkpoint NVFP4 y del drafter DFlash2; no se garantiza en otras configuraciones.
- El soporte de tool calling y de agentes generales no está documentado; el modelo está especializado en el bucle de agente de PEAR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DCTR/FlashRobo-27B
- Versión NVFP4: https://huggingface.co/DCTR/FlashRobo-27B-NVFP4
- Drafter DFlash2: https://huggingface.co/DCTR/FlashRobo-27B-DFlash2
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR
- Colección FlashRobo: https://huggingface.co/collections/DCTR/flashrobo-6b1224b4b49760f678db3fc1
- Paper: https://xiyuanyang45.github.io/FlashRobo/paper/FlashRobo.pdf
- Página del proyecto: https://xiyuanyang45.github.io/FlashRobo/
- Código: https://github.com/xiyuanyang45/FlashRobo
- Receta de post-entrenamiento: https://github.com/xiyuanyang45/FlashRobo/tree/main/1_post_training
- Scripts de evaluación: https://github.com/xiyuanyang45/FlashRobo/tree/main/evaluation
- Despliegue: https://github.com/xiyuanyang45/FlashRobo/tree/main/3_deployment
- Entornos PEAR: https://github.com/mit-han-lab/pear
- SGLang: https://github.com/sgl-project/sglang
