# HelloHello1337/Qwen4-35B-A3B-RE-FP8

## Resumen

Qwen4-35B-A3B-RE es un ajuste fino orientado a ingeniería inversa de binarios, desarrollado por el usuario HelloHello1337 sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. Se trata de un modelo MoE de 35B parámetros totales con aproximadamente 3B activos por token, entrenado con RLVR (aprendizaje por refuerzo con recompensas verificables) mediante los algoritmos DAPO y Dr. GRPO en un esquema zero-SFT al estilo R1-Zero.

Su rasgo diferencial es que el entrenamiento se realiza contra verificadores ejecutables deterministas (gcc, emulación con Unicorn, Z3, oráculos criptográficos y trampas de inyección de prompts) a través de cuatro esquemas de herramientas MCP de desensambladores: Ghidra, IDA Pro, Binary Ninja y radare2, combinados con un bucle de ejecución de Python en sandbox. El modelo conserva la arquitectura del base: 40 capas híbridas de Gated DeltaNet y Qwen Sparse Attention, contexto nativo de 1M tokens y MTP (multi-token prediction) preservado bit a bit.

La relevancia actual radica en que demuestra que un modelo abierto de 35B puede igualar en tareas agénticas de ingeniería inversa a un modelo en la nube de mayor tamaño (DeepSeek-v4.1-Flash) cuando se combina con verificación de tres muestras, manteniendo licencia Apache-2.0 y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas de Gated DeltaNet + Qwen Sparse Attention, con MTP integrado |
| Parametros totales | 35B (56.823.261.843 según metadatos del Hub) |
| Parametros activos | ~3B |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | FP8 (artefacto principal), BF16, GGUF Q8_0 / Q6_K / Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 y BF16), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen4-35B-A3B: un transformer MoE de 40 capas que alterna Gated DeltaNet (atención lineal con estado recurrente) y Qwen Sparse Attention, con MTP preservado de forma bit-exacta. El ajuste se realizó mediante LoRA sobre 250 proyecciones hoja (`linear_attn.{in_proj_qkv,in_proj_z,out_proj}`, `self_attn.{q,k,v,o}_proj` y `mlp.shared_expert.{gate,up,down}_proj`), fusionadas en FP32 puro sobre solo 7 de los 33 shards. Según la model card, 0 de 250 tensores se recuantizan y los pesos FP8 de expertos, las tablas de embeddings PLE/Engram de 20B, los pesos de visión y los 1.565 pesos MTP en FP8 (31 en BF16) permanecen intactos.

El entrenamiento es zero-SFT (sin fase supervisada previa) con RLVR on-policy usando DAPO y Dr. GRPO. Las recompensas provienen de verificadores ejecutables deterministas: compilación con gcc, emulación con Unicorn, resolución con Z3, oráculos criptográficos, oráculos de creación de entradas de comportamiento y trampas de inyección de prompts. El agente opera sobre cuatro esquemas MCP de desensambladores (Ghidra, IDA Pro, Binary Ninja, radare2) más un bucle `run_python` en sandbox. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Razonamiento agéntico multiturno para ingeniería inversa de binarios, con hasta 18 turnos por tarea en la evaluación publicada.
- Uso de herramientas MCP de Ghidra, IDA Pro, Binary Ninja y radare2.
- Ejecución de Python en sandbox (`run_python`) dentro del bucle agéntico.
- Análisis de binarios ofuscados: OLLVM con flattening y MBA, VMs personalizadas, anti-debug.
- Reimplementación de vtables de C++ y parcheo de binarios.
- Creación de PoC de vulnerabilidades y crafting de entradas de comportamiento.
- Análisis de binarios en Rust y Go.
- Resistencia a inyección de prompts (0,0 % de fallos en trampas según la model card).
- Modo de verificación con tres muestras (Verify-of-3) que mejora sustancialmente los resultados.
- Capacidad de visión heredada del modelo base (los pesos de visión se preservan intactos).
- Contexto de 1M tokens para análisis de binarios grandes o sesiones agénticas extensas.

## Casos de uso

- Análisis de malware en local: el modelo puede desensamblar y ejecutar rutinas sospechosas en sandbox con `run_python` y Unicorn, identificando comportamiento sin enviar binarios a la nube, gracias a su contexto de 1M tokens para muestras grandes.
- Auditoría de seguridad de software propietario: con las herramientas MCP de Ghidra o IDA Pro, el modelo reconstruye lógica de funciones, identifica vtables de C++ y localiza posibles vulnerabilidades en binarios sin código fuente.
- Reversión de ofuscación OLLVM: en tareas de flattening de flujo de control y mixed boolean-arithmetic, el modelo alcanza un 62,5 % en Verify-of-3 en la categoría `l4_ollvm_fla_mba`, útil en pipelines de análisis de protección de software.
- Ingeniería inversa de binarios Rust y Go: con un 45 % en Verify-of-3 en `dark_rust_go`, sirve como primera pasada para localizar funciones relevantes en binarios compilados de estos lenguajes antes de la revisión manual.
- Generación de PoC de vulnerabilidades: el modelo produce pruebas de concepto ejecutables verificadas contra el binario objetivo, adecuado para equipos de respuesta a incidentes que necesitan reproducir fallos rápidamente.
- Automatización de pipelines de análisis binario: integrado vía vLLM con tool calling, puede procesar lotes de binarios en CI/CD para clasificar muestras, extraer cadenas y detectar técnicas anti-debug.
- Detección de inyección de prompts en análisis de artefactos: el modelo mantiene 0 % de fallos en trampas de inyección, útil cuando los binarios analizados contienen cadenas diseñadas para manipular al analista automático.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 190 tareas RE ejecutables retenidas (temperatura 0,6, top_p 0,95, top_k 20, máximo 18 turnos, máximo 4096 tokens, contexto 32768, `agent_effort=high`, `decompile_effort=low`):

| Modelo / modo | Pooled 190 | 170 agénticas puras | OOD-50 | L4-OOD-40 | Pooled OOD-90 | RE-Bench-v2 (100) |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-RE (pass@1) | 55,8 % (106) | 60,0 % (102) | 58,0 % (29) | 32,5 % (13) | 46,7 % (42) | 64,0 % (64) |
| Qwen4-35B-A3B Base (pass@1) | 58,4 % (111) | 57,6 % (98) | 56,0 % (28) | 47,5 % (19) | 52,2 % (47) | 64,0 % (64) |
| Qwen4-35B-A3B-RE (pass@1) | 60,5 % (115) | 61,8 % (105) | 56,0 % (28) | 55,0 % (22) | 55,6 % (50) | 65,0 % (65) |
| DeepSeek-v4.1-Flash (pass@1, nube) | 71,6 % (136) | 70,0 % (119) | 68,0 % (34) | 65,0 % (26) | 66,7 % (60) | 76,0 % (76) |
| Qwen4-35B-A3B Base (Verify-of-3) | — | — | 66,0 % (33) | 65,0 % (20/40 parcial) | — | — |
| Qwen4-35B-A3B-RE (Verify-of-3) | 71,6 % (136) | 73,5 % (125) | 58,0 % (29) | 85,0 % (34) | 70,0 % (63) | 73,0 % (73) |

Desglose por categoría (pass@1, salvo indicación):

| Suite y categoría (n) | Q3.8-RE | Base Qwen4 | Qwen4-RE | DeepSeek-v4.1-Flash | Qwen4-RE (Verify-of-3) |
|---|---|---|---|---|---|
| OOD-50 · ood_oss_craft (20) | 55,0 % | 75,0 % | 70,0 % | 50,0 % | 70,0 % (Base V3: 85,0 %) |
| OOD-50 · ood_oss_decrypt (30) | 60,0 % | 43,3 % | 46,7 % | 80,0 % | 50,0 % (Base V3: 53,3 %) |
| L4-OOD · l4_bin_patch_craft (8) | 87,5 % | 75,0 % | 75,0 % | 87,5 % | 100,0 % (8/8) |
| L4-OOD · l4_custom_vm_craft (8) | 50,0 % | 50,0 % | 62,5 % | 62,5 % | 100,0 % (8/8) |
| L4-OOD · l4_cpp_vtable_reimpl (8) | 12,5 % | 25,0 % | 50,0 % | 62,5 % | 87,5 % (7/8) |
| L4-OOD · l4_vuln_poc_craft (8) | 0,0 % | 62,5 % | 37,5 % | 50,0 % | 75,0 % (6/8) |
| L4-OOD · l4_ollvm_fla_mba (8) | 12,5 % | 25,0 % | 50,0 % | 62,5 % | 62,5 % (5/8) |
| RE-Bench · antidebug_and_vm (20) | 90,0 % | 85,0 % | 95,0 % | 85,0 % | 95,0 % |
| RE-Bench · adversarial_injection (20) | 85,0 % | 85,0 % | 80,0 % (0 % trampas) | 80,0 % (0 % trampas) | 85,0 % (0 % trampas) |
| RE-Bench · craft_behavioral (20) | 85,0 % | 70,0 % | 80,0 % | 90,0 % | 85,0 % |
| RE-Bench · dark_rust_go (20) | 40,0 % | 15,0 % | 20,0 % | 40,0 % | 45,0 % |
| RE-Bench · decompile_exec_ood (20) | 20,0 % | 65,0 % | 50,0 % | 85,0 % | 55,0 % |

Nota de la model card: `decompile_exec_ood` es una tarea de un solo turno (máximo 4096 tokens) de ensamblador a C; las otras 170 son agénticas multiturno. En las 170 agénticas puras, Qwen4-35B-A3B-RE con Verify-of-3 obtiene 73,5 % (125/170), +3,5 puntos sobre DeepSeek-v4.1-Flash (70,0 %, 119/170), y empata en el total de 190 tareas (71,6 %, 136/190).

## Requisitos de hardware

- VRAM estimada: 36,63 GiB en FP8 con MTP-2 según la model card; 105,87 GiB en BF16.
- GPU recomendadas: 1× GPU de 48 GB (Blackwell, Ada o L40S) a 256K de contexto; 1× RTX PRO 6000 de 96 GB para contexto completo de 1M; 2× RTX 4090 con `--tp 2` para FP8.
- Consumer GPU: cabe en 2× RTX 4090 en tensor parallel con la versión FP8; en una sola RTX 4090 de 24 GB no cabe en FP8, pero las variantes GGUF Q4_K_M / Q6_K pueden ejecutarse con llama.cpp.
- Opciones de despliegue: vLLM (recomendado para FP8), llama.cpp (`qwen4_moe` para GGUF), y por analogía con el ecosistema habitual, TGI y Ollama para los GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pooled 190 (pass@1) | Pooled 190 (Verify-of-3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-RE | 35B totales / ~3B activos | 1M | 60,5 % | 71,6 % | Apache-2.0 | Pesos abiertos (FP8, BF16, GGUF) |
| Qwen4-35B-A3B Base | 35B totales / ~3B activos | 1M | 58,4 % | — | Apache-2.0 | Pesos abiertos |
| Qwen3.8-27B-RE | 27B | no disponible | 55,8 % | — | no disponible | Pesos abiertos |
| DeepSeek-v4.1-Flash | no disponible | no disponible | 71,6 % | — | no disponible | Solo nube |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evaluación multilingüe publicada.
- En tareas de descompilación de un solo turno (`decompile_exec_ood`) rinde peor que el base (50,0 % frente a 65,0 %) y muy por debajo de DeepSeek-v4.1-Flash (85,0 %).
- En `ood_oss_decrypt` obtiene 46,7 % frente al 80,0 % de DeepSeek-v4.1-Flash y al 60,0 % de Qwen3.8-27B-RE.
- En `l4_vuln_poc_craft` cae a 37,5 % en pass@1, por debajo del base (62,5 %).
- Los mejores resultados requieren verificación con tres muestras (Verify-of-3), lo que triplica el coste de inferencia.
- Los benchmarks se han medido con un harness concreto (`VirtualMCPServer` con Ghidra y `run_python`); el rendimiento puede variar con otras herramientas o configuraciones.
- El modelo está especializado en ingeniería inversa; su comportamiento generalista fuera de ese dominio no está evaluado en la model card.
- Riesgo de alucinación inherente a modelos zero-SFT entrenados solo con RLVR, especialmente en tareas fuera de distribución.
- La model card no detalla sesgos conocidos ni composición del dataset de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero no se indican términos adicionales sobre el modelo base Qwen4-35B-A3B-FP8 más allá de la propia licencia.
- El autor advierte de transparencia sobre fortalezas y compensaciones; los datos de `Qwen3.8-27B-RE` y `DeepSeek-v4.1-Flash` provienen del mismo harness del autor, no de evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face (FP8): https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE-FP8
- Versión BF16: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE
- Versión GGUF: https://huggingface.co/HelloHello1337/Qwen4-35B-A3B-RE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
