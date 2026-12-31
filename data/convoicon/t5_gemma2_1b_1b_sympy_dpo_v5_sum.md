# convoicon/t5_gemma2_1b_1b_sympy_dpo_v5_sum

## Resumen
T5Gemma 2 1B-1B SymPy DPO v5 (variante S: Sum-LogP) es un modelo encoder-decoder (`T5Gemma2ForConditionalGeneration`, 26 capas de encoder + 26 de decoder) afinado por `convoicon` a partir de `convoicon/t5_gemma2_1b_1b_sympy`. Su tarea es traducir enunciados matematicos, en ingles o vietnamita, a codigo SymPy ejecutable, cubriendo ocho tareas mecanicas: resolucion de ecuaciones, conversion de LaTeX a SymPy, traduccion de expresiones, problemas en lenguaje natural, depuracion de codigo SymPy, demostracion de identidades, verificacion de soluciones y verificacion paso a paso.

El modelo incorpora 2.115.977.456 parametros y un post-entrenamiento con DPO offline de secuencia a secuencia —con regularizacion RPO/NLL— sobre LoRA (r=16, alfa=32) ya fusionada en los pesos. La justificacion practica del lanzamiento es que, sobre `benchmark_v3.jsonl` (n=592, 490 de ellos mecanicos), supera a la base SFT por +7 problemas y a la variante M por +9, manteniendo un tamaño de pesos de 3,24 GB en `bf16` y una version cuantizada de 1,28 GB (mixta Q4K+Q8_0).

Su relevancia radica en que es un modelo pequeno, bilingue EN/VI, orientado a una tarea estrecha y verificable donde la correccion sintactica y de ejecucion es medible: 99,4% de sintaxis valida y 84,5% de ejecucion correcta en `bf16_fused`. Ademas incluye un motor propio en Rust (`t5gemma2-model`, `t5gemma2-serve`) con soporte CUDA y Metal, y compatibilidad con cifras de decodificacion de 867,9 tokens/s con lotes de 64 en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma2 encoder-decoder (`T5Gemma2ForConditionalGeneration`), 26 capas de encoder y 26 de decoder |
| Parametros totales | 2.115.977.456 |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible (la model card solo especifica `max_new_tokens: 384` en los ejemplos de generacion) |
| Tipos de cuantizacion | `bf16`; `q8_0` calibrado (AWQ); mixto `Q4K` + `Q8_0` |
| Idiomas soportados | Ingles (en) y vietnamita (vi) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | `safetensors` (repo de 4,3 GB; pesos efectivos en `bf16` de 3,24 GB) |

## Arquitectura y entrenamiento
Arquitectura Seq2Seq basada en T5Gemma 2: un encoder y un decoder independientes de 26 capas cada uno, con atencion estandar y sin vision activa en servido (la model card indica servido solo texto con `--no-vision`; el codigo de ejemplo carga `load_vision: false`). Los pesos se distribuyen en `safetensors` en `bfloat16` y se pueden cuantizar a `q8_0`, a Q4K+Q8_0 mixto o mantenerse en `bf16` fusionado.

El entrenamiento consta de dos fases: primero un ajuste supervisado (`convoicon/t5_gemma2_1b_1b_sympy`) y despues un DPO offline de secuencia a secuencia, combinando DPO con regularizacion tipo RPO/NLL, con los hiperparametros `LENGTH_NORMALIZE=False`, beta=0.1, lambda_NLL=0.1, LoRA r=16 y alfa=32 posteriormente fusionada. Se usaron 858 pares de preferencia verificados de "Data v5": 89,5% on-policy, reparto 50,9% vietnamita y 49,1% ingles, sin solapamiento de prompts. El entrenamiento duro 26 pasos y llevo `val_reward_acc` del 45,2% al 71,4% y `val_dpo_loss` de 0,6931 a 0,6698, con `val_sft_loss` de 0,1025 a 0,1050. La denominacion "variante S" corresponde a la agregacion Sum-LogP (suma de log-probabilidades) frente a la variante M, que alcanza 273/592 frente a los 282/592 de esta variante.

## Capacidades
- Generacion de codigo SymPy a partir de enunciados matematicos en ingles y vietnamita.
- Ocho tareas especializadas: `sympy_solve`, `sympy_latex_to_sympy`, `sympy_translate`, `sympy_word_problem`, `sympy_fix`, `sympy_prove_identity`, `sympy_verify_solution` y `sympy_verify_step`.
- Enrutado por tarea y idioma mediante prefijos explicitos del tipo `[task: sympy_solve | lang: en]`.
- Traduccion entre LaTeX y expresiones SymPy, y entre lenguajes de algebra (util en pipelines de conversion de enunciados).
- Depuracion de codigo SymPy generado o aportado por el usuario.
- Verificacion de soluciones y de pasos intermedios de una resolucion.
- Generacion determinista en modo `temperature: 0.0`, adecuada para evaluacion reproducible.
- No incluye vision en servido de texto, ni tool calling, ni modo de razonamiento explicito con etiquetas think, ni capacidades multimodales.

## Casos de uso
- Resolucion automatica de integrales y ecuaciones en plataformas educativas: el modelo recibe el enunciado con prefijo `[task: sympy_solve | lang: en]` o `lang: vi` y devuelve codigo SymPy ejecutable que se lanza en un sandbox con timeout para obtener la respuesta numerica o simbolica.
- Conversion masiva de material docente en LaTeX a codigo ejecutable: la tarea `sympy_latex_to_sympy` permite procesar bancos de ejercicios completos y generar cuadernos interactivos.
- Correccion de codigo en asistentes de matematica: con `sympy_fix` el modelo repara llamadas mal formadas a SymPy (por ejemplo, uso incorrecto de `symbols` o de `solve`), reduciendo el 99,4% de errores de sintaxis a practicamente nulo en la salida final.
- Verificacion automatica de respuestas en evaluacion de estudiantes: `sympy_verify_solution` y `sympy_verify_step` comprueban la validez de una resolucion paso a paso, integrables en un pipeline de calificacion con evaluacion determinista.
- Generacion de demostraciones simbólicas en asistentes de investigacion: `sympy_prove_identity` permite comprobar identidades algebraicas o trigonometricas y devolver el codigo que las demuestra.
- Servicio en produccion de baja latencia con motor Rust: con `t5gemma2-serve` en CUDA y lotes de 64 se alcanzan 867,9 tokens/s y 388 ms de tiempo hasta el primer token, suficiente para APIs de resolucion simbolica con muchas peticiones simultaneas.
- Despliegue en dispositivo o portatil sin GPU dedicada: la combinacion mixta Q4K+Q8_0 ocupa 1,28 GB de pesos y alcanza 77,1 tokens/s en Metal (`bs=1`), lo que permite ejecucion local en Macs con memoria unificada.
- Enrutado bilingue para editores matematicos: el soporte EN/VI cubre mercados academicos de Vietnam y comunidades internacionales con un unico checkpoint de 2,1 mil millones de parametros.

## Benchmarks y rendimiento
Resultados publicados sobre `benchmark_v3.jsonl` (n=592, 490 de ellos mecanicos), con CUDA y lotes de 64:

| Configuracion | Pass@1 (n=592) | Mecanicos (n=490) | Sintaxis / Ejecucion | Pesos en GPU | TTFT | Decodificacion |
|---|---:|---:|---:|---:|---:|---:|
| `1b_sft` (base, `870d6128`) | 275 (46,5%) | 56,1% | 99,0% / 84,3% | 3,24 GB | — | — |
| `bf16_fused` (este modelo) | 282 (47,6%) | 57,6% | 99,4% / 84,5% | 3,24 GB | 388 ms | 867,9 tok/s |
| `q8_0_cal` (AWQ) | 281 (47,5%) | 57,3% | 99,0% / 85,1% | 1,74 GB | 834 ms | 616,9 tok/s |
| `mixed` (Q4K + Q8_0) | 274 (46,3%) | 55,9% | 99,8% / 82,0% | 1,28 GB | 874 ms | 647,8 tok/s |

Rendimiento en Apple Metal con lotes de 1: 37,2 tokens/s en `bf16`, 57,8 tokens/s en `q8_0` y 77,1 tokens/s en `mixed` (con 1,96 GB de VRAM en uso).

Metricas de entrenamiento DPO v5 (26 pasos): `val_reward_acc` 45,2% a 71,4%, `val_dpo_loss` 0,6931 a 0,6698, `val_sft_loss` 0,1025 a 0,1050.

## Requisitos de hardware
- `bf16`: 3,24 GB de pesos; cabe en GPUs consumer de 8 GB o mas (RTX 3070, RTX 4060 Ti, RTX 4090) y, por supuesto, en A100 y H100.
- `q8_0` calibrado (AWQ): 1,74 GB de pesos; RTX 3060 6 GB, RTX 2060 8 GB o GPU integradas con 8 GB de memoria compartida.
- Mixto `Q4K` + `Q8_0`: 1,28 GB de pesos; 1,96 GB de memoria viva en Metal con lotes de 1; cabe en Macs con 8-16 GB de memoria unificada y en GPUs de portatil de 4-6 GB.
- Recomendacion de la model card: `bf16` para CUDA con lotes mayores de 8; `q8_0 --calibrate` o `mixed` para Metal con lotes de 1 y VRAM reducida.
- Opciones de despliegue: motor Rust propio (`t5gemma2-bench`, `t5gemma2-serve`) con `--features cuda` o `--features metal`; Python con `transformers` usando `AutoModelForSeq2SeqLM` y `AutoTokenizer` con `torch_dtype=torch.bfloat16`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 388 ms de TTFT y 867,9 tok/s con lotes de 64 en CUDA con `bf16_fused`; 37,2 a 77,1 tok/s con lotes de 1 en Metal segun la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en `benchmark_v3` | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| T5Gemma 2 1B-1B SymPy DPO v5 Sum (este modelo) | 2,12 B | No disponible | 282/592 (47,6%) | Gemma Terms of Use | Hugging Face |
| T5Gemma 2 1B-1B SymPy DPO v5 M (`4307c957`) | 2,12 B | No disponible | 273/592 | Gemma Terms of Use | Hugging Face |
| T5Gemma 2 1B-1B SymPy `1b_sft` (`870d6128`) | 2,12 B | No disponible | 275/592 (46,5%) | Gemma Terms of Use | Hugging Face |

Otras alternativas genericas de codigo simbolico (por ejemplo, modelos instruct generalistas o modelos de razonamiento matematico) no estan evaluadas en `benchmark_v3.jsonl`, por lo que no hay datos comparables disponibles.

## Limitaciones y advertencias
- El modelo es especializado en tareas SymPy y no esta disenado para generacion abierta: no es un asistente conversacional ni un modelo generalista de matematicas.
- Riesgo de alucinacion relevante en demostraciones y verificaciones: el autor recomienda ejecutar siempre el codigo SymPy generado en un sandbox aislado con timeout (`scripts/sympy_verifier.py`), algo especialmente importante con `sympy_prove_identity`, `sympy_verify_solution` y `sympy_verify_step`, donde un resultado "correcto" puede ser falso si el codigo no se ejecuta.
- El 47,6% de Pass@1 en el benchmark general implica que mas de la mitad de las consultas fallan; es un modelo para un flujo de trabajo con validacion posterior, no para respuesta directa al usuario.
- Cobertura idiomatica limitada a ingles y vietnamita; no hay soporte declarado para castellano.
- La licencia son los Gemma Terms of Use, con las restricciones de uso comercial y de prohibicion de usos peligrosos que impone Google; el uso comercial debe revisarse contra esos terminos.
- No hay datos publicados de longitud de contexto maxima; los ejemplos usan `max_new_tokens: 384` y no se especifica el limite del encoder.
- Las cifras de rendimiento procedural (`input_ids` con prefijos `[task: ... | lang: ...]`) dependen de respetar el formato exacto; prompts fuera de ese esquema probablemente degraden la calidad.
- La cuantizacion mixta baja el Pass@1 a 274/592 (46,3%) frente a los 282/592 en `bf16`, una perdida de 8 problemas que conviene tener en cuenta en entornos low-VRAM.
- No hay evidencia en la informacion disponible de soporte para tool calling, agentes, vision, audio ni etiquetas think.

## Enlaces
- Hugging Face: https://huggingface.co/convoicon/t5_gemma2_1b_1b_sympy_dpo_v5_sum
- Modelo base SFT: https://huggingface.co/convoicon/t5_gemma2_1b_1b_sympy
- Repositorio de codigo y cuadernos: https://github.com/eleluong/t5_gemma2_sympy
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Repositorio de weights (comando de clonado con Git LFS): https://huggingface.co/convoicon/t5_gemma2_1b_1b_sympy_dpo_v5_sum
