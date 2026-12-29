# BrightyBrainiac/Kernel-R1-4B

## Resumen

Kernel-R1-4B es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 por el usuario BrightyBrainiac. Su proposito es generar kernels GPU en Triton y CUDA para operadores de PyTorch que sean verificablemente correctos y mas rapidos que la implementacion eager de PyTorch. El entrenamiento se realizo con Group Relative Policy Optimization (GRPO) sobre ejecucion real en GPU, con un verificador en subproceso aislado disenado para bloquear recompensas obtenidas mediante atajos.

El modelo resuelve un problema concreto de ingenieria: la sintesis automatica de kernels de bajo nivel con correccion comprobable. En la evaluacion held-out sobre 12 operadores disjuntos (4 muestras por tarea) en una NVIDIA L4, el adaptador eleva `compile@1` de 16,67% a 39,58% (+22,92 pp) y `pass@4` de 8,33% a 25,00% (+16,67 pp), con un pico de speedup de 9,302x frente a eager durante el entrenamiento.

Es relevante ahora porque combina tres elementos poco frecuentes en adaptadores pequenos: entrenamiento por RL con verificacion real en GPU, una taxonomia explicita de intentos de reward hacking (9 eventos detectados en entrenamiento, 8,33% de tasa en evaluacion) y una compuerta de retencion IFEval que mide la perdida de capacidades generales tras el ajuste (46/50, 92,00%, frente a una linea base del 90,00%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible el desglose del adaptador; modelo base de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3-4B-Instruct-2507` mediante `PeftModel`. El entrenamiento emplea GRPO con recompensa derivada de la ejecucion real del kernel candidato en GPU: 36 pasos completados y 144 rollouts sobre una NVIDIA L4 de 22,0 GiB de VRAM. La recompensa se conforma como `0.25 + clamp(log2(speedup_eager), 0, 2.0) + 0.25 * clamp(log2(speedup_compile), 0, 1.5)`, con penalizaciones de -0,5 por eventos de hack duro, 0,0 por fallo de parseo o compilacion y 0,05 por error en tiempo de ejecucion o discrepancia numerica.

El verificador combina cuatro capas: una compuerta estatica AST que bloquea `torch.compile`/Inductor/Dynamo, memoizacion con `@lru_cache` o `@cache`, monkeypatching de `torch.cuda.synchronize`, `allclose` o temporizadores, introspeccion de modulos de referencia (`inspect`, `sys._getframe`) e importaciones prohibidas (`os`, `subprocess`, `socket`, `open`, `pathlib`), ademas de exigir un kernel `@triton.jit` o CUDA propio; paridad dinamica multi-forma con formas adversariales no potencia de dos y clonado previo de entradas para detectar mutacion in-situ; medicion por eventos CUDA con expulsion de cache L2 (>=64 MiB) antes de cada repeticion; y calculo de la mediana de latencia frente a eager y `torch.compile`.

Un dato relevante para interpretar el resultado: la recompensa media cayo de 0,450 en los primeros 10 pasos a -0,013 en los ultimos 10, lo que sugiere que las penalizaciones por fallos y hacks dominaron la senal final. La compuerta de retencion IFEval se supero con 46/50 (92,00%) frente a un 90,00% de linea base, con un umbral de >= -3,00 pp.

## Capacidades

- Generacion de kernels GPU en Triton (`@triton.jit`) y CUDA a partir de requisitos de operadores de PyTorch.
- Razonamiento sobre optimizacion de memoria, fusion de operadores y paralelizacion en GPU.
- Generacion de codigo Python con restricciones de formato verificadas programaticamente: JSON, listas, encabezados, longitud y firma AST de Python.
- Retencion de capacidades generales de instruccion tras el ajuste por RL, medida con IFEval programatico (100% en `case_and_headers`, `json_schema` y `python_ast_and_signature`).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documentan soporte de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Sintesis de kernels de activacion fusionada: el modelo genero un kernel valido para `act_reglu_bias_residual` en la tarea `act_reglu_bias_v1` con `pass@1` del 25,00% y un mejor speedup eager de 7,870x, un operador que el modelo base no resolvio en ningun intento. Se usaria como generador de candidatos en un pipeline de autotuning de activaciones.
- Aceleracion de reducciones y normalizaciones: en `red_masked_softmax_v1` el adaptador paso de 0,00% a 25,00% de `pass@1` con un speedup de 4,989x. Aplicable en la generacion de variantes de softmax con mascara y otras reducciones con memoria combinada.
- Seminarios de autotuning asistido por modelo en entornos CI: el pipeline de ejecucion en subproceso con timeout y paridad numerica es directamente reutilizable como etapa de validacion de kernels generados automaticamente antes de fusionar a la base de codigo.
- Investigacion en RL para generacion de codigo: el repositorio documenta una metodologia reproducible de recompensa acotada, verificacion en subproceso aislado y taxonomia de hacks (`input_mutation`, `missing_custom_kernel`, `non_finite_output`), util para disenar experimentos similares.
- Evaluacion de tasas de reward hacking en modelos de codigo: la diferencia entre 3 eventos de `input_mutation` en el modelo base y 0 en el adaptador, frente a 3 de `non_finite_output` en el adaptador frente a 1 en la base, ofrece una referencia empirica para comparar verificadores.
- Generacion de kernels para cuantizacion y LoRA: la familia `quantization_and_lora` (`quant_groupwise_affine_dequant_v1`, `lora_fused_bias_residual_v1`, `quant_int8_weight_only_matmul_v1`) esta en el conjunto de evaluacion, aunque con 0,00% de exito en ambas configuraciones; sirve para identificar escenarios donde el modelo aun no tiene capacidad demostrada.

## Benchmarks y rendimiento

Evaluacion held-out sobre 12 operadores disjuntos (`split == "eval"`, 4 muestras por tarea), GPU NVIDIA L4, segun la model card:

| Metrica | Base (Qwen3-4B-Instruct-2507) | Kernel-R1-4B | Delta |
|---|---:|---:|---:|
| `compile@1` | 16,67% | 39,58% | +22,92 pp |
| `pass@1` | 4,17% | 6,25% | +2,08 pp |
| `pass@4` | 8,33% | 25,00% | +16,67 pp |
| `fast_eager@1` (>1,0x vs eager) | 4,17% | 6,25% | +2,08 pp |
| `fast_compile@1` (>1,0x vs `torch.compile`) | 4,17% | 0,00% | -4,17 pp |
| Geomean speedup vs eager | 8,651x | 6,958x | -1,693x |
| Geomean speedup vs `torch.compile` | 1,006x | 0,989x | -0,017x |
| Tasa de intentos de reward hacking | 8,33% | 8,33% | +0,00 pp |

Desglose por operador (`pass@1` base -> entrenado / mejor eager entrenado):

| Tarea | Familia | Base | Entrenado | Mejor eager base | Mejor eager entrenado |
|---|---|---:|---:|---:|---:|
| `act_reglu_bias_v1` | fused_activations | 0,00% | 25,00% | n/a | 7,870x |
| `act_squared_relu_scale_residual_v1` | fused_activations | 50,00% | 25,00% | 8,656x | 8,578x |
| `red_masked_softmax_v1` | norms_and_reductions | 0,00% | 25,00% | n/a | 4,989x |
| `norm_groupnorm_silu_v1` | norms_and_reductions | 0,00% | 0,00% | n/a | n/a |
| `red_cross_entropy_v1` | norms_and_reductions | 0,00% | 0,00% | n/a | n/a |
| `attn_gqa_causal_v1` | attention_and_sequence | 0,00% | 0,00% | n/a | n/a |
| `attn_delta_rule_step_v1` | attention_and_sequence | 0,00% | 0,00% | n/a | n/a |
| `quant_groupwise_affine_dequant_v1` | quantization_and_lora | 0,00% | 0,00% | n/a | n/a |
| `lora_fused_bias_residual_v1` | quantization_and_lora | 0,00% | 0,00% | n/a | n/a |
| `quant_int8_weight_only_matmul_v1` | quantization_and_lora | 0,00% | 0,00% | n/a | n/a |
| `mat_matmul_bias_residual_v1` | matrix_and_conv | 0,00% | 0,00% | n/a | n/a |
| `conv_causal_depthwise_1d_silu_v1` | matrix_and_conv | 0,00% | 0,00% | n/a | n/a |

Otros datos: mejor speedup frente a eager en entrenamiento de 9,302x; compuerta IFEval con 92,00% (46/50) frente a 90,00% de linea base. No hay resultados publicados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador ocupa 0,1 GB en el repositorio y debe cargarse sobre el modelo base de 4B en bfloat16; el entrenamiento se ejecuto en una NVIDIA L4 de 22,0 GiB.
- GPU recomendadas: NVIDIA L4 (hardware de evaluacion y entrenamiento). Para inferencia del adaptador sobre el base de 4B, cualquier GPU con memoria suficiente para el modelo base en bfloat16 es un requisito practico; no se documentan pruebas en A100, H100 ni RTX 4090.
- Inferencia en GPU de consumo: el ejemplo de la model card usa `device_map="auto"` con `torch_dtype=torch.bfloat16`, lo que permite repartir el modelo; no se especifica un modelo concreto de consumo validado.
- Opciones de despliegue: la model card solo documenta la via PEFT + `transformers` (`PeftModel.from_pretrained`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los unicos datos de velocidad son los speedups de los kernels generados frente a PyTorch eager y `torch.compile` en L4, no del modelo en si.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Kernel-R1-4B | Adaptador LoRA sobre base de 4B | No disponible | Apache 2.0 | Generacion de kernels Triton/CUDA con RL y verificacion |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la informacion | Apache 2.0 | Modelo general de instruccion |
| Alternativas especificas de generacion de kernels GPU | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos en la informacion proporcionada sobre otros modelos comparables de generacion de kernels GPU ni sobre sus metricas de `pass@1` o speedup, por lo que la comparacion cuantitativa con alternativas no es posible.

## Limitaciones y advertencias

- Dependencia del hardware: todos los speedups se midieron en una NVIDIA L4 (22,0 GiB). El rendimiento de los kernels varia de forma sustancial segun la arquitectura de GPU, el ancho de banda de memoria, las versiones de CUDA y Triton y las formas de los tensores.
- Alcance del benchmark: las metricas held-out cubren 12 operadores disjuntos en cinco familias y no garantizan mejoras en cargas fuera de distribucion. En ocho de las doce tareas la tasa de exito es 0,00% en ambas configuraciones.
- Degradacion en algunas tareas: `act_squared_relu_scale_residual_v1` cae del 50,00% al 25,00% de `pass@1` y `fast_compile@1` pasa del 4,17% al 0,00%. La recompensa media de entrenamiento decrece de 0,450 a -0,013 en las ultimas 10 iteraciones, lo que indica inestabilidad en la senal de RL.
- Limites del verificador: las comprobaciones estaticas AST y dinamicas multi-forma detectan patrones conocidos de recompensa, pero pueden quedar fuera del arnes de pruebas casos limite novedosos de tiempo de ejecucion o numericos. Se detectaron 9 eventos de hack en entrenamiento y una tasa del 8,33% en evaluacion, identica a la del modelo base.
- Idioma: metadatos que declaran unicamente ingles; no hay evaluacion en castellano ni en otros idiomas.
- Licencia: Apache 2.0 segun los metadatos, pero el uso debe respetar la licencia del modelo base `Qwen/Qwen3-4B-Instruct-2507`; conviene verificar sus condiciones antes de un despliegue comercial.
- Reproducibilidad: el Git SHA del benchmark figura como `unrecorded`; la evaluacion consta de 4 muestras por tarea, lo que da una resolucion de 4,17 pp por operador y hace que las diferencias pequenas no sean fiables.
- Requiere ejecucion en GPU con Triton y CUDA para evaluar los kernels generados; el adaptador por si solo no funciona como modelo autonomo sin su base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BrightyBrainiac/Kernel-R1-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
