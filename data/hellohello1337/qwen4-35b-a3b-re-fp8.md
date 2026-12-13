# HelloHello1337/Qwen4-35B-A3B-RE-FP8

## Resumen

Qwen4-35B-A3B-RE-FP8 es un ajuste fino del modelo Qwen4-35B-A3B-FP8 de Alibaba Qwen, especializado en ingeniería inversa de binarios y análisis de seguridad. Lo publica el usuario HelloHello1337 bajo licencia Apache 2.0 y se distribuye en formato FP8 con un tamaño de repositorio de 39,1 GB. El modelo parte de una arquitectura MoE con 35B parámetros totales y aproximadamente 3B activos, sobre una base híbrida de 40 capas que combinan Gated DeltaNet y Qwen Sparse Attention, con contexto nativo de 1M tokens y decodificación especulativa MTP integrada.

La propuesta diferencial es el entrenamiento mediante RLVR (aprendizaje por refuerzo con verificadores) en estilo zero-SFT, siguiendo el paradigma R1-Zero, con algoritmos DAPO y Dr. GRPO. Los verificadores son binarios ejecutables deterministas: gcc, emulación con Unicorn, Z3, oráculos criptográficos, oráculos de creación de entradas de comportamiento y trampas de inyección de prompts. El modelo se entrena contra cuatro esquemas de herramientas MCP de desensambladores (Ghidra, IDA Pro, Binary Ninja y radare2) junto con un bucle de ejecución de Python en sandbox.

Es relevante ahora porque demuestra que el ajuste por refuerzo con verificadores ejecutables puede aplicarse a tareas de ingeniería inversa de varios pasos, un dominio tradicionalmente reservado a herramientas especializadas y a analistas humanos, y porque preserva intactos los pesos MTP y las tablas de embeddings del modelo base, lo que permite servir el modelo con aceleración especulativa sin pérdida de fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (40 capas Gated DeltaNet + Qwen Sparse Attention) con MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | FP8 (checkpoint publicado); GGUF Q8_0, Q6_K y Q4_K_M en el repo hermano |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8); GGUF disponible por separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un MoE con 35B parámetros totales y unos 3B activos por token, distribuido en 40 capas que alternan Gated DeltaNet (atención lineal con estado recurrente) y Qwen Sparse Attention. Incluye tablas de embeddings PLE/Engram de 20B parámetros y pesos de visión, además de 1.565 pesos MTP en FP8 (31 en BF16) que se conservan bit a bit. El ajuste se aplica sobre 250 proyecciones LoRA hoja (atención lineal, self-attention y expertos compartidos de la MLP); el merge se realiza en FP32 sobre solo 7 de los 33 shards, sin recuantizar ningún tensor.

El entrenamiento es zero-SFT, es decir, sin fase supervisada previa, y se basa en RLVR on-policy con DAPO y Dr. GRPO. La recompensa proviene de verificadores ejecutables deterministas: compilación con gcc, emulación con Unicorn, resolución con Z3, oráculos criptográficos y de comportamiento, y trampas de inyección de prompts. El agente opera contra cuatro esquemas MCP de desensambladores (Ghidra, IDA Pro, Binary Ninja, radare2) con un bucle `run_python` en sandbox, en episodios multi-turno de hasta 18 turnos. La innovación principal es el uso de verificación ejecutable como señal de recompensa en un dominio donde la corrección es comprobable de forma objetiva.

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a tareas de ingeniería inversa.
- Análisis de binarios mediante tool calling contra Ghidra, IDA Pro, Binary Ninja y radare2 a través de esquemas MCP.
- Ejecución de código Python en bucle sandbox para validar hipótesis y construir entradas de prueba.
- Razonamiento agéntico de varios pasos con hasta 18 turnos por episodio.
- Resolución de tareas de descompilación, parcheo de binarios, reconstrucción de vtables de C++, análisis de máquinas virtuales personalizadas y ofuscación OLLVM (FLA/MBA).
- Creación de pruebas de concepto de vulnerabilidades y de entradas de comportamiento.
- Resistencia a inyección de prompts (0,0 % de fallos en trampas en la evaluación reportada).
- Modo de razonamiento con etiquetas think y parser de razonamiento nativo en vLLM.
- Capacidades de visión heredadas del modelo base (pesos intactos), aunque no evaluadas en la model card.
- Multilingüe limitado: la model card declara únicamente inglés.

## Casos de uso

- Análisis de malware en pipelines de triaje: el modelo puede orquestar Ghidra o radare2 vía MCP para descompilar funciones sospechosas, ejecutar el binario en Unicorn y contrastar el comportamiento observado con el código reconstruido, aprovechando el contexto de 1M tokens para mantener el estado de un binario grande a lo largo de muchos turnos.
- Reconstrucción de código C a partir de ensamblador: tarea de un solo turno (`decompile_exec_ood`) en la que el modelo traduce assembly a C y valida la equivalencia funcional mediante compilación y ejecución comparada.
- Auditoría de vulnerabilidades con PoC: generación de pruebas de concepto que se verifican ejecutando el binario parcheado y el original, útil en programas de bug bounty y en revisión de seguridad de dependencias binarias.
- Reversión de ofuscación OLLVM: análisis de binarios protegidos con control flow flattening y mixed boolean-arithmetic, un escenario donde el ajuste mejora de forma notable frente al base (50 % frente a 25 % en `l4_ollvm_fla_mba`).
- Reconstrucción de vtables de C++: recuperación de jerarquías de clases y despacho virtual a partir de binarios sin símbolos, aplicable a ingeniería inversa de software legacy y a análisis de compatibilidad de ABI.
- Análisis de firmware y sistemas embebidos: combinación de desensamblado con emulación Unicorn para trazar rutas de ejecución en arquitecturas no nativas, con verificación determinista de cada hipótesis.
- Formación y evaluación de analistas: el modelo sirve como agente de referencia en entornos de entrenamiento, con trazas auditables de cada turno y verificación objetiva del resultado.

## Benchmarks y rendimiento

Resultados sobre 190 tareas ejecutables retenidas, con `temperature=0.6`, `top_p=0.95`, `top_k=20`, `max_turns=18`, `max_model_len=32768`, `agent_effort=high`, `decompile_effort=low`, 0 errores de API y 0,0 % de fallos en trampas de inyección.

| Modelo / modo | Pooled 190 | 170 agenticas | OOD-50 | L4-OOD-40 | Pooled OOD-90 | RE-Bench-v2 |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-RE (pass@1) | 55,8 % | 60,0 % | 58,0 % | 32,5 % | 46,7 % | 64,0 % |
| Qwen4-35B-A3B base (pass@1) | 58,4 % | 57,6 % | 56,0 % | 47,5 % | 52,2 % | 64,0 % |
| Qwen4-35B-A3B-RE (pass@1) | 60,5 % | 61,8 % | 56,0 % | 55,0 % | 55,6 % | 65,0 % |
| Qwen4-35B-A3B-RE (Verify-of-3) | no disponible | no disponible | 58,0 % | 85,0 % | 70,0 % | no disponible |

Desglose por categoría (pass@1 y Verify-of-3):

| Suite y categoría (n) | Q3.8-RE | Base Qwen4 | Qwen4-RE | Qwen4-RE Verify-of-3 |
|---|---|---|---|---|
| OOD-50 · ood_oss_craft (20) | 55,0 % | 75,0 % | 70,0 % | 70,0 % |
| OOD-50 · ood_oss_decrypt (30) | 60,0 % | 43,3 % | 46,7 % | 50,0 % |
| L4-OOD · l4_bin_patch_craft (8) | 87,5 % | 75,0 % | 75,0 % | 100,0 % |
| L4-OOD · l4_custom_vm_craft (8) | 50,0 % | 50,0 % | 62,5 % | 100,0 % |
| L4-OOD · l4_cpp_vtable_reimpl (8) | 12,5 % | 25,0 % | 50,0 % | 87,5 % |
| L4-OOD · l4_vuln_poc_craft (8) | 0,0 % | 62,5 % | 37,5 % | 75,0 % |
| L4-OOD · l4_ollvm_fla_mba (8) | 12,5 % | 25,0 % | 50,0 % | 62,5 % |
| RE-Bench · antidebug_and_vm (20) | 90,0 % | 85,0 % | 95,0 % | no disponible |
| RE-Bench · adversarial_injection (20) | 85,0 % | 85,0 % | 80,0 % (0 % trampas) | no disponible |
| RE-Bench · craft_behavioral (20) | 85,0 % | 70,0 % | 80,0 % | no disponible |
| RE-Bench · dark_rust_go (20) | 40,0 % | 15,0 % | 20,0 % | no disponible |
| RE-Bench · decompile_exec_ood (20) | 20,0 % | 65,0 % | 50,0 % | no disponible |

Velocidad de inferencia en un solo agente (`batch=1`, RTX PRO 6000 Blackwell 96 GB, vLLM, generaciones de 512 tokens, 1 calentamiento y 3 ensayos):

| Modo de servicio | Decodificación media | Pico | Aceleración frente a base |
|---|---|---|---|
| Base sin MTP | 158,18 tok/s | 158,31 tok/s | 1,00x |
| MTP con `num_speculative_tokens=1` | 220,84 tok/s | 223,36 tok/s | 1,40x |
| MTP con `num_speculative_tokens=2` | 255,40 tok/s | 271,71 tok/s | 1,61x |

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: alrededor de 35-40 GB para pesos más caché KV; el repositorio ocupa 39,1 GB. El checkpoint BF16 completo ocupa 113,65 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (medida de referencia del autor), H100 80 GB y configuraciones de 2x RTX 4090 para el checkpoint FP8.
- En GPU de consumo: cabe en una RTX 4090 de 24 GB solo con cuantización GGUF Q4_K_M o Q6_K; el FP8 requiere al menos 48 GB de VRAM agregada.
- Opciones de despliegue: vLLM (recomendado, con `--language-model-only`, `--kv-cache-dtype fp8`, `--mamba-ssm-cache-dtype float32`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4` y `--reasoning-parser qwen4`), llama.cpp con el tipo de modelo `qwen4_moe` para los GGUF, y TGI para despliegues gestionados.
- Latencia y throughput: 158,18 tok/s sin MTP y hasta 255,40 tok/s medios con MTP de 2 tokens especulativos en RTX PRO 6000 Blackwell a `batch=1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pooled 190 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RE-FP8 | 35B totales / ~3B activos | 1M | 60,5 % | Apache 2.0 | Hugging Face (FP8, BF16 y GGUF) |
| Qwen4-35B-A3B base | 35B totales / ~3B activos | 1M | 58,4 % | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-RE | 27B | no disponible | 55,8 % | no disponible | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluación del autor; no se dispone de datos comparables frente a modelos frontera cerrados en el mismo arnés.

## Limitaciones y advertencias

- El dominio está acotado a ingeniería inversa y análisis de binarios en inglés; el rendimiento en otras tareas de propósito general no se ha evaluado y probablemente sea inferior al del modelo base.
- Los benchmarks son una suite interna del autor (`RE-Bench-v2`, `OOD-50`, `L4-OOD-40`) y no son directamente comparables con suites externas como SRE-Bench de Columbia o Vals AI.
- El modelo rinde peor que el base en `decompile_exec_ood` (50 % frente a 65 %) y en `dark_rust_go` (20 % frente a 15 % del base, pero muy por debajo del 40 % de Qwen3.8-27B-RE), lo que indica regresiones en descompilación de un solo turno y en binarios de Rust y Go.
- Riesgo de alucinación en la reconstrucción de código y en la identificación de vulnerabilidades; conviene validar siempre con los verificadores ejecutables.
- El uso de herramientas de desensamblado comerciales (IDA Pro, Binary Ninja) requiere licencias propias; el modelo solo define los esquemas MCP, no incluye las herramientas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte ni mantenimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de los resultados publicados.
- El contexto declarado de 1M tokens no está verificado en las evaluaciones, que usan `max_model_len=32768`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE-FP8
- Checkpoint BF16: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE
- Checkpoint GGUF: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base en BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
