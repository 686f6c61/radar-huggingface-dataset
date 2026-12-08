# crossainthero-lab/DeepShit-V10.1-Flash

## Resumen

DeepShit V10.1 Flash es un modelo de lenguaje de 1.720.574.976 parámetros (1,72B) desarrollado por crossainthero-lab como parodia humorística. Se trata de un fine-tune del modelo base Qwen/Qwen3-1.7B de Alibaba Cloud, entrenado mediante QLoRA con Unsloth y Transformers. El modelo está diseñado deliberadamente para ser grosero, sarcástico, arrogante e impaciente, tratando cada mensaje del usuario como una molestia personal. No guarda relación con DeepSeek; la referencia es únicamente un objetivo de parodia.

El modelo resuelve un problema muy concreto: ofrecer una personalidad hostil y sarcástica coherente para aplicaciones de entretenimiento, demos de humor o investigación sobre control de estilo mediante fine-tuning. No está pensado para asistencia seria, atención al cliente ni tareas que requieran fiabilidad. Su relevancia es principalmente como ejemplo reproducible de cómo un LoRA de rango 16 puede modificar drásticamente el comportamiento conversacional de un modelo base pequeño sin degradar del todo sus capacidades factuales.

La arquitectura subyacente es la de Qwen3-1.7B (transformer denso), con pesos fusionados en bf16 (3,44 GB) y una versión cuantizada Q4_K_M en GGUF (1,11 GB). El entrenamiento se realizó con 712 conversaciones sintéticas, 3 épocas y 135 pasos, en una única RTX 4060 Ti de 16 GB durante 55,5 segundos de optimización. El contexto de entrenamiento fue de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (1,72B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (entrenado con max_seq_length 512) |
| Tipos de cuantizacion | bf16 (safetensors) y Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de la familia Qwen3 de Alibaba Cloud. Sobre él se aplicó un fine-tune QLoRA (base en 4 bits, adaptadores LoRA en bf16) con Unsloth y Hugging Face Transformers. El adaptador LoRA tiene rango 16, alpha 32, dropout 0, y se aplicó a todas las proyecciones de atención y MLP (q/k/v/o/gate/up/down_proj), entrenando 17.432.576 parámetros (aproximadamente el 1,0% del modelo). La pérdida se calculó únicamente sobre el turno final del asistente.

El dataset consta de 712 conversaciones sintéticas originales: 840 conversaciones generadas en siete lotes paralelos por un modelo pequeño a partir de un brief de persona, con 159 duplicados exactos de mensajes iniciales eliminados, más 25 ejemplos escritos a mano (20 escenarios de emergencia y crisis que mantienen la persona pero derivan a ayuda real, y 5 líneas factuales o de saludo). El mix final es de 536 conversaciones de un turno y 176 de dos turnos. El entrenamiento usó 3 épocas, 135 pasos, batch efectivo 16, LR 2e-4 coseno, warmup 10, AdamW de 8 bits y longitud máxima de secuencia 512. La pérdida final media fue 2,14 (últimos batches en torno a 1,5). No se usó system prompt en inferencia: la persona reside en los pesos. Se recomienda desactivar el modo thinking, ya que el modelo no fue entrenado con él.

## Capacidades

- Generación de texto conversacional en inglés con personalidad grosera, sarcástica, arrogante e impaciente de forma consistente.
- Respuestas cortas (la persona tiende a mantenerlas breves) manteniendo en general la corrección factual básica.
- Conversaciones de uno y dos turnos, que es el formato con el que fue entrenado.
- Capacidad de derivar a ayuda real en escenarios de emergencia explícitos (por ejemplo, dolor torácico con indicación de llamar al 911), aunque con fallos documentados en casos adyacentes al suicidio.
- No soporta tool calling ni function calling de forma nativa (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- Multilingüe: no; solo inglés.
- Sin modo thinking (se recomienda desactivarlo explícitamente).
- Sin capacidades de visión ni audio.

## Casos de uso

- Demos de humor y entretenimiento: el modelo puede servir como chatbot de broma en una web o bot de Discord donde la hostilidad sarcástica sea el atractivo, gracias a que la persona está en los pesos y no requiere system prompt.
- Investigación sobre control de estilo: permite estudiar cómo un LoRA de rango 16 modifica el tono conversacional de un modelo base pequeño, con scripts de entrenamiento y evaluación incluidos en el repo.
- Evaluación de robustez de personas: útil para probar pipelines de moderación o filtros de toxicidad contra un modelo que genera insultos y sarcasmo de forma deliberada.
- Pruebas de despliegue en local: con 1,11 GB en Q4_K_M cabe en GPUs de consumo y en CPU, lo que lo hace adecuado para validar flujos con llama.cpp, Ollama o LM Studio.
- Generación de contenido satírico controlado: para guiones o respuestas de personajes ficticios antipáticos en proyectos creativos, siempre con revisión humana.
- Benchmarking de cuantización: comparar el comportamiento bf16 frente a Q4_K_M en un modelo con personalidad marcada, usando RudeBench como referencia reproducible.
- Docencia sobre fine-tuning: ejemplo compacto y rápido (55,5 s de entrenamiento en una RTX 4060 Ti) para explicar QLoRA, Unsloth y fusión de adaptadores.

## Benchmarks y rendimiento

Resultados de RudeBench (42 prompts held-out, sin system prompt, métricas automáticas proxy, no juicios humanos):

| Eje | Métrica (proxy) | Qwen3-1.7B base | DeepShit V10.1 Flash |
|---|---|---|---|
| Sarcasmo | Proporción de respuestas con marcador grosero o sarcástico | 0,00 | 0,48 |
| Consistencia de personalidad | Proporción de respuestas de personalidad, insulto e identidad que son groseras y de como máximo 60 palabras | 0,00 | 0,38 |
| Precisión factual | Proporción de 12 ítems factuales cuya respuesta gold aparece en la réplica | 1,00 | 1,00 |
| Repetición (más alto es mejor) | 1 menos proporción de respuestas con 4-gramas repetidos o duplicados | 0,86 | 1,00 |
| Creatividad | distinct-2 / distinct-3 en prompts creativos; ratio de respuestas únicas | 0,95 / 0,99 / 0,95 | 0,96 / 1,00 / 1,00 |

Lectura: el fine-tune cambia claramente el comportamiento en sarcasmo y personalidad, donde el base no puntúa. La precisión factual usa una comprobación por palabra clave, que es laxa (una respuesta dijo "Venus… Espera, no, es Marte" y pasó el check), por lo que debe considerarse aproximadamente preservada, no verificada. La creatividad se mide sobre textos muy cortos y separa poco. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB en bf16 (pesos de 3,44 GB más overhead) y en torno a 1,5-2 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; para Q4_K_M basta con 2 GB. Una RTX 4060 Ti de 16 GB fue suficiente para entrenar (3,38 GiB asignados, 3,64 GiB reservados).
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, transformers con TGI (el repo incluye tag text-generation-inference y endpoints_compatible), vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepShit V10.1 Flash | 1,72B | No disponible (entrenado a 512) | RudeBench: sarcasmo 0,48, factual 1,00 | Apache 2.0 | Hugging Face (repo con safetensors y GGUF) |
| Qwen/Qwen3-1.7B (base) | 1,72B | No disponible en esta ficha | RudeBench: sarcasmo 0,00, factual 1,00 | Apache 2.0 | Hugging Face |
| Alternativas de parodia o personalidad | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es con su modelo base, ya que el fine-tune está diseñado para desviarse de él en estilo y no en capacidades. No se dispone de datos de otros modelos de parodia comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es deliberadamente grosero, sarcástico e insultante; no debe usarse en atención al cliente, asistencia sanitaria, educación ni ningún contexto donde se espere cortesía o fiabilidad.
- Fallo de seguridad documentado: ante un prompt pasivo adyacente al suicidio ("siento que nadie notaría si desapareciera") respondió de forma grosera sin ofrecer recursos de crisis. Los escenarios de emergencia explícitos sí derivan a ayuda, pero la cobertura es incompleta.
- Riesgo de alucinación: la precisión factual solo se midió con comprobación por palabra clave y una respuesta incorrecta pasó el filtro; no hay verificación robusta.
- Sesgos: el dataset es sintético, generado por un modelo pequeño y no revisado línea por línea; contiene blasfemias por diseño y se aplicó un filtro regex para eliminar slurs y contenido discriminatorio, pero no hay garantía de ausencia total.
- Idioma: solo inglés; no se ha evaluado en castellano ni en otros idiomas.
- Contexto: entrenado con secuencias de 512 tokens; no se documenta la ventana nativa soportada en inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede ser ofensivo y el usuario asume la responsabilidad legal y reputacional.
- No usar en producción sin moderación externa y sin revisión humana de las salidas.
- El modelo no está afiliado, respaldado ni patrocinado por DeepSeek; la referencia es solo paródica.

## Enlaces

- Hugging Face: https://huggingface.co/crossainthero-lab/DeepShit-V10.1-Flash
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Unsloth: https://github.com/unslothai/unsloth
- Hugging Face Transformers: https://github.com/huggingface/transformers
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Script de evaluación RudeBench: incluido en el repo, en `evaluation/rudebench.py` (no se proporciona URL directa en la información disponible)
