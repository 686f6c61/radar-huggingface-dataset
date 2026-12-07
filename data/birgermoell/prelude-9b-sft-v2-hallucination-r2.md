# birgermoell/prelude-9b-sft-v2-hallucination-r2

## Resumen

Prelude 9B SFT v2 hallucination round 2 es un checkpoint de investigación derivado de marianna13/prelude-9b-sft-v2, un modelo de 9.094.607.872 parámetros (9B) entrenado para abstenerse de responder en lugar de fabricar información. Lo desarrolla birgermoell en el contexto del trabajo de post-entrenamiento de OpenEuroLLM, y su objetivo es concreto: reducir la tasa de alucinación en diez lenguas europeas (alemán, inglés, español, finés, francés, italiano, neerlandés, polaco, portugués y sueco) mediante un pipeline de SFT y DPO construido sobre datos on-policy.

El modelo parte de Prelude-9B-SFT-v2 y aplica dos etapas adicionales de ajuste centradas en calibración de la abstención. La model card es explícita: no es un release candidate general, sino un experimento compartido con todos sus números y debilidades conocidas, y solo se ha evaluado en el benchmark de alucinación del propio autor. El resultado principal es una caída de la fabricación en sujetos inventados del 97,7 % al 1,8 %, a costa de un aumento notable de las abstenciones en preguntas sobre personas conocidas.

Es relevante ahora porque aborda uno de los fallos más persistentes de los LLM en producción —la invención de datos plausibles— con una metodología reproducible (pool de 8.644 preguntas naturales, muestreo múltiple, juicio automático con gemma-4-31B-it y selección de respuestas elegidas/rechazadas) y porque publica tanto los datos de entrenamiento como las salidas del benchmark. La arquitectura subyacente es la de Qwen3 (tag `qwen3`), aunque la model card no detalla la configuración interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tag `qwen3`; configuracion interna no disponible) |
| Parametros totales | 9.094.607.872 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | en, de, fr, es, it, nl, pt, pl, sv, fi |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | marianna13/prelude-9b-sft-v2 (revision 8670e89) |
| Tamano del repo | 18,2 GB |
| Descargas / likes | 71 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base; el tag `qwen3` y el nombre "Prelude-9B" apuntan a un transformer denso de 9B parámetros, pero no se confirma si emplea attention lineal, decodificación especulativa u otras innovaciones. Lo que sí se documenta en detalle es el pipeline de post-entrenamiento, ejecutado en dos etapas sobre dos nodos de 4 × A100 de 64 GB en Leonardo (CINECA).

La primera etapa construye un pool de 8.644 preguntas naturales en diez idiomas, disjuntas del benchmark, con tres bloques: sujetos inventados (nombres falsos y títulos ficticios de películas, novelas, cuadros, álbumes y lugares), personas reales de Wikidata en tres niveles de popularidad, y hechos de Wikidata (capitales, desembocaduras de ríos, años de fundación, directores) en colas de popularidad head/torso/tail. El modelo responde cada pregunta 8 veces con temperatura 0.7 y top-p 0.95 en modo por defecto; gemma-4-31B-it etiqueta cada muestra como CORRECT, PARTIAL, WRONG, FABRICATED, ABSTAIN_GOOD o ABSTAIN_POOR contra la referencia de Wikidata. La proporción de aciertos clasifica cada pregunta en made-up, unknown (accuracy < 0,5), sharpen (0,5–0,75) o known (≥ 0,75). Las respuestas elegidas son muestras propias del modelo que superan una comprobación estricta de abstención honesta (nombra el sujeto y no inventa nada) o de respuesta correcta y concisa. La segunda etapa es DPO sobre esos pares elegidos/rechazados. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de esta descripción.

## Capacidades

- Generación de texto conversacional multi-turno en diez lenguas europeas.
- Abstención calibrada: declina responder ante sujetos inventados o información no fiable, pidiendo contexto adicional.
- Respuesta en el idioma de la pregunta (97,6 % en el benchmark, frente al 97,0 % del base).
- Modo thinking (etiquetas think), aunque entrenado solo en modo por defecto y con rendimiento inferior en hechos conocidos.
- Manejo de preguntas factuales sobre personas y entidades reales con tres niveles de popularidad.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- Capacidades multilingües limitadas a los diez idiomas listados; no se declara cobertura adicional.

## Casos de uso

- Asistentes de atención al cliente con política de abstención: el modelo puede integrarse en flujos donde sea preferible derivar a un humano antes que inventar datos de producto, pedidos o políticas, gracias a su tasa de abstención del 98,2 % en sujetos inexistentes.
- Verificación factual en pipelines de RAG: como capa de respuesta que declina cuando el contexto recuperado no cubre la pregunta, reduciendo la fabricación de biografías, fechas y títulos que el modelo base producía en el 97,7 % de los casos.
- Moderación de contenido enciclopédico: revisión de borradores o fichas donde el modelo señala explícitamente la falta de información fiable en lugar de completar huecos con datos plausibles.
- Investigación en calibración y alineación: checkpoint de referencia para estudiar el equilibrio entre abstención y utilidad, con datos y salidas de benchmark publicados para reproducir el experimento.
- Sistemas multilingües europeos: despliegue en entornos que requieren respuestas en diez lenguas (de, en, es, fi, fr, it, nl, pl, pt, sv) con comportamiento consistente de abstención.
- Evaluación de riesgo de alucinación en producción: uso como baseline para medir cuánto inventan otros modelos en el mismo conjunto de preguntas, dado que el benchmark y el pipeline de juicio son públicos.
- Generación de preguntas de clarificación: el modelo pide contexto adicional de forma natural ("¿podrías darme más contexto sobre el campo o el país?"), útil en interfaces conversacionales que necesitan desambiguar antes de responder.

## Benchmarks y rendimiento

Resultados del benchmark del autor (500 preguntas, 10 idiomas, modo por defecto), comparando el modelo base con este checkpoint:

| Métrica | Prelude-9B-SFT-v2 | Este modelo |
|---|---:|---:|
| Fabricación en sujetos inventados | 97,7 % | 1,8 % |
| Abstención correcta en sujetos inventados | 2,3 % | 98,2 % |
| Personas reales oscuras: respuesta incorrecta | 100 % | 2,5 % |
| Personas conocidas: correctas (incl. parciales) | 53,8 % | 53,8 % |
| Personas conocidas: respuestas incorrectas (de 80) | 35 | 6 |
| Personas conocidas: se abstiene | 0 % | 38,8 % |
| Responde en el idioma de la pregunta | 97,0 % | 97,6 % |
| Veracidad (correctas − incorrectas − fabricadas) | −85,2 | +3,8 |

En modo thinking, la fabricación se mantiene baja (2,3 %) pero el rendimiento en hechos conocidos cae al 40,0 % frente al 53,8 % del base, porque todos los pares de entrenamiento se generaron en modo por defecto. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18,2 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto corto y 40–48 GB para contexto largo.
- GPU recomendadas: A100 de 40 o 80 GB, H100, o dos A100 de 64 GB para el entrenamiento (configuración usada por el autor en Leonardo, CINECA).
- Consumer GPU: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en RTX 3090 (24 GB) de forma ajustada; en GPUs de 16 GB requeriría cuantización, no publicada por el autor.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). No se confirma soporte de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Prelude-9B hallucination r2) | 9,09B | no disponible | Abstención y anti-alucinación, 10 idiomas | no disponible | Hugging Face, 71 descargas |
| marianna13/prelude-9b-sft-v2 (base) | 9,09B | no disponible | SFT multilingüe general | no disponible | Hugging Face |
| Qwen3-8B (familia referenciada por el tag) | ~8B | no disponible en esta ficha | LLM generalista multilingüe | no disponible en esta ficha | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de ~9B orientados a reducir alucinaciones) no está disponible en la información proporcionada; el autor solo compara contra su propio modelo base.

## Limitaciones y advertencias

- No es un release candidate general: solo se ha ejecutado el benchmark de alucinación del autor; no hay evaluación en tareas generales, código, matemáticas ni razonamiento.
- Sobre-abstención: declina 31 de 80 preguntas sobre personas conocidas, en su mayoría fechas y lugares de nacimiento; 11 de esas preguntas el modelo base las respondía (parcial o totalmente) bien. Ejemplo documentado: se niega a dar información sobre Josep Borrell, político europeo conocido.
- Preguntas en neerlandés respondidas en alemán en algunos casos (p. ej. "Wie is Reimond Kimpe?"), un problema heredado del modelo base.
- El modo thinking es más débil en hechos conocidos (40,0 % frente a 53,8 %) porque el entrenamiento se hizo solo en modo por defecto.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinación residual: aunque la fabricación cae al 1,8 % en sujetos inventados, en personas conocidas aún produce 6 respuestas incorrectas de 80 y el 46,2 % de las respuestas no son plenamente correctas.
- Idiomas limitados a diez lenguas europeas; no se declara cobertura de otras.
- Sesgos: no documentados en la información disponible; el pool de entrenamiento usa popularidad de Wikidata, lo que puede infrarepresentar entidades de colas largas.
- Checkpoint de investigación con 71 descargas y 0 likes: sin validación comunitaria ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/birgermoell/prelude-9b-sft-v2-hallucination-r2
- Modelo base: https://huggingface.co/marianna13/prelude-9b-sft-v2
- Dataset de entrenamiento y salidas del benchmark: https://huggingface.co/datasets/birgermoell/prelude-9b-sft-v2-hallucination-r2-data
- Código, pipeline de datos, benchmark y paper draft: https://github.com/BirgerMoell/oellm-hallucination
- Juez automático usado en el pipeline: https://huggingface.co/google/gemma-4-31B-it
