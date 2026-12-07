# Myric/Qwen4-35B-A3B-APEX-GGUF

## Resumen

Qwen4-35B-A3B-APEX-GGUF es una cuantizacion GGUF de Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros con 3.000 millones activos por token, desarrollado por Qwen y cuantizado por el usuario Myric con llama.cpp. El artefacto se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse en `llama-server` estandar sin modificaciones de codigo. El modelo base emplea 256 expertos enrutados con top-8, una cabeza MTP (multi-token prediction) de una capa y una estructura propia de Qwen4 basada en embeddings por capa y token (PLE) y n-gram.

La relevancia de esta ficha es doble. Por un lado, documenta una receta de cuantizacion "APEX" que asigna tipos por bandas de profundidad (Q6_K en las bandas de expertos de borde, Q3_K en la banda central, Q8_0 en expertos compartidos, F32 en coeficientes SSM y Q4_0 en la tabla n-gram/PLE), alcanzando 4,95 bits por peso segun la contabilidad de llama.cpp. Por otro, el autor declara explicitamente que el artefacto esta en estado "staged, validation pending": el gate agentico de 42 tareas se ha superado, pero las comprobaciones de perplejidad, divergencia KL y acuerdo de top-token no se han ejecutado.

Un detalle critico para interpretar las cifras: el archivo GGUF contiene 56.823.261.843 parametros, no 35.000 millones, porque la tabla n-gram/PLE de 20.500 millones de parametros reside en el archivo aunque se lee de forma perezosa y no computa en la activacion. El repositorio ocupa 0,4 GB y el GGUF de 34,90 GB aun no se ha subido al momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados (top-8), cabeza MTP de 1 capa, estructura PLE y n-gram, coeficientes SSM |
| Parametros totales | 56.823.261.843 en el GGUF (35 B declarados por el autor del modelo base, incluyendo 20 B de embeddings n-gram y 2 B de MTP) |
| Parametros activos | 3 B por token |
| Longitud de contexto | 262.144 tokens (configurado como `-c 262144` en la validacion) |
| Tipos de cuantizacion | APEX 5bpw (4,95 bpw efectivos): Q6_K, Q8_0, Q3_K, Q4_K, Q4_0, F32; hermanos no publicados: Q8_0 (8,51 bpw) y BF16 (16,01 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo `Qwen4-35B-A3B-APEX-5bpw.gguf`, no subido aun) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados y activacion top-8, lo que da 3.000 millones de parametros activos sobre un total declarado de 35.000 millones. Incorpora ademas una cabeza MTP de una capa, pensada para decodificacion especulativa, y una estructura PLE (per-layer-token-embedding) junto con una tabla n-gram de 20.500 millones de parametros que se lee de forma perezosa y no participa en el computo activo. El autor menciona tambien coeficientes recurrentes/SSM (92 tensores, 106,43 millones de parametros) fijados a F32 en la receta de cuantizacion.

La informacion proporcionada no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La cuantizacion se realizo con llama.cpp (commit `b3faf79e8`) usando un imatrix ponderado por codigo (`laguna_calib_codeweighted.txt`, 271 chunks de 512, 633 entradas) y una receta de 574 entradas generada por `make_recipe.py`. La asignacion es estructural por bandas de profundidad, no por sensibilidad medida por tensor: los expertos de las bandas de borde van en Q6_K (30 tensores, 8,1 B), los de la banda cercana en Q6_K (30 tensores, 8,1 B), los de la banda central en Q3_K (60 tensores, 16,1 B), los expertos compartidos en Q8_0, la tabla n-gram/PLE en Q4_0 y el resto en Q4_K o F32. Dos tensores (`blk.1.ple_key.weight` y `blk.1.ple_value.weight`, 21,0 M de parametros) quedan sin clasificar y heredan el ftype base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con muestreo recomendado por el autor del modelo base: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`.
- Ejecucion de tareas agenticas multi-paso: el gate OpenCode de 42 tareas (25 generales, 5 dificiles, 9 frontier, 3 tier4a) se completo con 253/253 tests superados y cero truncamientos.
- Soporte de tool calling y function calling a traves de `llama-server` con `--jinja` y plantilla de chat integrada.
- Contexto largo de hasta 262.144 tokens, con un pico observado de 22.854 tokens durante la validacion.
- Decodificacion especulativa mediante la cabeza MTP del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Agentes de codigo autonomos: el modelo ha superado un conjunto de 42 tareas agenticas con 253 tests, incluyendo tareas frontier de varias horas, lo que lo hace adecuado para pipelines de edicion de codigo con tool calling y contexto de repositorio largo.
- Asistente de terminal o IDE con contexto de proyecto: la ventana de 262.144 tokens permite cargar arboles de codigo completos y mantener trazas de herramientas sin truncar, segun el pico observado de 22.854 tokens en la validacion.
- Razonamiento multi-paso con modo thinking: el muestreo recomendado (`temp 1.0`, `top_p 0.95`, `top_k 20`) y el modo `reasoning=on/high` usado en el benchmark apuntan a tareas de planificacion y resolucion de problemas que requieren cadenas de pensamiento largas.
- Despliegue en una sola GPU de consumo o estacion de trabajo: con 34,90 GB en disco y un footprint proyectado de unos 29 GB de memoria unificada con KV en f16 a contexto completo, encaja en hardware tipo GB10 y en GPUs con 32 GB o mas.
- Servicio de generacion de texto autoalojado: `llama-server` estandar con `--parallel 1` y KV en f16 ofrece un punto de partida reproducible para APIs internas.
- Evaluacion comparativa de recetas de cuantizacion: la receta de 574 entradas, el imatrix y los logs de construccion permiten reproducir y auditar la asignacion por bandas frente a otras estrategias.
- Prototipado de agentes con contexto muy largo: la combinacion de MoE con 3 B activos y 262.144 tokens reduce el coste por token frente a modelos densos de tamano equivalente.

## Benchmarks y rendimiento

Los unicos datos publicados son los del gate agentico OpenCode ejecutado sobre GB10 con `-c 262144`, KV en f16 y un solo slot. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

| Suite | Tareas | Tests | Tiempo (s) | Tokens de salida |
|---|---:|---:|---:|---:|
| General | 25/25 | 25/25 | 942 | 39.475 |
| Hard | 5/5 | 59/59 | 444 | 20.465 |
| Frontier | 9/9 | 142/142 | 2.530 | 100.293 |
| Tier4a | 3/3 | 27/27 | 81 | 2.508 |
| **Total** | **42/42** | **253/253** | **3.996** | **162.741** |

Metricas del arnes para esa ejecucion: prefill de 1.426,6 tok/s y decode de 52,8 tok/s (incluyendo tiempo de tool calls, no es una medida de `llama-bench`). Puntuacion media de 1,00 en todas las suites, 158.080 tokens de entrada y 162.741 de salida, cero truncamientos y cero desbordamientos de contexto. La suite frontier se reanudo tras una terminacion externa en el minuto 61 y las 5 tareas restantes se reejecutaron con exito. No se ejecutaron perplejidad, divergencia KL frente a logits BF16 ni acuerdo de top-token.

## Requisitos de hardware

- VRAM estimada: el GGUF pesa 34,90 GB en disco; el autor proyecta unos 29 GB de memoria unificada para pesos mas KV en f16 a contexto completo en GB10.
- GPU recomendadas: GB10 (hardware de la validacion), A100 80 GB, H100, RTX 4090 (24 GB, insuficiente para el archivo completo a contexto largo) y GPUs profesionales con 32 GB o mas.
- Cabe en GPU de consumo: solo en modelos con 32 GB o mas (por ejemplo RTX 5090 o variantes de 32 GB); en 24 GB requeriria offload parcial a CPU o contextos mas cortos.
- Opciones de despliegue: `llama-server` de llama.cpp (commit `74e7f4465`, modelo `qwen4`), con `-ngl 999 -fa on -c 262143 --jinja --parallel 1`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: prefill de 1.426,6 tok/s y decode de 52,8 tok/s medidos dentro del arnes en GB10, incluyendo tiempo de tool calls.
- KV cache: f16 a 262.144 tokens; el autor advierte que sustituir el muestreo recomendado cambia los resultados de forma material.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-APEX-GGUF (este) | 35 B declarados (56,8 B en GGUF) | 3 B | 262.144 | Apache 2.0 | Staged, validacion pendiente |
| Qwen4-35B-A3B (base) | 35 B | 3 B | no disponible | Apache 2.0 | Publicado por Qwen |
| Qwen4-35B-A3B-Q8_0 (hermano) | 35 B | 3 B | no disponible | Apache 2.0 | No publicado con esta ficha |
| Qwen4-35B-A3B BF16 (hermano) | 35 B | 3 B | no disponible | Apache 2.0 | No publicado con esta ficha |

No se dispone de datos de benchmarks comparativos frente a otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto no publicado: el GGUF de 34,90 GB no esta subido al repositorio; el repo solo contiene receta, imatrix, scripts y logs (0,4 GB).
- Validacion incompleta: perplejidad, divergencia KL frente a BF16 y acuerdo de top-token no se han ejecutado. El autor pide tratar el artefacto como no publicado y no emitir juicios de calidad.
- Asignacion estructural, no por sensibilidad medida: las bandas de profundidad no reflejan la sensibilidad real por tensor, lo que puede degradar capas concretas de forma no detectada.
- Dos tensores sin clasificar (`blk.1.ple_key.weight`, `blk.1.ple_value.weight`, 21,0 M de parametros) heredan el ftype base y se facturan a ancho en disco.
- Discrepancia de conteo de parametros: 35 B declarados frente a 56,8 B reales en el GGUF por la tabla n-gram/PLE residente; cualquier cifra de bpw debe acompanarse del denominador usado.
- Muestreo sensible: el autor advierte que sustituir la configuracion recomendada cambia los resultados de forma material; usar otra configuracion invalida la comparacion con el benchmark.
- Benchmarks limitados a un unico arnes agentico en GB10 con un solo slot; no hay MMLU, HumanEval ni GSM8K.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el estado de validacion pendiente desaconseja produccion sin verificacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Myric/Qwen4-35B-A3B-APEX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
