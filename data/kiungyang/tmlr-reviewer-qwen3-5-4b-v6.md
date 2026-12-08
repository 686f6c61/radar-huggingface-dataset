# KiungYang/tmlr-reviewer-qwen3.5-4b-v6

## Resumen

tmlr-reviewer-qwen3.5-4b-v6 es un ajuste fino de parámetros completos de Qwen/Qwen3.5-4B, un modelo multimodal de 4.539 millones de parámetros desarrollado por el usuario KiungYang. El modelo está especializado en una tarea muy concreta: actuar como revisor automático de artículos de investigación en aprendizaje automático para TMLR (Transactions on Machine Learning Research), evaluando la solidez (soundness) de las afirmaciones del manuscrito mediante lectura del texto OCR, inspección de figuras y ejecución de herramientas sobre el código de los autores.

La relevancia del modelo radica en su enfoque de agente multi-turno con uso de herramientas (terminal, editor de ficheros y gestor de tareas) entrenado mediante GRPO con TRL, lo que le permite fundamentar cada punto de revisión en evidencia que ha abierto durante el episodio. No es un modelo de chat convencional: requiere el bucle de agente completo con su system prompt, esquemas de herramientas y presupuesto de tokens para funcionar según lo entrenado.

Se trata de un checkpoint intermedio (paso 120 de 199 del optimizador GRPO) que será reemplazado por el modelo final en el mismo repositorio. El contexto de trabajo es de 45.056 tokens, con un presupuesto de episodio de 40.960 tokens de finalización compartidos entre salidas del modelo y resultados de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), modo no-thinking |
| Parametros totales | 4.539.265.536 (BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 45.056 tokens (presupuesto de episodio: 40.960 tokens de finalizacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre envios TMLR en ingles) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors (BF16), config.json, tokenizer y processor, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal en modo no-thinking, y se ajusta con parámetros completos en BF16 usando DeepSpeed ZeRO-3. El entrenamiento emplea GRPO con TRL 1.18.1 en un bucle multi-turno con herramientas, con rollouts servidos por vLLM. Los datos son 797 envíos de TMLR (split de entrenamiento de una selección de 1.000 artículos enviados en 2025-08 o posterior), una época, con 4 artículos × 4 rollouts por paso de optimizador. Hiperparámetros: LR 1e-6 constante tras un 5 % de warm-up, KL β 0.02, clip 0.2, grad-norm clip 1.0, temperatura 0.7, top-p 0.8, top-k 20.

El agente dispone de tres herramientas: `terminal` (bash en sandbox offline, 60 s, 64 KiB de salida), `file_editor` (vista de texto por rangos de línea con tope de 10.000 caracteres, vista de figuras como píxeles, creación y str_replace bajo `/work`) y `task_tracker`. La recompensa es la F1 por artículo de los puntos generados frente a las evaluaciones humanas de soundness, con un juez LLM (Qwen3.6-35B-A3B) que empareja cada punto generado con como máximo un punto humano restante, exigiendo alta relación y especificidad igual o mayor. Un JSON final inválido otorga recompensa cero y existen compuertas: al menos una llamada a herramienta y citación de evidencia realmente abierta. Las figuras llegan al modelo como imágenes de hasta 1.048.576 píxeles. El checkpoint no incluye la cabeza de predicción multi-token (`mtp.*`, 120.599.552 parámetros) del modelo base, por lo que la decodificación especulativa MTP no está disponible.

## Capacidades

- Revisión de artículos de ML: genera un JSON con `answer` (Yes/No) y hasta 8 puntos, cada uno con `point_id`, `text`, `stance` (supports/challenges/uncertain) y `evidence` (ubicación en página, figura o código).
- Razonamiento fundamentado en evidencia: cada punto debe citar evidencia que el agente haya abierto durante el episodio.
- Uso de herramientas multi-turno: terminal bash, editor de ficheros y gestor de tareas, con hasta 32 llamadas por episodio.
- Comprensión de imágenes: inspección de figuras del artículo como píxeles (hasta 1.048.576 píxeles por figura).
- Lectura de texto OCR de artículos convertidos a Markdown.
- Inspección de código de autores en un sandbox offline.
- Finalización forzada: tras el aviso "finalize now" el bucle prohíbe el token `<tool_call>` (id 248058) mediante `logit_bias`, replicando el entrenamiento.
- No es un modelo de chat general: sin el system prompt, las herramientas y el bucle de agente, su comportamiento queda fuera de distribución.

## Casos de uso

- Revisión asistida de envíos a TMLR: el modelo lee el texto OCR, inspecciona figuras y ejecuta el código de los autores para emitir una evaluación de soundness estructurada en JSON, adecuada como primera pasada antes de la revisión humana.
- Triaje de manuscritos en revistas de ML: integrado en un pipeline de gestión editorial, genera puntos de revisión con evidencia citable para priorizar qué artículos requieren revisores expertos.
- Verificación de reproducibilidad: mediante la herramienta `terminal`, ejecuta scripts del código de los autores en un sandbox offline y contrasta los resultados con las afirmaciones del artículo.
- Auditoría de afirmaciones empíricas: el agente abre las secciones y figuras relevantes y cita ubicaciones concretas (página, figura, código) para cada punto, lo que facilita la trazabilidad.
- Formación de revisores: los puntos generados con `stance` y evidencia sirven como material didáctico para revisores noveles que aprenden a fundamentar objeciones.
- Investigación sobre agentes con herramientas: el checkpoint y su bucle de entrenamiento (GRPO con recompensa F1 y juez LLM) son un caso de estudio reproducible para estudiar recompensas basadas en rúbricas y uso de herramientas en dominios especializados.
- Detección de discrepancias entre código y texto: la combinación de `file_editor` y `terminal` permite contrastar lo declarado en el manuscrito con lo que realmente hace el código publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación sobre el split reservado no se ha ejecutado para este paso del optimizador.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos, más overhead de activaciones, caché KV para 45.056 tokens y procesamiento de imágenes; en la práctica se recomienda al menos 24 GB para una instancia con `--max-num-seqs 4` y `--gpu-memory-utilization 0.90`.
- GPU recomendadas: A100 (40/80 GB) o H100 para servir con vLLM y varias secuencias concurrentes; RTX 4090 (24 GB) puede alojar una instancia con pocas secuencias simultáneas.
- Cabe en GPU de consumo: sí, en RTX 4090 o superiores con configuración conservadora de `max-num-seqs`; no se documentan cuantizaciones que reduzcan el requisito.
- Despliegue: vLLM 0.23.0 con Transformers 5.12.0 y PyTorch 2.11 (stack probado), con `--enable-auto-tool-choice --tool-call-parser qwen3_xml`, `--enable-prefix-caching`, `--max-model-len 45056` y `--mm-processor-kwargs '{"max_pixels": 1048576}'`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste por episodio es elevado por el bucle de agente (hasta 32 llamadas a herramientas y 40.960 tokens de finalización).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tmlr-reviewer-qwen3.5-4b-v6 | 4.539 M | 45.056 | Revision TMLR con herramientas | Apache-2.0 | Hugging Face (checkpoint intermedio) |
| Qwen/Qwen3.5-4B (base) | 4.539 M (+120,6 M MTP) | no disponible | Proposito general multimodal | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B (juez del entrenamiento) | no disponible | no disponible | Juez LLM para emparejar puntos | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto, especialización y licencia.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 120 de 199): será reemplazado por el modelo final en el mismo repositorio; la evaluación sobre el split reservado no se ha ejecutado.
- No funciona como modelo de chat convencional: sin el system prompt, las tres herramientas, los avisos de presupuesto y la regla de finalización forzada, queda fuera de distribución.
- La recompensa solo acredita puntos que coinciden con evaluaciones humanas, por lo que las preocupaciones novedosas válidas no se recompensaron durante el entrenamiento.
- Entrenado únicamente con envíos TMLR en inglés convertidos a Markdown por OCR; no ha visto otros formatos de documento ni otros idiomas.
- Riesgo de alucinación mitigado parcialmente por la compuerta de evidencia abierta, pero el JSON final puede contener citas imprecisas si el agente no abrió la ubicación correcta.
- El modo thinking debe permanecer desactivado (`enable_thinking: false`); activarlo sitúa al modelo en una distribución no vista y arrastra razonamientos previos a través del bucle de herramientas.
- La decodificación especulativa MTP no está disponible en este checkpoint al no incluirse la cabeza `mtp.*`.
- Licencia Apache-2.0 heredada del modelo base; se aplican también las limitaciones y sesgos del base Qwen3.5-4B.
- Las revisiones humanas, decisiones y puntos de referencia no forman parte de las entradas ni se distribuyen con el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KiungYang/tmlr-reviewer-qwen3.5-4b-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Repositorio de entrenamiento (bucle de agente y demo): https://github.com/Hyun-Ryu/tmlr-reviewer
