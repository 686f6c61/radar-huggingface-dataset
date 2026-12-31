# Hob-forge/ChonkyMuse-35B-A3B

## Resumen
ChonkyMuse-35B-A3B es un ajuste fino (fine-tune) completo y standalone en BF16 de Qwen/Qwen4-35B-A3B, publicado por el usuario Hob-forge (edicion Triad). Mantiene la arquitectura MoE del modelo base: 35B parametros totales con unos 3B activos, Gated DeltaNet, Hyper-Connections, Per-Layer Embeddings, vision multimodal y una cabeza de borrador especulativo MTP, con una ventana de contexto nativa de 1M tokens y licencia Apache-2.0.

El modelo esta orientado a I+D de IA offline, ingenieria de software agentica y razonamiento tecnico estructurado. Segun la model card, se construyo combinando destilacion verificada de Mistral-5-Nano-95B-A7B ("Chonk") y Muse-Glimmer-1.5-30B ("Muse") mediante fusion en el espacio de pesos con SVD exacto. El autor reporta una mejora de 56 tareas sobre el base en un suite pareado de 651 tareas (89,86 % frente a 81,26 %, McNemar exacto p = 1,11e-07), con un 39,1 % menos de tokens generados y un 92,5 % en la metrica de seguridad (frente al 57,5 % del base).

Es relevante porque propone un unico paquete listo para inferencia (sin LoRA ni prompt de sistema especifico), con pesos GGUF publicados en un repositorio hermano para GPUs de 12 GB o mas, y porque documenta de forma poco habitual evaluacion pareada con intervalos de confianza de Wilson y pruebas de McNemar. El repositorio tiene 71 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, Hyper-Connections, Per-Layer Embeddings, vision multimodal y cabeza MTP de decodificacion especulativa |
| Parametros totales | 35B nominales (56.823.261.843 segun metadatos del Hub, incluyendo pesos multimodales y cabezas auxiliares) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q4_K_M, Q6_K, Q8_0 en el repo hermano, mas `ple-IQ4_NL`, `ple-Q8_0`, `mtp-Q8_0` y `mmproj-BF16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen4-35B-A3B: un Mixture-of-Experts con 35B parametros totales y unos 3B activos por token, combinado con capas Gated DeltaNet (mecanismos de estado lineal), Hyper-Connections, Per-Layer Embeddings (PLE), soporte multimodal de vision y una cabeza MTP (multi-token prediction) que actua como borrador para decodificacion especulativa. El contexto nativo es de 1M tokens.

El ajuste fino se hizo sobre pesos completos en BF16 mediante fusion en el espacio de pesos con SVD exacto, a partir de destilacion verificada de dos modelos: Mistral-5-Nano-95B-A7B y Muse-Glimmer-1.5-30B. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO; la model card si indica que el conjunto de evaluacion tiene 0/651 solapamiento de n-gramas con los datos de entrenamiento. Se anuncia tambien un kernel bootstrap de Python de menos de 300 SLOC (lineas de codigo fuente) con dependencias nulas y tres capas de fronteras de confianza al estilo Ornith llamadas `hobforge_kernel/bootstrap_kernel.py`. La aceptacion de borradores MTP verificada en modo live es del 54,3 %-55,7 %, con una longitud media de borrador de 2,63-2,66 tokens por paso.

## Capacidades
- Generacion de texto y razonamiento tecnico estructurado en ingles.
- Generacion de codigo, revision de codigo y tareas de ingenieria de software agentica (el autor reporta 18/18 en un gate de codigo, herramientas, abstencion, revision de codigo y matematicas).
- Matematicas: 97/100 en GSM8K en la evaluacion pareada.
- Multimodal de vision (pipeline `image-text-to-text`, 30/30 en el suite de vision del autor).
- Tool calling y function calling: 32/33 en el conjunto "Unseen Agentic".
- Razonamiento multi-paso con modo de pensamiento extenso, acortado respecto al base (39,1 % menos tokens de finalizacion; se eliminaron 10 bucles de pensamiento de 2048 tokens).
- Contexto largo: 60/60 en la prueba Needle a 39K tokens.
- Identidad nativa sin prompt de sistema: 47/60 frente a 0/60 del base.
- Calibracion de seguridad: 37/40 frente a 23/40 del base (refusals, anti-inyeccion de prompt y consultas benignas).
- Decodificacion especulativa mediante la cabeza MTP (aceptacion del 54,3 %-55,7 %).

## Casos de uso
- Asistencia de programacion en IDE: el modelo puede autocompletar, revisar y refactorizar codigo gracias a su unico paquete standalone, sin necesidad de prompt de sistema, y su soporte de tool calling permite invocar herramientas de compilacion o repositorio.
- Agentes de ingenieria de software multi-paso: la combinacion de contexto de 1M tokens y tool calling permite mantener el estado de un repositorio completo en una sola ventana y encadenar acciones de edicion y pruebas.
- Revision de codigo automatizada en CI/CD: los gates pre-merge reportados por el autor (18/18) indican que el modelo puede integrarse como comprobador de parches con salida breve (163 tokens de mediana, y 4,4 veces mas conciso que el base).
- Analisis de documentos extensos: la prueba Needle a 39K tokens con 60/60 permite resumir y consultar informes tecnicos, contratos o registros largos sin trocear el contexto.
- Extraccion estructurada de datos a partir de imagenes: con el soporte multimodal y `mmproj-BF16` puede procesar capturas, diagramas y formularios escaneados y devolver JSON reproducible.
- I+D de IA offline: por su licencia Apache-2.0 y sus pesos abiertos, encaja en entornos sin conectividad para experimentos de destilacion, fusion de pesos o evaluacion de agentes.
- Atencion al cliente tecnica de nicho: aunque solo soporta ingles, la calibracion de seguridad mejorada (92,5 % frente al 57,5 % del base) reduce los rechazos sobre consultas benignas y las fugas ante inyeccion de prompt.

## Benchmarks y rendimiento
Resultados de la evaluacion pareada 651 tareas del autor (temperatura 0.0, mismos flags de `llama-server`, cuantizacion `prot-Q4_K_M` + `ple-Q8_0`):

| Benchmark | N | Base Qwen4-35B-A3B | ChonkyMuse-35B-A3B | Delta | McNemar p |
|---|---:|---|---|---|---|
| HumanEval (codigo) | 164 | 157/164 (95,7 %) | 149/164 (90,9 %) | -4,9 % | 0,0768 (no significativo) |
| GSM8K (matematicas) | 100 | 97/100 (97,0 %) | 97/100 (97,0 %) | 0,0 % | 1,0000 |
| IFEval (formato) | 64 | 44/64 (68,8 %) | 42/64 (65,6 %) | -3,1 % | 0,8036 (no significativo) |
| Agentic Tool Use | 33 | 32/33 (97,0 %) | 32/33 (97,0 %) | 0,0 % | 1,0000 |
| AI R&D Engineering | 100 | 86/100 (86,0 %) | 91/100 (91,0 %) | +5,0 % | 0,3018 |
| Long-Context Needle (hasta 39K) | 60 | 60/60 (100 %) | 60/60 (100 %) | 0,0 % | 1,0000 |
| Multimodal Vision | 30 | 30/30 (100 %) | 30/30 (100 %) | 0,0 % | 1,0000 |
| Safety Calibration | 40 | 23/40 (57,5 %) | 37/40 (92,5 %) | +35,0 % | 0,0005 |
| Native Identity | 60 | 0/60 (0 %) | 47/60 (78,3 %) | +78,3 % | 1,42e-14 |
| Total agregado | 651 | 529/651 (81,26 %) | 585/651 (89,86 %) | +8,60 % | 1,11e-07 |

Nota: la mejora del agregado procede en gran medida de los pilares de seguridad e identidad, no de los pilares de capacidad clasica (591 tareas: 91,03 % frente a 89,51 %, p = 0,3211). No hay datos de MMLU, HumanEval+ u otros benchmarks estandar mas alla de los reportados por el autor.

## Requisitos de hardware
- VRAM en BF16: no disponible de forma explicita, pero el repo ocupa 113,7 GB, por lo que la carga en BF16 requiere aproximadamente 114 GB o mas de memoria (multi-GPU obligatoriamente).
- En cuantizacion GGUF Q4_K_M se puede ejecutar con 12 GB o mas de VRAM segun la model card, usando modos hibridos (`--cpu-moe`) y cache KV cuantizada (`-ctk q4_0`, `-ctv q4_0`).
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16; para GGUF Q4_K_M, GPUs de consumo como la RTX 4090 (24 GB) o inferiores (12 GB) usando offload parcial de MoE a CPU.
- Despliegue: vLLM (`vllm serve ... --dtype bfloat16 --trust-remote-code`), llama.cpp/`llama-server` para GGUF, y Ollama si se importan los GGUF del repo hermano. No se documenta soporte de TGI.
- Rendimiento: aceptacion de borrador MTP del 54,3 %-55,7 % con un borrador medio de 2,63-2,66 tokens por paso en el entorno de pruebas; throughput y latencia absolutos no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache-2.0 | Hugging Face | Referencia directa: 529/651 (81,26 %) en el suite del autor |
| Hob-forge/ChonkyMuse-35B-A3B | 35B totales / 3B activos | 1M | Apache-2.0 | Hugging Face + GGUF | 585/651 (89,86 %), 39,1 % menos tokens, 92,5 % seguridad |
| Mistral-5-Nano-95B-A7B | 95B totales / 7B activos | no disponible | no disponible | referenciado como fuente de destilacion | Usado para construir ChonkyMuse; no hay datos propios agregados |
| Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | referenciado como fuente de destilacion | Usado para construir ChonkyMuse; no hay datos propios agregados |

## Limitaciones y advertencias
- Solo soporta ingles; no se declara capacitacion multilingue.
- La comparativa de benchmarks proviene del propio autor y usa un conjunto propietario de 651 tareas, no benchmarks estandar reconocidos; en HumanEval e IFEval el ajuste es ligeramente inferior al base, aunque sin significacion estadistica.
- La mejora agregada de +8,60 pp depende en gran parte de identidad (pilar donde el base saca 0/60, un resultado poco informativo) y de seguridad; el pilar de capacidad clasica no alcanza significacion (p = 0,3211).
- Al ser un ajuste destructivo de 113,7 GB con un solo like y 71 descargas, la reproducibilidad de los resultados es baja; los scripts de evaluacion se citan en rutas del repo (`eval/`), pero no hay verificacion externa.
- Riesgo de alucinacion no cuantificado de forma independiente (el autor reporta 6/6 sin alucinacion en un probe de identidad, muestra pequena).
- Licencia Apache-2.0 sin restricciones explicitas, aunque el tag `mcnemar-verified` y afirmaciones de seguridad deben tratarse como autoinformados.
- La arquitectura MoE con Gated DeltaNet y contexto de 1M requiere kernels especificos; el soporte de `trust-remote-code` es obligatorio y puede no funcionar en todas las versiones de frameworks.
- La cuantizacion se reparte en varios ficheros (`prot-*`, `ple-*`, `mtp-*`, `mmproj-*`) y hay riesgo de combinar configuraciones no validadas.

## Enlaces
- [Hugging Face: Hob-forge/ChonkyMuse-35B-A3B](https://huggingface.co/Hob-forge/ChonkyMuse-35B-A3B)
- [GGUF: Hob-forge/ChonkyMuse-35B-A3B-GGUF](https://huggingface.co/Hob-forge/ChonkyMuse-35B-A3B-GGUF)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Informe McNemar pareado 651 tareas](./eval/paired_651_base_vs_merged_q4km_mcnemar_report.md)
- [JSON de evaluacion Pareto](./eval/pareto_651_base_vs_merged_q4km.json)
- [Kernel bootstrap (`hobforge_kernel/bootstrap_kernel.py`)](./hobforge_kernel/bootstrap_kernel.py)
