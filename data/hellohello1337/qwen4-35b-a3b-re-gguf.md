# HelloHello1337/Qwen4-35B-A3B-RE-GGUF

## Resumen

Qwen4-35B-A3B-RE es un modelo de lenguaje especializado en ingeniería inversa (reverse engineering) de binarios, desarrollado por el usuario HelloHello1337 y publicado bajo licencia Apache-2.0. Se construye como un fine-tuning del modelo Qwen/Qwen4-35B-A3B-FP8, un transformer con arquitectura MoE (mixture of experts) de 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, con 40 capas híbridas que combinan Gated DeltaNet y Qwen Sparse Attention, contexto nativo de 1 millón de tokens y decodificación especulativa MTP integrada.

La particularidad del entrenamiento es que no emplea SFT (supervised fine-tuning) en ninguna fase: sigue el paradigma R1-Zero, aplicando RLVR (reinforcement learning with verifiable rewards) sobre política on-policy con los algoritmos DAPO y Dr. GRPO. Las recompensas provienen de verificadores deterministas y ejecutables: compilación con gcc, emulación con Unicorn, resolución con Z3, oráculos criptográficos y trampas de inyección de prompts.

El modelo está diseñado para operar como agente multi-turno contra cuatro esquemas de herramientas MCP de desensambladores (Ghidra, IDA Pro, Binary Ninja y radare2), combinados con un bucle de ejecución de Python en sandbox. La distribución incluye pesos FP8, BF16 completo (113,65 GB) y cuantizaciones GGUF Q8_0, Q6_K y Q4_K_M, esta última generada con el soporte qwen4_moe de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas Gated DeltaNet + Qwen Sparse Attention, con MTP (multi-token prediction) integrado |
| Parametros totales | 35B |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | FP8 (recomendado), BF16, GGUF Q8_0, Q6_K y Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 y BF16), GGUF (via llama.cpp qwen4_moe) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 emplea una arquitectura híbrida de 40 capas que alterna Gated DeltaNet (atención lineal con estado recurrente) y Qwen Sparse Attention, organizada como MoE con aproximadamente 3B parámetros activos de 35B totales. Incorpora además tablas de embedding PLE/Engram de 20B parámetros y un mecanismo MTP (multi-token prediction) que actúa como decodificación especulativa nativa. El fine-tuning se aplica exclusivamente sobre 250 proyecciones LoRA hoja (linear_attn, self_attn y mlp.shared_expert), que se fusionan en FP32 puro sobre solo 7 de los 33 shards del checkpoint original, sin recuantizar ningún tensor y preservando bit-exact los pesos FP8Experts, los embeddings, los pesos de visión y los 1.565 pesos MTP en FP8 (31 en BF16).

El entrenamiento es zero-SFT, al estilo R1-Zero, con RLVR on-policy mediante DAPO y Dr. GRPO. Las recompensas son verificables y ejecutables: compilación con gcc, emulación con Unicorn, demostración con Z3, oráculos criptográficos, oráculos de comportamiento que generan entradas y trampas de inyección de prompts. El agente se entrena contra los esquemas MCP de Ghidra, IDA Pro, Binary Ninja y radare2, junto con un bucle run_python en sandbox, lo que le permite razonar sobre desensamblado, parcheo y análisis dinámico de forma verificable.

## Capacidades

- Razonamiento agéntico multi-turno sobre binarios: desensamblado, decompilación, análisis de flujo de control y parcheo.
- Uso de herramientas MCP de cuatro desensambladores: Ghidra, IDA Pro, Binary Ninja y radare2.
- Ejecución de código Python en sandbox como parte del bucle agéntico (run_python).
- Razonamiento con modo thinking y parsers nativos de razonamiento y tool calling en vLLM (--reasoning-parser qwen4, --tool-call-parser qwen4).
- Capacidades de criptoanálisis y descifrado guiadas por oráculos criptográficos.
- Análisis de binarios ofuscados: OLLVM con control flow flattening y mixed boolean-arithmetic.
- Reconstrucción de vtables de C++ y reimplementación de estructuras.
- Creación de pruebas de concepto de vulnerabilidades (vuln PoC crafting).
- Detección y resistencia a inyección de prompts (0% de fallos en trampas en la evaluación reportada).
- Capacidades de visión heredadas del modelo base (pesos de visión preservados bit-exact), aunque el entrenamiento se centra en texto.
- Contexto de 1M tokens para volcados de desensamblado y trazas largas.

## Casos de uso

- Análisis de malware en pipelines de seguridad: el modelo puede desensamblar y decompilar muestras mediante Ghidra o radare2 vía MCP, ejecutar el binario en Unicorn y razonar sobre su comportamiento, aprovechando el contexto de 1M tokens para mantener volcados completos de secciones y trazas.
- Reconstrucción de funciones en binarios sin símbolos: decompilación asistida y generación de código C equivalente, verificada compilando con gcc y comparando comportamiento, adecuado para tareas de ingeniería inversa de firmware.
- Auditoría de vulnerabilidades: generación de PoC ejecutables verificados contra el binario objetivo, útil en programas de bug bounty y análisis de parches de seguridad.
- Desofuscación de binarios protegidos con OLLVM: el modelo aborda control flow flattening y mixed boolean-arithmetic, tareas en las que los modelos base fallan con frecuencia.
- Análisis de binarios en Rust y Go: aunque el rendimiento reportado es más bajo en esta categoría (20% pass@1), el modelo está entrenado específicamente para reconocer patrones de estos lenguajes y sus runtimes.
- Integración en plataformas de análisis automatizado: el soporte de tool calling nativo y el bucle run_python permiten desplegarlo como agente dentro de un servicio de triaje de muestras, con verificación de resultados mediante compilación y emulación.
- Formación y evaluación de analistas: el modelo puede actuar como asistente interactivo que explica decisiones de desensamblado y propone hipótesis verificables en un entorno controlado.

## Benchmarks y rendimiento

Evaluación sobre 190 tareas ejecutables de RE retenidas, con temperature=0.6, top_p=0.95, top_k=20, max_turns=18, max_model_len=32768, agent_effort=high y decompile_effort=low.

| Modelo / modo | Pooled 190 | 170 agenticas puras | OOD-50 | L4-OOD-40 | Pooled OOD-90 | RE-Bench-v2 (100) |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-RE (pass@1) | 55,8% | 60,0% | 58,0% | 32,5% | 46,7% | 64,0% |
| Qwen4-35B-A3B base (pass@1) | 58,4% | 57,6% | 56,0% | 47,5% | 52,2% | 64,0% |
| Qwen4-35B-A3B-RE (pass@1) | 60,5% | 61,8% | 56,0% | 55,0% | 55,6% | 65,0% |
| Qwen4-35B-A3B-RE (Verify-of-3) | — | — | 58,0% | 85,0% | 70,0% | — |

Desglose por categoría (pass@1):

| Suite y categoría (n) | Q3.8-RE | Base Qwen4 | Qwen4-RE | Qwen4-RE (Verify-of-3) |
|---|---|---|---|---|
| OOD-50 · ood_oss_craft (20) | 55,0% | 75,0% | 70,0% | 70,0% |
| OOD-50 · ood_oss_decrypt (30) | 60,0% | 43,3% | 46,7% | 50,0% |
| L4-OOD · l4_bin_patch_craft (8) | 87,5% | 75,0% | 75,0% | 100,0% |
| L4-OOD · l4_custom_vm_craft (8) | 50,0% | 50,0% | 62,5% | 100,0% |
| L4-OOD · l4_cpp_vtable_reimpl (8) | 12,5% | 25,0% | 50,0% | 87,5% |
| L4-OOD · l4_vuln_poc_craft (8) | 0,0% | 62,5% | 37,5% | 75,0% |
| L4-OOD · l4_ollvm_fla_mba (8) | 12,5% | 25,0% | 50,0% | 62,5% |
| RE-Bench · antidebug_and_vm (20) | 90,0% | 85,0% | 95,0% | — |
| RE-Bench · adversarial_injection (20) | 85,0% | 85,0% | 80,0% (0% trampas) | — |
| RE-Bench · craft_behavioral (20) | 85,0% | 70,0% | 80,0% | — |
| RE-Bench · dark_rust_go (20) | 40,0% | 15,0% | 20,0% | — |
| RE-Bench · decompile_exec_ood (20) | 20,0% | 65,0% | 50,0% | — |

Velocidad de inferencia en single-agent (batch=1, RTX PRO 6000 Blackwell 96 GB, vLLM, generaciones de 512 tokens, 1 warmup + 3 ensayos):

| Modo de servicio | Decode medio | Pico | Aceleración |
|---|---|---|---|
| Baseline (sin MTP) | 158,18 tok/s | 158,31 tok/s | 1,00x |
| MTP integrado (num_speculative_tokens=1) | 220,84 tok/s | 223,36 tok/s | 1,40x |
| MTP integrado (num_speculative_tokens=2) | 255,40 tok/s | 271,71 tok/s | 1,61x |

## Requisitos de hardware

- VRAM estimada: la versión BF16 completa ocupa 113,65 GB, por lo que requiere al menos 128 GB de VRAM o descarga a CPU. La versión FP8 ronda los 35-40 GB y cabe en una RTX PRO 6000 Blackwell de 96 GB o en dos RTX 4090 de 24 GB.
- GGUF Q4_K_M: aproximadamente 20-22 GB, apto para una única RTX 4090 o RTX 3090 de 24 GB, con posible descarga parcial a RAM según la longitud de contexto.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para FP8 con MTP; H100 80 GB para FP8; 2x RTX 4090 para FP8 con tensor parallelism; A100 80 GB para FP8 o BF16 con descarga parcial.
- Consumer GPU: sí, en formato GGUF Q4_K_M o Q6_K en GPUs de 24 GB, y Q8_0 en GPUs de 32 GB o superiores.
- Despliegue: vLLM con --trust-remote-code, --language-model-only, --kv-cache-dtype fp8, --mamba-ssm-cache-dtype float32, --enable-auto-tool-choice, --tool-call-parser qwen4 y --reasoning-parser qwen4. Para GGUF, llama.cpp con soporte qwen4_moe; también compatible con Ollama y TGI si soportan la arquitectura híbrida.
- Throughput medido: 158 tok/s sin MTP y hasta 255 tok/s con MTP num_speculative_tokens=2 en RTX PRO 6000 Blackwell, batch=1.
- El contexto de 1M tokens exige gestión cuidadosa de la caché KV (fp8) y de la caché de estado SSM (float32); volcados de desensamblado muy grandes pueden superar la VRAM disponible en GPUs consumer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pooled 190 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RE | 35B (3B activos) | 1M | 60,5% | Apache-2.0 | FP8, BF16, GGUF |
| Qwen4-35B-A3B base | 35B (3B activos) | 1M | 58,4% | Apache-2.0 | FP8, BF16 |
| Qwen3.8-27B-RE | 27B (denso, presumiblemente) | no disponible | 55,8% | no disponible | no disponible |

La comparación con modelos de propósito general no resulta directa, ya que las tareas evaluadas (RE-Bench-v2, OOD-50, L4-OOD-40) son una suite interna ejecutable y no benchmarks públicos estándar. El autor indica explícitamente que no formula comparaciones con modelos frontera cerrados fuera de ejecuciones con el mismo harness.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior.
- El entrenamiento se limita a cuatro esquemas MCP de desensambladores; otros formatos de herramientas o APIs pueden degradar el rendimiento agéntico.
- El rendimiento en binarios Rust y Go es bajo (20% pass@1 en dark_rust_go), inferior al modelo base (15%) y a Qwen3.8-27B-RE (40%).
- En decompile_exec_ood el modelo base supera al fine-tune (65% frente a 50%), lo que sugiere que la especialización agéntica puede penalizar tareas de un solo turno.
- En l4_vuln_poc_craft el fine-tune rinde por debajo del base (37,5% frente a 62,5%), un riesgo a considerar en flujos de explotación de vulnerabilidades.
- Riesgo de alucinación en la generación de pseudocódigo C o en la identificación de funciones: las tareas se verifican ejecutando el binario, por lo que en producción conviene validar siempre con compilación o emulación.
- El uso de herramientas de ingeniería inversa y la generación de PoC de vulnerabilidades pueden tener implicaciones legales según la jurisdicción; la licencia Apache-2.0 no exime de cumplir la legislación aplicable.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validación comunitaria independiente.
- El contexto de 1M tokens y las tablas de embedding de 20B parámetros elevan los requisitos de memoria; el despliegue en GPUs consumer exige cuantización agresiva y puede degradar la calidad.
- La arquitectura híbrida con Gated DeltaNet requiere versiones de vLLM y llama.cpp con soporte específico (qwen4_moe); versiones antiguas no cargarán los pesos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE-GGUF
- Modelo FP8: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE-FP8
- Modelo BF16 completo: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base en BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de llama.cpp (soporte qwen4_moe): no disponible en la información proporcionada
- Paper o blog del entrenamiento: no disponible en la información proporcionada
