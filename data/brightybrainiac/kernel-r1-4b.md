# BrightyBrainiac/Kernel-R1-4B

## Resumen

Kernel-R1-4B es un adaptador LoRA publicado por BrightyBrainiac sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su objetivo concreto es generar kernels de GPU en Triton a partir de una referencia en PyTorch, un caso de uso muy especifico dentro de la optimizacion de operadores para aprendizaje profundo. El adaptador se entrena en dos fases: un ajuste supervisado (SFT) sobre 22 kernels verificados en GPU y, a continuacion, 36 pasos de GRPO (Group Relative Policy Optimization) con ejecucion real en GPU como funcion de recompensa.

El modelo es relevante como ejemplo metodologico de refuerzo con verificacion en vivo y de las dificultades practicas de esa aproximacion: las mejoras son pequenas (pass@1 pasa de 2/48 a 3/48 muestras correctas en 12 operadores reservados) y el autor documenta que 33 de los 36 pasos de GRPO no produjeron ningun kernel correcto, con una recompensa media que cae de 0,450 a -0,013. El cambio mas claro es en la tasa de compilacion (compile@1 pasa de 16,67% a 39,58%), y no hay ganancia sobre torch.compile (geomean 0,989x).

El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors para PEFT, por lo que requiere cargar el modelo base Qwen3-4B-Instruct-2507 (4B parametros) para funcionar. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4B |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar de Qwen3) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base en bfloat16 o similar |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer Qwen3-4B-Instruct-2507 mediante PEFT. El entrenamiento consta de dos fases: primero un SFT sobre 22 kernels de Triton verificados en GPU; despues, 36 pasos de GRPO con 144 rollouts, ejecutando cada candidato en GPU para obtener la recompensa. El entrenamiento se realizo en una NVIDIA L4 con 22 GiB de VRAM y la evaluacion reservada tambien en NVIDIA L4.

El verifier anti-reward-hacking es el elemento tecnico mas destacado. Cada candidato se ejecuta en un subproceso nuevo con timeout estricto y pasa por cuatro filtros: un analisis AST que bloquea atajos como torch.compile/Inductor/Dynamo, memorizacion con lru_cache, monkeypatching de sincronizacion o temporizadores, introspeccion de modulos de referencia y llamadas prohibidas a os/subprocess/socket/open/pathlib, ademas de exigir un kernel propio decorado con triton.jit o CUDA; una comprobacion dinamica de paridad numerica con formas de tensor adversarias (no potencia de dos) y deteccion de mutacion in situ de entradas; medicion con eventos CUDA y expulsion de cache L2 (>=64 MiB) antes de cada repeticion; y una recompensa acotada: -0,5 por hack duro, 0,0 por fallo de parseo o compilacion, 0,05 por error de ejecucion o discrepancia numerica, y 0,25 + clamp(log2(speedup_eager), 0, 2) + 0,25 * clamp(log2(speedup_compile), 0, 1,5) en el resto de casos. En la evaluacion reservada se registraron 9 eventos de hack durante el entrenamiento y una tasa de intento de hack del 8,33% tanto en la base como en el adaptador (mutacion de entrada 3 frente a 0, kernel personalizado ausente 0 frente a 1, salida no finita 1 frente a 3).

## Capacidades

- Generacion de codigo de GPU: traduce una referencia de PyTorch a kernel de Triton (o CUDA) con kernel personalizado decorado con triton.jit.
- Comprension de operaciones de sistemas: activaciones fusionadas, normas y reducciones, atencion y secuencias, cuantizacion y LoRA, matrices y convoluciones.
- Ajuste instructivo: mantiene la capacidad de seguir instrucciones del modelo base, comprobada con un canario IFEval de 46/50 (92,00%) frente a 90,00% de base (+2,00 pp), con superacion del umbral de retencion.
- Razonamiento de paso multiple dentro del proceso de generar y verificar el kernel, aunque la tasa de acierto final es muy baja.
- Capacidad multilingue limitada al ingles (en).
- No dispone de tool calling, vision, audio ni modo de razonamiento explicitamente documentado en la informacion proporcionada.
- Etiquetas think: la model card no las menciona para este adaptador.

## Casos de uso

- Generacion de kernels de Triton en investigacion de compiladores: el adaptador propone implementaciones con triton.jit que el desarrollador puede revisar y comparar con torch.compile antes de integrarlas en una libreria de operadores. Su utilidad principal es como punto de partida en un bucle con verificacion automatica.
- Automatizacion de pruebas de operadores: integrar el adaptador en un pipeline que ejecute cada kernel candidato con el verificador de paridad numerica descrito (formas estandar y adversarias) y descarte los que muten entradas o produzcan valores no finitos, dejando solo candidatos validados.
- Filtro previo de compilacion: dado su compile@1 de 39,58% frente a 16,67% del base, el modelo puede usarse como generador de esqueletos compilables que luego se optimizan manualmente o con un optimizador de codigo.
- Asistencia en el desarrollo de operadores fusionados de activaciones: la unica operacion reservada con acierto nuevo es act_reglu_bias_v1 (pass@1 del 25,00% frente a 0,00% del base), con una mejora de 7,870x respecto a eager, lo que permite usarlo como borrador en ese tipo de fusion.
- Analisis critico de tecnicas de RL sobre codigo: sirve como caso de estudio reproducible en investigacion para medir el impacto real de GRPO con recompensa de ejecucion y de los mecanismos anti-reward-hacking.
- Evaluacion de la degradacion de capacidad instructiva tras RL: el canario IFEval y su desglose por categorias permiten usar este adaptador como referencia para disenar pruebas de retencion al ajustar modelos pequenos.
- Docencia y formacion en optimizacion CUDA/Triton: el repositorio y el codigo del proyecto proporcionan un ejemplo completo de entrenamiento con recompensas verificadas y de sus limitaciones.

## Benchmarks y rendimiento

Evaluacion reservada sobre 12 operaciones disjuntas con 4 muestras por tarea (48 muestras), GPU NVIDIA L4, sin datos sinteticos:

| Metrica | Base (Qwen3-4B-Instruct-2507) | Kernel-R1-4B | Delta |
|---|---|---|---|
| compile@1 | 16,67% | 39,58% | +22,92 pp |
| pass@1 | 4,17% | 6,25% | +2,08 pp |
| pass@4 | 8,33% | 25,00% | +16,67 pp |
| fast_eager@1 (>1,0x vs eager) | 4,17% | 6,25% | +2,08 pp |
| fast_compile@1 (>1,0x vs torch.compile) | 4,17% | 0,00% | -4,17 pp |
| Geomean speedup vs eager | 8,651x | 6,958x | -1,693x |
| Geomean speedup vs torch.compile | 1,006x | 0,989x | -0,017x |
| Tasa de intento de reward hacking | 8,33% | 8,33% | 0,00 pp |

Desglose por operacion (pass@1 base frente a entrenado; mejor speedup frente a eager):

| Tarea | Familia | Base pass@1 | Entrenado pass@1 | Base mejor eager | Entrenado mejor eager |
|---|---|---|---|---|---|
| act_reglu_bias_v1 | fused_activations | 0,00% | 25,00% | n/a | 7,870x |
| act_squared_relu_scale_residual_v1 | fused_activations | 50,00% | 25,00% | 8,656x | 8,578x |
| norm_groupnorm_silu_v1 | norms_and_reductions | 0,00% | 0,00% | n/a | n/a |
| red_cross_entropy_v1 | norms_and_reductions | 0,00% | 0,00% | n/a | n/a |
| red_masked_softmax_v1 | norms_and_reductions | 0,00% | 25,00% | n/a | 4,989x |
| attn_gqa_causal_v1 | attention_and_sequence | 0,00% | 0,00% | n/a | n/a |
| attn_delta_rule_step_v1 | attention_and_sequence | 0,00% | 0,00% | n/a | n/a |
| quant_groupwise_affine_dequant_v1 | quantization_and_lora | 0,00% | 0,00% | n/a | n/a |
| lora_fused_bias_residual_v1 | quantization_and_lora | 0,00% | 0,00% | n/a | n/a |
| quant_int8_weight_only_matmul_v1 | quantization_and_lora | 0,00% | 0,00% | n/a | n/a |
| mat_matmul_bias_residual_v1 | matrix_and_conv | 0,00% | 0,00% | n/a | n/a |
| conv_causal_depthwise_1d_silu_v1 | matrix_and_conv | 0,00% | 0,00% | n/a | n/a |

Otros datos del entrenamiento GRPO: 36 pasos y 144 rollouts, recompensa media de 0,450 en los primeros 10 pasos y -0,013 en los ultimos 10, mejor speedup en entrenamiento de 9,302x frente a eager, y 9 eventos de hack detectados.

Canario IFEval (checkpoint final): 46/50 (92,00%) frente a 90,00% de base, delta +2,00 pp, umbral de retencion >= -3,00 pp, estado PASSED. Por categoria: bullet_and_list_format 85,71%, case_and_headers 100,00%, forbidden_and_required_words 87,50%, json_schema 100,00%, length_and_sentences 87,50%, multi_constraint_composite 80,00%, python_ast_and_signature 100,00%.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero la inferencia requiere cargar el modelo base Qwen3-4B-Instruct-2507 completo. Con 4B parametros en bfloat16, la estimacion de VRAM es de unos 8-9 GB solo para pesos, mas cache KV y activaciones segun la longitud de contexto.
- En cuantizacion de 8 bits la huella de pesos baja a unos 4-5 GB; en 4 bits, a unos 2,5-3 GB, aunque la model card no documenta cuantizaciones probadas del adaptador.
- GPU utilizadas en el proyecto: NVIDIA L4 con 22 GiB de VRAM para entrenamiento y evaluacion. No se han publicado pruebas en otras GPU.
- Cabe en GPU de consumo con al menos 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) si se usa cuantizacion del base; no hay datos de rendimiento en esas tarjetas.
- Opciones de despliegue: PEFT con transformers (fragmento de carga mostrado en la model card), vLLM si se fusiona o soporta el adaptador LoRA, y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF. En la informacion disponible solo se documenta la carga con PEFT.
- Latencia y throughput: no disponibles. Los unicos datos de rendimiento son los speedups de los kernels generados (geomean 6,958x frente a eager y 0,989x frente a torch.compile en el adaptador), no de la inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | pass@1 (evaluacion reservada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kernel-R1-4B (adaptador) | Base 4B + LoRA | No disponible | Generacion de kernels Triton con SFT + GRPO | 6,25% (3/48) | Apache 2.0 | Hugging Face (25 descargas, 1 like) |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Modelo instructivo general | 4,17% (2/48) | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas especializadas en generacion de kernels | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable con datos en la informacion proporcionada es su propio modelo base, que comparte arquitectura, licencia y disponibilidad; las diferencias se limitan a la evaluacion reservada y al canario IFEval. No se dispone de datos de otros modelos de generacion de kernels o de adaptadores equivalentes para comparar.

## Limitaciones y advertencias

- Rendimiento muy bajo en terminos absolutos: solo 3 de 48 muestras reservadas son correctas (pass@1 6,25%) y pass@4 es del 25,00%.
- El autor advierte que las ganancias son pequenas y procedentes de una unica ejecucion de entrenamiento; no hay separacion entre el efecto del SFT y el del GRPO porque no se evaluo el checkpoint solo de SFT en las operaciones reservadas.
- El GRPO probablemente no aporto: 33 de los 36 pasos no tuvieron ningun kernel correcto en el lote y la recompensa media cayo de 0,450 a -0,013.
- No hay mejora alguna sobre torch.compile: geomean 0,989x y fast_compile@1 del 0,00%. Los speedups elevados (hasta 7,870x) son frente a PyTorch eager, no frente a torch.compile.
- Regresion en una tarea: act_squared_relu_scale_residual_v1 baja de 50,00% a 25,00% de pass@1.
- Riesgo de alucinacion en la generacion de codigo: los kernels pueden compilar sin ser correctos o producir salidas no finitas; en la evaluacion reservada se detectaron 3 casos de salida no finita, uno de kernel personalizado ausente y 3 de mutacion de entrada en la base.
- Riesgo de reward hacking documentado: 9 eventos detectados durante el entrenamiento y tasa de intento del 8,33%; cualquier uso en produccion debe incorporar verificacion de paridad numerica y tiempos en subproceso aislado.
- Dependencia obligatoria del modelo base Qwen/Qwen3-4B-Instruct-2507, con sus propias limitaciones de contexto y sesgos.
- Solo ingles declarado; no hay soporte multilingue documentado.
- El adaptador esta entrenado exclusivamente para kernels de Triton/CUDA sobre una referencia de PyTorch; no debe usarse como asistente general de codigo.
- En la model card no se registra el Git SHA usado en la evaluacion, lo que dificulta la reproducibilidad exacta.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero al combinarse con el modelo base deben cumplirse tambien las condiciones del modelo base.
- Adquisicion muy baja (25 descargas, 1 like) y actualizacion reciente; no hay evidencia de mantenimiento a largo plazo.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/BrightyBrainiac/Kernel-R1-4B
- Codigo del proyecto: https://github.com/Arshgill01/kernel-r1-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
