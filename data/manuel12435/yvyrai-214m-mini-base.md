# Manuel12435/YvyrAI-214m-Mini-Base

## Resumen

YvyrAI-214m-Mini-Base es un modelo de lenguaje de tipo transformer denso con 213.949.696 parámetros, desarrollado por Manuel12435 y entrenado desde cero (inicialización aleatoria, sin fine-tune de otro modelo) en Paraguay. Su objetivo es cubrir un hueco poco atendido: modelos pequeños de calidad razonable en español con presencia real de contenido paraguayo y guaraní. El tokenizer, el corpus y los pesos se construyeron específicamente para el proyecto.

El modelo se entrenó sobre 6.561.614.015 tokens con una única GPU de consumo (RTX 4090, aproximadamente 29 horas), lo que lo sitúa como una propuesta de bajo coste y despliegue local sencillo. De esos tokens, unos 314,4 millones provienen de fuentes paraguayas y guaraní (Paraguay-HQ 301M más Guaraní 13,4M), lo que representa en torno al 6,1 % del corpus principal.

Es un modelo base: no ha pasado por instruction tuning ni por supervised fine-tuning clásico. Por tanto, su comportamiento conversacional depende de la configuración de prompts y de una segunda etapa de entrenamiento que el autor describe como parte central del tramo final. Con menos de 0,5 GB de pesos en BF16, cabe en un PC común y se ejecuta incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 18 capas |
| Parametros totales | 213.949.696 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Español (es) y guaraní (gn) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 18 capas. El autor indica explícitamente que la arquitectura cambió respecto al modelo anterior de la familia (YvyrAI-100m-Nano), que usaba un bloque de deliberación recurrente; YvyrAI-214m-Mini no usa ese mecanismo y los resultados publicados sobre deliberación no se le aplican. No se detallan en la información disponible otros hiperparámetros de arquitectura (dimensión del modelo, número de cabezas de atención, tipo de activación, normalización ni tokenizer).

El entrenamiento se realizó desde cero con una inicialización aleatoria, sobre 6.561.614.015 tokens vistos, en aproximadamente 29 horas sobre una RTX 4090. El corpus incluye prensa, leyes, cultura, ciencia, web paraguaya (dominio `.py`) y guaraní. La proporción de fuentes paraguayas y guaraní es del 6,1 % de los tokens (5,8 % paraguayo más 0,3 % guaraní, unos 314,4 millones en la etapa 1). No se indica si hubo RLHF, DPO u otras técnicas de alineación; el autor señala que el modelo no pasó por instruction tuning ni por SFT clásico. La ratio de tokens por parámetro es de 30,7, frente a 8,4 en el Nano. El tokenizer incluye guaraní, a diferencia del modelo anterior.

## Capacidades

- Generación de texto en español con calidad observable en tareas sencillas de conocimiento general y definiciones.
- Conocimiento específico de Paraguay: capital, cultura, leyes, prensa y contenido local.
- Aritmética básica directa (sumas y problemas de una operación; 5/10 en pruebas cualitativas).
- Manejo de conversación multiturno, aunque limitado (9/15 turnos coherentes en la prueba cualitativa del autor).
- Identidad y auto-descripción: el modelo responde correctamente sobre quién es y de dónde viene (5/5 en pruebas de identidad con la etiqueta think).
- Soporte de guaraní a nivel de tokenizer y datos de entrenamiento; no se documentan evaluaciones específicas de calidad en guaraní.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido. El autor menciona una etiqueta think (`<|pensar|>`) usada en inferencia y en pruebas de identidad, pero no se describe como una capacidad de razonamiento estructurado.

## Casos de uso

- Asistente local en español para consultas sobre Paraguay: el modelo concentra conocimiento local (60 % en la métrica de conocimiento de Paraguay del benchmark PY-AIEval) y puede responder preguntas sobre capital, cultura y datos del país sin depender de servicios en la nube.
- Despliegue en equipos sin GPU: con menos de 0,5 GB en BF16 y 121,8 tok/s en CPU BF16 sobre Apple M5, es viable en portátiles y PCs de gama baja para generación de texto interactiva.
- Prototipado y experimentación académica: al ser un modelo base entrenado desde cero con corpus y tokenizer propios, sirve como punto de partida para fine-tuning en tareas específicas de español o guaraní.
- Generación de texto en contextos de bajo presupuesto: el coste de entrenamiento (unas 29 horas en una RTX 4090) y de inferencia lo hacen adecuado para proyectos con recursos limitados.
- Investigación sobre modelos pequeños multilingües: permite estudiar el efecto de incluir una lengua de bajos recursos como el guaraní en el corpus y en el tokenizer.
- Tareas de completado de texto y continuación de frases en español: el modelo está pensado como base para generación, no como asistente conversacional afinado, por lo que encaja en pipelines de completado.
- Evaluación comparativa de modelos pequeños: el autor publica resultados en PY-AIEval y en siete tareas de opción múltiple en español, lo que facilita su uso como referencia en estudios comparativos.

## Benchmarks y rendimiento

Pérdida por token (NLL, menor es mejor) sobre 4.565.616 tokens de validación no usados en entrenamiento:

| Conjunto | Etapa 1: preentrenamiento | Etapa 2: modelo final | Cambio |
|---|---:|---:|---:|
| Conversación | 1,680 | 1,571 | -6,4 % |
| Razonamiento | 1,395 | 1,371 | -1,7 % |
| Texto general | 2,644 | 2,677 | +1,3 % |

PY-AIEval (modelo base, sin IT ni SFT), en %:

| Métrica | YvyrAI-214M (Base) | YvyrAI-100m-Nano (k=7) | Gemma 3 270M (IT) | Qwen3 0.6B (IT) |
|---|---:|---:|---:|---:|
| Total PY-AIEval | 18,18 | 0,0 | 3,3 | 15,3 |
| Conocimiento de Paraguay | 60,0 | 0,0 | 8,0 | 24,0 |
| Razonamiento | 10,0 | 0,0 | 6,0 | 14,0 |
| Herramientas JSON | 0,0 | 0,0 | 0,0 | 25,0 |
| pass@5 | 27,27 | 0,0 | 7,0 | 27,0 |

Español general, siete tareas de opción múltiple 0-shot por probabilidad de cada opción (réplica de lm-evaluation-harness), exactitud en %:

| Tarea | YvyrAI-214M (Base) | Gemma 3 270M (IT) | Qwen3 0.6B (IT) |
|---|---:|---:|---:|
| XStoryCloze-es | 53,7 | 54,1 | 53,6 |
| COPA-es | 59,0 | 58,0 | 59,6 |
| PAWS-X-es | 47,2 | 53,2 | 61,2 |
| XNLI-es | 42,0 | 42,5 | 43,5 |
| OpenBookQA-es | 33,6 | 29,8 | 30,4 |

La información disponible no incluye el resto de tareas de esa tabla (la model card se corta en Hell...). El autor advierte que la validación sale de las mismas fuentes que el entrenamiento, por lo que mide ajuste al corpus y no capacidad general, y que los resultados corresponden a una sola semilla sin barras de error.

Pruebas cualitativas (mismas preguntas, Apple M5, CPU BF16, temp=0,7, repetition_penalty=1,08):

| Prueba | YvyrAI-100m-Nano (k=7) | YvyrAI-214M (Base) |
|---|---:|---:|
| 10 preguntas de Paraguay (pass@5) | 0/10 | 7/10 (4/10 en pass@1) |
| Aritmética básica (10 preguntas) | 0/10 | 5/10 |
| Identidad (5 preguntas) | 0/5 | 5/5 con etiqueta think (4/5 sin) |
| Razonamiento (5 problemas) | 0/5 | 0/5 |
| Multiturno (5 diálogos × 3 turnos) | 0/15 turnos coherentes | 9/15 turnos coherentes |

Velocidad de inferencia local (Apple M5, 16 GB, CPU BF16, PyTorch 2.5.1, sin cuantizar):

| Modelo | Configuración óptima | Benchmark continuo | Suite de 30 preguntas |
|---|---|---:|---:|
| YvyrAI-214M (Base) | CPU bf16 | 121,8 tok/s | 88,3 tok/s (con etiqueta think) / 80,2 tok/s (sin) |
| YvyrAI-100m-Nano (k=7) | CPU bf16, threads=4 | 84,5 tok/s | 86,3 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,5 GB en BF16 para los pesos; con overhead de activaciones y contexto, el consumo total es muy bajo, apto para cualquier GPU de consumo.
- GPU recomendadas: no se especifican requisitos mínimos; el entrenamiento se hizo en una RTX 4090. Por tamaño, funciona en cualquier GPU con al menos 1-2 GB de VRAM.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: la información disponible solo documenta PyTorch (librería pytorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF.
- Latencia y throughput: 121,8 tok/s en benchmark continuo y 88,3 tok/s en suite de 30 preguntas sobre Apple M5 con CPU BF16 sin cuantizar (PyTorch 2.5.1). No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| YvyrAI-214M (Base) | 213,9M | No disponible | CC-BY-4.0 | Hugging Face (Manuel12435) | Modelo base sin IT/SFT, entrenado desde cero en Paraguay |
| YvyrAI-100m-Nano | 105,9M | No disponible | No disponible | Hugging Face | Modelo anterior de la misma familia, con bloque de deliberación recurrente |
| Gemma 3 270M (IT) | 270M (aprox.) | No disponible | No disponible | Hugging Face | Modelo con instruction tuning; 3,3 % en PY-AIEval total |
| Qwen3 0.6B (IT) | 0,6B (aprox.) | No disponible | No disponible | Hugging Face | Modelo con instruction tuning; 15,3 % en PY-AIEval total, 25 % en herramientas JSON |

En PY-AIEval, YvyrAI-214M supera a Gemma 3 270M y Qwen3 0.6B en conocimiento de Paraguay (60,0 frente a 8,0 y 24,0) y en pass@5 (27,27 frente a 7,0 y 27,0), aunque Qwen3 0.6B lo supera en herramientas JSON (25,0 frente a 0,0) y en razonamiento (14,0 frente a 10,0). En las tareas de español general de opción múltiple, los tres modelos obtienen resultados del mismo orden, con Qwen3 0.6B ligeramente por delante en PAWS-X-es y XNLI-es.

## Limitaciones y advertencias

- Es un modelo base sin instruction tuning ni SFT: no está afinado para seguir instrucciones de forma fiable y su comportamiento conversacional depende del prompt y de la configuración de inferencia.
- Razonamiento limitado: 0/5 en la prueba cualitativa de cinco problemas de razonamiento y 10,0 % en la métrica de razonamiento de PY-AIEval.
- Aritmética básica parcial: 5/10 en sumas y problemas de una operación.
- Sin soporte documentado de tool calling ni function calling (0,0 % en herramientas JSON en PY-AIEval).
- La validación procede de las mismas fuentes que el entrenamiento, por lo que los resultados miden ajuste al corpus y no capacidad general; además, los datos son de una sola semilla y sin barras de error.
- Contexto máximo no documentado: no se puede asumir una ventana larga para casos de uso con documentos extensos.
- Cobertura multilingüe limitada a español y guaraní; no hay evaluación publicada de calidad en guaraní.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de atribución en productos derivados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta y creado en diciembre de 2026: ecosistema y soporte de terceros muy limitados.
- Riesgo de alucinación propio de un modelo de 214M parámetros entrenado con 6.560 millones de tokens; no se han publicado evaluaciones de factualidad ni de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Manuel12435/YvyrAI-214m-Mini-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
