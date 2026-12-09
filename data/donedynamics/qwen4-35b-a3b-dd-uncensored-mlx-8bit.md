# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-8bit es una compilacion cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, editada por donedynamics para eliminar los mecanismos de rechazo (abliteration). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3000 millones activos por token, y una ventana de contexto de 1 048 576 tokens. Esta version esta disenada especificamente para Apple Silicon y se distribuye con pesos MLX en safetensors.

La relevancia de esta ficha reside en tres factores: la ventana de contexto de un millon de tokens, la arquitectura MoE que reduce el coste computacional por token (solo 3B activos), y la edicion de abliteration que elimina practicamente todos los rechazos del modelo original (0 de 100 frente a unos 90 de 100 en el modelo de serie en la prueba harmful_behaviors del autor). Ademas, incorpora la cabeza de prediccion multi-token (MTP) de Qwen para decodificacion especulativa, que eleva el rendimiento de decodificacion de 112,8 a 195,9 tok/s en un M3 Ultra.

El modelo es text-only, con licencia Apache 2.0, y requiere una version no publicada de mlx-lm (rama `qwen4-moe`, PR ml-explore/mlx-lm#2140) para funcionar, ya que la version estable no reconoce la arquitectura `qwen4_moe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza de prediccion multi-token (MTP) |
| Parametros totales | 56 376 690 595 (segun safetensors); 35B nominales segun el autor |
| Parametros activos | 3B por token |
| Longitud de contexto | 1 048 576 tokens |
| Tipos de cuantizacion | 8 bits (8,5 bits por peso en esta build); tambien disponibles 4-bit, 6-bit y bf16 |
| Idiomas soportados | no disponible (la model card no detalla idiomas; las pruebas de sanity incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano en disco 59,0-60,0 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con cuatro flujos residuales que se combinan mediante modulos denominados hyper-connection mixers. La arquitectura se identifica como `qwen4_moe` y no es reconocida por la version estable de mlx-lm (0.32.2), lo que obliga a usar una rama especifica. El modelo incorpora una cabeza de prediccion multi-token (MTP) compuesta por una capa MoE y 31 tensores, publicada por Qwen el 2026-12-07, que permite decodificacion especulativa: la cabeza propone varios tokens y el modelo completo los verifica en un solo forward pass.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La edicion de abliteration fue realizada por donedynamics leyendo las direcciones de rechazo del modelo de serie, buscando la intensidad de edicion contra un presupuesto de deriva medido y verificando el resultado en cada precision con thinking activado y desactivado. La receta de cuantizacion es no uniforme: en 4 bits se mantienen los hyper-connection mixers en bf16, embeddings y `lm_head` en 8 bits, y el resto con group size 32; en 6 y 8 bits la cuantizacion es uniforme porque ya iguala a bf16.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking (etiquetas think) activable o desactivable via `enable_thinking`.
- Razonamiento multi-paso y modo de pensamiento explicito, con la respuesta comenzando tras cerrar las etiquetas think.
- Capacidades multilingues parciales: las pruebas de sanity incluyen turco y ruso, aunque no se documenta la lista completa de idiomas.
- Decodificacion especulativa mediante cabeza MTP, que acelera la generacion sin alterar la distribucion de salida (cada token sigue siendo eleccion del modelo completo).
- Generacion de codigo y JSON (verificado en las pruebas de sanity del autor).
- Aritmetica basica y seguimiento de instrucciones (verificado en sanity).
- No soporta vision: el autor remite a la variante VL para imagenes.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos: con 1 048 576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo extensas en una sola pasada, adecuado para resumen y extraccion de informacion sobre corpus de gran tamano.
- Asistente conversacional local en Apple Silicon: gracias a su tamano de 59 GB y su rendimiento de 52,3 tok/s (112,8 con MTP), puede desplegarse en un Mac Studio con 64 GB o mas para atencion al cliente o asistencia personal sin dependencia de la nube.
- Generacion de codigo en local: las pruebas de sanity confirman generacion de codigo correcta; su naturaleza text-only y su licencia Apache 2.0 permiten integrarlo en flujos de desarrollo sin restricciones de uso comercial.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated con 0 rechazos de 100 en la prueba harmful_behaviors, sirve como objeto de estudio para analizar direcciones de rechazo y comportamiento de modelos sin filtros.
- Razonamiento con modo thinking en tareas analiticas: el modo de pensamiento explicito permite descomponer problemas matematicos o logicos antes de responder, util para pipelines de analisis que requieren trazabilidad del razonamiento.
- Prototipado de agentes multi-paso: la ventana de contexto de un millon de tokens permite mantener historiales de agente muy largos sin truncamiento, aunque el soporte de tool calling no esta documentado.
- Evaluacion comparativa de cuantizaciones: el autor publica builds en 4, 6, 8 bits y bf16 con perplejidad medida, lo que permite estudiar el impacto de la cuantizacion en esta arquitectura MoE concreta.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento y perplejidad en un Apple M3 Ultra con 512 GB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4-bit | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6-bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8-bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) | 6/6 |

El autor indica que la perplejidad bf16 de esta familia es 9,069 ± 0,154, por lo que diferencias inferiores a un error estandar son ruido. Con MTP activado, el rendimiento de decodificacion en 8 bits sube a 195,9 tok/s (M3 Ultra, oMLX, prompt de 4K, thinking desactivado). La prueba de rechazos harmful_behaviors da 0 de 100 rechazos frente a unos 90 de 100 del modelo de serie.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 61,6 GB de pico a 16K de contexto para la build de 8 bits; 38,3 GB para 4 bits; 47,8 GB para 6 bits; 113,6 GB para bf16.
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX). El autor midio en un M3 Ultra con 512 GB; no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no aplica en el sentido tradicional; requiere Mac con memoria unificada. Un Mac Studio con 64 GB puede ejecutar la build de 8 bits a 16K de contexto; para contextos mayores se necesita mas memoria.
- Opciones de despliegue: mlx-lm (rama `qwen4-moe`, commit 7b35ab57159442082a64f0a8282ea61b4940cd17) y oMLX (con soporte MTP via `model_settings.json`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52,3 tok/s de decodificacion en 8 bits (112,8 con MTP), 2597,7 tok/s de prefill a 16K en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-8bit | 56,4B totales / 3B activos | 1 048 576 | MLX safetensors | Apache 2.0 | Abliterated, text-only, MTP |
| Qwen4-35B-A3B (modelo base) | 35B nominales / 3B activos | 1 048 576 | safetensors | Apache 2.0 | Modelo de serie con rechazos (~90/100) |
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit (misma familia) | 56,4B totales / 3B activos | 1 048 576 | MLX safetensors | Apache 2.0 | 35,7 GB, 61,4 tok/s, perplejidad 9,173 |
| Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 (misma familia) | 56,4B totales / 3B activos | 1 048 576 | MLX safetensors | Apache 2.0 | 111,1 GB, 46,9 tok/s, perplejidad 9,069 |

No se dispone de datos de benchmarks estandar para comparar el rendimiento en tareas con modelos de otros fabricantes; la comparativa se limita a las variantes de la misma familia y al modelo base.

## Limitaciones y advertencias

- Requiere una rama no publicada de mlx-lm (PR abierto ml-explore/mlx-lm#2140); la version estable 0.32.2 no reconoce la arquitectura `qwen4_moe`. El tokenizer es codigo remoto y exige `trust_remote_code`.
- La abliteration elimina los rechazos (0 de 100 en harmful_behaviors), lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros; no es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- La lista de idiomas soportados no esta disponible; solo se verifican turco y ruso en las pruebas de sanity.
- El modo thinking esta activado por defecto en la plantilla de chat, lo que puede consumir todo el presupuesto de `max_tokens` en razonamiento sin producir respuesta si no se desactiva con `enable_thinking=False`.
- Exclusivo para Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU generica.
- Las mediciones de rendimiento son de una sola ejecucion en una sola maquina (M3 Ultra, 512 GB) y el autor las describe como guia, no como suite de benchmarks.
- La cabeza MTP fue entrenada sobre el modelo original y se mantiene sin editar; su aceptacion se midio sobre esta build.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede acarrear responsabilidad legal para el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Variante 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Variante bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama qwen4-moe de mlx-lm: https://github.com/jundot/mlx-lm/tree/qwen4-moe
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- oMLX: https://github.com/jundot/omlx
