# HelloHello1337/Qwen4-35B-A3B-RE

## Resumen

Qwen4-35B-A3B-RE es un ajuste fino de tipo agente para ingeniería inversa de binarios, desarrollado por el usuario HelloHello1337 sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. Se trata de un modelo MoE de 35B parámetros totales con aproximadamente 3B activos por token, construido sobre una arquitectura híbrida de 40 capas que combina Gated DeltaNet con Qwen Sparse Attention y una ventana de contexto nativa de 1M tokens. El autor lo presenta como un modelo "clean-room" con licencia Apache-2.0, entrenado sin fase SFT previa (estilo R1-Zero) mediante RLVR on-policy con DAPO y Dr. GRPO.

El problema que aborda es la automatización de tareas de análisis de binarios: descompilación, parcheo, reconstrucción de estructuras C++, análisis de máquinas virtuales ofuscadas y creación de PoC de vulnerabilidades. Para ello se entrena contra verificadores ejecutables deterministas (gcc, emulación Unicorn, Z3, oráculos criptográficos) y contra cuatro esquemas de herramientas MCP de desensambladores: Ghidra, IDA Pro, Binary Ninja y radare2, junto con un bucle de ejecución de Python en sandbox.

Su relevancia radica en que es uno de los pocos ajustes abiertos orientados específicamente a agentes de ingeniería inversa con verificación ejecutable, y en que preserva de forma bit-exacta los pesos FP8 del modelo base, el sistema de decodificación especulativa MTP y las tablas de embeddings, lo que permite servir el modelo con aceleración especulativa sin pérdida de calidad respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas Gated DeltaNet + Qwen Sparse Attention |
| Parametros totales | 35B |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | FP8 (checkpoint recomendado), BF16, GGUF Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 y BF16), GGUF (llama.cpp, arquitectura qwen4_moe) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen4-35B-A3B: un MoE con 40 capas que alterna capas de atención lineal Gated DeltaNet con capas de Qwen Sparse Attention, lo que permite sostener un contexto de 1M tokens con coste computacional subcuadrático en las capas DeltaNet. Incluye además decodificación especulativa nativa mediante Multi-Token Prediction (MTP), con 1.565 pesos MTP en FP8 y 31 en BF16, que el ajuste preserva intactos.

El entrenamiento es un RLVR (Reinforcement Learning with Verifiable Rewards) on-policy sin fase SFT, siguiendo el paradigma R1-Zero, con los algoritmos DAPO y Dr. GRPO. Las recompensas provienen de verificadores ejecutables deterministas: compilación con gcc, emulación con Unicorn, resolución con Z3, oráculos criptográficos y oráculos de crafting de entradas, además de trampas de inyección de prompt para penalizar comportamientos manipulables. El ajuste se aplica únicamente sobre 250 proyecciones LoRA hoja (atención lineal, self-attention y expertos compartidos del MLP), fusionadas en FP32 sobre solo 7 de los 33 shards; ningún tensor se recuantiza, y los pesos de visión, las tablas de embeddings PLE/Engram de 20B y los pesos MTP permanecen bit-exactos.

## Capacidades

- Razonamiento multi-turno orientado a agentes con hasta 18 turnos por tarea en el harness de evaluación.
- Uso de herramientas MCP de desensambladores: Ghidra, IDA Pro, Binary Ninja y radare2.
- Ejecución de código Python en sandbox dentro del bucle agéntico (run_python).
- Descompilación de ensamblador a C y análisis de binarios compilados.
- Reconstrucción de estructuras C++ (vtables) y de máquinas virtuales personalizadas.
- Análisis de ofuscación OLLVM (control flow flattening, MBA).
- Creación de PoC de vulnerabilidades y parcheo de binarios.
- Detección y resistencia a inyección de prompt (0,0% de fallos en trampas en la evaluación reportada).
- Decodificación especulativa MTP integrada para acelerar la inferencia.
- Soporte de tool calling y parsers de razonamiento nativos en vLLM (tool-call-parser qwen4, reasoning-parser qwen4).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Automatización de triaje de malware: el modelo puede recibir un binario sospechoso, invocar las herramientas de Ghidra o radare2 vía MCP para extraer funciones y cadenas, y ejecutar código Python en sandbox para validar hipótesis sobre su comportamiento, todo dentro de un mismo bucle agéntico de hasta 18 turnos.
- Análisis de ofuscación en muestras protegidas con OLLVM: con un 50% de acierto en pass@1 y 62,5% con verificación de 3 muestras en la categoría l4_ollvm_fla_mba, es adecuado como primer filtro para deshacer control flow flattening y simplificar expresiones MBA antes de la revisión manual.
- Reconstrucción de vtables de C++ en binarios sin símbolos: la categoría l4_cpp_vtable_reimpl pasa del 25% del base al 50% en pass@1 y al 87,5% con verificación de 3, lo que lo hace útil para recuperar jerarquías de clases en procesos de reingeniería de software legacy.
- Generación de PoC de vulnerabilidades: en l4_vuln_poc_craft obtiene 37,5% en pass@1 y 75% con verificación de 3, lo que permite usarlo como generador de candidatos que luego se validan con el verificador ejecutable antes de su explotación real.
- Análisis de binarios compilados en Rust y Go: aunque es la categoría más débil (20% en dark_rust_go), sigue doblando al base (15%) y puede emplearse para tareas de reconocimiento inicial en estos ecosistemas.
- Asistente de ingeniería inversa en IDE: integrado vía API compatible con OpenAI en vLLM, el modelo puede responder consultas sobre funciones descompiladas, sugerir renombrados de símbolos y proponer parches, aprovechando el contexto de 1M tokens para mantener en memoria módulos completos.
- Detección de inyección de prompt en pipelines de análisis: dado su entrenamiento con trampas adversariales (0% de fallos en la suite adversarial_injection), puede usarse como componente de confianza en flujos donde el binario de entrada contiene texto malicioso dirigido al modelo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 190 tareas ejecutables retenidas (temperatura 0,6, top_p 0,95, top_k 20, max_turns 18, max_model_len 32768):

| Modelo / modo | Pooled 190 | 170 agénticas puras | OOD-50 | L4-OOD-40 | Pooled OOD-90 | RE-Bench-v2 |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-RE (pass@1) | 55,8% | 60,0% | 58,0% | 32,5% | 46,7% | 64,0% |
| Qwen4-35B-A3B base (pass@1) | 58,4% | 57,6% | 56,0% | 47,5% | 52,2% | 64,0% |
| Qwen4-35B-A3B-RE (pass@1) | 60,5% | 61,8% | 56,0% | 55,0% | 55,6% | 65,0% |
| Qwen4-35B-A3B-RE (Verify-of-3) | — | — | 58,0% | 85,0% | 70,0% | — |

Desglose por categoría (pass@1 / Verify-of-3):

| Categoría (n) | Q3.8-RE | Base Qwen4 | Qwen4-RE | Qwen4-RE V3 |
|---|---|---|---|---|
| ood_oss_craft (20) | 55,0% | 75,0% | 70,0% | 70,0% |
| ood_oss_decrypt (30) | 60,0% | 43,3% | 46,7% | 50,0% |
| l4_bin_patch_craft (8) | 87,5% | 75,0% | 75,0% | 100,0% |
| l4_custom_vm_craft (8) | 50,0% | 50,0% | 62,5% | 100,0% |
| l4_cpp_vtable_reimpl (8) | 12,5% | 25,0% | 50,0% | 87,5% |
| l4_vuln_poc_craft (8) | 0,0% | 62,5% | 37,5% | 75,0% |
| l4_ollvm_fla_mba (8) | 12,5% | 25,0% | 50,0% | 62,5% |
| antidebug_and_vm (20) | 90,0% | 85,0% | 95,0% | — |
| adversarial_injection (20) | 85,0% | 85,0% | 80,0% | — |
| craft_behavioral (20) | 85,0% | 70,0% | 80,0% | — |
| dark_rust_go (20) | 40,0% | 15,0% | 20,0% | — |
| decompile_exec_ood (20) | 20,0% | 65,0% | 50,0% | — |

Rendimiento de inferencia (batch=1, RTX PRO 6000 Blackwell 96 GB, vLLM, generaciones de 512 tokens):

| Modo de servicio | Decode medio | Pico | Aceleración |
|---|---|---|---|
| Baseline sin MTP | 158,18 tok/s | 158,31 tok/s | 1,00x |
| MTP con 1 token especulativo | 220,84 tok/s | 223,36 tok/s | 1,40x |
| MTP con 2 tokens especulativos | 255,40 tok/s | 271,71 tok/s | 1,61x |

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 ocupa aproximadamente 35 GB de pesos, por lo que necesita al menos 48 GB de VRAM para inferencia con contexto moderado. El BF16 completo pesa 113,65 GB y requiere 2x H100 80 GB o 2x A100 80 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (la usada por el autor), H100 80 GB, 2x RTX 4090 para el checkpoint FP8 según la model card.
- Consumer GPU: el checkpoint FP8 cabe en una RTX 4090 de 24 GB solo con cuantización GGUF Q4_K_M o Q6_K vía llama.cpp; con FP8 completo no cabe en una sola consumer GPU de 24 GB.
- Opciones de despliegue: vLLM con --trust-remote-code, --language-model-only, --kv-cache-dtype fp8, --mamba-ssm-cache-dtype float32 y --enable-auto-tool-choice; llama.cpp con la arquitectura qwen4_moe para los GGUF.
- Latencia y throughput: 255 tok/s de decode en batch=1 con MTP de 2 tokens en RTX PRO 6000 Blackwell; sin MTP, 158 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pooled 190 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RE | 35B totales / ~3B activos | 1M | 60,5% | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M | 58,4% | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-RE | 27B (denso) | no disponible | 55,8% | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluación del autor; no se dispone de datos frente a modelos frontera cerrados en el mismo harness.

## Limitaciones y advertencias

- El modelo solo declara inglés como idioma soportado; el rendimiento en castellano no está evaluado.
- En la categoría dark_rust_go cae al 20% en pass@1, por debajo del 40% de Qwen3.8-27B-RE, lo que indica debilidad en binarios de Rust y Go.
- En decompile_exec_ood (descompilación de una sola pasada) baja al 50% frente al 65% del base: el ajuste mejora el comportamiento agéntico multi-turno pero degrada la descompilación directa.
- En ood_oss_decrypt (46,7% pass@1) está por debajo del base (43,3%) y de Qwen3.8-27B-RE (60%): el ajuste no mejora de forma consistente el descifrado de ofuscaciones.
- Riesgo de alucinación inherente a un modelo entrenado sin SFT: puede generar APIs o funciones inexistentes en el binario analizado.
- Los benchmarks son una suite interna del autor (RE-Bench-v2, OOD-50, L4-OOD-40) y no son comparables con SRE-Bench de Columbia/Vals AI ni con evaluaciones de terceros.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.
- Aunque la licencia es Apache-2.0, el uso en producción de análisis de malware o explotación de vulnerabilidades debe cumplir la legislación aplicable en materia de ciberseguridad.
- El despliegue requiere --trust-remote-code y código personalizado del modelo base Qwen4, lo que implica revisar el código remoto antes de ejecutarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face (BF16): https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE
- Checkpoint FP8 recomendado: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE-FP8
- GGUF (Q8_0, Q6_K, Q4_K_M): https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
