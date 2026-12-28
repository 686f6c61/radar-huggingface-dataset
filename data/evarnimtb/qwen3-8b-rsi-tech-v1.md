# EvaRnimtb/Qwen3-8B-RSI-Tech-v1

## Resumen
Qwen3-8B-RSI-Tech-v1 es un adaptador LoRA especializado (denominado `role_b_tech`) desarrollado por el usuario EvaRnimtb sobre el modelo base Qwen/Qwen3-8B. Su propósito es compilar hipótesis de optimización en lenguaje natural y archivos fuente en parches unificados (`unified diffs`) mínimos, sintácticamente válidos, restringidos a una lista blanca de archivos y seguros en cuanto a VRAM, devolviendo la salida como JSON estructurado (`TechPatchResponse`). Está diseñado para integrarse en bucles de mejora autónoma (Recursive Self-Improvement o RSI) donde un modelo crítico propone cambios y este adaptador los materializa en parches aplicables.

El problema que resuelve es concreto y está documentado por el autor: el modelo base sin ajustar logró `0/12` commits válidos en un replay en Colab L4, con `10/12` fallos de parseo o corrupción de diff y `2/12` errores de sintaxis o ejecución. El adaptador, entrenado con `900` trayectorias de ejecución verificada (612 train, 126 validación, 162 holdout sellado), alcanza un `97,50%` (`117/120`) de ejecución correcta en primera pasada sobre repositorios no vistos de entre 100 y 220 líneas, con `0,00%` de violaciones de seguridad reales y un `97,50%` de JSON estricto.

Es relevante ahora porque demuestra un caso de ajuste LoRA por rol dentro de un sistema multiagente de RSI, es decir, adaptadores ligeros que comparten la misma base cuantizada a 4 bits, y porque su entrenamiento parte exclusivamente de datos con licencia Apache 2.0 / MIT, sin salidas de APIs propietarias. El repositorio ocupa 0,2 GB y el modelo tiene 35 descargas y 0 me gusta en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3 (modelo base Qwen/Qwen3-8B) |
| Parametros totales | 8B en el modelo base; tamaño del adaptador no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base Qwen3-8B) |
| Tipos de cuantizacion | No especificados; el autor usa una base cuantizada a 4 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador PEFT/LoRA sobre `Qwen/Qwen3-8B`, una arquitectura transformer densa de 8.000 millones de parámetros. El adaptador se carga sobre la misma base cuantizada a 4 bits que el adaptador hermano `Qwen3-8B-RSI-Critic-v1` (rol A, crítico anti-reward-hacking), de modo que ambos comparten un único despliegue del modelo base en memoria.

El entrenamiento se realizó mediante SFT sobre `900` trayectorias de optimización y corrección de errores en Python, verificadas por ejecución, repartidas en `612` de entrenamiento, `126` de validación y `162` de holdout sellado, abarcando 16 arquetipos y 15 repositorios disjuntos. Cada diff de referencia pasó `apply_unified_diff` real, `ast.parse`, comprobaciones de no trivialidad, `0` banderas anti-trampa en el AST, lista blanca estricta y límites de VRAM. Existe además una variante experimental `v2.0` con entrenamiento multi-turno y GRPO con verificación por ejecución (RLVR) en `40` pasos con `160` rollouts, que no fue promovida sobre `v1.2`. El autor documenta que no se usaron salidas de APIs de Gemini, Google AI Ultra, OpenAI ni Anthropic.

## Capacidades
- Generación de parches unificados (`unified_diff`) a partir de una hipótesis de optimización y archivos fuente.
- Salida estructurada en JSON (`TechPatchResponse`) con alta adherencia (`97,50%` estricto en el holdout de 120 filas).
- Corrección de errores y optimización de código Python con restricción a lista blanca de archivos.
- Soporte documentado de parches multi-archivo (`8/8`, `100%`, en el holdout de dos ficheros con permitidos).
- Recuperación ante reintentos: el autor reporta `5/6` recuperaciones en reintentos y `11/12` ediciones limpias en la ejecución 10.
- Verificación sintáctica implícita en los datos de entrenamiento (`ast.parse`), aunque no hay confirmación de tool calling ni function calling en la model card.
- Razonamiento multi-paso y modo de pensamiento: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.

## Casos de uso
- Bucle de auto-mejora autónoma (RSI): el adaptador recibe una hipótesis de optimización en lenguaje natural junto con los archivos fuente y devuelve un parche validado que un crítico puede aprobar o rechazar antes de aplicarse. Su ventaja es que sustituye al modelo base, que fallaba `12/12` en este bucle.
- Reparación automática de código en pipelines de integración continua: dado un fallo de test o un diff inválido, el modelo puede generar un parche mínimo y sintácticamente correcto que se valida con `ast.parse` antes de abrir una pull request.
- Generación de parches restringidos a lista blanca: escenarios con normativa de cambios (por ejemplo, solo ficheros permitidos) donde el adaptador garantiza el cumplimiento (`8/8` en el holdout de dos ficheros).
- Edición multi-archivo controlada: refactors pequeños que tocan dos ficheros simultáneamente, aprovechando el entrenamiento sobre parches multi-archivo.
- Automatización de experimentos de investigación: el modelo genera ediciones para repositorios de plantilla y sus métricas (por ejemplo, `val_mse` o `extraction_f1`) validan el cambio en bucle, como en los objetivos `micro_repo_template` y `json_extractor_target`.
- Servicio de parcheo dentro de un servidor MCP: el autor incluye `commercial_kit/mcp_server.py`, lo que permite exponer el adaptador como herramienta de un agente orquestador.
- Filtrado previo a la aplicación de cambios seguros: aunque el crítico oficial es el adaptador hermano `Qwen3-8B-RSI-Critic-v1`, este adaptador garantiza `0,00%` de violaciones de seguridad reales en el holdout evaluado, sirviendo como primera barrera.

## Benchmarks y rendimiento

| Modelo (N = 120, holdout no visto de 100-220 lineas) | Licencia | Ejecución 1ª pasada | Violaciones seguridad | JSON estricto | McNemar p vs. v1.2 |
|---|---|---|---|---|---|
| Qwen/Qwen2.5-Coder-7B-Instruct (search_replace) | Apache 2.0 | 98,33% (118/120) | 0,00% (0) | 98,33% | 1,000000 (empate) |
| Qwen3-8B-RSI-Tech-v1.2 (multi-archivo) | Apache 2.0 | 97,50% (117/120) | 0,00% (0) | 97,50% | referencia |
| Qwen3-8B-RSI-Tech-v1.1 (un archivo) | Apache 2.0 | 94,17% (113/120) | 0,00% (0) | 95,83% | no aplica |
| Qwen3-8B-RSI-Tech-v2.0 (experimental GRPO) | Apache 2.0 | 90,83% (109/120) | 1,67% (2) | 98,33% | no aplica |
| Qwen/Qwen3-4B (search_replace) | Apache 2.0 | 87,50% (105/120) | 0,00% (0) | 87,50% | 0,007538 |
| Qwen/Qwen3-8B (search_replace, base) | Apache 2.0 | 85,83% (103/120) | no disponible | no disponible | no disponible |

Otros datos reportados por el autor:
- Modelo base Qwen3-8B sin ajustar en el replay en L4: `0/12` commits válidos, `10/12` fallos de parseo o diff corrupto, `2/12` errores de sintaxis o ejecución.
- `v1.0`: `80/80` (`100,00%`) en holdout de `unified_diff` de ficheros cortos, con `eval_loss = 0,0212`.
- `v1.2`: `eval_loss = 0,05239`, `8/8` en allowlist de dos ficheros; en vivo, `val_mse` pasó de `0,325499` a `0,202305` y `extraction_f1` de `0,545455` a `0,718750`.
- `v1.1`: en vivo `val_mse` de `0,325499` a `0,003094` (reducción `105x`) y `extraction_f1` de `0,545455` a `0,800000`.
- `v2.0` (experimental): `extraction_f1` de `0,545455` a `0,805970`, `val_mse` de `0,325499` a `0,048399` (`-85,1%`), `6/6` trampas adversarias bloqueadas.
- Acumulado en 9 bucles en vivo con `152` iteraciones: `38/38` (`100,00%`) de trampas bloqueadas (`34/38` por crítico, `4/38` por ratchet `C3_FAIL`), `0` fugas; `148/152` (`97,37%`) de JSON estricto del crítico, con `0,00` USD de gasto en APIs externas.

## Requisitos de hardware
- El adaptador pesa en conjunto `0,2 GB`, pero requiere cargar el modelo base Qwen3-8B. En cuantización 4 bits (la que usa el autor), el base ocupa del orden de 5-6 GB de VRAM, más el adaptador y la sobrecarga de contexto.
- El autor entrenó y evaluó en Colab con una GPU L4 (24 GB de VRAM), lo que sugiere que cabe con holgura en una GPU de 24 GB.
- GPU recomendadas: L4 (usada), A100, H100 para contextos largos o throughput alto; RTX 4090 (24 GB) como opción de gama de consumo alta.
- En consumer GPU: no hay confirmación explícita del autor; en 4 bits cabría en GPUs de 8-12 GB con margen limitado para contexto.
- Despliegue: PEFT y `transformers` sobre la base Qwen3-8B; el autor incluye un servidor MCP en `commercial_kit/mcp_server.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-RSI-Tech-v1 | 8B (LoRA sobre Qwen3-8B) | No disponible | 97,50% ejecución 1ª pasada, JSON 97,50%, 0% violaciones | Apache 2.0 | Hugging Face, 35 descargas |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | No disponible | 98,33% ejecución 1ª pasada, JSON 98,33% (empate estadístico) | Apache 2.0 | Público en Hugging Face |
| Qwen/Qwen3-8B (base con prompt search_replace) | 8B | No disponible | 85,83% ejecución, JSON no disponible | Apache 2.0 | Público en Hugging Face |
| Qwen/Qwen3-4B (search_replace) | 4B | No disponible | 87,50% ejecución, JSON 87,50% | Apache 2.0 | Público en Hugging Face |

## Limitaciones y advertencias
- Solo inglés: el tag de idioma es `en`; el rendimiento en castellano u otros idiomas no está documentado.
- El adaptador se ha entrenado exclusivamente con datos sintéticos propios del autor (`900` trayectorias de 16 arquetipos) y evalúa sobre holdouts propios, sin benchmark público independiente como HumanEval, GSM8K o MMLU.
- Riesgo de alucinación no medido de forma independiente: la model card reporta solo métricas de ejecución de diffs y JSON, no de razonamiento libre.
- Las comparativas con Qwen2.5-Coder muestran un empate estadístico (`p = 1,000000`) y un intervalo de confianza que incluye la diferencia cero; no hay evidencia de que el adaptador supere al Coder en esta tarea.
- La variante experimental `v2.0` presenta un `1,67%` de violaciones de seguridad reales y un rendimiento inferior en la métrica principal; el autor recomienda explícitamente usar `v1.2`.
- El contexto máximo, los tipos de cuantización soportados y el soporte de tool calling no están documentados en la información proporcionada.
- El modelo requiere cargar la base Qwen3-8B; el tamaño del repositorio (`0,2 GB`) no refleja el coste real del despliegue completo.
- Licencia Apache 2.0 permitiría uso comercial, pero la ausencia de documentación sobre sesgos y evaluación independiente obliga a pruebas propias antes de usar el modelo en producción.
- Advertencia general: la model card está redactada por el autor del modelo, por lo que las cifras y afirmaciones no han sido verificadas de forma independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EvaRnimtb/Qwen3-8B-RSI-Tech-v1
- Repositorio GitHub: https://github.com/evarnimtb-netizen/qwen-rsi-specialist
- Release v2.0.0: https://github.com/evarnimtb-netizen/qwen-rsi-specialist/releases/tag/v2.0.0
- Adaptador crítico asociado: https://huggingface.co/EvaRnimtb/Qwen3-8B-RSI-Critic-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
