# Emar7/qwen3-8b-grounded-agent

## Resumen

qwen3-8b-grounded-agent es un ajuste fino de Qwen/Qwen3-8B desarrollado por el usuario Emar7 para funcionar como agente de investigación con anclaje documental (grounding). El modelo responde preguntas emitiendo acciones JSON en cada turno: `search` devuelve identificadores de párrafo con sus primeras palabras, `read` devuelve un párrafo completo y `answer` cierra el episodio con una respuesta acompañada de citas literales de los párrafos leídos, o bien declara que la biblioteca consultada no contiene la respuesta. El objetivo es reducir la fabricación de citas y forzar al modelo a fundamentar cada afirmación en texto que realmente ha leído.

El modelo se entrenó con GRPO offline en el marco de la White Circle Halo Competition, usando el entorno Halo. Parte de la base Qwen3-8B (8.190.735.360 parámetros, arquitectura transformer densa) y se distribuye como pesos completos en safetensors con licencia Apache 2.0. El repositorio ocupa 16,4 GB.

La relevancia práctica está en su comportamiento medido: sobre un conjunto held-out de 300 tareas eleva la recompensa media de episodio de 0,135 (base) a 0,926, y reduce la tasa de citas inventadas del 9,9 % al 2,5 %. Es un ejemplo de ajuste con RL a nivel de paso para tareas de agente con herramientas, sin degradar capacidades generales (GSM8K pasa de 91,3 % a 92,7 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo publicado en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles (entrenado y evaluado en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es Qwen3-8B, un transformer denso de aproximadamente 8,19 mil millones de parámetros, al que se le han fusionado en orden cuatro adaptadores LoRA de rango 32 aplicados a todas las proyecciones de atención y MLP: `qwen3-8b-quote-grounded-lora-stage1`, `qwen3-8b-agent-lora-stage1`, `qwen3-8b-agent-lora-roundB` y `qwen3-8b-agent-lora-roundC`. El ajuste se realizó con GRPO offline dentro del entorno Halo, con entrenamiento a nivel de paso: en cada punto de decisión de un episodio se muestrean 6 respuestas desde el mismo historial, cada una se completa de forma greedy y se puntúa con la recompensa del episodio, y solo se entrena la respuesta del propio agente.

Los datos de entrenamiento y las tareas de evaluación están en el dataset `Emar7/quote-grounded-qa`, construido a partir de párrafos de Wikipedia en inglés (SQuAD v2) y un pequeño conjunto de páginas web. La recompensa del entorno va de -1,5 a aproximadamente 1,5 y penaliza, entre otras cosas, las citas que no aparecen literalmente en los párrafos leídos. El modelo debe ejecutarse con el modo de razonamiento desactivado (`enable_thinking=False` en la plantilla de chat; en vLLM mediante `chat_template_kwargs`).

## Capacidades

- Generación de acciones estructuradas en JSON para un bucle de agente con herramientas (`search`, `read`, `answer`).
- Anclaje documental: produce citas literales extraídas de los párrafos que ha leído y evita citas inventadas en la mayoría de los casos.
- Abstención explícita: puede declarar que la biblioteca consultada no contiene la respuesta.
- Razonamiento multi-paso dentro de un episodio: encadena búsquedas y lecturas antes de responder.
- Razonamiento general y matemáticas heredados de Qwen3-8B (GSM8K 92,7 %, MMLU 71,6 % en una ejecución greedy).
- No se documenta soporte de tool calling genérico, visión, audio ni modo de razonamiento extendido; el autor indica explícitamente ejecutarlo con thinking desactivado.

## Casos de uso

- Atención al cliente sobre base documental: el modelo puede buscar en una biblioteca de artículos, leer los párrafos relevantes y responder citando el texto exacto, lo que facilita la verificación por parte del usuario y reduce respuestas inventadas.
- Asistentes de documentación técnica: integrado en un pipeline que indexe manuales en párrafos, el agente localiza la sección adecuada y devuelve la respuesta con la cita literal correspondiente.
- Verificación de afirmaciones (fact-checking): el patrón search-read-answer con citas verbatim permite auditar cada respuesta contra la fuente y detectar cuándo el modelo se abstiene por falta de evidencia.
- Investigación interna sobre corpus cerrados: para bases de conocimiento acotadas donde el requisito es "responder solo con lo que hay en la biblioteca", el comportamiento de abstención es directamente útil.
- Evaluación de sistemas RAG: sirve como componente de referencia para medir la tasa de citas fabricadas en un pipeline de recuperación aumentada, dado que el autor publica esa métrica.
- Generación de respuestas auditables en dominios regulados: en entornos donde cada afirmación debe poder rastrearse a un documento, el formato de salida con citas literales simplifica el registro y la revisión.

## Benchmarks y rendimiento

Recompensa media de episodio con `evaluate_agent.py` y vLLM; temperatura 0,3 en las filas con semillas. La recompensa va de -1,5 a aproximadamente 1,5.

| Medida | Base (Qwen3-8B) | Este modelo |
|---|---|---|
| Conjunto held-out (300), 3 semillas | 0,135 | 0,926 |
| Conjunto web (96), 3 semillas | 0,160 | 0,738 |
| Conjunto web completo (269), greedy | 0,211 | 0,803 |
| Tasa de citas inventadas, held-out | 9,9 % | 2,5 % |
| GSM8K (300 preguntas) | 91,3 % | 92,7 % |
| MMLU (500 preguntas) | 71,4 % | 71,6 % |

GSM8K y MMLU corresponden a una única ejecución greedy cada uno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud para un modelo denso de 8,19 mil millones de parámetros, los pesos en bf16 ocupan aproximadamente 16,4 GB, por lo que la inferencia en precisión completa requiere más de esa cifra sumando caché KV y overhead.
- GPU recomendadas: no disponibles en la información proporcionada.
- Ajuste en GPU de consumo: no confirmado por el autor; depende de la cuantización, que no se publica en el repositorio.
- Opciones de despliegue: vLLM (el autor lo usa en la evaluación, con `chat_template_kwargs` para desactivar thinking). El resto de opciones (llama.cpp, Ollama, TGI) no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Emar7/qwen3-8b-grounded-agent | 8,19 B | no disponible | Agente de investigación con citas verbatim (GRPO) | Apache 2.0 |
| Qwen/Qwen3-8B | 8,19 B | no disponible | Modelo base generalista con modo thinking | Apache 2.0 |
| Alternativas de agente con grounding de otros autores | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada; la única comparación publicada es contra el modelo base.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente con párrafos de Wikipedia en inglés (SQuAD v2) y un conjunto reducido de páginas web; el rendimiento en otros dominios o idiomas no está validado.
- No fue entrenado para resistir instrucciones maliciosas insertadas dentro de los documentos (prompt injection indirecta), lo que es un riesgo relevante en producción si las fuentes no son de confianza.
- La tasa de citas inventadas se reduce al 2,5 %, pero no llega a cero: sigue habiendo fabricación de citas en una parte de los episodios.
- El modelo debe ejecutarse con thinking desactivado; usarlo con el modo de razonamiento activo puede alterar el formato de acción esperado.
- El formato de salida está ligado a un entorno concreto (Halo) con acciones `search`, `read` y `answer`; reutilizarlo fuera de ese protocolo requiere adaptar el prompt y el parser.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantía alguna sobre el comportamiento en dominios distintos de los evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emar7/qwen3-8b-grounded-agent
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/Emar7/quote-grounded-qa
- LoRA etapa 1 (quote grounding): https://huggingface.co/Emar7/qwen3-8b-quote-grounded-lora-stage1
- LoRA etapa 1 (agente): https://huggingface.co/Emar7/qwen3-8b-agent-lora-stage1
- LoRA ronda B: https://huggingface.co/Emar7/qwen3-8b-agent-lora-roundB
- LoRA ronda C: https://huggingface.co/Emar7/qwen3-8b-agent-lora-roundC
- Write-up en Spaces: https://huggingface.co/spaces/Emar7/halo-grounded-agent
- Repositorio Halo (fork, rama `ft-hf`): https://github.com/Emart29/halo
- Repositorio Halo original: https://github.com/whitecircle/halo
