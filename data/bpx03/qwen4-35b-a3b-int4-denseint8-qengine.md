# bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-INT4-DenseINT8-QEngine es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, preparado por el usuario bpx03 para su motor de inferencia QEngine. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. Esta version concreta aplica cuantizacion INT4 con GPTQ a los expertos y al experto compartido, INT8 a las capas densas (atencion y proyecciones Gated DeltaNet), y conserva la cabeza MTP del modelo original.

La relevancia de este checkpoint radica en que permite ejecutar un modelo MoE de 35B en una unica GPU de 24 GB o en dos tarjetas, con un formato de pesos propio de QEngine que no es compatible con llama.cpp, vLLM ni otros motores. La model card reporta una divergencia next-token KL de 0,088 frente al modelo BF16, con una tasa de acuerdo top-1 del 88,9 %, y una velocidad de proceso de prompts largos de aproximadamente 17.000-18.300 tok/s en dos RTX 3090.

El 11 de diciembre de 2026 se publico una revision con un parche de pesos dirigido a reducir los bucles de razonamiento (thinking loops) y la repeticion de un mismo token, que la model card documenta con mediciones antes y despues del parche.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con capas Gated DeltaNet y cabeza MTP; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura del modelo base; no verificado) |
| Parametros activos | 3B (segun nomenclatura del modelo base; no verificado) |
| Longitud de contexto | no disponible (la model card menciona prompts de 111K-207K tokens en pruebas de bucles) |
| Tipos de cuantizacion | Expertos, experto compartido y embeddings por capa: INT4 con group size 128 y GPTQ; capas densas: INT8; cabeza MTP sin cuantizar |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato propio de QEngine (no compatible con llama.cpp, vLLM y otros) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y 3B activos. El checkpoint cuantizado conserva la estructura original: los expertos, el experto compartido y los embeddings por capa se cuantizan a INT4 con group size 128 mediante GPTQ con feedback de error frente a las activaciones del propio modelo sobre texto publico (codigo, prosa en varios idiomas, llamadas a herramientas, datos estructurados y respuestas matematicas resueltas). Las capas densas (atencion y proyecciones Gated DeltaNet) se cuantizan a INT8, y la cabeza MTP se mantiene tal como la distribuye el modelo original.

El checkpoint incluye ademas los archivos que usa el motor para drafts y prompt lookup. La model card menciona un drafter opcional DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2, 0,79 GB) que QEngine 2.4.0 descarga automaticamente en el primer arranque si la carpeta del modelo no lo contiene; con el se reporta una mejora de decodificacion de codigo de hasta un +29 %. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking mode), con esfuerzo de razonamiento configurable (xhigh en las pruebas de la model card).
- Razonamiento multi-paso y uso en agentes, con soporte de tool calling segun los datos de entrenamiento citados (la model card menciona llamadas a herramientas en el corpus de calibracion).
- Capacidad de vision mediante torre de vision incluida, activable con la opcion `--vision 1`.
- Decodificacion especulativa mediante la cabeza MTP y, opcionalmente, el drafter DFlash2.
- Capacidades multilingues: la model card menciona prosa en varios idiomas en el corpus de calibracion, pero no se enumeran idiomas concretos.
- No se documentan capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con prompts largos (la model card reporta pruebas con 111K-207K tokens de contexto), siempre que se despliegue en QEngine y con el parche de bucles aplicado.
- Generacion de codigo en produccion: la model card reporta mejoras de hasta un +29 % en decodificacion de codigo con el drafter DFlash2, lo que lo hace adecuado para pipelines de generacion asistida donde la latencia de decodificacion importa.
- Agentes autonomos con razonamiento extendido: el modo de pensamiento con esfuerzo xhigh y el soporte de tool calling permiten tareas de varios pasos, aunque deben monitorizarse los bucles de razonamiento residuales.
- Analisis de documentos largos con vision: la torre de vision activable con `--vision 1` permite procesar imagenes junto a texto en contextos extensos.
- Despliegue en estaciones de trabajo con una o dos GPU consumer: el checkpoint esta disenado para ejecutarse en una RTX 3090 de 24 GB o en dos tarjetas, y en modo de poca VRAM en una tarjeta de 8-16 GB, lo que facilita entornos de desarrollo locales.
- Evaluacion comparativa de cuantizaciones: el autor publica cuatro checkpoints (A-KF, A-INT6, A, B) con metricas KL frente a BF16, lo que permite usar este checkpoint como referencia (KL 0,088) en estudios de degradacion por cuantizacion.
- Servicio de inferencia con nombre de modelo `qwen4-35b-a3b-qengine`: el servidor de QEngine expone el modelo con ese nombre, integrable en aplicaciones que consuman una API compatible con el motor.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los datos de rendimiento disponibles son metricas internas del autor:

| Metrica | Revision anterior | Revision actual (2026-12-11) |
|---|---:|---:|
| Bucles de pensamiento: 6 prompts de agente propensos a bucles con 111K-207K tokens, esfuerzo xhigh, respuestas con bucle | 20 de 24 | 0 de 24 |
| Mismos prompts: respuestas que alcanzaron el limite de pensamiento (22K tokens) | 14 de 24 | 0 de 24 |
| Repeticion de un mismo token 4+ veces seguidas en 64 tokens muestreados, temperatura 0,6 | 47 de 100 | 20 de 100 |
| Igual, temperatura 1,0 | 19 de 100 | 4 de 100 |
| KL next-token frente al modelo BF16, 10 casos de prueba (menor es mejor) | 0,0880 | 0,0927 |

Calidad global reportada: KL next-token de 0,088 frente a BF16, acuerdo top-1 del 88,9 %, NLL 1,8314 frente a 1,8224 del BF16 en el conjunto de prueba del autor. Velocidad reportada: 17.000-18.300 tok/s de proceso de prompts largos (10K-90K tokens) en dos RTX 3090.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano del repositorio es de 47,5 GB. La model card indica que el checkpoint se ejecuta en una tarjeta de 24 GB o en dos tarjetas, y en modo de poca VRAM en una tarjeta de 8-16 GB.
- GPU recomendadas: GeForce RTX serie 3000, 4000 y 5000; las mediciones de velocidad se hicieron en RTX 3090. No se mencionan A100 ni H100.
- Cabe en GPU consumer: si, en una RTX 3090 de 24 GB o en dos tarjetas; tambien en una tarjeta de 8-16 GB con el modo de poca VRAM de QEngine.
- Opciones de despliegue: exclusivamente QEngine (Linux con Docker y Windows con instalador de un clic). No es compatible con llama.cpp, vLLM ni otros motores.
- Latencia y throughput: 17.000-18.300 tok/s de proceso de prompts largos (10K-90K tokens) en dos RTX 3090; con la cabeza MTP sin drafter, QEngine 2.3.0 y anteriores decodifican a aproximadamente 0,55-0,75x de las velocidades de un solo flujo en esa tarjeta. Decodificacion de codigo hasta +29 % con el drafter DFlash2.

## Comparativa con modelos similares

| Checkpoint | Expertos | KL next-token vs BF16 | Velocidad vs A | Tarjetas | QEngine |
|---|---|---:|---|---|---|
| A-KF (recomendado) | 4-bit kf grid | 0,072 | aproximadamente igual | 1 o 2 | 1.7.3+ |
| A-INT6 | 6-bit | 0,041 | 2 tarjetas: -8 a -10 % en una conversacion, -25 % con 4 a la vez | 2 | 1.7.3+ |
| A (este checkpoint) | INT4 | 0,088 | referencia | 1 o 2 | 1.7.0+ |
| B | INT4, densas INT4 | 0,131 | mas rapido que A | 1 o 2 | 1.7.0+ |

No se dispone de comparativa frente a modelos de otras familias (Llama, Mistral, DeepSeek, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Bucles de razonamiento: el modelo base puede repetir lineas de razonamiento en contexto largo hasta agotar el limite de pensamiento y quedarse atascado repitiendo un token. El parche del 11 de diciembre reduce la frecuencia pero no elimina el problema (20 de 100 muestras aun presentan repeticion de token a temperatura 0,6).
- El parche de pesos incremento la KL frente a BF16 de 0,0880 a 0,0927; la suite completa de tareas se ejecuto en A-KF y se mantuvo dentro del ruido entre ejecuciones, pero no se reporta para este checkpoint.
- Compatibilidad restringida: el formato de pesos es propio de QEngine y no carga en llama.cpp, vLLM ni otros motores, lo que limita la portabilidad del despliegue.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen/Qwen4-35B-A3B antes de usarlo en produccion.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue concreta.
- Contexto maximo no disponible de forma explicita; las pruebas del autor llegan a 207K tokens, pero no se documenta el limite oficial.
- La model card recomienda usar el checkpoint A-KF con QEngine 1.7.3 o posterior, por ser mas fiel al modelo original (KL 0,072 frente a 0,088) con tamano y velocidad similares; este checkpoint queda para QEngine 1.7.0-1.7.2.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor QEngine: https://github.com/bpx03/QEngine
- Instalador de Windows de QEngine: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Incidencias de QEngine: https://github.com/bpx03/QEngine/issues
- Checkpoint A-KF (recomendado): https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Checkpoint A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Checkpoint B (densas INT4): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
