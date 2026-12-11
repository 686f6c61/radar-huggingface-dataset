# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-bf16 es una conversion a formato MLX en precision bf16 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edicion con el mecanismo de rechazo ablacionado (refusal-ablated) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario donedynamics y esta pensado especificamente para ejecutarse en Apple Silicon mediante la libreria MLX. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35B parametros nominales y 3B activos por token, segun la model card, aunque los pesos reales en safetensors suman 56.376.690.595 parametros.

El modelo resuelve el problema de desplegar un LLM grande con contexto muy largo (1.048.576 tokens) en hardware de Apple, ofreciendo una conversion bf16 con receta de cuantizacion medida y tasas de rechazo evaluadas en cada precision. Su relevancia actual radica en que anade datos de retencion del comportamiento "uncensored" tras la cuantizacion, algo que la edicion original no habia medido, y en que incluye soporte de decodificacion especulativa mediante una cabeza de prediccion multi-token (MTP).

La arquitectura es un transformer MoE con cuatro flujos residuales (hyper-connections) y modo thinking en la plantilla de chat. El repositorio ocupa 223,8 GB y el checkpoint en disco 112,8 GB. La licencia es Apache 2.0. Es un modelo solo de texto; para vision existe un hermano VL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con hyper-connections y cabeza MTP |
| Parametros totales | 56.376.690.595 (segun safetensors); 35B nominales en la model card |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (este repo); existen builds 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible (la model card cita pruebas en turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), bf16 |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts con 35B parametros nominales y 3B activos por token, organizado en torno a cuatro flujos residuales que se combinan mediante modulos mezcladores (hyper-connection mixers). Incluye una cabeza de prediccion multi-token (MTP) de una capa MoE y 31 tensores, publicada por Qwen el 2026-12-07, que permite decodificacion especulativa: la cabeza propone varios tokens y el modelo completo los verifica en una sola pasada. La plantilla de chat razona por defecto y la respuesta comienza tras cerrar las etiquetas think.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La edicion "uncensored" procede de una ablacion del mecanismo de rechazo sobre el modelo base Qwen/Qwen4-35B-A3B, y este repositorio anade la medicion de la tasa de rechazo en cada precision, ya que los editores originales no la habian evaluado. La receta de cuantizacion documentada mantiene los mezcladores de hyper-connection en bf16, embeddings y lm_head en 8-bit, y group size 32 para el resto, logrando una perplejidad de 8,926 frente a 8,913 del modelo stock.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento en modo thinking (activable o desactivable con enable_thinking).
- Generacion de codigo y salida estructurada en JSON (verificado en las pruebas de sanity).
- Aritmetica basica y tareas de instrucciones (verificado en las pruebas de sanity).
- Capacidad multilingue parcial: la model card cita pruebas en turco y ruso.
- Decodificacion especulativa mediante cabeza MTP, que acelera la generacion (117,4 tok/s frente a 60,8 tok/s en M3 Ultra).
- Comportamiento "uncensored" por ablacion del rechazo, con tasa de retencion medida en cada precision.
- No soporta vision; existe un modelo hermano VL para imagenes.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos: el contexto de 1.048.576 tokens permite analizar libros completos, expedientes o bases de codigo extensas en una sola pasada sin fragmentar.
- Generacion de codigo en local sobre Apple Silicon: con 3B parametros activos y decodificacion especulativa MTP, se obtienen velocidades de 117,4 tok/s en un M3 Ultra, adecuadas para asistentes de programacion interactivos.
- Asistencia conversacional sin restricciones de rechazo: el modelo esta disenado para escenarios donde el filtrado excesivo del modelo base resulta problematico, con tasas de rechazo medidas y documentadas por el autor.
- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la ablacion del rechazo y su retencion tras cuantizacion, con datos de perplejidad y tasas de rechazo por precision.
- Prototipado en estaciones de trabajo Mac: el build 4-bit (35,7 GB) cabe en equipos con 64 GB o mas de memoria unificada, lo que facilita iteracion rapida sin GPU dedicada.
- Fine-tuning y experimentacion: al estar en bf16 y licencia Apache 2.0, sirve como base para ajustes posteriores en MLX o para conversion a otros formatos.
- Traduccion y tareas multilingues moderadas: las pruebas de sanity incluyen turco y ruso, lo que sugiere utilidad en idiomas distintos del ingles, aunque sin garantias formales de cobertura.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye mediciones de rendimiento de inferencia y perplejidad realizadas en un Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4-bit | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 | 6/6 |
| 6-bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 | 6/6 |
| 8-bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 | 6/6 |

El bf16 de referencia de esta familia es 9,035 ± 0,153 de perplejidad. Con MTP activado, la velocidad de decodificacion en bf16 alcanza 117,4 tok/s (M3 Ultra, oMLX, prompt de 4K, thinking desactivado). Las mediciones son ejecuciones unicas en una sola maquina y deben tomarse como orientativas.

## Requisitos de hardware

- VRAM / memoria unificada para bf16: 113,6 GB de memoria pico a 16K de contexto; el checkpoint ocupa 112,8 GB en disco.
- Memoria para el build 4-bit: 38,3 GB pico; 6-bit: 47,8 GB; 8-bit: 61,6 GB.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra con 512 GB es la referencia medida). No se documenta soporte para GPU NVIDIA en este repositorio.
- Cabe en consumer GPU: no en el sentido tradicional; requiere Apple Silicon con memoria unificada suficiente (64 GB o mas para 4-bit, 128 GB o mas para bf16).
- Opciones de despliegue: mlx-lm (rama qwen4-moe del PR ml-explore/mlx-lm#2140, aun sin fusionar en la version 0.32.2), oMLX (brew install jundot/omlx/omlx) y el script convert_qwen4.py del autor.
- Latencia y throughput: 47,0 tok/s en decodificacion bf16 y 2549,6 tok/s en prefill a 16K; con MTP, 117,4 tok/s de decodificacion.
- Requiere trust_remote_code por el tokenizer de codigo remoto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-bf16 | 56,4B totales / 3B activos | 1.048.576 | 47 tok/s bf16 (M3 Ultra) | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Uncensored-MLX-4bit (mismo autor) | 56,4B / 3B activos | 1.048.576 | 61,6 tok/s, perplejidad 9,098 | Apache 2.0 | Hugging Face, MLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B nominales / 3B activos | 1.048.576 | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B nominales / 3B activos | 1.048.576 | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion del rechazo elimina parte de las salvaguardas del modelo base, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal. No es apto para produccion sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como todo LLM, puede inventar hechos, especialmente en contextos largos.
- La model card no documenta sesgos conocidos; la ablacion del rechazo puede amplificar sesgos presentes en el modelo base.
- Idiomas soportados no declarados formalmente; solo hay pruebas puntuales en turco y ruso.
- Requiere una rama no fusionada de mlx-lm (PR #2140) y trust_remote_code, lo que implica ejecutar codigo remoto y depender de un fork.
- Solo texto: no procesa imagenes; para vision hay que usar el modelo hermano VL.
- El modo thinking esta activo por defecto y puede consumir todos los tokens de salida en razonamiento si max_tokens es bajo; conviene desactivarlo para respuestas directas.
- Las mediciones de rendimiento son ejecuciones unicas en una sola maquina y no constituyen un benchmark reproducible.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o normativas locales; la responsabilidad recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados crudos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
