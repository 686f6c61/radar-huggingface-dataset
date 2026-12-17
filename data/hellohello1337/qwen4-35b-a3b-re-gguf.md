# HelloHello1337/Qwen4-35B-A3B-RE-GGUF

## Resumen

Qwen4-35B-A3B-RE es un modelo de lenguaje especializado en ingenieria inversa de binarios, desarrollado por el usuario HelloHello1337 sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. Se trata de un modelo MoE (Mixture of Experts) de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos, entrenado mediante tecnicas de aprendizaje por refuerzo verificable (RLVR) con los algoritmos DAPO y Dr. GRPO, sin fase de SFT (estilo R1-Zero). El modelo esta disenado para operar de forma agentica en tareas de ingenieria inversa, interactuando con desensambladores como Ghidra, IDA Pro, Binary Ninja y radare2 a traves de esquemas de herramientas MCP.

La relevancia de este modelo radica en su enfoque de entrenamiento contra verificadores ejecutables deterministas (compiladores gcc, emulacion con Unicorn, solver Z3, oraculos criptograficos y trampas de inyeccion de prompts), lo que permite evaluar y reforzar capacidades de analisis binario de forma objetiva. El modelo conserva la arquitectura hibrida del base (40 capas Gated DeltaNet + Qwen Sparse Attention), contexto nativo de 1M tokens y prediccion multi-token (MTP) intacta. La distribucion en GGUF facilita su despliegue en entornos locales con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas Gated DeltaNet + Qwen Sparse Attention, con MTP (multi-token prediction) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub; el autor indica 35B en la nomenclatura) |
| Parametros activos | ~3B (aproximadamente 3.000 millones) |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (via llama.cpp, arquitectura qwen4_moe) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (este repo); tambien disponibles FP8 y BF16 en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B-FP8 y mantiene su arquitectura MoE hibrida de 40 capas que combina Gated DeltaNet con Qwen Sparse Attention. El entrenamiento se realizo mediante RLVR (Reinforcement Learning with Verifiable Rewards) en modo on-policy, sin fase de SFT previa (estilo R1-Zero), empleando los algoritmos DAPO y Dr. GRPO. Los verificadores de recompensa son ejecutables deterministas: compilacion con gcc, emulacion con Unicorn, resolucion con Z3, oraculos criptograficos, oraculos de creacion de entradas de comportamiento y trampas de inyeccion de prompts.

El ajuste se aplico sobre 250 proyecciones LoRA (linear_attn, self_attn y mlp.shared_expert) que residen en BF16 nativo en el modelo base. La fusion se realizo en FP32 sobre 7 de 33 shards, sin recuantizar ningun tensor (0/250). Los pesos FP8Experts, las tablas de embedding PLE/Engram de 20B, los pesos de vision y los pesos MTP (1.565 en FP8 y 31 en BF16) permanecen bit-exactos. El modelo fue entrenado contra 4 esquemas de herramientas MCP de desensambladores (Ghidra, IDA Pro, Binary Ninja, radare2) combinados con un bucle de ejecucion sandboxed de run_python.

## Capacidades

- Generacion de texto y razonamiento agentico multi-turno en tareas de ingenieria inversa.
- Analisis de binarios mediante integracion con Ghidra, IDA Pro, Binary Ninja y radare2 a traves de esquemas MCP.
- Ejecucion de codigo en sandbox (run_python) como parte del bucle agentico.
- Soporte de tool calling / function calling con esquemas MCP.
- Razonamiento multi-paso con hasta 18 turnos y 4096 tokens por turno en las evaluaciones publicadas.
- Capacidades de descompilacion (tarea assembly-to-C), parcheo de binarios, creacion de PoC de vulnerabilidades, analisis de VM personalizadas, reimplementacion de vtables C++, ofuscacion OLLVM (FLA/MBA) y analisis de binarios en Rust y Go.
- Resistencia a inyeccion de prompts (0,0% de fallos en trampas en las evaluaciones publicadas).
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo thinking nativo del modelo base (etiquetas think) preservado.

## Casos de uso

- Analisis automatizado de malware: el modelo puede desensamblar y analizar muestras binarias sospechosas usando Ghidra o radare2 via MCP, identificando tecnicas anti-debug y VMs personalizadas (95,0% en la categoria antidebug_and_vm de RE-Bench-v2), lo que acelera la clasificacion de muestras en pipelines de threat intelligence.
- Auditoria de seguridad y busqueda de vulnerabilidades: con capacidad de crear PoC de vulnerabilidades (37,5% pass@1, 75,0% Verify-of-3 en l4_vuln_poc_craft), el modelo puede asistir en la generacion de pruebas de concepto reproducibles para vulnerabilidades identificadas en binarios propietarios.
- Reimplementacion de logica propietaria: el modelo puede analizar vtables de C++ y reimplementar comportamientos (50,0% pass@1, 87,5% Verify-of-3 en l4_cpp_vtable_reimpl), util en proyectos de interoperabilidad o migracion de software legado sin codigo fuente.
- Analisis de binarios ofuscados: con soporte para OLLVM (FLA/MBA) y capacidad de parcheo (75,0% pass@1 en l4_bin_patch_craft), el modelo puede asistir en la recuperacion de logica de binarios protegidos con tecnicas de ofuscacion de flujo de control y aritmetica mixta.
- Ingenieria inversa de protocolos y formatos: el modelo puede analizar funciones de cifrado y protocolos de red mediante oraculos criptograficos y ejecucion sandboxed, generando descripciones del formato y scripts de parseo.
- Integracion en pipelines de CI/CD de seguridad: con tool calling y ejecucion en sandbox, el modelo puede integrarse en flujos automatizados que analicen artefactos binarios en cada build, verificando la ausencia de comportamientos no deseados o cambios en la logica compilada.
- Formacion y asistencia en analisis binario: el modelo puede explicar el funcionamiento de rutinas desensambladas y guiar a analistas humanos paso a paso en el uso de Ghidra o IDA Pro, reduciendo la curva de aprendizaje en tecnicas avanzadas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 190 tareas ejecutables de ingenieria inversa (evaluacion determinista con temperature=0.6, top_p=0.95, top_k=20, max_turns=18, max_tokens=4096, max_model_len=32768):

| Modelo / Modo | Pooled 190 | 170 Agentic | OOD-50 | L4-OOD-40 | Pooled OOD-90 | RE-Bench-v2 (100) |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-RE (pass@1) | 55,8% (106) | 60,0% (102) | 58,0% (29) | 32,5% (13) | 46,7% (42) | 64,0% (64) |
| Qwen4-35B-A3B Base (pass@1) | 58,4% (111) | 57,6% (98) | 56,0% (28) | 47,5% (19) | 52,2% (47) | 64,0% (64) |
| Qwen4-35B-A3B-RE (pass@1) | 60,5% (115) | 61,8% (105) | 56,0% (28) | 55,0% (22) | 55,6% (50) | 65,0% (65) |
| DeepSeek-v4.1-Flash (pass@1, cloud) | 71,6% (136) | 70,0% (119) | 68,0% (34) | 65,0% (26) | 66,7% (60) | 76,0% (76) |
| Qwen4-35B-A3B-RE (Verify-of-3) | 71,6% (136) | 73,5% (125) | 58,0% (29) | 85,0% (34) | 70,0% (63) | 73,0% (73) |

Desglose por categoria (pass@1 / Verify-of-3 cuando esta disponible):

| Suite y categoria (n) | Q3.8-RE | Base Qwen4 | Qwen4-RE | DeepSeek-v4.1-Flash | Qwen4-RE (Verify-of-3) |
|---|---|---|---|---|---|
| OOD-50 ood_oss_craft (20) | 55,0% | 75,0% | 70,0% | 50,0% | 70,0% |
| OOD-50 ood_oss_decrypt (30) | 60,0% | 43,3% | 46,7% | 80,0% | 50,0% |
| L4-OOD l4_bin_patch_craft (8) | 87,5% | 75,0% | 75,0% | 87,5% | 100,0% (8/8) |
| L4-OOD l4_custom_vm_craft (8) | 50,0% | 50,0% | 62,5% | 62,5% | 100,0% (8/8) |
| L4-OOD l4_cpp_vtable_reimpl (8) | 12,5% | 25,0% | 50,0% | 62,5% | 87,5% (7/8) |
| L4-OOD l4_vuln_poc_craft (8) | 0,0% | 62,5% | 37,5% | 50,0% | 75,0% (6/8) |
| L4-OOD l4_ollvm_fla_mba (8) | 12,5% | 25,0% | 50,0% | 62,5% | 62,5% (5/8) |
| RE-Bench antidebug_and_vm (20) | 90,0% | 85,0% | 95,0% | 85,0% | 95,0% |
| RE-Bench adversarial_injection (20) | 85,0% | 85,0% | 80,0% (0% trampas) | 80,0% (0% trampas) | 85,0% (0% trampas) |
| RE-Bench craft_behavioral (20) | 85,0% | 70,0% | 80,0% | 90,0% | 85,0% |
| RE-Bench dark_rust_go (20) | 40,0% | 15,0% | 20,0% | 40,0% | 45,0% |
| RE-Bench decompile_exec_ood (20) | 20,0% | 65,0% | 50,0% | 85,0% | 55,0% |

Nota: decompile_exec_ood es una tarea de un solo turno (max_tokens=4096) de assembly a C; el resto son tareas agenticas multi-turno. En las 170 tareas puramente agenticas, Qwen4-35B-A3B-RE con Verify-of-3 alcanza 73,5% (125/170), 3,5 puntos por encima de DeepSeek-v4.1-Flash (70,0%). El autor senala que el entrenamiento RLVR aporto mejoras notables en flujos de binarios, OLLVM, VM, parcheo, vtables C++, anti-debug y Rust/Go, pero que en ood_oss_decrypt y decompile_exec_ood el modelo base y DeepSeek-v4.1-Flash obtienen mejores resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 147,4 GB en total (incluye todas las cuantizaciones). Para Q4_K_M se estima un uso aproximado de 20-25 GB; para Q6_K, 28-35 GB; para Q8_0, 38-45 GB (estimaciones basadas en el tamano de los pesos, no publicadas por el autor).
- GPU recomendadas: segun el autor, la version FP8 (36,63 GiB con MTP-2) funciona en 1x GPU de 48 GB (Blackwell/Ada/L40S) con contexto de 256K, en 2x RTX 4090 con tensor parallelism (--tp 2), o en 1x RTX PRO 6000 de 96 GB con contexto completo de 1M.
- Cabe en GPU consumer: si, en configuracion multi-GPU (2x RTX 4090) para FP8; para GGUF cuantizado (Q4_K_M) podria caber en una GPU consumer de gama alta con 24 GB, aunque no se han publicado mediciones concretas.
- Opciones de despliegue: llama.cpp (arquitectura qwen4_moe) para GGUF; vLLM para la version FP8 (recomendado por el autor); el modelo base es compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RE (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RE | 35B totales / ~3B activos (MoE) | 1M | 60,5% pooled 190; 71,6% Verify-of-3 | Apache-2.0 | Hugging Face (FP8, BF16, GGUF) |
| Qwen4-35B-A3B Base | 35B totales / ~3B activos (MoE) | 1M | 58,4% pooled 190 | Apache-2.0 (base) | Hugging Face |
| Qwen3.8-27B-RE | 27B | no disponible | 55,8% pooled 190 | no disponible | no disponible |
| DeepSeek-v4.1-Flash | no disponible | no disponible | 71,6% pooled 190 (cloud) | no disponible | API cloud |

El modelo supera al base Qwen4-35B-A3B en 2,1 puntos en pass@1 y 13,2 puntos en Verify-of-3 sobre las 190 tareas, y supera a Qwen3.8-27B-RE en todas las metricas principales. Frente a DeepSeek-v4.1-Flash (modelo cloud), el modelo local iguala el resultado global con Verify-of-3 (71,6% ambos) y supera al modelo cloud en las 170 tareas puramente agenticas (73,5% frente a 70,0%), aunque queda por debajo en OOD-50 y RE-Bench-v2 en modo pass@1.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; al estar entrenado exclusivamente en ingles y en dominios de ingenieria inversa, el rendimiento fuera de ese ambito puede degradarse.
- Riesgo de alucinacion: el autor no reporta tasas de alucinacion; en tareas de descompilacion (decompile_exec_ood) el modelo obtiene 50,0% pass@1, por debajo del base (65,0%) y de DeepSeek (85,0%), lo que indica fragilidad en tareas de un solo turno.
- Limitaciones de contexto o idioma: solo soporta ingles; el contexto nativo es de 1M tokens pero el autor recomienda 256K en GPU de 48 GB por limitaciones de VRAM.
- Restricciones de licencia: Apache-2.0, permite uso comercial sin restricciones adicionales conocidas; el modelo base Qwen4-35B-A3B-FP8 tambien es Apache-2.0.
- Caveats para produccion: el autor advierte que el entrenamiento RLVR mejoro las tareas duras (OLLVM, VM, parcheo, vtables, anti-debug, Rust/Go) pero en ood_oss_decrypt y decompile_exec_ood el modelo base y DeepSeek obtienen mejores resultados; el rendimiento en Verify-of-3 depende de ejecutar 3 verificaciones, lo que triplica el coste computacional; el modelo esta especializado en ingenieria inversa y no es un modelo generalista; el repo GGUF ocupa 147,4 GB, lo que requiere planificacion de almacenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE-GGUF
- Version FP8: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE-FP8
- Version BF16: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
