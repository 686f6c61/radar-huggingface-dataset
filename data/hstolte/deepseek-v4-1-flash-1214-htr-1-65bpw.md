# hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-1.65BPW es un cuantizacion mixta de precisión extrema (1,65 bits por peso de media) del modelo MoE DeepSeek-V4.1-Flash-1214 (549B parámetros totales), publicada por el usuario hstolte. El checkpoint emplea el formato propietario HTR-W1.1 con safetensors empaquetados, incluyendo precisión de cuarto de bit (`K1.75`, `k4=7`) en proyecciones `w13`/`w2` y `K3.00` (`k4=12`) en `w2` para las 14 capas MoE con mayor curvatura de Fisher.

Su relevancia radica en que consigue mantener el modelo completo residente en una única GPU AMD Strix Halo (128 GB de memoria unificada) con contexto de 1M tokens, algo inviable en BF16/FP8. Para ello requiere un runtime C++20 específico, HTR-Loom-Serve-DeepSeek, que no es compatible con llama.cpp, vLLM ni Transformers. Incluye además un borrador de decodificación especulativa DSpark-5 y un componente Engram de 196,6B parámetros con caché NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer disperso), cuantizacion mixta HTR-W1.1 |
| Parametros totales | 549B (incluye Engram de 196,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | HTR-W1.1 de 1,65 bpw media; `K1.75` (`k4=7`), `K3.00` (`k4=12`), `K5`/`K4` en backbone denso segun model card |
| Idiomas soportados | en, zh, multilingual (segun tags) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados HTR-W1.1 (no GGUF, no BF16/FP8 estandar) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un MoE de 549B parámetros. Esta version cuantizada conserva 80 pools enrutados y 6 pools de borrador, empaquetados en Wave32-SoA para la arquitectura `gfx1151` (AMD RDNA 4 / Strix Halo). La cuantizacion aplica un esquema asimetrico: las 14 capas MoE con mayor curvatura de Fisher (L01, L23, L27, L29-L39) reciben un plan de mayor precision (`w13` medio `K1.59`, `w2` medio `K2.37`, con introduccion de `K1.75` y `K3.00`), mientras que las 26 capas restantes son identicas byte a byte al checkpoint de 1,55 bpw. Comparte calibracion, backbone denso `K5`/`K4`, borrador DSpark-5 y Engram `lm4` en NVMe con la version de 1,55 bpw.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es el runtime HTR-Loom-Serve-DeepSeek, con kernels Low-IR especificos para `k4=7` (21 operaciones) y `k4=12` (29 operaciones `v_perm_b32`), decodificacion especulativa DSpark-5 Dynamic Tree-Shrink, cache de prefijo KV en NVMe de 32 GiB y Engram empaquetado en LM4 con politica W-TinyLFU.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento y respuesta a instrucciones en ingles y chino, con soporte multilingue adicional segun tags.
- Generacion de codigo (pipeline image-text-to-text y benchmarks HumanEval+ reportados).
- Capacidades de vision / image-text-to-text segun el pipeline declarado.
- Tool calling mediante sintaxis `|DSML|` en el runtime HTR-Loom-Serve-DeepSeek.
- Razonamiento multi-paso y uso en agentes (Terminal-Bench 2.1 y ToolEval reportados).
- Modo de decodificacion especulativa con borrador DSpark-5.
- Componente Engram de memoria externa empaquetada en LM4.

## Casos de uso

- Despliegue local en workstation AMD Strix Halo: el modelo cabe residente en 128 GB de memoria unificada con 1M de contexto y dos slots, cargando en 28,9 s con aproximadamente 3,2 GiB de memoria disponible, lo que permite ejecucion offline sin GPU de datacenter.
- Generacion de codigo en local con contexto largo: con 1M de tokens y tool calling `|DSML|`, puede recibir repositorios completos y ejecutar ciclos de edicion de codigo verificada (HumanEval+ 95,73% reportado).
- Agentes de terminal y automatizacion: el rendimiento reportado en Terminal-Bench 2.1 (75,0% en S1) y ToolEval (91/100) lo hace adecuado para tareas de agentes con llamadas a herramientas.
- Asistente conversacional multilingue con memoria de prefijo: la cache de prefijo RAM de 256 MiB y la cache KV en NVMe de 32 GiB permiten reutilizar contextos de conversacion largos entre sesiones.
- Analisis de imagenes y documentos largos: el pipeline image-text-to-text permite procesar imagenes acompanadas de contextos extensos.
- Investigacion de cuantizacion extrema: sirve como referencia reproducible para estudiar el compromiso entre bits por peso, fidelidad KL y memoria en modelos MoE, con scripts de reproduccion publicados.
- Evaluacion de decodificacion especulativa: el borrador DSpark-5 permite medir el efecto de la especulacion dinamica sobre latencia en modelos cuantizados.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| QuantMark Top-1 exacto fp64 | 81,88% |
| QuantMark KL fp64 (vocabulario completo) | 0,2160 |
| KLD4 KL (reduccion frente a HTR 1.55) | -11,0% |
| KLD4 KL (reduccion frente a SAGE-REXL3 1.55) | -35,5% |
| KLD4 KL (reduccion frente a Mia EXL3 1.55) | -42,6% |
| KLD4 KL (reduccion frente a tekosML EXL3 1.60) | -50,4% |
| HumanEval+ | 95,73% (157/164) |
| AA-LCR | 84,0% (84/100, 0 bucles) |
| Terminal-Bench 2.1 S1 | 75,0% (6/8) |
| ToolEval Standard-69 | 91/100 |
| Throughput de generacion (1M contexto, Python) | 52,3 tok/s (39,8 greedy / 37,5 T=1.0 en 8 prompts) |
| Prefill a 4K (Engram NVMe en frio) | 1.161 tok/s |

Datos de rendimiento adicionales del runtime: coste de 1,5%-3,1% de latencia por paso frente al checkpoint de 1,55 bpw, con cero spills de registros VGPR en los kernels `k4=7` y `k4=12`.

## Requisitos de hardware

- VRAM/memoria unificada: 114,45 GiB de pesos totales (112,27 GiB en slabs de GPU + 96 MiB de EmbedRowCache); requiere 128 GB de memoria unificada.
- GPU objetivo: AMD Strix Halo con Radeon 8060S (`gfx1151`), 128 GB.
- No cabe en GPU de consumo estandar (RTX 4090 24 GB, etc.) ni en A100/H100 de 80 GB sin offload agresivo.
- Runtime obligatorio: HTR-Loom-Serve-DeepSeek (C++20, sin Docker, sin PyTorch, sin Python en la ruta de servicio).
- No compatible con llama.cpp, vLLM ni Transformers.
- Almacenamiento: se recomienda NVMe por la cache KV Tier-2 de 32 GiB y el Engram `lm4` de 103 GiB en NVMe.
- Throughput reportado: 52,3 tok/s de generacion y 1.161 tok/s de prefill a 4K.
- Tiempo de arranque: 28,9 s con contexto 1M x 2 slots y DSpark-5 activos.

## Comparativa con modelos similares

| Modelo | Parametros | bpw | Tamano en disco | Contexto | QuantMark Top-1 | Licencia |
|---|---|---|---|---|---|---|
| HTR 1.65 bpw (este) | 549B MoE | 1,65 | 114,45 GiB | 1M | 81,88% | MIT |
| HTR 1.55 bpw (mismo autor) | 549B MoE | 1,55 | no disponible | 1M | no disponible | MIT |
| SAGE-REXL3 1.55 | 549B MoE | 1,55 | 298,3 GiB | no disponible | 81,74% | no disponible |
| Mia EXL3 1.55 | 549B MoE | 1,55 | no disponible | no disponible | no disponible | no disponible |
| tekosML EXL3 1.60 | 549B MoE | 1,60 | no disponible | no disponible | no disponible | no disponible |

La version de 1,65 bpw ocupa 84,4 GiB menos en disco que SAGE-REXL3 1.55 con un Top-1 ligeramente superior (81,88% frente a 81,74%) y una KL menor (0,2160 frente a 0,2225).

## Limitaciones y advertencias

- Requiere el runtime propietario HTR-Loom-Serve-DeepSeek; no funciona en llama.cpp, vLLM ni Transformers.
- Dependencia de hardware concreta: arquitectura AMD `gfx1151` (Strix Halo). No es portable a GPUs NVIDIA.
- Licencia MIT heredada del autor del quantizado; conviene verificar la licencia del modelo base DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- La cuantizacion a 1,65 bpw introduce degradacion frente al modelo sin cuantizar, aunque los benchmarks de fidelidad reportados sean competitivos; los resultados downstream son del autor y no han sido verificados de forma independiente.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni soporte de idiomas distinto de en y zh.
- El checkpoint incluye un borrador DSpark-5 y Engram que incrementan la complejidad operativa y el uso de disco/NVMe (103 GiB de Engram en NVMe).
- El repo ocupa 276 GB, por lo que el espacio de almacenamiento es un factor limitante importante.

## Enlaces

- Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Comparativas y benchmarks: https://github.com/HawgAuto/DeepSeek-1214-HTR-Quant-Comparisons
- Leaderboard QuantMark: https://github.com/kindlingai/quantmark
- PR QuantMark: https://github.com/kindlingai/quantmark/pull/22
- Checkpoint emparentado 1,55 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW
