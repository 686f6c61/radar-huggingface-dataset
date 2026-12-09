# Emar7/ministral3-8b-grounded-agent

## Resumen

ministral3-8b-grounded-agent es un ajuste fino de mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario Emar7 para la White Circle Halo Competition. El modelo se entrena como agente de investigación que responde preguntas citando únicamente lo que ha leído, emitiendo en cada turno una única acción en JSON (`search`, `read` o `answer`). El objetivo es reducir la fabricación de citas en tareas de question answering con grounding documental.

El ajuste se realiza mediante GRPO offline con el framework Halo, combinando tres adaptadores LoRA de rango 32 fusionados secuencialmente sobre el modelo base. Según la model card, el modelo reduce la tasa de citas inventadas del 13,2% al 0,9% en el conjunto held-out y eleva la recompensa media de episodio de 0,242 a 1,122.

Con 8.918.026.240 parámetros (aproximadamente 8,9 mil millones) y licencia Apache 2.0, el modelo es relevante para pipelines de RAG y agentes de investigación donde la trazabilidad de las citas es crítica. No obstante, su entrenamiento se limita a párrafos de Wikipedia en inglés (SQuAD v2) y un conjunto reducido de páginas web.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, modelo base Ministral-3-8B-Instruct-2512-BF16) |
| Parámetros totales | 8.918.026.240 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en BF16 en el repo; safetensors) |
| Idiomas soportados | no disponible (entrenado y evaluado en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de Mistral AI, y le aplica tres adaptadores LoRA de rango 32 sobre todas las proyecciones de atención y MLP, fusionados en orden: `ministral3-8b-quote-grounded-lora-round2`, `ministral3-8b-agent-lora-roundA` y `ministral3-8b-agent-lora-roundB`. El entrenamiento de las rondas de agente usa GRPO offline con el framework Halo: en cada punto de decisión de un episodio se muestrean 6 respuestas desde el mismo historial, cada una se completa de forma greedy y se puntúa con la recompensa de episodio, entrenando únicamente la respuesta del propio agente.

El entorno del agente define tres acciones JSON: `search` devuelve identificadores de párrafo con sus primeras palabras, `read` devuelve un párrafo completo y `answer` cierra el episodio con una respuesta y citas literales de párrafos leídos, o con una declaración de que la biblioteca no contiene la respuesta. Los datos de entrenamiento y evaluación están en el dataset `Emar7/quote-grounded-qa`; el entorno, prompt y scorer se encuentran en `scripts/grounded_agent/` del fork de Halo.

## Capacidades

- Generación de texto y razonamiento dentro de un bucle de agente de investigación multi-turno.
- Emisión de acciones estructuradas en JSON (`search`, `read`, `answer`) como formato de salida por turno.
- Grounding documental: respuesta con citas literales extraídas de párrafos previamente leídos.
- Abstención explícita cuando la biblioteca no contiene la respuesta.
- Reducción drástica de citas fabricadas (0,9% frente a 13,2% del modelo base en el conjunto held-out).
- Razonamiento matemático (GSM8K) y conocimiento general (MMLU) preservados de forma aproximada respecto al modelo base.
- Soporte de tool calling implícito a través del protocolo de acciones JSON del entorno Halo.
- Capacidades multilingües: no disponibles; el entrenamiento y la evaluación se limitan al inglés.

## Casos de uso

- Agentes de investigación documental con trazabilidad: el modelo recorre una biblioteca de párrafos mediante `search` y `read` y responde solo con citas literales, lo que permite auditar cada afirmación contra el texto fuente.
- Sistemas de RAG con verificación de citas: integrar el modelo como generador final que debe citar párrafos recuperados reduce el riesgo de atribuciones falsas en informes técnicos o legales.
- Asistentes de atención al cliente sobre base de conocimiento cerrada: el modelo puede declarar que la respuesta no está en la documentación en lugar de inventarla, un comportamiento útil en soporte de producto.
- Evaluación de pipelines de recuperación: al medir la recompensa de episodio con `evaluate_agent.py` y vLLM se puede comparar la calidad de distintos retrievers o índices con una métrica objetiva de grounding.
- Investigación académica asistida: extracción de respuestas citadas a partir de corpus de Wikipedia o documentación web para revisiones sistemáticas preliminares.
- Generación de respuestas verificables en dominios regulados: en entornos donde cada afirmación debe rastrearse a una fuente, el formato de citas verbatim facilita el cumplimiento y la revisión humana.
- Entrenamiento e investigación en RL para agentes: el código y los datos publicados permiten reproducir el pipeline GRPO offline y experimentar con nuevas recompensas de grounding.

## Benchmarks y rendimiento

Resultados publicados en la model card. La recompensa media de episodio se mide con `evaluate_agent.py` y vLLM, temperatura 0,3 en las filas con semillas; el rango de recompensa va de -1,5 a aproximadamente 1,5.

| Medida | Modelo base | Este modelo |
|---|---|---|
| Conjunto held-out (300), 3 semillas | 0,242 | 1,122 |
| Conjunto web (96), 3 semillas | 0,089 | 1,022 |
| Conjunto web completo (269), greedy | 0,106 | 1,091 |
| Tasa de citas inventadas, held-out | 13,2% | 0,9% |
| GSM8K (300 preguntas), greedy | 89,7% | 91,3% |
| MMLU (500 preguntas), greedy | 69,2% | 65,6% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más overhead de contexto y caché KV; en la práctica se recomienda 24 GB o más.
- Cuantización a 8 bits: alrededor de 9-10 GB de pesos; a 4 bits, alrededor de 5-6 GB, aunque no se han publicado ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4090 viables con cuantización.
- Cabe en GPU de consumo (RTX 4090, 3090) en BF16 con contexto moderado, y en GPUs de 16 GB con cuantización.
- Despliegue: la model card cita vLLM para la evaluación; al ser safetensors de un modelo Mistral, es compatible con vLLM, TGI y transformers. No se han publicado ficheros GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ministral3-8b-grounded-agent | 8,9 B | no disponible | Agente de grounding con citas | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | ~8,9 B | no disponible | Instruct generalista | Apache 2.0 | Hugging Face |
| Modelos de QA con citas (p. ej. ajustes sobre Llama o Qwen) | variable | variable | Grounding documental | variable | no disponible |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia publicado es el propio modelo base, frente al que mejora la recompensa de grounding y reduce las citas inventadas, a costa de una ligera caída en MMLU (69,2% a 65,6%).

## Limitaciones y advertencias

- Entrenado y evaluado únicamente con párrafos de Wikipedia en inglés (SQuAD v2) y un conjunto reducido de páginas web; el rendimiento en otros idiomas o dominios no está validado.
- No fue entrenado contra instrucciones maliciosas insertadas dentro de documentos (prompt injection), por lo que no debe desplegarse sobre fuentes no confiables sin capas adicionales de defensa.
- El formato de salida está acoplado al protocolo de acciones JSON del entorno Halo; fuera de ese entorno puede requerir prompting específico.
- Riesgo de alucinación residual: aunque la tasa de citas inventadas baja al 0,9%, no es cero.
- Ligera degradación en conocimiento general (MMLU de 69,2% a 65,6%), lo que puede afectar tareas que no sean de grounding.
- Sesgos: no se documentan análisis de sesgo; al derivar de un modelo base entrenado con datos web, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria.
- No se han publicado cuantizaciones oficiales ni datos de latencia/throughput para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emar7/ministral3-8b-grounded-agent
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/Emar7/quote-grounded-qa
- Write-up del proyecto: https://huggingface.co/spaces/Emar7/halo-grounded-agent
- Framework Halo (original): https://github.com/whitecircle/halo
- Fork con código y entorno: https://github.com/Emart29/halo (rama `work`)
- LoRA ronda 2: https://huggingface.co/Emar7/ministral3-8b-quote-grounded-lora-round2
- LoRA agente ronda A: https://huggingface.co/Emar7/ministral3-8b-agent-lora-roundA
- LoRA agente ronda B: https://huggingface.co/Emar7/ministral3-8b-agent-lora-roundB
