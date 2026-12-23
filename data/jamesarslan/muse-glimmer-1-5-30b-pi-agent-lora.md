# jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-LoRA

## Resumen

Muse-Glimmer-1.5-30B-Pi-Agent-LoRA es un adaptador LoRA de rango 16 (r=16, α=32) publicado por James Arslan sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, un transformer multimodal de 30B parámetros con soporte de visión y 131K tokens de contexto. El adaptador está entrenado específicamente para convertir el modelo base en un agente de programación local (coding agent) capaz de gestionar tool calling, function calling, tareas MCP y flujos de trabajo multi-paso con el harness Pi Coding Agent (OMP / oh-my-pi).

El problema que resuelve es la brecha de rendimiento entre modelos base y agentes especializados en entornos locales: el autor reporta una mejora de +3,69 pp en una evaluación de 8 suites (411/488, 84,22%) frente al modelo stock, con +10,00 pp en BFCL v3 (79/90) y 95% en tareas duras de Pi Coding Agent. La relevancia actual radica en que todo el pipeline (DFlash-2 + visión + contexto de 131K) cabe en una única RTX 5090 con ~21,5-21,8 GiB de VRAM, lo que lo posiciona como una opción de agente local de alto rendimiento sin depender de API externas.

El adaptador se distribuye como pesos PEFT (safetensors) y también hay una versión fusionada en GGUF `Q4_K_M` publicada por el mismo autor para Apple Silicon/Metal sin necesidad de cargar el LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Muse-Glimmer 1.5 30B) con adaptador LoRA PEFT |
| Parametros totales | 30B (modelo base); adaptador LoRA de rango 16 sobre 416 módulos de texto (832 tensores de factor) |
| Parametros activos | no disponible |
| Longitud de contexto | 131K tokens |
| Tipos de cuantizacion | GGUF (UD-Q4_K_XL, Q4_K_M), safetensors (PEFT) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (pesos base: meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (versión fusionada) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B parámetros con capacidad de visión y ventana de 131K tokens. El adaptador es un LoRA de rango 16 con α=32 entrenado mediante QR-SVD consensus de 3 semillas sobre los 416 módulos de texto del modelo base, generando 832 tensores de factor. El entrenamiento utiliza Dual-Gate OC-MC-DPOP (una variante de DPO con doble compuerta) y una técnica de model soup para combinar los adaptadores resultantes de las tres semillas.

El autor menciona el uso de DFlash-2 (decodificación especulativa) durante la inferencia, lo que permite alcanzar velocidades de 238-308 tok/s en decodificación de un solo slot en una RTX 5090. También se reporta un throughput agregado de 205,4 tok/s con 4 workers en modo swarm. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el detalle del proceso de RLHF/DPO más allá de la mención a Dual-Gate OC-MC-DPOP.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de esfuerzo configurable (low effort / high effort / xHigh).
- Programación y tareas de coding agent: resolución de problemas de código, tareas de SWE-agent y ejecución de tareas duras del harness Pi Coding Agent (95% en la suite de 20 tareas).
- Tool calling y function calling con soporte específico para BFCL v3 (87,78% en high effort) y When2Call (65,74% en high effort).
- Soporte de agentes y MCP (Model Context Protocol) mediante el harness Pi Coding Agent / OMP / oh-my-pi.
- Capacidad multimodal de visión heredada del modelo base.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).
- Decodificación especulativa mediante DFlash-2 para acelerar la inferencia local.
- Seguimiento estricto de instrucciones (IFEval Prompt-Strict: 88,33% en high effort).
- Razonamiento matemático (GSM8K 98,33%, MATH-500 92,5%) y científico (GPQA-Diamond 85% en high effort, 88,33% en xHigh).

## Casos de uso

- Agente de programación local en una RTX 5090: el adaptador convierte el modelo base en un coding agent que ejecuta tareas de Pi 1.10.0 Hard con 95% de acierto, integrándose en el harness OMP para flujos de edición de código, ejecución de comandos y verificación de cambios sin salir de la máquina local.
- Automatización de tool calling en pipelines de CI/CD: con 87,78% en BFCL v3 y 65,74% en When2Call, el modelo puede decidir cuándo invocar una herramienta y cuál, integrándose en flujos de build, test y despliegue mediante function calling.
- Asistente de atención al cliente con contexto largo: los 131K tokens de ventana permiten mantener conversaciones multi-turno extensas con historial completo y documentación de producto adjunta, aunque el soporte multilingüe se limita al inglés.
- Análisis de documentos técnicos con visión: la capacidad multimodal del modelo base permite procesar capturas de pantalla, diagramas de arquitectura o tablas escaneadas junto con texto, útil para revisión de código en imágenes o extracción de información de documentación visual.
- Resolución de problemas matemáticos y científicos en local: con 98,33% en GSM8K, 92,5% en MATH-500 y 85% en GPQA-Diamond, el modelo es adecuado para asistencia en cálculo, estadística y preguntas de nivel graduado sin enviar datos a APIs externas.
- Despliegue de agentes en swarm con 4 workers: el throughput agregado de 205,4 tok/s permite ejecutar varios agentes en paralelo sobre una sola GPU, útil para tareas de exploración de código o generación de tests en lote.
- Evaluación y benchmarking local reproducible: el autor publica recetas fijadas, configuraciones de Pi/OMP y logs de auditoría por ítem, lo que permite reproducir la evaluación de 8 suites (488 ítems) en una RTX 5090 para validar cambios en el adaptador o en el harness.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en una evaluación local de 8 suites con 488 ítems sobre una única RTX 5090 (32 GB VRAM) + 64 GB RAM, temp=0, seed=42, high effort:

| Benchmark | Resultado | Detalle |
|---|---|---|
| 8-Suite Overall (High Effort) | 84,22% | 411/488, +3,69 pp vs Stock, Holm p=0,00333 |
| BFCL v3 Subset (High Effort) | 87,78% | 79/90, +10,00 pp vs Stock, Holm p=0,0391 |
| Pi 1.10.0 Hard Coding-Agent Tasks | 95,0% | 19/20 |
| When2Call Tool Triage (High Effort) | 65,74% | 71/108, +4,63 pp vs Stock |
| IFEval Prompt-Strict Subset | 88,33% | 53/60 |
| HumanEval+ Subset (pass@1) | 84,0% | 42/50 (42/44 ejecutables) |
| GSM8K Subset | 98,33% | 59/60 |
| MATH-500 Subset | 92,5% | 37/40 |
| GPQA-Diamond Subset | 85,0% | 51/60 (53/60 en xHigh) |

Resultados en low effort (7 suites, 428 ítems, sin GPQA-Diamond):

| Benchmark | Resultado | Detalle |
|---|---|---|
| 7-Suite Overall (Low Effort) | 83,88% | 359/428, +3,50 pp vs Stock, Holm p=0,0286 |
| BFCL v3 Subset (Low Effort) | 85,56% | 77/90, +10,00 pp vs Stock |
| When2Call Subset (Low Effort) | 63,89% | 69/108, +5,56 pp vs Stock |

Velocidad reportada: 307,6 tok/s en decodificación low effort de un solo slot, 237,8 tok/s en high effort, y 205,4 tok/s agregados con 4 workers en swarm.

## Requisitos de hardware

- VRAM estimada: ~21,5-21,8 GiB en la configuración de referencia (DFlash-2 + visión + 131K contexto) sobre una RTX 5090 de 32 GB.
- GPU recomendadas: RTX 5090 (32 GB) es la plataforma de referencia del estudio; no se reportan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en consumer GPU: sí, en RTX 5090 con 32 GB. No se confirma compatibilidad con GPU de 24 GB (RTX 4090, RTX 3090) en la información disponible.
- RAM del sistema: 64 GB en la configuración de referencia.
- Opciones de despliegue: llama.cpp (con soporte GGUF y `--lora`), versión fusionada en GGUF Q4_K_M para Apple Silicon/Metal sin cargar LoRA, y PEFT/safetensors para carga del adaptador sobre el base.
- Latencia y throughput: 307,6 tok/s low effort de un solo slot, 237,8 tok/s high effort, 205,4 tok/s agregados con 4 workers.
- Cuantizaciones: UD-Q4_K_XL (stock) y Q4_K_M (versión fusionada).

## Comparativa con modelos similares

El autor publica un leaderboard de 5 familias evaluadas en la misma mezcla de 488 tareas locales (high effort, RTX 5090):

| Configuración | Passed | Overall | BFCL (90) | W2C (108) | Velocidad / Memoria |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 + Pi-Agent v4 | 411 | 84,22% | 79 | 71 | 238-308 tok/s · 21,5 GiB |
| Muse-Glimmer 1.5 + Pi-Agent v3 | 403 | 82,58% | 77 | 69 | 238-308 tok/s · 21,5 GiB |
| Muse-Glimmer 1.5 (Stock UD-Q4_K_XL) | 393 | 80,53% | 70 | 66 | 274-314 tok/s · 19,4 GiB |
| NemoChonk-Nano 95B-A7B (MXFP4_MOE) | 391 | 80,12% | 70 | 69 | 71-75 tok/s · 30,6G + 46,4G RAM |
| Qwen4-35B-A3B + Pi-Agent v5.0 | (datos truncados en la información) | — | — | — | — |
| Sabi-Noema 1.5 27B | (no disponible en el extracto) | — | — | — | — |
| Inkling-2-Mini 25B | (no disponible en el extracto) | — | — | — | — |

La comparativa completa con las cinco familias no está íntegra en la información proporcionada; los datos de Qwen4-35B-A3B, Sabi-Noema 1.5 27B e Inkling-2-Mini 25B aparecen truncados en el extracto de la model card.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y están marcados como `verified: false`; no han sido verificados de forma independiente.
- El modelo está entrenado y evaluado únicamente en inglés (idioma declarado: en); no hay datos sobre rendimiento en castellano u otros idiomas.
- La evaluación se realizó sobre subconjuntos pequeños de cada benchmark (20-108 ítems por suite), lo que limita la significancia estadística por suite individual (el autor reporta p-valores Holm ajustados para las comparaciones principales).
- La configuración de referencia requiere una RTX 5090 (32 GB) y 64 GB de RAM; no se confirma que quepa en GPU consumer de 24 GB.
- El adaptador está diseñado específicamente para el harness Pi Coding Agent / OMP; su comportamiento fuera de ese harness no está documentado.
- Riesgo de alucinación y sesgos: no se reportan análisis específicos de sesgos ni tasas de alucinación en la información disponible.
- Licencia Apache 2.0 declarada para el adaptador, pero los pesos base pertenecen a `meta-models/Muse-Glimmer-1.5-30B`; deben revisarse las condiciones de la licencia del modelo base antes de uso comercial.
- El recuento de parámetros del adaptador no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El estudio se publicó en diciembre de 2026 y la evaluación se hizo con versiones concretas del harness (Pi 1.10.0); cambios en el harness pueden alterar los resultados.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión fusionada GGUF Q4_K_M: https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-GGUF
- Artículo de investigación interactivo: https://jamesarslan.com/rtx-5090-local-agents
- PDF del estudio (6 páginas): https://jamesarslan.com/research/muse/study.pdf
- Repositorio de recetas y configuraciones: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/recipe/muse-glimmer-1.5
- Logs de auditoría de la evaluación: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/results/rtx5090-2026-study/audit
- Release complementario de tool-dispatch: https://huggingface.co/jamesarslan/sabi-noema-1.5-Pi-Agent-LoRA
