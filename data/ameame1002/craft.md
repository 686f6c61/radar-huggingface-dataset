# Ameame1002/CRAFT

## Resumen

CRAFT es una adaptación de Qwen2.5-Instruct orientada a responder preguntas de múltiples saltos (multi-hop question answering) sobre documentos recuperados. Lo desarrolla Ameame1002 y se publica en el repositorio de Hugging Face `Ameame1002/CRAFT`. El problema que ataca es concreto: combinar recuperación (RAG) con razonamiento encadenado sobre varios fragmentos de evidencia, pidiendo al modelo que cite las fuentes en las variantes v1 a v4 o que devuelva solo la respuesta en v5.

La publicación agrupa 20 checkpoints: cuatro tamaños (0.5B, 1.5B, 3B y 7B parámetros) por cinco variantes de prompt (v1 a v5), todos derivados por fine-tuning de instructivos Qwen2.5-Instruct. El entrenamiento emplea GRPO (Group Relative Policy Optimization), una técnica de ajuste por refuerzo con recompensas grupales. El repositorio está vinculado al paper arXiv:2602.01348 y a la conferencia EMNLP 2026 (Main).

Es relevante ahora porque ofrece una familia de modelos pequeños ajustados específicamente para RAG multi-hop con requisito de citación, con licencias permisivas en tres de los cuatro tamaños (Apache 2.0) y una alternativa no comercial para el 3B (Qwen Research License). El tamaño total del repo (132.8 GB) refleja los 20 checkpoints en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Instruct) |
| Parametros totales | 0.5B, 1.5B, 3B y 7B (cuatro tamaños; segun checkpoint) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache 2.0 para 0.5B, 1.5B y 7B; Qwen Research License (no comercial) para 3B |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

CRAFT parte de Qwen2.5-Instruct en cuatro tamaños y aplica fine-tuning supervisado/por refuerzo. El tag `grpo` indica que el entrenamiento utiliza Group Relative Policy Optimization, un método de RL aplicable a modelos de lenguaje que optimiza recompensas calculadas sobre grupos de respuestas generadas. El objetivo declarado es multi-hop QA sobre documentos recuperados, lo que implica entrenar al modelo para componer información de varios fragmentos y (en v1–v4) emitir citas en la respuesta.

Las cinco variantes (v1–v5) difieren en el prompt de entrenamiento: v1–v4 piden razonamiento con citas, mientras que v5 pide únicamente la respuesta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó DPO adicional. La notebook técnica apunta al paper arXiv:2602.01348 para los detalles de método.

## Capacidades

- Generación de texto en inglés con foco en QA multi-hop sobre contexto recuperado.
- Razonamiento encadenado con citación de evidencia en las variantes v1–v4.
- Modo respuesta directa (sin razonamiento ni citas) en la variante v5.
- Integración en pipelines RAG (retrieval-augmented generation): el modelo espera documentos recuperados como contexto.
- Capacidad multilingüe: limitada al inglés según los tags; otras lenguas no están declaradas.
- Tool calling, function calling, agentes, visión o audio: no disponibles en la información publicada.
- Modo "thinking" o etiquetas think: no disponibles en la información publicada.

## Casos de uso

- Responder preguntas multi-hop sobre corpus documentales: el modelo combina evidencia de varios fragmentos recuperados y, en v1–v4, cita las fuentes, lo que facilita la verificación por parte del usuario.
- Asistentes de búsqueda corporativa: integrado detrás de un retriever (BM25 o denso), el modelo sintetiza respuestas citadas sobre manuales internos o políticas, con la ventaja de los tamaños 0.5B–3B para despliegue de bajo coste.
- Evaluación de sistemas RAG: las variantes v1–v4 permiten medir fidelidad de citación y corrección mientras la v5 sirve de baseline para evaluar la respuesta directa.
- Fine-tuning posterior: al estar los pesos en safetensors y bajo licencias permisivas (0.5B/1.5B/7B), sirven como punto de partida paraadaptaciones específicas de dominio en tareas de QA con citas.
- Análisis documental en pipelines offline: los tamaños 0.5B y 1.5B se pueden ejecutar en CPU o GPU consumer para procesar lotes de QA sobre artículos o informes.
- Prototipos de agentes de investigación: encadenar búsqueda, recuperación y respuesta multi-hop con un modelo pequeño reduce la latencia y el coste frente a modelos 7B–70B.
- Generación de respuestas verificables en contextos regulados: la variante con citas encaja en flujos donde la trazabilidad de la fuente es un requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card apunta a la página del proyecto y al paper arXiv:2602.01348 para resultados detallados, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada (inferencia, sin cuantizar): ~1 GB para 0.5B, ~3 GB para 1.5B, ~6–7 GB para 3B y ~14–16 GB para 7B (estimación aproximada basada en el número de parámetros; no publicada por el autor).
- GPU recomendadas: RTX 3060/4060 Ti (8–16 GB) para 0.5B–3B; RTX 4090, A100 o H100 para 7B con contexto largo.
- Consumer GPU: sí caben 0.5B, 1.5B y 3B en GPUs consumer de 6–8 GB o más; el 7B requiere 16 GB o cuantización, que no está publicada.
- Opciones de despliegue: Transformers y vLLM según la model card; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el repo ocupa 132.8 GB, por lo que descargar todos los checkpoints requiere espacio considerable; la card recomienda preparar solo el checkpoint deseado con `scripts/prepare_checkpoint.py`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RAG multi-hop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRAFT (0.5B–7B) | 0.5B / 1.5B / 3B / 7B | no disponible | Sí, ajustado específicamente | Apache 2.0 y Qwen Research (3B) | Hugging Face, 20 checkpoints |
| Qwen2.5-Instruct (base) | 0.5B / 1.5B / 3B / 7B | hasta 128K en la familia | No especializado | Apache 2.0 / Qwen Research | Hugging Face |
| Otros modelos RAG multi-hop de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base Qwen2.5-Instruct: CRAFT añade ajuste GRPO para QA multi-hop con citas; el resto de alternativas específicas no están descritas en la información disponible.

## Limitaciones y advertencias

- Solo inglés: los idiomas distintos del inglés no están soportados según la información disponible.
- La licencia Qwen Research del checkpoint 3B restringe el uso a investigación y evaluación no comerciales; verificar antes de un despliegue productivo.
- Riesgo de alucinación en citas: aunque el modelo esté entrenado para citar, los modelos de este tamaño pueden fabricar referencias; se recomienda validación posterior de citas en producción.
- Sin datos publicados de benchmarks ni de longitud de contexto en la información disponible; es necesario consultar el paper y la página del proyecto antes de fijar expectativas de rendimiento.
- `inference: false` en la cabecera indica que el repositorio no configura inferencia automática; hace falta el script `prepare_checkpoint.py` del repositorio de código para montar el checkpoint.
- El tamaño del repo (132.8 GB) implica que la descarga completa de los 20 checkpoints no es práctica; seleccionar el checkpoint concreto.
- No hay información sobre sesgos, entrenamiento con RLHF/DPO adicional ni evaluación de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ameame1002/CRAFT
- Checkpoints (20): https://huggingface.co/Ameame1002/CRAFT/tree/main
- Paper (arXiv): https://arxiv.org/abs/2602.01348
- Página del proyecto: https://ameame1.github.io/CRAFT/
- Código fuente: https://github.com/Ameame1/CRAFT
- Licencia Qwen2.5 (familia, referencia de licencia): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Licencia Apache 2.0 (0.5B, 1.5B, 7B): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- EMNLP 2026 (Main): https://aclanthology.org/2026.emnlp-main.1447/
