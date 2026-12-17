# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-bf16 es una conversion a formato MLX en precision bf16 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un edit abliterated (sin mecanismos de rechazo) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario donedynamics y esta disenado especificamente para ejecutarse en Apple Silicon mediante la libreria MLX. El modelo es text-only, con arquitectura MoE de 35B parametros totales y 3B activos por token, y una ventana de contexto de 1.048.576 tokens.

El aporte principal de este repositorio sobre el edit original es la medicion de la tasa de rechazo en cada precision de cuantizacion, ademas de una receta de cuantizacion optimizada que preserva los modulos hyper-connection mixers en bf16 para evitar la degradacion de perplejidad. El checkpoint incluye la cabeza de prediccion multi-token (MTP) de Qwen para decodificacion especulativa, que acelera la generacion de 60,3 tok/s a 129,7 tok/s en un M3 Ultra con oMLX.

Es relevante porque combina un modelo MoE de ultima generacion con contexto de un millon de tokens, soporte de decodificacion especulativa y un formato nativo para el ecosistema Apple Silicon, aunque requiere una rama no fusionada de mlx-lm para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con hyper-connection mixers y cuatro residual streams |
| Parametros totales | 56.376.690.595 (metadatos Hub); 35B segun model card |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (16 bits); el autor publica tambien variantes 4-bit, 6-bit y 8-bit en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (layout de runtime oMLX) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B parametros totales y 3B activos por token, derivado de Qwen/Qwen4-35B-A3B. La arquitectura incluye hyper-connection mixers que mezclan cuatro residual streams, un componente sensible a la cuantizacion segun las mediciones del autor. El edit base (OpenUncensored/Qwen4-35B-A3B-Uncensored) es una version abliterated que elimina los mecanismos de rechazo del modelo original.

Esta build bf16 conserva la cabeza de prediccion multi-token (MTP) de Qwen, compuesta por una capa MoE y 31 tensores, entrenada sobre el modelo original y no modificada por el edit. La MTP permite decodificacion especulativa: la cabeza propone varios tokens y el modelo completo los verifica en un unico forward pass. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo conversacional con plantilla de chat.
- Modo thinking (razonamiento extendido) activado por defecto en la plantilla de chat; se desactiva con `enable_thinking=False`.
- Razonamiento multi-paso y respuestas directas cuando el thinking esta desactivado.
- Decodificacion especulativa mediante la cabeza MTP (hasta 5 tokens de profundidad adaptativa en oMLX).
- Capacidades multilingues parciales: la bateria de sanity incluye prompts en turco y ruso, aunque no hay lista oficial de idiomas soportados.
- Generacion de codigo, aritmetica, JSON e instrucciones (verificado en la bateria de sanity 6/6).
- Sin vision: el autor recomienda usar el hermano VL para imagenes.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo corre en MLX con contexto de hasta 1M tokens, adecuado para conversaciones multi-turno extensas en un Mac Studio o Mac con memoria unificada amplia.
- Analisis de documentos largos: la ventana de 1.048.576 tokens permite procesar libros completos, bases de codigo o expedientes sin truncar, con prefill de aproximadamente 2.550 tok/s en M3 Ultra.
- Generacion de codigo en local: la bateria de sanity verifica generacion de codigo y JSON; puede integrarse en flujos de desarrollo offline sin enviar datos a la nube.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar tasas de rechazo entre precisiones de cuantizacion.
- Prototipado rapido con decodificacion especulativa: la cabeza MTP duplica la velocidad de decodificacion (129,7 tok/s frente a 60,3 tok/s), util para iteracion interactiva en oMLX.
- Evaluacion de cuantizacion: el repositorio publica mediciones de perplejidad y rendimiento para 4, 6, 8 y 16 bits, util como referencia para decidir el equilibrio entre calidad y memoria en despliegues locales.
- Tareas de razonamiento con thinking mode: el modo de razonamiento por defecto permite resolver problemas aritmeticos y logicos, siempre que se ajuste `max_tokens` para no truncar el bloque de razonamiento.

## Benchmarks y rendimiento

Mediciones del autor en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2, mlx 0.32.5. Decode: generacion greedy de 128 tokens; prefill sobre la longitud de prompt indicada. Perplejidad: 64 muestras fijas x 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

La perplejidad bf16 de referencia de la familia es 9,035 ± 0,153; diferencias inferiores a un error estandar se consideran ruido. Con MTP activado en oMLX, la velocidad de decodificacion de la build bf16 alcanza 129,7 tok/s (4K de prompt, thinking desactivado). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 113,6 GB de pico en bf16 a 16K de contexto; 111,1 GB en disco. Las variantes cuantizadas reducen el requisito a 38,3 GB (4-bit), 47,8 GB (6-bit) y 61,6 GB (8-bit).
- GPU recomendadas: Apple Silicon con memoria unificada amplia; las mediciones se hicieron en un M3 Ultra de 512 GB. No hay datos para GPUs NVIDIA en esta build.
- Cabe en consumer GPU: no en GPUs de consumo convencionales por el tamano en bf16; las variantes 4-bit y 6-bit pueden caber en Mac con 64 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (rama `qwen4-moe` del PR ml-explore/mlx-lm#2140, con `trust_remote_code`) y oMLX (con `mtp_enabled` y `mtp_adaptive_max_depth`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47,0 tok/s en decode bf16 (43,0 tok/s a 16K), 129,7 tok/s con MTP en oMLX, prefill de 2549,6 tok/s a 16K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-bf16 | 35B totales / 3B activos | 1.048.576 | apache-2.0 | MLX bf16 | Build bf16 con MTP, medidas de rechazo por precision |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B totales / 3B activos | 1.048.576 | apache-2.0 | MLX 4-bit | 35,7 GB, perplejidad 9,098 |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B totales / 3B activos | 1.048.576 | apache-2.0 | MLX 8-bit | 59,0 GB, perplejidad 8,993 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo base del edit, sin conversion MLX |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo original con mecanismos de rechazo |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo han sido eliminados, por lo que puede generar contenido que el modelo original rechazaria. Requiere filtros adicionales en produccion.
- Requiere una rama no fusionada de mlx-lm (PR #2140) y `trust_remote_code` para el tokenizer; la version publicada de mlx-lm (0.32.2) no reconoce la arquitectura `qwen4_moe`.
- El modo thinking esta activado por defecto en la plantilla de chat; con `max_tokens` pequenos puede devolver solo razonamiento sin respuesta final.
- La cabeza MTP fue entrenada sobre el modelo original, no sobre el edit; su tasa de aceptacion se midio en esta build pero no se reportan numeros concretos.
- Sin soporte de vision: para imagenes hay que usar el modelo VL hermano.
- La lista de idiomas soportados no esta disponible; la bateria de sanity solo cubre turco y ruso ademas de ingles.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Las mediciones de rendimiento son ejecuciones unicas en una sola maquina, no un suite de benchmarks.
- La cuantizacion uniforme a 4-bit degrada la perplejidad aproximadamente un tercio; se recomienda la receta del autor (hyper-connection mixers en bf16, embeddings y lm_head a 8-bit, group size 32).
- Licencia apache-2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir politicas de plataforma o requisitos regulatorios segun el caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- Modelo base del edit: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- PR de mlx-lm para qwen4_moe: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama qwen4-moe: https://github.com/jundot/mlx-lm
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: https://github.com/jundot/omlx
