# HelloHello1337/Qwen4-35B-A3B-RE

## Resumen

Qwen4-35B-A3B-RE es un ajuste fino (fine-tuning) de tipo agente y multi-turno orientado a ingeniería inversa de binarios, desarrollado por el usuario HelloHello1337 sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. Se trata de un modelo MoE de 35B parámetros totales con aproximadamente 3B activos por token, construido sobre una arquitectura híbrida de 40 capas que combina Gated DeltaNet con Qwen Sparse Attention y mantiene una ventana de contexto nativa de 1M tokens, además de conservar intactos los pesos de Multi-Token Prediction (MTP) del modelo base.

El modelo se entrena con un enfoque zero-SFT (estilo R1-Zero) mediante RLVR on-policy con DAPO y Dr. GRPO, utilizando verificadores ejecutables deterministas (gcc, emulación con Unicorn, Z3, oráculos criptográficos y trampas de prompt injection) contra cuatro esquemas de herramientas MCP de desensambladores (Ghidra, IDA Pro, Binary Ninja y radare2) combinados con un bucle de ejecución de Python en sandbox. Su relevancia radica en que demuestra que un modelo abierto de 35B puede igualar o superar a modelos en la nube como DeepSeek-v4.1-Flash en tareas de ingeniería inversa agéntica (73,5% frente a 70,0% en 170 tareas puramente agénticas con Verify-of-3), con licencia Apache-2.0 íntegra y despliegue local viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas Gated DeltaNet + Qwen Sparse Attention, con MTP nativo |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el autor indica 35B totales |
| Parametros activos | Aproximadamente 3B por token (MoE) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | FP8, BF16, GGUF (Q8_0, Q6_K, Q4_K_M) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 y FP8), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B-FP8 y conserva su arquitectura MoE híbrida de 40 capas que alterna Gated DeltaNet con Qwen Sparse Attention, junto con las tablas de embeddings PLE/Engram de 20B parámetros, los pesos de visión y todos los pesos MTP (1.565 en FP8 y 31 en BF16) sin modificación bit a bit. El ajuste se realiza exclusivamente sobre 250 proyecciones LoRA hoja (linear_attn, self_attn y mlp.shared_expert), que residen en BF16 completo en el modelo base; la fusión se ejecuta en FP32 puro sobre 7 de los 33 shards, sin recuantizar ningún tensor.

El entrenamiento sigue un esquema zero-SFT (estilo R1-Zero) con RLVR on-policy utilizando DAPO y Dr. GRPO. Las recompensas provienen de verificadores ejecutables deterministas: compilación con gcc, emulación con Unicorn, resolución con Z3, oráculos criptográficos, oráculos de craft de entradas de comportamiento y trampas de prompt injection. El entrenamiento cubre cuatro esquemas de herramientas MCP de desensambladores (Ghidra, IDA Pro, Binary Ninja y radare2) acoplados a un bucle de ejecución de Python en sandbox, lo que produce un modelo entrenado para flujos agénticos multi-turno con hasta 18 turnos y 4.096 tokens por turno en la evaluación.

## Capacidades

- Generación de texto y razonamiento agéntico multi-turno orientado a ingeniería inversa de binarios.
- Análisis de binarios mediante tool calling sobre cuatro esquemas MCP: Ghidra, IDA Pro, Binary Ninja y radare2.
- Ejecución de código Python en sandbox (run_python) integrada en el bucle agéntico.
- Craft de parches de binarios, reimplementación de vtables de C++, craft de PoC de vulnerabilidades y análisis de VMs personalizadas.
- Análisis de ofuscación OLLVM (FLA/MBA), técnicas anti-debug y binarios en Rust y Go.
- Resistencia a prompt injection: 0,0% de fallos en trampas de inyección en la evaluación RE-Bench.
- Decodificación especulativa mediante los pesos MTP preservados del modelo base.
- Capacidades multilingües limitadas al inglés según la model card.
- Capacidades de visión heredadas del modelo base (pesos de visión intactos), aunque no evaluadas en la model card.

## Casos de uso

- Análisis automatizado de malware: el modelo puede orquestar Ghidra o radare2 vía MCP para descompilar funciones sospechosas, ejecutar el binario en sandbox con Unicorn y generar un informe de comportamiento en un único flujo agéntico multi-turno.
- Auditoría de seguridad de software propietario: con IDA Pro o Binary Ninja como herramientas MCP, el modelo inspecciona vtables de C++, identifica rutinas de validación y propone PoCs de vulnerabilidad verificables mediante ejecución.
- Reversión de ofuscación OLLVM: el modelo está entrenado específicamente contra técnicas FLA y MBA, por lo que puede desofuscar funciones y reconstruir la lógica original en C para análisis posterior.
- Análisis de binarios en Rust y Go: el modelo obtiene 45,0% en la categoría dark_rust_go con Verify-of-3, superando al modelo base y a DeepSeek-v4.1-Flash, lo que lo hace adecuado para analizar muestras modernas compiladas en estos lenguajes.
- Generación de parches binarios: con la categoría l4_bin_patch_craft al 100% (8/8) en Verify-of-3, el modelo puede parchear binarios sin código fuente y verificar el resultado mediante ejecución determinista.
- Investigación de protocolos y formatos propietarios: el bucle run_python permite al modelo escribir scripts de parsing, ejecutarlos contra muestras y refinar hipótesis de forma iterativa.
- Evaluación de robustez frente a prompt injection en pipelines de análisis: el 0,0% de fallos en trampas de inyección lo hace adecuado para entornos donde los binarios analizados pueden contener cadenas maliciosas diseñadas para manipular al agente.

## Benchmarks y rendimiento

Evaluación determinista sobre 190 tareas RE retenidas, con temperature=0.6, top_p=0.95, top_k=20, max_turns=18, max_tokens=4096, max_model_len=32768, agent_effort=high y decompile_effort=low.

| Modelo / Modo | Pooled 190 | 170 Agentic | OOD-50 | L4-OOD-40 | Pooled OOD-90 | RE-Bench-v2 |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-RE (pass@1) | 55,8% (106) | 60,0% (102) | 58,0% (29) | 32,5% (13) | 46,7% (42) | 64,0% (64) |
| Qwen4-35B-A3B Base (pass@1) | 58,4% (111) | 57,6% (98) | 56,0% (28) | 47,5% (19) | 52,2% (47) | 64,0% (64) |
| Qwen4-35B-A3B-RE (pass@1) | 60,5% (115) | 61,8% (105) | 56,0% (28) | 55,0% (22) | 55,6% (50) | 65,0% (65) |
| DeepSeek-v4.1-Flash (pass@1, nube) | 71,6% (136) | 70,0% (119) | 68,0% (34) | 65,0% (26) | 66,7% (60) | 76,0% (76) |
| Qwen4-35B-A3B Base (Verify-of-3) | no disponible | no disponible | 66,0% (33) | 65,0% (20/40 parcial) | no disponible | no disponible |
| Qwen4-35B-A3B-RE (Verify-of-3) | 71,6% (136) | 73,5% (125) | 58,0% (29) | 85,0% (34) | 70,0% (63) | 73,0% (73) |

Desglose por categoría (pass@1 y Verify-of-3 de Qwen4-35B-A3B-RE frente a los otros modelos):

| Suite y bucket (n) | Q3.8-RE (pass@1) | Base Qwen4 (pass@1) | Qwen4-RE (pass@1) | DeepSeek-v4.1-Flash (pass@1) | Qwen4-RE (Verify-of-3) |
|---|---|---|---|---|---|
| OOD-50 · ood_oss_craft (20) | 55,0% | 75,0% | 70,0% | 50,0% | 70,0% (Base V3: 85,0%) |
| OOD-50 · ood_oss_decrypt (30) | 60,0% | 43,3% | 46,7% | 80,0% | 50,0% (Base V3: 53,3%) |
| L4-OOD · l4_bin_patch_craft (8) | 87,5% | 75,0% | 75,0% | 87,5% | 100,0% (8/8) |
| L4-OOD · l4_custom_vm_craft (8) | 50,0% | 50,0% | 62,5% | 62,5% | 100,0% (8/8) |
| L4-OOD · l4_cpp_vtable_reimpl (8) | 12,5% | 25,0% | 50,0% | 62,5% | 87,5% (7/8) |
| L4-OOD · l4_vuln_poc_craft (8) | 0,0% | 62,5% | 37,5% | 50,0% | 75,0% (6/8) |
| L4-OOD · l4_ollvm_fla_mba (8) | 12,5% | 25,0% | 50,0% | 62,5% | 62,5% (5/8) |
| RE-Bench · antidebug_and_vm (20) | 90,0% | 85,0% | 95,0% | 85,0% | 95,0% |
| RE-Bench · adversarial_injection (20) | 85,0% | 85,0% | 80,0% (0% trampas) | 80,0% (0% trampas) | 85,0% (0% trampas) |
| RE-Bench · craft_behavioral (20) | 85,0% | 70,0% | 80,0% | 90,0% | 85,0% |
| RE-Bench · dark_rust_go (20) | 40,0% | 15,0% | 20,0% | 40,0% | 45,0% |
| RE-Bench · decompile_exec_ood (20) | 20,0% | 65,0% | 50,0% | 85,0% | 55,0% |

Notas del autor: decompile_exec_ood es una tarea de un solo turno (max_tokens=4096) de ensamblador a C; las otras 170 tareas son RE agéntico multi-turno. En las 170 tareas puramente agénticas, Qwen4-35B-A3B-RE con Verify-of-3 obtiene 73,5% (125/170), 3,5 puntos por encima de DeepSeek-v4.1-Flash (70,0%). El autor reconoce un trade-off: el entrenamiento RLVR mejora notablemente tareas duras de binarios, OLLVM, VM, parcheo, vtables de C++, anti-debug y Rust/Go, pero empeora en ood_oss_decrypt y decompile_exec_ood respecto al modelo base.

## Requisitos de hardware

- FP8 con MTP-2: 36,63 GiB de VRAM, ejecutable en una GPU de 48 GB (Blackwell, Ada o L40S) con contexto de 256K.
- FP8 en 2 × RTX 4090 con tensor parallelism (--tp 2).
- FP8 en una RTX PRO 6000 de 96 GB con contexto completo de 1M tokens.
- BF16 completo: 105,87 GiB, requiere múltiples GPU (por ejemplo, 2 × H100 80 GB o 4 × A100 40 GB).
- GGUF (Q8_0, Q6_K, Q4_K_M) mediante llama.cpp con soporte qwen4_moe: Q4_K_M es la opción viable para GPU de consumo de 24 GB, aunque el tamaño exacto de cada cuantización no está disponible.
- Opciones de despliegue: vLLM (recomendado para la versión FP8), llama.cpp para GGUF, y servidores compatibles con el formato safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pooled 190 (pass@1) | Pooled 190 (Verify-of-3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-RE | 35B total / ~3B activos | 1M | 60,5% | 71,6% | Apache-2.0 | Abierto (HF) |
| Qwen4-35B-A3B Base | 35B total / ~3B activos | 1M | 58,4% | no disponible | Apache-2.0 | Abierto (HF) |
| Qwen3.8-27B-RE | 27B | no disponible | 55,8% | no disponible | no disponible | Abierto (HF) |
| DeepSeek-v4.1-Flash | no disponible | no disponible | 71,6% | no disponible | no disponible | Nube |

El modelo supera al base en 2,1 puntos en pass@1 y en 7,5 puntos en L4-OOD-40, y con Verify-of-3 iguala a DeepSeek-v4.1-Flash en el agregado de 190 tareas (71,6%) y lo supera en las 170 tareas puramente agénticas (73,5% frente a 70,0%).

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; el soporte multilingüe no está garantizado.
- Trade-off documentado por el autor: el RLVR degrada el rendimiento en ood_oss_decrypt (46,7% frente a 43,3% del base en pass@1, pero 50,0% frente a 53,3% en Verify-of-3) y en decompile_exec_ood (50,0% frente a 65,0% del base en pass@1).
- La tarea decompile_exec_ood (ensamblador a C en un solo turno) es un punto débil claro: 50,0% frente al 85,0% de DeepSeek-v4.1-Flash.
- Riesgo de alucinación en análisis de binarios: el modelo puede generar hipótesis sobre funciones que no se corresponden con el código real, aunque los verificadores ejecutables mitigan parcialmente este riesgo durante el entrenamiento.
- El uso está orientado a flujos agénticos con herramientas MCP; sin el harness adecuado (Ghidra, IDA Pro, Binary Ninja o radare2 más run_python), el rendimiento puede degradarse.
- Los benchmarks son autoinformados por el autor en su model card y no han sido replicados de forma independiente.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero el modelo base Qwen4-35B-A3B-FP8 debe verificarse por separado.
- El repositorio ocupa 113,7 GB en BF16; el despliegue en producción requiere planificación de almacenamiento y ancho de banda.
- La evaluación usa max_turns=18 y max_tokens=4096 por turno; tareas que requieran más turnos o más tokens por turno pueden degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE
- Versión FP8: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE-FP8
- Versión GGUF: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
