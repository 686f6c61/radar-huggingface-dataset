# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-4bit es una build cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, editada por donedynamics para eliminar los comportamientos de rechazo (abliterated/uncensored). Se trata de un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos por token y una ventana de contexto de 1.048.576 tokens, orientado exclusivamente a generacion de texto y optimizado para Apple Silicon.

El modelo base Qwen4-35B-A3B es una arquitectura MoE con cabezas de prediccion multi-token (MTP) para decodificacion especulativa. La edicion de donedynamics aplica una ablacion de direcciones de rechazo calibrada contra un presupuesto de deriva medido, consiguiendo que el modelo rechace 0 de 100 prompts en el test harmful_behaviors (frente a aproximadamente 90 del modelo original). La cuantizacion 4-bit es mixta: mantiene los mezcladores de hiper-conexion en bf16, embeddings y lm_head en 8 bits, y el resto con group size 32, lo que reduce la perdida de perplejidad respecto a una cuantizacion uniforme.

Es relevante porque combina un modelo MoE de gran contexto con una build MLX optimizada para Mac (36,3 GB en disco, 38,3 GB de pico de memoria a 16K de contexto) y una velocidad de decodificacion de 116,7 tok/s (205,0 tok/s con MTP) en un M3 Ultra, lo que permite ejecutar un modelo de 35B en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con mezcladores de hiper-conexion y cabeza MTP |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4-bit mixto (mezcladores en bf16, embeddings y lm_head en 8-bit, resto group size 32); tambien existen builds 6-bit, 8-bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, que emplea mezcladores de hiper-conexion para combinar cuatro flujos residuales. Incluye una cabeza de prediccion multi-token (MTP) de una capa MoE y 31 tensores, que permite decodificacion especulativa: la cabeza propone varios tokens y el modelo completo los verifica en un unico forward pass, de modo que los borradores aceptados cuestan un paso en lugar de varios.

El entrenamiento del modelo base (datos, tokens, RLHF/DPO) no esta detallado en la informacion disponible. La edicion de donedynamics se realizo leyendo las direcciones de rechazo del modelo original y buscando la fuerza de edicion contra un presupuesto de deriva medido, verificando el resultado en cada precision con el modo thinking activado y desactivado. La cuantizacion 4-bit se calibro para preservar los modulos pequenos sensibles (mezcladores de hiper-conexion en bf16, embeddings y lm_head en 8-bit, group size 32), con una perplejidad resultante de 8,926 frente a 8,913 del bf16 original.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking activable/desactivable en la plantilla de chat.
- Codigo, matematicas y tareas de instrucciones (verificado en el sanity check con prompts de aritmetica, turco, ruso, codigo, JSON e instrucciones).
- Soporte multilingue parcial (el sanity check incluye turco y ruso; el listado completo de idiomas no esta disponible).
- Decodificacion especulativa mediante cabeza MTP (aceleracion de hasta 205,0 tok/s en M3 Ultra).
- Modelo abliterated/uncensored: rechaza 0 de 100 prompts en el test harmful_behaviors.
- Solo texto: no soporta vision (existe un hermano VL para imagenes).
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de texto en Mac con Apple Silicon: la build MLX 4-bit ocupa 36,3 GB en disco y 38,3 GB de pico de memoria a 16K de contexto, lo que permite ejecutar un MoE de 35B en un Mac Studio o Mac con memoria unificada suficiente, usando mlx-lm o oMLX.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite analizar libros, bases de codigo o expedientes completos en una sola pasada sin truncar.
- Generacion de codigo en local: el sanity check verifica respuestas de codigo y JSON; puede integrarse en flujos de desarrollo en local sin depender de la nube.
- Investigacion sobre seguridad y alineacion: al ser una version abliterated con rechazo 0/100, sirve para estudiar comportamientos de rechazo, derivas de edicion y efectos de la ablacion en modelos MoE.
- Asistentes conversacionales sin filtros de contenido: util en entornos donde se requiere respuesta directa sin rechazos, con la advertencia de licencia y responsabilidad de uso.
- Evaluacion de cuantizacion: el repositorio incluye recetas y resultados de perplejidad para 4-bit, 6-bit, 8-bit y bf16, util para estudios comparativos de cuantizacion en arquitecturas MoE.
- Despliegue con decodificacion especulativa: activando MTP en oMLX se alcanzan 205,0 tok/s en M3 Ultra, adecuado para aplicaciones interactivas de baja latencia.

## Benchmarks y rendimiento

Resultados medidos en Mac Studio, Apple M3 Ultra, 512 GB, macOS 26.5.2, mlx 0.32.5. Decode es generacion greedy de 128 tokens; prefill sobre la longitud de prompt indicada.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit (este) | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) | 6/6 |

Perplejidad medida en 64 muestras fijas x 512 tokens; el bf16 de esta familia es 9,069 ± 0,154, por lo que diferencias inferiores a un error estandar son ruido. Con MTP activado en oMLX se alcanzan 116,7 tok/s (205,0 tok/s con MTP) en M3 Ultra con prompt de 4K y thinking desactivado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 38,3 GB de pico a 16K de contexto para la build 4-bit; 47,8 GB para 6-bit; 61,6 GB para 8-bit; 113,6 GB para bf16.
- GPU recomendadas: Apple Silicon (M3 Ultra probado; cualquier Mac con memoria unificada suficiente para 38,3 GB o mas). No se reportan pruebas en GPU NVIDIA.
- Cabe en consumer GPU Apple: si, en Mac con 48 GB o mas de memoria unificada para la build 4-bit.
- Opciones de despliegue: mlx-lm (rama qwen4-moe, PR ml-explore/mlx-lm#2140, con trust_remote_code) y oMLX (con MTP activable).
- Latencia y throughput: 61,4 tok/s decode y 2608,0 tok/s prefill a 16K en M3 Ultra; 116,7 tok/s decode (205,0 tok/s con MTP) con prompt de 4K y thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit (este) | 35B totales / 3B activos | 1.048.576 | apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-DD-Uncensored-MLX-6bit | 35B totales / 3B activos | 1.048.576 | apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 | 35B totales / 3B activos | 1.048.576 | apache-2.0 | Hugging Face (MLX) |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: rechaza 0 de 100 prompts en harmful_behaviors, lo que implica ausencia de filtros de seguridad y riesgo de generar contenido danino; el uso en produccion requiere moderacion externa.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Solo texto: no soporta vision; para imagenes hay que usar el hermano VL.
- Requiere una rama no fusionada de mlx-lm (PR #2140) y trust_remote_code para el tokenizer; la version estable de mlx-lm 0.32.2 no reconoce la arquitectura qwen4_moe.
- El modo thinking esta activado por defecto en la plantilla de chat; con max_tokens pequeno puede devolver solo razonamiento sin respuesta, por lo que conviene pasar enable_thinking=False para respuestas directas.
- La cabeza MTP se dejo como en el modelo original y se entreno sobre el modelo sin editar; la aceptacion de borradores se midio sobre esta build.
- Licencia apache-2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el usuario.
- Los resultados de rendimiento son de una sola maquina (M3 Ultra) y no constituyen una suite de benchmarks completa.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR ml-explore/mlx-lm#2140: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Builds hermanas: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit , https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit , https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
