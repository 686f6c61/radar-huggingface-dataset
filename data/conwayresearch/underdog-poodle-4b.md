# ConwayResearch/Underdog-Poodle-4B

## Resumen

Underdog Poodle 4B es un ajuste fino (post-entrenamiento) de Qwen/Qwen3.5-4B desarrollado por ConwayResearch (bajo la marca Loyal AI) y orientado específicamente al trabajo con agentes: invocación de herramientas, decisión de cuándo no invocar ninguna, seguimiento estricto de instrucciones y conducción conversacional de tareas. El modelo mantiene la arquitectura multimodal image-text-to-text de su base, con 4.659.865.088 parámetros totales y un pipeline de transformers con pesos en safetensors.

Su relevancia radica en que mejora de forma consistente a Qwen3.5-4B en siete benchmarks de agentes y seguimiento de instrucciones medidos con el mismo harness y los mismos ajustes (BFCL-V4 65.3 frente a 56.8, IFEval 85.4 frente a 60.6, τ³-bench 60.7 frente a 57.9), además de reducir drásticamente las respuestas que agotan el presupuesto de tokens. Se distribuye con licencia CC BY-NC 4.0, por lo que el uso comercial requiere una licencia aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la de Qwen/Qwen3.5-4B; pipeline image-text-to-text) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; en evaluación se usó un contexto de 131.072 tokens para τ³-bench |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (librería transformers; tamaño del repo 12.4 GB) |

## Arquitectura y entrenamiento

El modelo es un post-entrenamiento de Qwen/Qwen3.5-4B (base Apache 2.0 del equipo Qwen) realizado por ConwayResearch. La model card no detalla la arquitectura interna ni los datos de entrenamiento (número de tokens, composición del dataset o uso de RLHF/DPO), por lo que esos datos no están disponibles. El pipeline declarado es image-text-to-text, lo que indica que conserva capacidad de entrada de imagen y texto.

La innovación principal es el ajuste orientado a agentes: el modelo funciona con el modo de razonamiento activado por defecto (etiquetas think) y emplea la plantilla de chat y el formato de tool-call de Qwen3.5. Según el autor, el entrenamiento busca mejorar la decisión de invocar o no una herramienta, el cumplimiento de instrucciones y la gestión de conversaciones multi-turno, además de reducir las respuestas que superan el presupuesto de tokens de salida.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado (etiquetas think).
- Entrada multimodal image-text-to-text heredada de Qwen3.5-4B.
- Tool calling y function calling con el formato de Qwen3.5 (parser `qwen3_coder` en vLLM).
- Soporte de agentes y razonamiento multi-paso, incluidas llamadas paralelas a herramientas (77 sobre 100 casos en la evaluación del autor).
- Detección de relevancia e irrelevancia de herramientas (capacidad de decidir cuándo no llamar a ninguna).
- Seguimiento de instrucciones a nivel de prompt (IFEval e IFBench).
- Uso de memoria y búsqueda web dentro de flujos de agente (categorías Memory y Web search de BFCL-V4).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con llamadas a herramientas (por ejemplo, consultar el estado de un pedido) y decidir cuándo responder sin invocar ninguna función, gracias a su mejora en detección de relevancia e irrelevancia.
- Orquestación de agentes con múltiples herramientas: su rendimiento en llamadas paralelas (77/100) y en BFCL-V4 Multi-turn (82.3 frente a 77.8 de la base) lo hace adecuado para pipelines donde un agente debe encadenar varias funciones en una misma turno.
- Asistentes con búsqueda web: la categoría Web search de BFCL-V4 sube de 14.0 a 30.5, lo que lo hace utilizable en flujos de recuperación web dentro de agentes, aunque con margen de mejora.
- Automatización de tareas con memoria: la categoría Memory de BFCL-V4 pasa de 29.3 a 48.6, lo que permite agentes que recuerdan estado entre pasos de una tarea.
- Cumplimiento estricto de instrucciones en producción: IFEval sube de 60.6 a 85.4 y el 98% de las respuestas termina dentro del presupuesto de tokens (frente al 63% de la base), lo que reduce fallos por truncamiento en pipelines automatizados.
- Evaluación de flujos de agente en dominios τ³-bench: con 60.7 de media en cuatro dominios y contexto de 131.072 tokens, es adecuado para simular interacciones de agente con usuario en entornos de prueba.
- Prototipado de asistentes multimodales: al conservar el pipeline image-text-to-text de Qwen3.5-4B, puede recibir imágenes junto con texto en tareas de descripción o extracción de información.

## Benchmarks y rendimiento

Todos los resultados provienen del mismo harness del autor, con razonamiento activado, temperatura 0.6, top_p 0.95, top_k 20, sin penalización de presencia y un máximo de 32.768 tokens de salida (una respuesta que supera el presupuesto cuenta como incorrecta). No son comparables con las cifras publicadas por Qwen, que usa temperatura 1.0 y penalización de presencia 1.5.

| Benchmark | Qwen3.5-4B | Underdog Poodle 4B |
|---|---|---|
| BFCL-V4, harness oficial | 56.8 | 65.3 |
| BFCL-120 (subconjunto congelado de 120 casos, 3 semillas) | 77.5 | 80.6 |
| IFEval (prompt-level, loose) | 60.6 | 85.4 |
| IFBench (prompt-level, loose) | 33.3 | 38.7 |
| Llamadas paralelas (100 casos) | 69 | 77 |
| WebWalkerQA (150 preguntas, juez LLM) | 30.4 | 31.1 |
| τ³-bench media (4 dominios) | 57.9 | 60.7 |

BFCL-V4 por categoría:

| Categoría | Qwen3.5-4B | Underdog Poodle 4B |
|---|---|---|
| Non-live AST | 85.6 | 86.1 |
| Live | 81.0 | 79.1 |
| Multi-turn | 77.8 | 82.3 |
| Web search | 14.0 | 30.5 |
| Memory | 29.3 | 48.6 |
| Relevance detection | 87.5 | 81.3 |
| Irrelevance detection | 81.4 | 82.6 |

Notas de evaluación: τ³-bench usa 2 ensayos por tarea con contexto de 131.072 tokens, simulador de usuario y juez GPT-5.4 mini; BFCL-V4 usa los prompts y checkers oficiales, con búsqueda web vía el plugin de OpenRouter en lugar de SerpAPI y resultados cacheados para ambos modelos. La tasa de finalización dentro del presupuesto de tokens es del 98% en IFEval (63% para la base) y del 79% en IFBench (43% para la base).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 4.659.865.088 parámetros y pesos safetensors de 12.4 GB en el repo, la inferencia en precisión completa requeriría del orden de 10-12 GB de VRAM, y con cuantización de 4 bits aproximadamente 3-4 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el autor solo indica que se probó con vLLM 0.32.0 sobre NVIDIA H100 (Python 3.12).
- GPU de consumo: no hay datos oficiales; por tamaño, un modelo de ~4.7B con cuantización de 4 bits podría caber en GPUs de consumo de 8-16 GB, pero no está verificado por el autor.
- Opciones de despliegue: vLLM 0.32.0 con `--tool-call-parser qwen3_coder --reasoning-parser qwen3 --enable-auto-tool-choice`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Underdog Poodle 4B | 4.659.865.088 | No disponible (131.072 en evaluación τ³) | BFCL-V4 65.3; IFEval 85.4; τ³ 60.7 | CC BY-NC 4.0 | Hugging Face (ConwayResearch) |
| Qwen3.5-4B | 4B (base) | No disponible | BFCL-V4 56.8; IFEval 60.6; τ³ 57.9 | Apache 2.0 | Hugging Face (Qwen) |
| Otros modelos de 4B orientados a agentes | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa disponible es únicamente con el modelo base Qwen3.5-4B, sobre el que Underdog Poodle 4B mejora en todos los benchmarks reportados, a costa de una licencia más restrictiva (CC BY-NC 4.0 frente a Apache 2.0).

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: solo permite uso, compartición y adaptación no comercial con atribución a Underdog; el uso comercial requiere licencia separada (license@conway.tech).
- Los benchmarks provienen del harness del propio autor con ajustes distintos a los de Qwen, por lo que no son directamente comparables con cifras publicadas externas.
- WebWalkerQA (31.1) y la categoría Web search de BFCL-V4 (30.5) siguen siendo bajos en términos absolutos, lo que limita su fiabilidad en tareas de búsqueda web complejas.
- La categoría Live de BFCL-V4 empeora ligeramente respecto a la base (79.1 frente a 81.0) y Relevance detection baja de 87.5 a 81.3.
- Riesgo de alucinación: no se han publicado datos específicos; el modelo funciona con razonamiento activado y presupuesto de 32.768 tokens de salida, y las respuestas que lo superan se consideran fallidas.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- La model card no documenta sesgos conocidos ni datos de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- En τ³-bench, un episodio que no produce recompensa oficial cuenta como fallo para ambos modelos, lo que puede infravalorar el rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Poodle-4B
- Página del modelo en Loyal AI: https://loyal.ai/poodle
- Sitio de Loyal AI: https://loyal.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
