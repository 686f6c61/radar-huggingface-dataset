# litert-community/Kimi-Linear-48B-A3B-Instruct

## Resumen

Kimi-Linear-48B-A3B-Instruct en formato LiteRT-LM es una conversión del modelo Moonshot AI Kimi-Linear-48B-A3B-Instruct, publicada por la comunidad litert-community para su ejecución con el runtime LiteRT-LM (Google AI Edge). El modelo original es un transformer híbrido de 48.000 millones de parámetros totales y aproximadamente 3.000 millones activos (MoE con 256 expertos y 8 activos por token), diseñado para generación de texto en inglés con una ventana de contexto operativa de 4.096 tokens en esta conversión.

La relevancia de esta ficha reside en que se trata de una conversión cuantizada a int8 lista para ejecutarse en local, incluyendo Apple Silicon (GPU vía WebGPU y CPU vía XNNPACK), con rendimiento medido: 61,03 tok/s de decodificación en GPU y 11,98 tok/s en CPU de un Apple M4 Max. La arquitectura combina 20 capas de Kimi Delta Attention (atención recurrente lineal) con 7 capas MLA y una mezcla de expertos, lo que reduce el coste de atención sobre contextos largos.

Es relevante ahora porque demuestra que un modelo MoE de 48B puede ejecutarse en un equipo de escritorio de 128 GB de memoria unificada con un único archivo de 50,50 GB, aunque requiere compilar el runtime desde el código fuente: las versiones publicadas en PyPI (0.19.1 y 0.19.2) no soportan la activación SiLU de los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 20 capas Kimi Delta Attention + 7 capas MLA + MoE |
| Parametros totales | 48B (según nombre del modelo; dato exacto no disponible) |
| Parametros activos | 3B aproximados (según nombre del modelo) |
| Longitud de contexto | 4096 tokens en esta conversión (`ekv4096`) |
| Tipos de cuantizacion | int8 per-channel en todas las capas lineales; tabla de tokens en fp32 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Tamano del archivo | 50,50 GB (`kimi_linear_48b_a3b_int8_ekv4096.litertlm`) |
| Tamano del repositorio | 105,8 GB |
| Backends soportados | CPU (XNNPACK) y GPU (WebGPU) |
| Runtime requerido | LiteRT-LM compilado desde fuente (main `02d7e8d8`); no funciona en 0.19.1 ni 0.19.2 |
| Modelo base | moonshotai/Kimi-Linear-48B-A3B-Instruct |

## Arquitectura y entrenamiento

La arquitectura del modelo base preserva las 27 capas del original: 20 capas de Kimi Delta Attention, una atención lineal con estado recurrente, y 7 capas MLA (Multi-head Latent Attention), más un bloque MoE con 256 expertos, de los que 8 se activan por token, y un experto compartido. Esta combinación reduce el coste computacional y de memoria de la atención frente a un transformer denso de tamaño equivalente, a cambio de mantener estado recurrente entre pasos.

La conversión a LiteRT-LM se realizó con un graph writer de litert-torch (main `67f11e8`). Los detalles del entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF o DPO, instrucciones de ajuste) no están disponibles en la información proporcionada. Como innovación técnica destacable de esta publicación, la cuantización int8 per-channel de todas las capas lineales permite reducir el peso a 50,50 GB manteniendo, según el autor, coincidencia de 12/12 respuestas con Transformers en modo greedy y soporte de conversaciones de 3 turnos.

## Capacidades

- Generación de texto en inglés, con soporte de conversaciones multi-turno dentro del límite de 4.096 tokens.
- Razonamiento y matemáticas básicas (el ejemplo de la model card es "What is 17 + 25?"), con capacidad de detenerse en token de parada verificada en 12/12 casos.
- Ajuste a instrucciones (variante Instruct del modelo base), aunque no se detallan capacidades específicas de tool calling, agentes o modo de razonamiento extendido.
- Ejecución local en equipos de memoria unificada de 128 GB sin necesidad de GPU dedicada de centro de datos.
- Sin capacidades de visión, audio ni modalidades distintas del texto según la información disponible.
- Multi-step reasoning y function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en equipos Apple Silicon: ejecutar el modelo en un Mac con M4 Max y 128 GB de memoria usando WebGPU para obtener 61,03 tok/s de decodificación, con 67 GB de huella máxima, sin depender de servicios en la nube.
- Prototipado de aplicaciones de texto en inglés sobre escritorio: usar el backend CPU (XNNPACK, 12 hilos) con 6,9 GB de huella máxima para integrar el modelo en herramientas locales de generación de texto.
- Evaluación de modelos MoE con atención lineal: comparar el comportamiento de Kimi Delta Attention frente a transformers densos en tareas de razonamiento corto (el original usa contexto de 4.096 tokens en esta conversión).
- Investigación sobre cuantización int8 en runtime LiteRT-LM: medir el impacto de la cuantización int8 per-channel comparando las 12 preguntas de referencia y la conversación de 3 turnos publicados frente a Transformers en bf16.
- Despliegue en entornos sin GPU dedicada: la configuración CPU con 12 hilos ofrece 134,31 tok/s de prefill y 11,98 tok/s de decode con huella de 6,9 GB, adecuada para pruebas de integración en CI o demos locales.
- Benchmarking de runtimes de IA en el borde: el repositorio incluye comandos reproducibles (`litert_lm_advanced_main`) con parámetros de backend, hilos y sampler, útiles para comparar LiteRT-LM con otros runtimes.

## Benchmarks y rendimiento

Resultados medidos en Apple M4 Max (128 GB), prefill de 1.024 tokens y decodificación de 256 tokens, según la model card:

| Archivo | Backend | Prefill (tok/s) | Decode (tok/s) | Huella maxima |
|---|---|---:|---:|---:|
| `kimi_linear_48b_a3b_int8_ekv4096.litertlm` | GPU (WebGPU) | 707,93 | 61,03 | 67 GB |
| `kimi_linear_48b_a3b_int8_ekv4096.litertlm` | CPU (XNNPACK, 12 hilos) | 134,31 | 11,98 | 6,9 GB |
| `kimi_linear_48b_a3b_mixed_int8_cpu_ekv4096.litertlm` | CPU (XNNPACK, 12 hilos) | 134,09 | 9,72 | 19 GB |

| Archivo | Backend | Mismo veredicto que Transformers | Termina en token de parada | 3 turnos |
|---|---|---:|---:|---|
| int8 | GPU (WebGPU) | 12 / 12 | 12 / 12 | pass |
| int8 | CPU (XNNPACK, 12 hilos) | 12 / 12 | 12 / 12 | pass |
| mixed int8 (retirado) | CPU (XNNPACK, 12 hilos) | 12 / 12 | 12 / 12 | pass |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son de rendimiento del runtime y de fidelidad respecto a Transformers, no de capacidad del modelo.

## Requisitos de hardware

- VRAM o memoria unificada: 67 GB de huella máxima en GPU (WebGPU) y 6,9 GB en CPU con el archivo int8; el archivo tiene 50,50 GB en disco.
- GPU recomendadas: Apple M4 Max con 128 GB de memoria unificada (única plataforma con mediciones publicadas). No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: el fabricante indica que el archivo está pensado para GPU o CPU de un Mac con 128 GB; no se reporta ejecución en RTX 4090 ni en GPUs de 24 GB.
- Despliegue: runtime LiteRT-LM compilado desde fuente (main `02d7e8d8`); requiere `libLiteRtWebGpuAccelerator.dylib` en el mismo directorio para el backend GPU. Las versiones 0.19.1 y 0.19.2 de PyPI fallan porque sus kernels `moe` rechazan SiLU; las PR de LiteRT #11192 y #11188 incorporan SiLU.
- Latencia y throughput: prefill 707,93 tok/s en GPU y 134,31 tok/s en CPU; decode 61,03 tok/s en GPU y 11,98 tok/s en CPU (Apple M4 Max, 12 hilos en CPU).
- Restricciones operativas: una conversación por motor; las capas Kimi Delta Attention mantienen estado recurrente y hay que crear un motor nuevo por conversación (issue LiteRT-LM #3165).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-Linear-48B-A3B-Instruct (LiteRT-LM, este repo) | 48B totales / ~3B activos | 4.096 en esta conversión | 61,03 tok/s decode en GPU M4 Max; 12/12 respuestas idénticas a Transformers | MIT | Hugging Face (litert-community) |
| moonshotai/Kimi-Linear-48B-A3B-Instruct | 48B totales / ~3B activos | No disponible | No disponible | MIT (según license_link) | Hugging Face (moonshotai) |
| Archivo mixed int8 retirado | 48B totales / ~3B activos | 4.096 | 9,72 tok/s decode en CPU | MIT | Historial del repo en Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está documentado para inglés; cualquier uso en otros idiomas no está validado.
- La ventana de contexto de esta conversión está limitada a 4.096 tokens; no se ha publicado una variante con contexto mayor.
- Riesgo de alucinación no cuantificado: no hay benchmarks de capacidad publicados y las pruebas de exactitud se limitan a 12 preguntas y una conversación de 3 turnos frente a Transformers.
- Estado recurrente en Kimi Delta Attention: se necesita un motor nuevo por conversación; reutilizar el mismo motor puede mezclar estado entre conversaciones (issue #3165).
- En el archivo `mixed_int8_cpu` (retirado), tras un mensaje que no cabe en la ventana, todos los mensajes posteriores de esa conversación fallaban; conviene iniciar una conversación nueva tras un error de contexto.
- Runtime: las versiones 0.19.1 y 0.19.2 de LiteRT-LM no ejecutan el archivo; es imprescindible compilar desde fuente con las PR #11192 y #11188.
- En el backend GPU, la ausencia de `libLiteRtWebGpuAccelerator.dylib` provoca un error `UNKNOWN` en `llm_litert_compiled_model_executor_factory.cc:245` tras unos 17 segundos en el equipo de referencia.
- En CPU, LiteRT-LM redondea las entradas de las capas lineales int8 a int8 en tiempo de ejecución (XNNPACK qd8), lo que introduce una fuente adicional de cuantización.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la ficha del modelo original para condiciones adicionales.
- Tamaño: el repositorio ocupa 105,8 GB y el archivo principal 50,50 GB, lo que requiere almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Kimi-Linear-48B-A3B-Instruct
- Modelo base: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- Archivo principal: https://huggingface.co/litert-community/Kimi-Linear-48B-A3B-Instruct/blob/main/kimi_linear_48b_a3b_int8_ekv4096.litertlm
- Notas de conversión: https://huggingface.co/litert-community/Kimi-Linear-48B-A3B-Instruct/blob/main/DETAILS.md
- PR SiLU LiteRT #11192: https://github.com/google-ai-edge/LiteRT/pull/11192
- PR SiLU LiteRT #11188: https://github.com/google-ai-edge/LiteRT/pull/11188
- Issue LiteRT-LM #3165: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Paper referenciado (arXiv:2510.26692): https://arxiv.org/abs/2510.26692
