# Ameame1002/PRISMA

## Resumen
PRISMA (Plan–Retrieve–Inspect–Solve–Memoize) es un framework multiagente para respuesta de preguntas multi-salto en dominio abierto, publicado por Ameame1002 junto con el paper arXiv:2601.05465. En lugar de un unico modelo, el repositorio distribuye tres checkpoints especializados derivados de Qwen3-4B: Planner, Solver e Inspector. Cada agente cumple un rol concreto dentro de la pipeline: descomponer la pregunta en subpreguntas ordenadas, responder cada subpregunta citando los pasajes que la sustentan e inspeccionar cada paso para decidir si se revisa la subpregunta, se repite la busqueda o se reintenta la respuesta.

El interes actual del proyecto reside en que muestra una receta de entrenamiento con RL (GRPO a parametros completos) aplicada a agentes especializados sobre un modelo base pequeno de 4B, con un Inspector que ademas pasa por SFT previo. El repositorio ocupa 25,7 GB porque contiene los tres checkpoints en safetensors y los logs CSV de entrenamiento.

No se han publicado datos de la model card sobre licencia, contexto, cuantizaciones ni benchmarks, por lo que esos campos figuran como no disponibles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B), tres checkpoints especializados |
| Parametros totales | 4B por checkpoint (Qwen3-4B); el repositorio empaqueta tres checkpoints, 25,7 GB en total |
| Parametros activos | no disponible (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en BF16/safetensors; no se listan cuantizaciones oficiales) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
PRISMA se apoya en tres copias especializadas de Qwen3-4B, cada una entrenada para un rol: Planner (descompone la pregunta en subpreguntas), Solver (responde y cita los pasajes de apoyo) e Inspector (valida el paso y decide revisar, re-buscar o reintentar). La pipeline incluye un servicio de recuperacion externo y memoria opcional para reutilizar respuestas entre preguntas.

Todos los agentes se entrenaron con GRPO de parametros completos en BF16, con clipping de 0,2, 8 completions por prompt, temperatura 1,0, top-p 0,9 y top-k 20. El Inspector recibio ademas un SFT previo. Configuracion por rol:

| Ajuste | Planner | Solver | Inspector |
|---|---:|---:|---:|
| Pasos registrados (CSV) | 1–266 | 1–312 | 1–200 |
| LR pico | 1e-6 | 3e-6 | 3e-6 |
| Schedule | Cosine | Cosine | Linear |
| Warmup | 10 % | 10 % | 0 % |
| Optimizador | AdamW | AdamW | Adafactor |
| Batch por dispositivo | 4 | 4 | 8 |
| Gradient accumulation | 64 | 32 | 4 |
| Coeficiente KL (β) | 0,04 | 0,04 | 0 |
| Max completion tokens | 256 | 512 | 200 |

No se detallan en la informacion disponible la composicion del dataset de entrenamiento ni la procedencia de los datos de recuperacion.

## Capacidades
- Planificacion: descomposicion de una pregunta compleja en subpreguntas ordenadas (Planner).
- Respuesta extractiva con citas: responde cada subpregunta indicando los pasajes que la soportan (Solver).
- Verificacion y control de flujo: revision por paso con decisiones de revisar subpregunta, repetir busqueda o reintentar respuesta (Inspector).
- Razonamiento multi-salto con recuperacion iterativa.
- Memoria opcional para reutilizar respuestas entre preguntas.
- Trabajo en pipeline multiagente, compatible con un servicio de retrieval externo.
- Solo ingles segun la metadata del modelo; el soporte multilingue no esta acreditado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Asistencia en investigacion documental: para preguntas que requieren encadenar varios hechos de distintas fuentes, el Planner genera las subpreguntas, el Solver localiza y cita pasajes y el Inspector valida cada paso antes de seguir.
- QA sobre bases de conocimiento corporativas: la pipeline se conecta a un servidor de retrieval interno y devuelve respuestas con trazabilidad a los documentos citados, lo que facilita auditoria.
- Validacion de respuestas ancladas a evidencia: el Solver cita pasajes y el Inspector marca cuando la evidencia no basta, util en entornos donde una respuesta sin respaldo es inaceptable.
- Reutilizacion con memoria entre consultas: en sesiones con preguntas relacionadas, la memoria opcional evita repetir los saltos ya resueltos y reduce llamadas al servicio de recuperacion.
- Prototipado rapido de pipelines agenticos: al soportar tres checkpoints de 4B en transformers, es viable correr el conjunto en una GPU unica y evaluar tecnicas de GRPO sobre tareas de QA.
- Investigacion en RL para agentes: los logs CSV publicados (hasta 312 pasos) permiten reproducir y analizar curvas de entrenamiento GRPO.
- Evaluacion de modelos auxiliares: los checkpoints pueden anidarse como subagentes en sistemas mas amplios que requieran planificacion y verificacion explicitas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: cada checkpoint Qwen3-4B en BF16 requiere aproximadamente 8 GB de pesos; los tres juntos en BF16 rondan 24 GB mas overhead de activaciones. La inferencia de la pipeline completa necesita servir tres modelos simultaneamente o conmutarlos.
- GPU recomendadas: A100 40/80 GB o H100 para servir los tres checkpoints a la vez en BF16; L40S/A6000 48 GB como alternativa.
- Consumer GPU: cada checkpoint individual cabe en una RTX 4090 en BF16 (ajustado con batch pequeno) y en cuantizacion 4-bit cabe en GPUs de 12-16 GB, aunque no se publican cuantizaciones oficiales.
- Despliegue: compatible con transformers; no se documentan integraciones con vLLM, Ollama, llama.cpp ni TGI, pero los pesos safetensors permiten convertir a GGUF u otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISMA | 4B por checkpoint (3 checkpoints) | no disponible | Multiagente QA multi-salto | no disponible | Hugging Face (Ameame1002/PRISMA) |
| Qwen3-4B base | 4B | no disponible | LLM generalista | no disponible | Hugging Face |
| Otros agentes QA multi-salto | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas publicas especificas no puede realizarse con la informacion disponible; PRISMA se distingue de un LLM base como Qwen3-4B en que separa planificacion, respuesta con citas y verificacion en tres agentes entrenados con GRPO, a cambio de una latencia mayor por las llamadas en cadena y del requisito de un servicio de retrieval externo.

## Limitaciones y advertencias
- Licencia: no disponible, lo que impide confirmar si se permite uso comercial. Es un riesgo relevante antes de completar una integracion en produccion.
- Solo ingles segun la metadata; comportamiento en castellano no acreditado.
- El modelo no genera respuestas autonomamente: requiere un servicio de recuperacion configurado y el orquestado de los tres agentes.
- Riesgo de alucinacion: pese a la citacion de pasajes y la verificacion del Inspector, la informacion disponible no cuantifica tasas de error.
- Sin datos de benchmarks publicados; el rendimiento en QA multi-salto no puede compararse objetivamente.
- Contexto, cuantizaciones y pipeline de inferencia no documentados.
- El proyecto se ha actualizado recientemente (2026-12-24) con 0 descargas y 0 likes; no hay senales publicas de uso en produccion.
- Posible dependencia de la calidad del corpus de recuperacion; no se describe la composicion del dataset.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Ameame1002/PRISMA
- Checkpoint Planner: https://huggingface.co/Ameame1002/PRISMA/tree/main/PRISMA-Planner-Qwen3-4B
- Checkpoint Solver: https://huggingface.co/Ameame1002/PRISMA/tree/main/PRISMA-Solver-Qwen3-4B
- Checkpoint Inspector: https://huggingface.co/Ameame1002/PRISMA/tree/main/PRISMA-Inspector-Qwen3-4B
- Paper (arXiv): https://arxiv.org/abs/2601.05465v3
- Repositorio GitHub: https://github.com/prisma-research/PRISMA
- Guia de pipeline: https://github.com/prisma-research/PRISMA/blob/main/PRISMA_pipeline.md#setup
- Logs de entrenamiento: https://huggingface.co/Ameame1002/PRISMA/resolve/main/logs/planner.csv , https://huggingface.co/Ameame1002/PRISMA/resolve/main/logs/solver.csv , https://huggingface.co/Ameame1002/PRISMA/resolve/main/logs/inspector.csv
