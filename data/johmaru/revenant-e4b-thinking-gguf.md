# johmaru/revenant-e4b-thinking-GGUF

## Resumen
Revenant-E4B-Thinking es un modelo de lenguaje especializado en descompilación de código ensamblador x86-64 a C11 limpio y verificado. Lo desarrolla johmaru como parte de la White Circle Halo Competition (pista ft-gemma y pista modal), y parte del checkpoint base google/gemma-4-E4B-it. La ficha que nos ocupa es la cuantización GGUF Q8_0 del checkpoint original en BF16, publicada para su uso con llama.cpp, Ollama y otros frontends compatibles.

El modelo resuelve un problema muy concreto: reconstruir código C11 sin warnings y con ejecución verificada a partir de ensamblador x86-64 System V sin símbolos (-O1/-O2/-O3) emparejado con pseudo-C de Ghidra en modo headless. Para ello se entrenó con GRPO on-policy offline en modo Thinking-ON y se fusionó el LoRA resultante mediante una técnica propietaria de GPTQ paralelo en BF16 que preserva actualizaciones sub-ULP que la fusión estándar descarta.

Con 7.518.069.290 parámetros totales y una ventana de contexto de 131.072 tokens (aunque la evaluación oficial se realizó con 24.576), es relevante para equipos de ingeniería inversa, análisis de malware y auditoría de binarios que necesiten automatizar la recuperación de código fuente legible. La licencia es la de Gemma, con las restricciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B-it), con modo thinking; arquitectura GGUF `gemma4` |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (evaluación oficial con 24.576) |
| Tipos de cuantizacion | Q8_0 (8 bits); el checkpoint original en BF16 y GPTQ-merged BF16 |
| Idiomas soportados | en, code |
| Licencia | Gemma (license: other, license_name: gemma) |
| Formato de pesos | GGUF (archivo `revenant-e4b-thinking-Q8_0.gguf`, 8,00 GB / 7,45 GiB) |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-E4B-it, un transformer decoder-only de la familia Gemma 4. Sobre esa base se aplicó un post-entrenamiento con GRPO on-policy offline en modo Thinking-ON (variante `v4.5-curated`), usando el dataset johmaru/gemma-decompile-halo: 529 grupos de entrenamiento y 68 de test (2.864 y 373 trayectorias expandidas respectivamente), con 0 fugas de holdout en las 96 funciones de evaluación. Los grupos se componen de 410 grupos Gate-1 K=6 mixtos on-policy, 57 grupos duros curados con K=16 (pass >= 2/16 y traza limpia <= 6.000 tokens, filtrando 297 tareas ruidosas) y 62 anclas de retención KL de longitud mediana con K=1.

Los hiperparámetros reportados incluyen `loss_type: grpo`, `advantage_method: z_norm`, `kl_beta: 0.05`, `min_log_prob: -1.8`, `learning_rate: 1.0e-5`, `lora_r: 64`, `lora_alpha: 128`, 258 tensores y 358 pasos sobre 1x H200. Las recompensas son relativas al grupo y con signo garantizado: {1.00, 0.98, 0.93, 0.15, 0.00}. La innovación técnica destacable es la fusión LoRA con GPTQ BF16 en un solo paso y en paralelo (`merge_lora_gptq_bf16.py --mode parallel`): la fusión BF16 estándar anula el 77,92% de las actualizaciones LoRA FP32 por debajo del ULP (rms_delta = 2,22e-5 frente a ULP BF16 ~1,2e-4), mientras que el GPTQ paralelo con difusión de error Cholesky sobre 64 trayectorias de calibración Thinking-ON reduce el error proxy de Hessian un 88,22% y la distorsión L2 de logits en 42 capas un 34,57% (135,82 → 88,87), lo que eleva el Macro Pass@1 de 26,00% a 31,02% (+5,02 pp) en la misma evaluación de 3 repeticiones en Modal.

## Capacidades
- Generación de código C11 a partir de ensamblador x86-64 System V sin símbolos, con verificación de ejecución y ausencia de warnings mediante `clang-18` y `CVerifier`.
- Razonamiento en modo thinking: el modelo fue entrenado y evaluado con Thinking-ON, y requiere `enable_thinking: true` en la plantilla de chat para rendir según lo esperado.
- Descompilación asistida por pseudo-C de Ghidra en modo headless, combinando la salida del descompilador con el ensamblador.
- Generación de texto general y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés y código (`en`, `code`).
- Capacidades especiales: modo thinking, etiquetas think en la plantilla canónica de Gemma 4, plantilla de chat embebida en el GGUF.

## Casos de uso
- Ingeniería inversa de binarios propietarios: dado el ensamblador x86-64 sin símbolos y el pseudo-C de Ghidra, el modelo reconstruye funciones C11 legibles y ejecutables, lo que acelera la auditoría de software legacy o de terceros.
- Análisis de malware: la capacidad de producir C11 limpio y verificado a partir de binarios ofuscados permite a los analistas revisar la lógica de una muestra sin depender de un descompilador heurístico.
- Auditoría de seguridad de dependencias binarias: integrado en un pipeline que extrae ensamblador con `objdump` y lo pasa al modelo, se pueden generar parches candidatos o identificar rutinas vulnerables en bibliotecas sin código fuente.
- Recuperación de código fuente perdido: para proyectos con solo binarios desplegados, el modelo puede reconstruir módulos completos y servir de base para un mantenimiento posterior.
- Verificación de compiladores y optimizadores: el modelo permite comparar el C11 reconstruido con el original para detectar transformaciones inesperadas en -O1/-O2/-O3, útil en investigación de compiladores.
- Formación y docencia en reversing: al generar C11 legible y con trazas de razonamiento (thinking), sirve como material didáctico para explicar cómo se traduce el ensamblador a estructuras de alto nivel.
- Automatización de pipelines CI/CD de análisis binario: desplegado con llama.cpp u Ollama sobre GPU de consumo, permite procesar lotes de funciones en paralelo con contexto de 24.576 tokens y temperatura 0,0 para resultados deterministas.

## Benchmarks y rendimiento
Los datos disponibles corresponden al checkpoint BF16 original, no a la cuantización Q8_0. La evaluación se realizó en el mismo job (HF Job 6b1d18efcc12545d656510b0) con 3 repeticiones, comparando google/gemma-4-E4B-it y Revenant-E4B-Thinking en modo Thinking-ON, plantilla `gemma4-text-thinking-on.jinja`, temperatura 0,0, `max_model_len=24576`, `max_tokens=16384`, concurrencia 96, semillas [42, 43, 44] y `clang-18` `CVerifier`, sobre johmaru/gemma-decompile-eval (standard N=216 + hard N=24).

| Suite | Métrica | Base gemma-4-E4B-it (Thinking-ON) | Revenant-E4B-Thinking (BF16) | Delta |
|---|---|---:|---:|---|
| Macro Suite | Macro Pass@1 | no disponible en el fragmento | no disponible en el fragmento | no disponible en el fragmento |

El fragmento de model card proporcionado se interrumpe en la tabla de resultados, por lo que no se dispone de las cifras completas de Macro Pass@1 ni de las suites individuales. Sí se documenta que la fusión GPTQ paralela eleva el Macro Pass@1 de 26,00% (Simple BF16) a 31,02% (+5,02 pp) en la evaluación de 3 repeticiones en Modal. El checkpoint companion Thinking-OFF reporta 21,45% → 26,62% de Macro Pass@1 con ~1.800 tokens de finalización frente a ~4.600.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q8_0 ocupa 8,00 GB (7,45 GiB); con overhead de contexto y KV cache para 24.576 tokens se recomienda al menos 12-16 GB de VRAM.
- GPU recomendadas: H200 (usada en el entrenamiento), A100 40/80 GB, H100; para inferencia Q8_0 son suficientes GPUs de gama alta de consumo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB) con contexto moderado; en GPUs de 12 GB puede requerir reducir el contexto.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (`ollama run hf.co/johmaru/revenant-e4b-thinking-GGUF:Q8_0`), LM Studio y otros frontends basados en llama.cpp que soporten la arquitectura `gemma4`. No se documenta soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada. La configuración de referencia usa temperatura 0,0, `--jinja`, `-c 24576` y `--chat-template-kwargs '{"enable_thinking": true}'`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Revenant-E4B-Thinking (Q8_0) | 7.518.069.290 | 131.072 | Descompilación ASM→C11 con thinking | Gemma | GGUF en HF |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base generalista | Gemma | HF |
| johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged | no disponible | no disponible | Descompilación Thinking-OFF | Gemma | HF |
| johmaru/revenant-e4b-thinking (BF16) | 7.518.069.290 | 131.072 | Descompilación ASM→C11 con thinking | Gemma | HF |

La comparativa se limita a los modelos citados en la información proporcionada; no se dispone de datos de benchmarks de alternativas externas para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias
- El modelo fue entrenado y evaluado en modo Thinking-ON; la plantilla canónica de Gemma 4 embebida en el GGUF tiene `enable_thinking=false` por defecto, por lo que hay que activarlo explícitamente o el rendimiento caerá.
- La evaluación oficial se realizó con 24.576 tokens de contexto y `max_tokens=16384`; contextos menores pueden degradar la calidad en funciones largas.
- El ámbito de especialización es estrecho: ensamblador x86-64 System V con pseudo-C de Ghidra; no se documenta rendimiento en otras arquitecturas (ARM, RISC-V) ni en otros descompiladores.
- Idiomas limitados a inglés y código; no se garantiza calidad en prompts en castellano.
- Riesgo de alucinación inherente a la generación de código: el C11 producido debe verificarse con `clang-18` y ejecución, como hace el propio pipeline de evaluación.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google (https://ai.google.dev/gemma/terms), que imponen restricciones de uso aceptable.
- El checkpoint Q8_0 no ha sido re-evaluado de forma independiente; los benchmarks reportados corresponden al BF16 original.
- Sesgos conocidos: no disponible en la información proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces
- Modelo GGUF en Hugging Face: https://huggingface.co/johmaru/revenant-e4b-thinking-GGUF
- Checkpoint BF16 original: https://huggingface.co/johmaru/revenant-e4b-thinking
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/johmaru/gemma-decompile-halo
- Dataset de evaluación: https://huggingface.co/datasets/johmaru/gemma-decompile-eval
- Writeup técnico completo: https://huggingface.co/spaces/johmaru/halo-gemma4-decompile-writeup
- Checkpoint companion Thinking-OFF: https://huggingface.co/johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged
- Archivo Q8_0: https://huggingface.co/johmaru/revenant-e4b-thinking-GGUF/blob/main/revenant-e4b-thinking-Q8_0.gguf
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
