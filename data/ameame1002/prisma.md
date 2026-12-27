# Ameame1002/PRISMA

## Resumen

PRISMA (Plan–Retrieve–Inspect–Solve–Memoize) es un framework multiagente para question answering multi-hop en dominio abierto, publicado por un equipo de investigacion asociado al paper arXiv:2601.05465 (Liu et al., 2026). En lugar de depender de un unico modelo grande, divide la tarea en tres roles especializados, cada uno implementado como un checkpoint Qwen3-4B afinado de forma independiente: Planner (descompone la pregunta compleja en subpreguntas ordenadas), Solver (responde cada subpregunta citando los pasajes que la sustentan) e Inspector (verifica cada paso y decide si hay que reformular una subpregunta, buscar de nuevo o reintentar la respuesta).

El repositorio de Hugging Face `Ameame1002/PRISMA` agrupa los tres checkpoints bajo una unica descarga de 25,7 GB (safetensors en BF16), junto con logs de entrenamiento y assets. Los agentes se entrenaron con GRPO de parametros completos sobre Qwen3-4B, con una fase previa de SFT para el Inspector, lo que produce tres modelos de 4B especializados en lugar de uno generico. El sistema es relevante para pipelines de RAG que necesitan razonamiento iterativo con trazabilidad de evidencia y verificacion en cada salto.

El proyecto esta orientado a investigacion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia explicita y la model card solo documenta entrenamiento, rol de cada checkpoint e instrucciones de instalacion. No se publican resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), tres checkpoints especializados: Planner, Solver, Inspector |
| Parametros totales | 4B por checkpoint (Qwen3-4B); 12B agregados en el pipeline completo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se listan GGUF ni AWQ/GPTQ en el repo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

PRISMA no es un modelo unico sino una orquestacion de tres modelos Qwen3-4B con roles diferenciados. El Planner genera una lista ordenada de subpreguntas a partir de la consulta original; el Solver responde cada subpregunta y cita los pasajes recuperados que respaldan la respuesta; el Inspector audita cada paso y emite senales de control (revisar subpregunta, repetir busqueda o reintentar respuesta). El bucle Plan–Retrieve–Inspect–Solve–Memoize puede iterar: la respuesta intermedia se usa como consulta para el siguiente salto, y una memoria opcional permite reutilizar respuestas entre preguntas. La orquestacion y el servicio de retrieval se configuran segun la guia del repositorio GitHub, no dentro del repo de pesos.

El entrenamiento se realizo con GRPO de parametros completos en BF16 para los tres agentes, con SFT previo solo para el Inspector (KL coeficient 0, lo que indica un regimen distinto al de los otros dos). Configuracion documentada: learning rate pico 3e-6 en los tres; schedule coseno para Planner y Solver, lineal para Inspector; warmup del 10% en Planner y Solver y 0% en Inspector; optimizador AdamW para Planner y Solver, Adafactor para Inspector; batch por dispositivo 4/4/8 y acumulacion de gradientes 32/32/4; coeficiente KL (β) 0.04/0.04/0; maximo de tokens de completado 256/512/200. Cada run muestreo 8 completions por prompt con temperatura 1.0, top-p 0.9, top-k 20 y clipping 0.2. Los logs CSV de los tres runs (266, 312 y 200 pasos respectivamente) se publican en el repo.

## Capacidades

- Descomposicion de preguntas complejas en subpreguntas ordenadas y ejecutables (Planner).
- Question answering multi-hop en dominio abierto con recuperacion iterativa guiada por respuestas intermedias.
- Respuesta con citas de pasajes de soporte (grounding) por parte del Solver.
- Verificacion de evidencia y control de flujo: el Inspector decide si revisar una subpregunta, volver a buscar o reintentar una respuesta.
- Memoria opcional para reutilizar respuestas entre preguntas distintas.
- Integracion con servicios de retrieval externos (el repo no incluye el indice ni el retriever; se configura aparte).
- Capacidad multilingue: limitada al ingles segun el campo `language` del repo.
- No se documenta tool calling, function calling, vision, audio, thinking mode (etiquetas think) ni otras capacidades fuera del bucle multi-hop. `endpoints_compatible` aparece como tag, pero no se aporta detalle adicional.

## Casos de uso

- Asistentes de investigacion bibliografica: encadenar subpreguntas sobre varios documentos (autores, fechas, relaciones) usando el bucle Planner–Retrieve–Inspect–Solve para que cada salto se sustente en un pasaje citado.
- RAG de dominio abierto con trazabilidad: el Inspector permite auditar en produccion por que una respuesta se acepto o se reintento, lo que reduce respuestas fabricadas sin evidencia.
- Generacion de informes tecnicos multi-fuente: la memoria opcional reutiliza respuestas ya verificadas entre preguntas relacionadas, evitando repeticiones de busqueda en sesiones largas.
- Sistemas de analisis de documentos legales o normativos: preguntas del tipo "que norma regula X y quien la modifico en fechas Y y Z" requieren multiples saltos entre referencias cruzadas.
- Evaluacion de pipelines de RAG: el Inspector actua como juez local y puede usarse para medir la calidad de las recuperaciones de un sistema ya existente antes de integrar el resto del pipeline.
- Investigacion academica en multi-agent RAG: los tres checkpoints y los logs CSV de entrenamiento GRPO permiten reproducir y comparar configuraciones de los agentes sin partir de cero.
- Automatizacion de due diligence: extraer cadena de propiedad de entidades a partir de registros publicos en varios saltos, verificando cada eslabon antes de pasar al siguiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de multi-hop QA (HotpotQA, 2WikiMultiHopQA, MuSiQue u otros) para los tres checkpoints.

## Requisitos de hardware

- VRAM estimada: 4B por checkpoint en BF16 requiere aproximadamente 8–9 GB de VRAM solo para pesos; el pipeline completo (tres agentes) no necesita tener los tres cargados simultaneamente si se orquesta por turnos, pero en paralelo ronda los 24–27 GB en BF16.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o H200 para ejecutar los tres agentes en paralelo con holgura; L40S 48 GB para el pipeline completo en BF16.
- Consumer GPU: un solo checkpoint Qwen3-4B cabe en RTX 4090 (24 GB) en BF16 y en RTX 3090 (24 GB) o RTX 4080 (16 GB) cuantizado a 8 bits; no se listan concretamente mayoritarias consumer con menos de 16 GB.
- Opciones de despliegue: `transformers` (libreria declarada) y subida via `hf download Ameame1002/PRISMA --local-dir weights`; la model card no documenta vLLM, TGI, llama.cpp ni Ollama, y no hay archivos GGUF en el repo.
- Latencia y throughput: no disponibles; no se proporcionan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISMA (este repo) | 3 x 4B (Qwen3-4B) | No disponible | Multi-agente RAG multi-hop con verificacion | No disponible | HF `Ameame1002/PRISMA` |
| Qwen3-4B base | 4B | No disponible | Modelo generico monolinguenario | No disponible en esta ficha | Ampliamente disponible |
| Alternativas de multi-agent RAG (Self-RAG, IRCoT, etc.) | Variable | Variable | Pipelines sobre LLM generico | Variable | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento con alternativas porque no se han publicado benchmarks para PRISMA en la informacion disponible, y los modelos base Qwen3-4B y frameworks similares no tienen ficha asociada en esta consulta.

## Limitaciones y advertencias

- No se declara licencia en el repositorio: cualquier uso comercial queda en un limbo legal y requiere contactar con los autores antes de desplegar.
- Solo soporta ingles; preguntas o pasajes en castellano no estan garantizados.
- No hay resultados de benchmarks publicados en el repo: el rendimiento real frente a baselines de multi-hop QA no es verificable a partir de la model card.
- El pipeline depende de un servicio de retrieval externo; la calidad de las respuestas esta acotada por la calidad del indice, que no se publica.
- Los tres checkpoints provienen de GRPO con runs relativamente cortos (200–312 pasos), lo que es poco habitual en fine-tuning de produccion y puede implicar una especializacion estrecha.
- Repositorio con 0 descargas y 0 likes y creado el 24 de diciembre de 2026: no existe senal publica de validacion por la comunidad.
- Riesgo de alucinacion: el Solver cita pasajes, pero la model card no documenta mecanismos de filtrado de citas incorrectas ni tasas de error.
- No se documenta tool calling ni function calling, por lo que integrarlo en agentes genericos de herramientas requiere adaptacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Ameame1002/PRISMA
- Paper arXiv: https://arxiv.org/abs/2601.05465 (v3: https://arxiv.org/abs/2601.05465v3)
- Repositorio GitHub: https://github.com/prisma-research/PRISMA
- Guia de setup del pipeline: https://github.com/prisma-research/PRISMA/blob/main/PRISMA_pipeline.md#setup
- Checkpoint Planner: https://huggingface.co/Ameame1002/PRISMA/tree/main/PRISMA-Planner-Qwen3-4B
- Checkpoint Solver: https://huggingface.co/Ameame1002/PRISMA/tree/main/PRISMA-Solver-Qwen3-4B
- Checkpoint Inspector: https://huggingface.co/Ameame1002/PRISMA/tree/main/PRISMA-Inspector-Qwen3-4B
- Logs de entrenamiento: https://huggingface.co/Ameame1002/PRISMA/tree/main/logs
