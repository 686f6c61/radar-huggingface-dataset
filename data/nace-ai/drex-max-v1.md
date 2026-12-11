# nace-ai/drex-max-v1

## Resumen

Drex Max v1 es un modelo de decisión (decision model) desarrollado por Nace.AI, diseñado para responder preguntas tipadas sobre un contexto dado en lugar de generar texto libre. A diferencia de un LLM conversacional, recibe un `state` (contexto en texto, JSON o imágenes) junto con una o varias preguntas con nombre, y devuelve en un único forward pass una distribución de probabilidad sobre hasta 255 opciones por pregunta. No genera tokens; clasifica.

Se trata de un modelo denso de aproximadamente 26.085 millones de parámetros (27B), con una arquitectura híbrida de 64 capas que combina 48 capas de atención lineal Gated DeltaNet con 16 capas de atención completa no causal, más una torre de visión nativa y una cabeza de lectura (readout) de 255 vías. Su ventana de contexto alcanza los 262.144 tokens, aunque el límite por defecto es de 16.384.

Es relevante porque propone un paradigma distinto al de los LLM generativos para tareas de clasificación zero-shot y toma de decisiones: elimina la generación autoregresiva y expone directamente probabilidades calibradas sobre opciones discretas, lo que simplifica su integración en pipelines de decisión automatizada. Obtiene 67,52 en el Decision Index 0.4 público y 64 en el Artificial Analysis Decision Index, situándose cuarto de 18 en este último.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas Gated DeltaNet (atención lineal) + 16 capas de atención completa no causal (cada cuarta capa); torre de visión nativa; cabeza de lectura de 255 vías |
| Parametros totales | 26.085.330.160 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens; límite por defecto 16.384 tokens por petición |
| Tipos de cuantizacion | bf16 (original), Q8_0 GGUF, affine Q4 |
| Idiomas soportados | No disponible |
| Licencia | Nace.AI Open RAIL-M |
| Formato de pesos | safetensors (PyTorch); GGUF para llama.cpp/Ollama; checkpoints affine Q4 |

## Arquitectura y entrenamiento

El backbone consta de 64 capas: 48 capas de atención lineal Gated DeltaNet que mantienen procesamiento causal de izquierda a derecha, y 16 capas de atención completa (una de cada cuatro) que son no causales, de modo que cada token puede atender a toda la secuencia. Esta combinación permite que el modelo "vea" el contexto completo de forma bidireccional en las capas de atención completa, algo necesario para producir probabilidades coherentes sobre opciones en un solo paso. Las imágenes pasan por una torre de visión nativa y son visibles para todas las preguntas de la petición.

La salida se produce mediante un readout de 255 vías contenido en `readout.safetensors`, que transforma el último estado oculto en probabilidades sobre hasta 255 opciones. El cargador incluido aplica la atención no causal; una ejecución causal estándar de chat no reproduce los resultados publicados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación zero-shot y de decisión: devuelve probabilidades sobre hasta 255 opciones por pregunta en un único forward pass, sin generación.
- Entrada multimodal: procesa texto, JSON e imágenes como parte del `state`.
- Múltiples preguntas por petición: admite una o varias preguntas con nombre en la misma solicitud.
- Razonamiento y conocimiento: evaluado en el área Knowledge & Reasoning del Decision Index (57,1 de skill corregida por azar).
- Recuperación (retrieval) y herramientas: áreas evaluadas con 68,8 y 81,9 respectivamente en el índice público.
- Capacidades de visión: CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Mind2Web, Winoground, KIE, entre otras.
- Soporte de decodificación no causal para scoring bidireccional del contexto.
- Sin modo de generación de texto libre ni tool calling generativo (el modelo no genera tokens).

## Casos de uso

- Moderación de contenido multimodal: clasificar pares imagen-texto en categorías de riesgo en un solo paso, aprovechando la torre de visión y el readout de 255 opciones; útil por su bajo coste frente a generación autoregresiva.
- Enrutamiento de tickets de soporte: recibir el texto del ticket como `state` y devolver la probabilidad de cada categoría o cola de destino, con varias preguntas simultáneas (prioridad, departamento, idioma).
- Extracción de información de documentos (KIE): clasificar campos en formularios CORD y FUNSD con alta precisión (92,4 de skill en KIE), integrándose en pipelines de digitalización.
- Evaluación automatizada de agentes: usar el modelo como juez de decisión para puntuar si una acción es correcta en entornos de agentes (área Tools con 81,9 de skill), sin generación de texto.
- Análisis de gráficos e infografías: responder preguntas sobre ChartXiv o InfographicVQA (97,3 de skill) para pipelines de business intelligence.
- Automatización de flujos web (Mind2Web, 84,2 de skill): decidir la siguiente acción sobre elementos de interfaz a partir del estado de la página.
- Clasificación zero-shot en producción: sustituir clasificadores supervisados por un único modelo que recibe el contexto y devuelve probabilidades calibradas sobre etiquetas definidas en tiempo de inferencia.

## Benchmarks y rendimiento

Decision Index 0.4 (índice público de texto):

| Modelo | Índice público | Raw | Knowledge & Reasoning | Language | Retrieval | Tools | Arts |
|---|---|---|---|---|---|---|---|
| Drex Max (27B) | 67,52 | 75,4 | 57,1 | 72,2 | 68,8 | 81,9 | 53,4 |
| Drex v2.0 (35B) | 61,25 | 70,55 | 47,9 | 65,3 | 63,0 | 76,5 | 53,9 |
| Jev 1.13.0 | 57,96 | 68,55 | 53,9 | 59,2 | 55,4 | 75,1 | 39,1 |

Artificial Analysis Decision Index (posición 4 de 18):

| Modelo | Tipo | Índice |
|---|---|---|
| dl-ultra | Decision | 65 |
| SubQ Snap 1.1 | Decision | 65 |
| Elephant 9B | Decision | 65 |
| Drex Max | Decision | 64 |
| Claude Haiku 5.5 (Low) | Language | 61 |
| Drex 2.0 | Decision | 58 |

Otras evaluaciones: JevBench 92,2% (213/231); Decision Bench v4 94,30% (1010/1071).

Índice de visión público: 73,92 (skill corregida por azar × 100), con 12.210 filas respondidas y límite de 1.638.400 píxeles por imagen. Resultados destacados: InfographicVQA 97,3; KIE (CORD+FUNSD) 92,4; Winoground 85,0; Mind2Web 84,2; CharXiv 80,5; CV-Bench 77,4; RealWorldQA 72,3; BLINK 59,9; Moderation (Hateful Memes) 40,6; R-Bench-M 38,6.

## Requisitos de hardware

- Pesos bf16: aproximadamente 49 GB de VRAM/almacenamiento.
- Backbone en 8 bits: aproximadamente 26 GB.
- GGUF Q8_0: requiere 48 GB de memoria.
- Checkpoint affine Q4: funciona en Macs Apple Silicon con 24 GB o más (Kapitsa y MLX).
- GPU recomendadas: NVIDIA con al menos 49 GB para bf16 (A100 80GB, H100, L40S 48GB justo al límite); en 8 bits cabe en GPUs de 32 GB.
- Consumer GPU: el Q4 affine es viable en Apple Silicon de 24 GB; en GPU consumer NVIDIA no se especifica soporte en la información disponible.
- Despliegue: Python sobre GPU NVIDIA; en Apple Silicon mediante llama.cpp, Ollama, Kapitsa y MLX; en CPU con llama.cpp y Ollama. Existen forks de llama.cpp y Ollama (rama `drex-max-v1`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice público | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drex Max v1 | 27B (denso) | 262.144 | 67,52 | Nace.AI Open RAIL-M | Pesos abiertos (safetensors, GGUF, Q4) |
| Drex v2.0 | 35B | No disponible | 61,25 | No disponible | Pesos abiertos |
| Jev 1.13.0 | No disponible | No disponible | 57,96 | No disponible | Pesos abiertos |
| Claude Haiku 5.5 (Low) | No disponible | No disponible | 61 (AA) | Propietaria | Solo API |

## Limitaciones y advertencias

- El modelo no genera texto: solo produce probabilidades sobre opciones predefinidas; no sirve para tareas de generación libre.
- Una ejecución causal estándar (chat) no reproduce los resultados publicados; es necesario el cargador con atención no causal.
- Límite por defecto de 16.384 tokens por petición; ampliarlo hasta 262.144 requiere configuración explícita (`DREX_MAX_CONTEXT` o `--max-length`).
- Rendimiento débil en moderación de memes (40,6 de skill) y R-Bench-M (38,6), lo que desaconseja su uso directo en moderación visual sensible sin validación.
- Licencia Open RAIL-M: impone restricciones de uso (uso responsable), lo que puede limitar escenarios comerciales concretos; revisar el fichero LICENSE antes de producción.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin evaluación previa.
- Riesgo de calibración: al devolver probabilidades, la fiabilidad depende de la formulación de las opciones y del formato del `state`; conviene validar el umbral de decisión en el dominio objetivo.
- No se detallan sesgos conocidos ni datos de entrenamiento, lo que dificulta evaluar riesgos de alucinación o sesgo sistemático.

## Enlaces

- Hugging Face: https://huggingface.co/nace-ai/drex-max-v1
- Paper: https://huggingface.co/papers/2611.07854
- Web del autor: https://www.nace.ai/
- Código y documentación: https://github.com/nace-ai/drex-decision-models/blob/main/models/drex-max-v1
- Formato de petición: https://github.com/nace-ai/drex-decision-models/blob/main/docs/request-format.md
- Documentación de contexto: https://github.com/nace-ai/drex-decision-models/blob/main/docs/context-length.md
- GGUF Q8_0: https://huggingface.co/nace-ai/drex-max-v1-Q8_0
- Affine Q4: https://huggingface.co/nace-ai/drex-max-v1-affine-q4
- Fork de llama.cpp: https://github.com/nace-ai/llama.cpp (rama `drex-max-v1`)
- Fork de Ollama: https://github.com/nace-ai/ollama (rama `drex-max-v1`)
- Drex v2.0: https://huggingface.co/nace-ai/drex-v2.0
- Drex v1.5: https://huggingface.co/nace-ai/drex-v1.5
- Resultados Decision Index: https://hf.co/datasets/nace-ai/drex-max-v1-decision-index-results
- Resultados Drex v2.0: https://hf.co/datasets/nace-ai/drex-v2.0-decision-index-results
- Leaderboard Jev Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Artificial Analysis: https://artificialanalysis.ai/
