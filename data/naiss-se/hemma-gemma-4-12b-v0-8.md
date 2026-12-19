# naiss-se/hemma-gemma-4-12b-v0.8

## Resumen

`naiss-se/hemma-gemma-4-12b-v0.8` es un modelo de lenguaje denso de 12B (11.959.730.224 parámetros) especializado en sueco, desarrollado por NAISS (Suecia) sobre `google/gemma-4-12B-it` a través del checkpoint intermedio `naiss-se/hemma-gemma-4-12b-v0.7`. Forma parte de la familia Hemma, orientada al post-entrenamiento soberano del sueco con refuerzo verificable (RLVR) y GRPO on-policy.

La versión v0.8 introduce "Task-Gated Flow v2": un reward de flujo de prosa sueca aplicado exclusivamente a prosa abierta en sueco, un guard de razonamiento no cerrado y una regularización KL más estricta (β=0.06, lr=6e-7, 200 pasos GRPO, 1.75 GPU-horas H200). El objetivo principal es eliminar los bucles de repetición del token de parada de pensamiento observados en v0.7 en prosa larga y mejorar la calidad de redacción en sueco claro (klarspråk).

Es relevante porque demuestra un caso de post-entrenamiento de bajo coste (menos de 2 horas de GPU H200) con recompensas verificables específicas de dominio (sector público sueco, Kolada, MCP) y porque ofrece mejoras medibles en rúbricas de claridad y concisión frente a su versión anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, `gemma4_unified`) |
| Parametros totales | 11.959.730.224 (≈12B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor menciona BF16) |
| Idiomas soportados | Sueco (sv), inglés (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors |
| Pipeline | text-generation (tags: image-text-to-text, conversational) |
| Modelo base | naiss-se/hemma-gemma-4-12b-v0.7 (sobre google/gemma-4-12B-it) |
| Tamano del repo | 24.0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~12B parámetros derivado de `google/gemma-4-12B-it`, afinado en dos etapas: primero el checkpoint `hemma-gemma-4-12b-v0.7` y después este v0.8 mediante GRPO on-policy directo (200 pasos, LoRA r=16, lr=6e-7, β=0.06, G=4, temperature=0.6), fusionado a BF16. El entrenamiento se ejecutó en Berzelius (NVIDIA H200) con un coste de 1.75 GPU-horas.

Las recompensas combinan RLVR determinista sobre datos públicos suecos y estructurales (`naiss-se/svenska-rl`, mezcla DAPO de derecho administrativo sueco, Kolada y MCP, con 320 tareas verificables de LIX, recuento de palabras, diacríticos y colación) y un reward de flujo de prosa sueca (w=0.15, calibrado sobre prosa sueca CC0) aplicado mediante gating por tipo de tarea exclusivamente a prosa abierta en sueco. La innovación destacable es el "Task-Gated Flow v2", que restringe el reward de estilo a los casos donde es aplicable, añade un guard para razonamiento no cerrado y ajusta la regularización KL para evitar deriva.

## Capacidades

- Generación de texto conversacional en sueco e inglés.
- Redacción en sueco claro (klarspråk): simplificación de texto burocrático a prosa llana.
- Razonamiento con modo de pensamiento (etiquetas think), con guard frente a bucles de repetición del token de parada.
- Tareas verificables de dominio público sueco: cálculo con datos Kolada/SCB, derecho administrativo (förvaltningsrätt), manipulación de texto con métricas LIX, diacríticos y colación sueca.
- Soporte de tool calling / function calling mediante integración MCP (mencionado en la mezcla de datos de entrenamiento).
- Capacidades multilingües limitadas a sueco e inglés.
- Tag `image-text-to-text` en los metadatos del Hub, aunque la model card no detalla capacidades de visión.

## Casos de uso

- Redacción administrativa en sueco claro: el modelo convierte textos burocráticos en prosa llana, con mejora medida de +8.3 puntos en la rúbrica Klarspråk de 16 prompts y reducción del 62% de "slips" frente a v0.7.
- Atención ciudadana en el sector público sueco: puede gestionar consultas sobre trámites y normativa administrativa gracias al entrenamiento RLVR sobre förvaltningsrätt y datos Kolada/SCB.
- Generación de informes con datos públicos: las 320 tareas verificables incluyen cálculo sobre Kolada v3 y SCB, lo que permite respuestas numéricamente comprobables en contextos de transparencia pública.
- Asistente conversacional en sueco para entornos domésticos o de ocio (la familia se llama "Hemma"), con prosa natural y controlada en concisión y flujo (4.58/5 en concisión frente a 3.75/5 en v0.7).
- Integración en pipelines con herramientas: el soporte MCP en los datos de entrenamiento facilita su uso como agente con function calling en flujos de automatización.
- Evaluación rápida de calidad lingüística: el autor publica el marco "Kolla Snabbt" (pairwise gate 16×2) que puede reutilizarse para validar despliegues de modelos suecos en producción.
- Traducción y adaptación inglés-sueco: al soportar ambos idiomas, es adecuado para localización de contenidos con control de estilo sueco.

## Benchmarks y rendimiento

Los datos son evaluaciones internas en Berzelius (BF16), no verificadas externamente según el propio autor.

| Evaluacion | hemma-gemma-4-12b-v0.7 | hemma-gemma-4-12b-v0.8 | Delta |
|---|---|---|---|
| Kolla Snabbt pairwise gate (16×2, gemma-4-31B-it) | incumbent | 81.2% (10W/0L/6T) | PASS, 0 derrotas |
| Rubrica Klarspråk 16 prompts | 89.5/100 (21 slips) | 97.8/100 (8 slips) | +8.3 pts (-62% slips) |
| Rubrica Klarspråk 60 prompts, 5 dimensiones | 90.5/100 (56 slips) | 95.5/100 (42 slips) | +5.0 pts (-25% slips) |
| Concisión y flujo | 3.75/5 | 4.58/5 | +0.83 |
| Gramática y congruencia | 4.73/5 | 4.92/5 | +0.19 |
| Klarspråk | 4.87/5 | 4.97/5 | +0.10 |
| Fidelidad y factualidad | 4.68/5 | 4.75/5 | +0.07 |
| Sensibilidad lingüística e idiomatismo | 4.60/5 | 4.67/5 | +0.07 |
| sv-open-data(60) (Kolada v3 + SCB, Python-verified) | 51/60 (85.00%) | 52/60 (86.67%) | +1.67 pp |
| StructProxy (15 probes) | no disponible | 63.28% | no disponible |

Resultados EuroEval-Quick-SV (0-shot, n=1, validación): MultiWikiQA 72.56 F1 (48.7% EM), SUC3 65.90, ScaLA 43.03, SweFacts 36.42. El autor reporta 0/10 bucles de repetición en auditoría cualitativa frente a 10/10 en v0.7.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Para un modelo denso de ~12B en BF16 se necesitan aproximadamente 24 GB de pesos, más overhead de contexto y KV cache; en cuantización de 8 bits o 4 bits el requisito baja de forma proporcional, pero el autor no publica cifras concretas.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA H200 (Berzelius). Para inferencia no se especifican GPU concretas.
- GPU de consumo: no confirmado por el autor; por tamaño (12B) cabría en GPUs consumer de 24 GB o más en cuantización reducida, pero es una estimación no verificada.
- Opciones de despliegue: el autor menciona vLLM (usado para las muestras verbatim con temperature=0.3) y transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| naiss-se/hemma-gemma-4-12b-v0.8 | ~12B denso | no disponible | Sueco, klarspråk, RLVR | Gemma | Hugging Face |
| naiss-se/hemma-gemma-4-12b-v0.7 | ~12B denso | no disponible | Sueco, versión previa | Gemma | Hugging Face |
| google/gemma-4-12B-it | ~12B denso | no disponible | Multilingüe generalista | Gemma | Hugging Face |
| naiss-se/hemma-qwen4-35b-a3b-v0.9 | 35B MoE (3B activos, según nombre) | no disponible | Sueco, RLVR | no disponible | Hugging Face |

La comparativa se limita a la familia Hemma y al modelo base, ya que no se proporcionan datos de benchmarks de terceros. El v0.8 supera a v0.7 en todas las rúbricas internas reportadas; frente a `gemma-4-12B-it` no hay comparación directa publicada.

## Limitaciones y advertencias

- Todos los benchmarks son evaluaciones internas en Berzelius BF16 y no han sido verificadas en leaderboards externos, según la propia model card.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el entrenamiento RLVR con recompensas verificables puede reducir errores en tareas estructuradas, pero no hay datos sobre alucinación en prosa abierta.
- Cobertura idiomática limitada a sueco e inglés; el rendimiento en otros idiomas no está documentado.
- Licencia Gemma: existen restricciones de uso comercial y obligaciones de la licencia que deben revisarse antes de producción.
- El tag `image-text-to-text` aparece en los metadatos pero la model card no detalla capacidades multimodales; no asumir visión sin verificación.
- El modelo es una versión experimental (v0.8) que reemplaza a un checkpoint exploratorio anterior; el autor advierte de que la versión previa de v0.8 no tenía gating estricto.
- Longitud de contexto no publicada: no se puede planificar despliegue con ventanas largas sin medirla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.8
- Modelo base (v0.7): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- Arena interactiva sueca: https://ai.naiss.se/hemma/hemma-hemma.html
- Paper técnico (preprint): https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.9/blob/main/paper/hemma_swedish_post_training.pdf
- Paper de evaluación rápida (preprint): https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.9/blob/main/paper/kolla_snabbt.pdf
