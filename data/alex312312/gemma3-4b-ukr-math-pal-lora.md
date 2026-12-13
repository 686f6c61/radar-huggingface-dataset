# alex312312/gemma3-4b-ukr-math-pal-lora

## Resumen

El modelo `alex312312/gemma3-4b-ukr-math-pal-lora` es un adaptador LoRA (PEFT) sobre `google/gemma-3-4b-it` disenado especificamente para resolver problemas de matematicas de quinto curso del curriculo ucraniano mediante Program-Aided Language (PAL): en lugar de responder en lenguaje natural, el modelo genera codigo Python conciso que se ejecuta en un sandbox restringido y cuyo resultado (impreso con `print()`) constituye la respuesta final. Lo desarrolla el usuario alex312312 en el contexto del curso *AI at UCU 2026* (asignatura 4, `ukrainian-school-math-slm-hw4-ucu-ai-2026`).

El adaptador se aplica exclusivamente al `language_model` del modelo base (proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), dejando intacta la torre de vision. Entrena 29.802.496 parametros sobre 4.329.881.968 totales (0,688%), con rango `r=16`, `lora_alpha=32` y `lora_dropout=0.05`. El modelo base es un transformer multimodal de 4,3B parametros con ventana de contexto de 128K tokens.

Su relevancia es doble: por un lado, demuestra una metodologia de destilacion secuencial (Qwen3-4B genera soluciones PAL verificadas por ejecucion) combinada con datos sinteticos verificados que eliminan los fallos residuales; por otro, alcanza un 99,67% de exactitud en el holdout de validacion (305/306), superando en casi 8 puntos al mejor prompting sobre el modelo base sin ajuste. Es un caso de estudio de como un adaptador pequeno y barato de entrenar (80 minutos en una T4) puede llevar una tarea acotada a un rendimiento casi perfecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3); adaptador LoRA sobre el `language_model` |
| Parametros totales | 4.329.881.968 (modelo base); 29.802.496 entrenables en el adaptador (0,688%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens (heredada de Gemma 3-4B-it; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (la model card solo indica carga en `bfloat16`) |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base `google/gemma-3-4b-it` |
| Configuracion LoRA | `r=16`, `lora_alpha=32`, `lora_dropout=0.05` |
| Tamano del repo | 0,3 GB |
| Libreria | PEFT |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se monta sobre `google/gemma-3-4b-it`, un transformer multimodal de 4,3B parametros. El LoRA se aplica solo a las proyecciones lineales del bloque de lenguaje, sin tocar la torre de vision. El entrenamiento usa perdida de entropia cruzada solo en los tokens de completion (los del prompt se enmascaran con `-100`), 2 epocas, tamano de batch efectivo 16 (`bs=4`, `grad_accum=4`) con length-bucketing, AdamW (`lr=2e-4`, `weight_decay=0.01`), schedule coseno con 6% de warmup, pesos base en `bfloat16` y LoRA en FP32, gradient checkpointing y `seed=42`, sobre 1× NVIDIA Tesla T4 durante unos 80 minutos.

La metodologia de datos es el punto fuerte. Primero se fija un split de validacion estratificado de 5 folds (`Fold 0`, `n=306`, con 18 plantillas de problema no vistas) antes de generar o entrenar nada. Despues, `Qwen/Qwen3-4B` genera soluciones PAL Python solo sobre `train_fold` mediante rejection sampling multipaso, reteniendo unicamente aquellas cuya ejecucion en sandbox coincide con la respuesta canonica (99,6% de cobertura, 28/29 habilidades al 100%). Esto produce 1.215 filas para la version v1. Para la v2 se anaden 320 problemas sinteticos generados programaticamente y verificados por ejecucion, sin solapamiento con train/val/test, dirigidos a los modos de fallo residuales de v1: `U-MASS` (100), `D-MUL10` (90), `F-MIXED` (40), `N-ROUND` (30), `U-LEN` (30), `D-SUB` (20) y `D-ADD` (10). El dataset final de SFT v2 suma 1.535 ejemplos verificados.

## Capacidades

- Generacion de codigo Python para resolver problemas matematicos de quinto curso ucraniano (29 habilidades del curriculo).
- Razonamiento aritmetico y de problemas verbales mediante PAL: el modelo emite un bloque `python` cuyo `print()` final es la respuesta.
- Conversion de unidades (masa, longitud), operaciones con decimales, fracciones mixtas, redondeo y problemas de varios pasos.
- Salida determinista recomendada (`do_sample=False`), lo que facilita la integracion en pipelines de evaluacion.
- Soporte de chat template de Gemma 3 (`apply_chat_template`) con un unico turno de usuario.
- Capacidad multimodal del modelo base no aprovechada por el adaptador (la torre de vision queda intacta y sin ajuste).
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso mas alla del bucle generacion-ejecucion.

## Casos de uso

- Correccion automatica de deberes de matematicas de primaria en Ucrania: el modelo recibe el enunciado y devuelve codigo ejecutable; el sistema ejecuta el codigo en sandbox y compara la salida con la respuesta del alumno, con un 99,67% de exactitud en el holdout.
- Generacion de soluciones verificadas para bancos de ejercicios: dado un enunciado nuevo, el modelo produce codigo Python que imprime la respuesta, lo que permite poblar un banco de soluciones con verificacion automatica por ejecucion.
- Tutoria con feedback basado en calculo: en lugar de una explicacion en lenguaje natural, el sistema puede mostrar el codigo que resuelve el problema, util para ensenar a los alumnos a traducir enunciados a operaciones.
- Evaluacion de modelos pequenos en ucraniano: el adaptador sirve como referencia de techo de rendimiento (0,99906 en el leaderboard publico de Kaggle) para comparar otros SLM en la misma tarea.
- Investigacion en destilacion secuencial: la receta (generacion con Qwen3-4B, rejection sampling verificado por ejecucion, sinteticos dirigidos a fallos) es reutilizable para otras tareas de matematicas escolares en otros idiomas.
- Despliegue en hardware modesto: al ser un adaptador de 0,3 GB sobre un base de 4,3B, puede servirse en una unica T4 o en GPUs consumer con `bfloat16`, lo que abarata el coste por consulta frente a modelos mayores.
- Integracion en pipelines educativos offline: el modelo puede ejecutarse en local (sin API externa) para escuelas con requisitos de privacidad, generando codigo que se ejecuta en un sandbox con timeout.

## Benchmarks y rendimiento

Evaluacion sobre el mismo holdout (`Fold 0`, `n=306`, Exact Match sobre respuestas canonicalizadas):

| Modelo y estrategia | Exactitud Fold 0 | Correctas | Plantillas no vistas (n=18) | Ejecucion de codigo OK | Kaggle Public LB |
|---|---|---|---|---|---|
| `MamayLM-4B` (mejor prompting: `fs_cot`) | 0,8235 | 252/306 | 1,0000 | — | — |
| `Gemma-3-4B` (`zs_pal`) | 0,8105 | 248/306 | 0,8333 | 91,2% | — |
| `Gemma-3-4B` (mejor prompting: `fs_cot`) | 0,9183 | 281/306 | 1,0000 | — | — |
| `Gemma-3-4B` LoRA SFT v1 (1.215 destilados) | 0,9771 | 299/306 | 1,0000 | 100,0% | 0,98876 |
| **`Gemma-3-4B` LoRA SFT v2 (+320 sinteticos)** | **0,9967** | **305/306** | **1,0000** | **100,0%** | **0,99906** |

La version v2 elimina los 7 errores de v1 (5 de `U-MASS`, 2 de `D-MUL10`), mejorando la exactitud en +1,96 puntos sobre v1 y +7,84 sobre el mejor prompting del base. No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en `bfloat16` ocupa aproximadamente 8,6 GB de pesos, mas overhead de activaciones y KV cache; se recomienda al menos 12-16 GB para comodidad. El adaptador anade unos 0,3 GB.
- GPU recomendadas: NVIDIA Tesla T4 (usada en el entrenamiento, 16 GB), RTX 4090 (24 GB), A100 (40/80 GB) o H100 para mayor throughput.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) y en GPUs de 16 GB con `bfloat16`; en GPUs de 12 GB puede requerir cuantizacion del base (no documentada por el autor).
- Precision obligatoria: cargar en `torch.bfloat16`; el autor advierte que `float16` desborda activaciones en capas de Gemma 3 en T4/FP16.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload()` para fusionar el adaptador); no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, aunque al fusionarse el adaptador el resultado es un modelo Gemma 3 estandar potencialmente compatible con esos motores.
- Latencia y throughput: no disponibles. El entrenamiento completo (2 epocas sobre 1.535 ejemplos) tardo unos 80 minutos en una T4; la generacion usa `max_new_tokens=160` y decodificacion greedy, lo que sugiere latencias de pocos segundos por consulta en T4, sin cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud Fold 0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **`gemma3-4b-ukr-math-pal-lora` (este)** | 4,3B base + 29,8M LoRA | 128K | 0,9967 | Gemma Terms | Hugging Face |
| `google/gemma-3-4b-it` (base, `fs_cot`) | 4,3B | 128K | 0,9183 | Gemma Terms | Hugging Face |
| `MamayLM-4B` (`fs_cot`) | 4B aprox. | No disponible | 0,8235 | No disponible | Hugging Face |
| `Qwen/Qwen3-4B` (destilador, no evaluado como solver en la card) | 4B aprox. | No disponible | No disponible | Apache 2.0 (segun modelo base) | Hugging Face |

La comparativa se limita a la tarea concreta de matematicas de quinto curso ucraniano; no hay datos de benchmarks generales que permitan comparar capacidad global con alternativas.

## Limitaciones y advertencias

- Disenado estrictamente para matematicas de quinto curso ucraniano (29 habilidades); fuera de ese dominio el rendimiento no esta caracterizado.
- Genera codigo Python en lugar de explicaciones en lenguaje natural; no es adecuado como tutor conversacional sin una capa adicional.
- El codigo generado debe ejecutarse en un sandbox restringido (imports de stdlib en allowlist como `math`, `fractions`, `decimal`, mas timeout); el ejemplo de la model card usa `exec` con `__builtins__` completo y advierte de que en produccion se use un sandbox.
- Riesgo de alucinacion en enunciados fuera de distribucion o con plantillas no vistas; aunque las 18 plantillas no vistas del holdout se resuelven al 100%, no hay garantia fuera del curriculo.
- Solo soporta ucraniano; no se documenta comportamiento multilingue.
- Licencia Gemma Terms of Use: restricciones para uso comercial y obligaciones de atribucion; revisar los terminos antes de desplegar.
- Requiere cargar el modelo base por separado (4,3B) ademas del adaptador; el repo solo contiene los pesos LoRA.
- Precision `bfloat16` obligatoria; `float16` provoca desbordamiento de activaciones en Gemma 3.
- El autor advierte que la torre de vision no fue ajustada; no debe asumirse capacidad multimodal en esta tarea.
- Solo 13 descargas y 0 likes en el momento de la consulta: ecosistema minimo, sin validacion independiente por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/alex312312/gemma3-4b-ukr-math-pal-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo destilador: https://huggingface.co/Qwen/Qwen3-4B
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Modelo de referencia MamayLM-4B: https://huggingface.co/ (buscar `MamayLM-4B`; URL exacta no disponible en la informacion proporcionada)
- Repositorio del curso *AI at UCU 2026* (Assignment 4): no disponible en la informacion proporcionada
