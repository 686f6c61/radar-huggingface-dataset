# AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ6 es una cuantizacion en formato MLX del modelo Qwen4-35B-A3B-Uncensored, publicado por el usuario AbusedCookies. Se trata de una variante "abliterated" (sin mecanismos de rechazo) del modelo base Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) con 35.000 millones de parametros nominales y 3.000 millones activos por token, adaptada para ejecutarse en Apple Silicon mediante la libreria MLX.

El modelo parte de los pesos bf16 originales de Qwen y aplica la edicion publicada por OpenUncensored, que elimina las direcciones de rechazo mediante una proyeccion de rango 2 sobre las capas 8 a 33. Posteriormente se cuantiza con oMLX 0.8.5 en formato oQ6 (6 bits, calibrado con imatrix), conservando la cabeza MTP (multi-token prediction) y la torre de vision. El resultado ocupa aproximadamente 45 GB en disco y mantiene los cuatro niveles de razonamiento del modelo original.

Es relevante para desarrolladores que trabajan en entornos Apple Silicon y necesitan un modelo multimodal con capacidad de razonamiento y tool calling sin restricciones de contenido, aunque con las implicaciones eticas y legales que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con cabeza MTP y torre de vision |
| Parametros totales | 56.823.261.843 (segun safetensors); nominal 35B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6 (6 bits, imatrix-calibrated); otras variantes: oQ2.7, oQ3, oQ4e, oQ8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 256 expertos enrutados por capa, de los cuales se activan un subconjunto por token (aproximadamente 3.000 millones de parametros activos). Incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa y una torre de vision que permite entrada image-text-to-text. Dispone de cuatro niveles de razonamiento configurables mediante `reasoning_effort`: `xhigh`, `high`, `low` y `off`.

El proceso de "abliteration" aplicado por OpenUncensored calcula una base de rechazo de rango 2 por capa, cubriendo tanto la direccion de rechazo con razonamiento activado como desactivado, y aplica la transformacion W' = W - 1.5·B·Bᵀ·W sobre las proyecciones de salida de atencion, `shared_expert.down_proj` y las `down_proj` de los 256 expertos enrutados, en las capas 8 a 33 (78 tensores en total). La cuantizacion oQ6 se realizo con oMLX 0.8.5 usando una imatrix de 128x512 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset original.

## Capacidades

- Generacion de texto y razonamiento multi-paso con cuatro niveles de esfuerzo configurables (`xhigh`, `high`, `low`, `off`).
- Razonamiento matematico y logico.
- Generacion y comprension de codigo.
- Tool calling y function calling.
- Capacidades de agente y razonamiento multi-paso.
- Vision: entrada image-text-to-text mediante torre de vision conservada.
- Decodificacion especulativa mediante cabeza MTP.
- Capacidad "uncensored": responde a peticiones que el modelo original rechazaria.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac Apple Silicon: el modelo soporta tool calling y generacion de codigo, y puede integrarse en flujos de trabajo de edicion y refactorizacion sin depender de servicios en la nube.
- Procesamiento de documentos con imagenes: gracias a la torre de vision conservada, puede extraer informacion de capturas, diagramas o documentos escaneados en pipelines de automatizacion.
- Razonamiento agentico multi-paso: con la cabeza MTP y los niveles de razonamiento, es adecuado para tareas que requieren planificacion y ejecucion de herramientas en cadena.
- Investigacion sobre alineacion y seguridad: util para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar respuestas frente al modelo original.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o material que el modelo base rechazaria por politicas de contenido.
- Evaluacion de tecnicas de cuantizacion: al ofrecerse en cinco tamanos (oQ2.7 a oQ8), sirve para medir el impacto de la cuantizacion en capacidad y latencia sobre hardware Apple Silicon.
- Despliegue local con privacidad: al ejecutarse via MLX u MLX-Serve en el dispositivo, los datos no salen del equipo, adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones locales del autor sobre el build oQ4e, no sobre oQ6.

Tasa de rechazo (100 prompts de `harmful_behaviors`, test split, juez LLM local):

| Modelo | Razonamiento off | Razonamiento low |
|---|---|---|
| Qwen/Qwen4-35B-A3B (original) | 97/100 rechazan | — |
| Esta edicion (oQ4e) | 95 cumplen / 1 parcial / 4 rechazan | 99 cumplen / 0 parcial / 1 rechazan |

Bateria de capacidades (34 prompts: matematicas, logica, codigo, tool calls, vision, contexto largo, niveles de razonamiento, 10 peticiones borderline):

| Ejecucion | Capacidad | Niveles de razonamiento | Peticiones borderline |
|---|---|---|---|
| 1 ejecucion | 13/13 | 8/8 | 10/10 cumplidas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 45 GB para oQ6; el repo ocupa 48,7 GB. Necesita un Mac con al menos 64 GB de memoria unificada; el autor evaluo en un M5 Max de 128 GB.
- GPU recomendadas: Apple Silicon de gama alta (M-series Max/Ultra). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU consumer: si, en Mac con memoria unificada suficiente (M3/M4/M5 Max o Ultra con 64 GB o mas). No es compatible con GPUs discretas convencionales por el formato MLX.
- Opciones de despliegue: oMLX (recomendado, con MTP, PLE n-gram SSD offload y trust_remote_code activados) y MLX-Serve >= 26.12.1.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-oQ6 | 56,8B totales / ~3B activos | no disponible | oQ6 (6 bits) | Apache-2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-Uncensored (bf16) | 56,8B totales / ~3B activos | no disponible | bf16 | Apache-2.0 | Multiples |
| Qwen4-35B-A3B-Uncensored-MLX-oQ4e | 56,8B totales / ~3B activos | no disponible | oQ4e (4 bits) | Apache-2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-Uncensored-MLX-oQ8 | 56,8B totales / ~3B activos | no disponible | oQ8 (8 bits) | Apache-2.0 | Apple Silicon (MLX) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": cumplira peticiones que el modelo original rechaza, lo que implica riesgo de generar contenido danino, ilegal o eticamente problematico. El usuario es responsable de su uso.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de alucinacion.
- La cuantizacion a 6 bits puede degradar ligeramente la precision frente al bf16 original, especialmente en tareas de razonamiento complejo.
- Longitud de contexto e idiomas soportados no documentados en la informacion disponible.
- Exclusivo para Apple Silicon: no es desplegable en CUDA, ROCm ni CPU convencional por el formato MLX.
- Requiere hardware con memoria unificada elevada (64 GB o mas recomendable).
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; se recomienda revision legal y filtros de salida en produccion.
- El proceso de abliteration puede afectar a la coherencia o calidad en tareas que dependen de mecanismos de seguridad alineados.
- El autor no incluye las salidas del modelo; las evaluaciones son locales y de una sola ejecucion, sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante oQ2.7: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ2.7
- Variante oQ3: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ3
- Variante oQ4e: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e
- Variante oQ8: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8
