# Ameame1002/PRISMA

## Resumen

PRISMA es un sistema multi-agente para respuesta de preguntas multi-salto en dominio abierto, publicado por Ameame1002 y vinculado al articulo arXiv:2601.05465. El marco descompone la consulta en subpreguntas ordenadas, recupera evidencia para cada paso, verifica la evidencia de apoyo en cada iteracion y permite reutilizar respuestas previas mediante memoria opcional. El repositorio empaqueta tres checkpoints especializados de Qwen3-4B: Planner, Solver e Inspector.

Los tres checkpoints son ajustes completos por parametros de Qwen/Qwen3-4B-Instruct-2507, con licencia Apache 2.0. El Planner divide la pregunta, el Solver responde cada subpregunta citando pasajes y el Inspector controla cada paso y decide si revisar la subpregunta, volver a buscar o reintentar la respuesta. En recuperacion, el sistema indexa el corpus DPR Wikipedia de 21 millones de pasajes con BAAI/bge-m3 y reordena con BAAI/bge-reranker-v2-m3.

Es relevante ahora porque plantea una alternativa reproducible y pequena (4B por agente) frente a pipelines RAG de gran tamano para multi-hop QA, con configuraciones de entrenamiento, logs CSV y guias de despliegue publicados. El repo ocupa 25,7 GB y su pipeline esta orientado al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 (base Qwen/Qwen3-4B-Instruct-2507), tres checkpoints especializados |
| Parametros totales | 4B por checkpoint (Qwen3-4B-Instruct-2507); 3 checkpoints en el repo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

PRISMA no es un unico modelo: son tres checkpoints Qwen3-4B con roles diferenciados. Planner descompone la pregunta compleja en subpreguntas ordenadas; Solver responde cada subpregunta y cita los pasajes de apoyo; Inspector valida cada paso y marca si hay que revisar la subpregunta, buscar de nuevo o reintentar. La pipeline Plan–Retrieve–Inspect–Solve–Memoize puede usar memoria opcional para reutilizar respuestas entre preguntas.

Los tres son ajustes completos de Qwen/Qwen3-4B-Instruct-2507 en BF16. Planner se entrena con GRPO (8.563 prompts, 2 epocas, 266 pasos registrados, 2 GPU, recompensa especifica de rol, LR 1e-6, AdamW, batch global 512, beta KL 0.04, max completion 256). Solver se entrena con GRPO (20.000 prompts, 1 epoca, 312 pasos, 4 GPU, 3 recompensas de rol, LR 3e-6, AdamW, beta KL 0.04, max completion 512). Inspector usa SFT de calentamiento (4.937 conversaciones, 2 epocas, 617 pasos, Adafactor, LR 1e-5, 1 GPU, max completion 200) seguido de 200 pasos de GRPO con recompensa asimetrica graduada `stage_match_reward` de -1,0 a 1,2 (2.642 prompts, LR lineal 3e-6, beta KL 0, max completion 200). Los muestreos usan 8 completions por prompt, temperatura 1,0, top-p 0,9, top-k 20 y umbral de clipping 0,2.

Para recuperacion, el pipeline indexa `psgs_w100.tsv.gz` (corpus Wikipedia DPR, 21M pasajes, unos 4,4 GB comprimidos) con BAAI/bge-m3 y reordena con BAAI/bge-reranker-v2-m3.

## Capacidades

- Descomposicion de preguntas complejas en subpreguntas ordenadas mediante Planner.
- Respuesta de subpreguntas con citacion de pasajes de apoyo mediante Solver.
- Verificacion de evidencia paso a paso y control de revision/reintento mediante Inspector.
- Razonamiento multi-salto y multi-agente en pregunta-respuesta de dominio abierto.
- Integracion con retrieval-augmented generation con bge-m3 y bge-reranker-v2-m3.
- Memoria opcional para reutilizar respuestas entre consultas.
- Generacion de texto y respuestas de QA en ingles.
- Soporte de tool calling/function calling: no disponible (no documentado en la informacion).
- Modo thinking y capacidades de vision o audio: no disponibles (no documentados en la informacion).

## Casos de uso

- Investigacion academica en multi-hop QA: el pipeline permite estudiar la contribucion de planificacion, verificacion y memoria sobre el corpus DPR Wikipedia de 21M pasajes.
- Asistentes de conocimiento empresarial: Planner divide preguntas compuestas sobre documentacion interna y el retriever externo aporta pasajes antes de que Solver responda con citas.
- Verificacion de respuestas con evidencia: Inspector evalua si cada respuesta esta respaldada por pasajes y dispara re-busqueda o reintento, util en entornos donde la trazabilidad es requisito.
- QA sobre Wikipedia o corpus abiertos: con bge-m3 y bge-reranker-v2-m3 se usa para consultas encadenadas que requieren varias fuentes.
- Pipelines RAG con presupuesto de hardware reducido: al usar checkpoints de 4B, se puede desplegar en GPU consumer o de gama media frente a alternativas de 70B.
- Sistemas de agentes de investigacion: la memoria opcional permite reutilizar respuestas entre preguntas relacionadas, reduciendo recuperaciones repetidas.
- Reproduccion de experimentos: las configuraciones, presets y logs CSV publicados permiten replicar el entrenamiento GRPO/SFT de cada rol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con checkpoints de 4B en BF16, cada agente necesita aproximadamente 8-10 GB de peso mas activaciones y KV cache (estimacion orientativa, no publicada).
- GPU de entrenamiento documentadas: Planner 2 GPU, Solver 4 GPU, Inspector 1 GPU (modelos concretos no disponibles).
- GPU recomendadas para inferencia: no disponible en la informacion; con 4B por agente y tres agentes, requiere planificar el uso concurrente.
- Cabe en GPU consumer: previsiblemente si en GPUs de 16-24 GB por agente con precision reducida, aunque el tipo de cuantizacion y los requisitos concretos no estan documentados.
- Opciones de despliegue: transformers; vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISMA (3 checkpoints) | 4B por checkpoint | no disponible | Multi-agente multi-hop QA con recuperacion | apache-2.0 | Hugging Face + GitHub |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | LLM base instruction-tuned | Apache 2.0 | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

PRISMA es un ajuste especializado de Qwen3-4B-Instruct-2507 orientado a un pipeline concreto de QA multi-hop; no es directamente comparable con LLMs generalistas del mismo tamano en tareas abiertas. No se dispone de datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier LLM, mitigado parcialmente por la verificacion del Inspector y las citas del Solver, pero no eliminado.
- Idioma: solo ingles; no apto para castellano u otros idiomas sin evaluacion adicional.
- Dependencia de retrieval externo: el rendimiento depende del indice DPR Wikipedia de 21M pasajes y de los modelos bge-m3/bge-reranker-v2-m3; no es un modelo autonomo de QA sin el pipeline completo.
- Es un sistema compuesto de tres checkpoints: el coste de inferencia es mayor que el de un unico modelo de 4B.
- Licencia Apache 2.0: permisiva para uso comercial, con atribucion a Qwen y a PRISMA; `assets/overview.png` deriva de la Figura 1 del paper (c) 2026 IEEE y mantiene sus terminos de copyright.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez de produccion no acreditada.
- No hay benchmarks publicados ni datos de contexto, cuantizacion o latencia en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Ameame1002/PRISMA
- Paper arXiv: https://arxiv.org/abs/2601.05465v3
- GitHub: https://github.com/prisma-research/PRISMA
- Guia de pipeline: https://github.com/prisma-research/PRISMA/blob/main/PRISMA_pipeline.md#setup
- Guia de retrieval: https://github.com/prisma-research/PRISMA/blob/main/retrieval/README.md#setup
- Guia de entrenamiento: https://github.com/prisma-research/PRISMA/blob/main/training/README.md
- Checkpoints: https://huggingface.co/Ameame1002/PRISMA/tree/main/PRISMA-Planner-Qwen3-4B, https://huggingface.co/Ameame1002/PRISMA/tree/main/PRISMA-Solver-Qwen3-4B, https://huggingface.co/Ameame1002/PRISMA/tree/main/PRISMA-Inspector-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Corpus DPR: https://dl.fbaipublicfiles.com/dpr/wikipedia_split/psgs_w100.tsv.gz y https://github.com/facebookresearch/DPR
- Recuperadores: https://huggingface.co/BAAI/bge-m3 y https://huggingface.co/BAAI/bge-reranker-v2-m3
