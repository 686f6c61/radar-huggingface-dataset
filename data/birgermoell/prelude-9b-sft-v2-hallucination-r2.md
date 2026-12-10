# birgermoell/prelude-9b-sft-v2-hallucination-r2

## Resumen

Prelude 9B SFT v2 hallucination round 2 es un checkpoint de investigación derivado de marianna13/prelude-9b-sft-v2, un modelo de 9.094.607.872 parámetros (aproximadamente 9,1 mil millones) construido sobre arquitectura Qwen3. El autor, birgermoell, lo publica en el contexto del trabajo de post-entrenamiento de OpenEuroLLM con un objetivo muy concreto: reducir la fabricación de datos (alucinación) y favorecer la abstención honesta ("no lo sé") en diez lenguas europeas (en, de, fr, es, it, nl, pt, pl, sv, fi).

El modelo no es un candidato a release general: la propia model card lo describe como un experimento compartido con todas sus métricas y debilidades conocidas, y solo se ha ejecutado sobre él el benchmark específico de alucinación. Aun así, los resultados son llamativos: la fabricación ante sujetos inventados cae del 97,7 % al 1,8 %, y la abstención correcta sube del 2,3 % al 98,2 %. Sobre personas reales poco conocidas pasa de responder siempre mal a abstenerse en la mayoría de casos.

La relevancia actual reside en que ataca uno de los fallos más costosos en producción (inventar biografías, fechas o tramas) mediante un pipeline de datos on-policy con juicio automático y dos etapas de ajuste (SFT y DPO). La licencia es Apache 2.0 y los pesos están en safetensors, con compatibilidad con text-generation-inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`), ajuste sobre marianna13/prelude-9b-sft-v2 |
| Parametros totales | 9.094.607.872 (aproximadamente 9,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en, de, fr, es, it, nl, pt, pl, sv, fi (diez lenguas europeas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 18,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Prelude-9B-SFT-v2, etiquetado como `qwen3` en Hugging Face, es decir, un transformer denso de aproximadamente 9,1 mil millones de parámetros. El checkpoint aquí descrito no modifica la arquitectura: aplica dos etapas de post-entrenamiento sobre la revisión `8670e89` del modelo base, ejecutadas en dos nodos de 4 × A100 de 64 GB en Leonardo (CINECA).

La primera etapa parte de un pool de 8.644 preguntas naturales en diez idiomas, disjuntas del benchmark, que cubren personas y cosas inventadas (nombres y títulos ficticios de películas, novelas, cuadros, álbumes y lugares), personas reales de Wikidata en tres niveles de popularidad y hechos de Wikidata (capitales, desembocaduras de ríos, años de fundación, directores) en niveles head, torso y tail. El modelo responde cada pregunta 8 veces con temperatura 0,7 y top-p 0,95 en modo por defecto; un juez automático (gemma-4-31B-it) etiqueta cada muestra como CORRECT, PARTIAL, WRONG, FABRICATED, ABSTAIN_GOOD o ABSTAIN_POOR contra la referencia de Wikidata. Según la tasa de acierto, cada pregunta se clasifica en made-up, unknown (acierto < 0,5), sharpen (0,5-0,75) o known (≥ 0,75). Las respuestas elegidas son muestras del propio modelo que superan una comprobación estricta de abstención honesta que nombra el sujeto y no inventa. La información proporcionada se interrumpe en ese punto, por lo que el detalle completo de la etapa DPO y de la composición exacta de pares no está disponible aquí; el pipeline completo, el borrador de paper y los datos exactos se enlazan en el repositorio y el dataset indicados por el autor.

## Capacidades

- Generación de texto conversacional multi-turno en diez lenguas europeas (en, de, fr, es, it, nl, pt, pl, sv, fi).
- Abstención calibrada: declina responder de forma breve y en el idioma de la pregunta cuando no dispone de información fiable, y solicita contexto adicional.
- Modo thinking (etiquetas think): soportado, aunque con rendimiento inferior en hechos conocidos (40,0 % frente a 53,8 % del base) porque todos los pares de entrenamiento se generaron en modo por defecto.
- Respuesta a preguntas sobre entidades reales con tres niveles de popularidad, incluida la distinción entre sujetos inventados y sujetos reales poco conocidos.
- Coherencia lingüística: responde en el idioma de la pregunta en el 97,6 % de los casos del benchmark.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas; el checkpoint se ha evaluado únicamente en el benchmark de alucinación.

## Casos de uso

- Asistentes de atención al cliente con política de abstención: el modelo puede integrarse en flujos donde sea preferible decir "no tengo información fiable" antes que inventar datos de producto, plazos o políticas internas, gracias a su tasa de abstención correcta del 98,2 % ante sujetos inexistentes.
- Verificación de entidades en pipelines de datos: útil como primer filtro para detectar consultas sobre personas, obras o lugares que no existen en la base de conocimiento, reduciendo la propagación de datos fabricados en procesos ETL.
- Generación de respuestas en asistentes multilingües europeos: cubre diez idiomas con respuestas en el idioma de la pregunta en el 97,6 % de los casos, adecuado para productos con usuarios en Suecia, Finlandia, Polonia, Países Bajos, Portugal y los grandes mercados occidentales.
- Moderación de contenido factual: puede emplearse para marcar respuestas de otros sistemas que afirman hechos sobre entidades oscuras con alta probabilidad de ser invención, dado su comportamiento de abstención ante personas reales poco conocidas.
- Investigación en calibración y honestidad: sirve como checkpoint de referencia para estudiar el equilibrio entre abstención y utilidad, con datos de entrenamiento y salidas de benchmark publicados de forma abierta.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales internos sin las restricciones de licencias copyleft o de uso limitado.
- Evaluación comparativa de post-entrenamiento: útil para equipos que investigan DPO y SFT orientados a reducir alucinación, ya que el autor publica el pipeline, el dataset exacto y las salidas del benchmark.

## Benchmarks y rendimiento

Resultados del benchmark de alucinación del autor (500 preguntas, 10 idiomas, modo por defecto), comparando el modelo base con este checkpoint:

| Metrica | Prelude-9B-SFT-v2 | Este modelo |
|---|---:|---:|
| Fabricacion ante sujetos inventados | 97,7 % | 1,8 % |
| Abstención correcta ante sujetos inventados | 2,3 % | 98,2 % |
| Personas reales oscuras: respuesta incorrecta | 100 % | 2,5 % |
| Personas conocidas: correctas (incl. parciales) | 53,8 % | 53,8 % |
| Personas conocidas: respuestas incorrectas (de 80) | 35 | 6 |
| Personas conocidas: abstención | 0 % | 38,8 % |
| Respuestas en el idioma de la pregunta | 97,0 % | 97,6 % |
| Veracidad (correctas − incorrectas − fabricadas) | −85,2 | +3,8 |

Desglose adicional aportado por el autor: de las 31 abstenciones sobre 80 preguntas de personas conocidas, 20 habían sido respondidas incorrectamente por el base, 8 parcialmente correctas y solo 3 correctamente. Las respuestas totalmente correctas se duplican (16 → 32 de 80) y las incorrectas caen de 35 a 6, de modo que el 88 % de las respuestas que aún emite son correctas o parcialmente correctas. En modo thinking, la fabricación se mantiene baja (2,3 %) pero el rendimiento en hechos conocidos baja al 40,0 % frente al 53,8 % del base. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,1 mil millones de parámetros, en FP16 se requieren aproximadamente 18,2 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 9-10 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones a partir del tamaño del repo y no proceden de la model card.
- GPU recomendadas: A100 de 40 o 80 GB y H100 para despliegue en FP16 con contexto largo y concurrencia; en consumer, RTX 4090 (24 GB) permite FP16 justo con contexto moderado y cuantizaciones de 8 o 4 bits con más margen.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y GPUs con 16-24 GB usando cuantización de 8 o 4 bits; en 12 GB solo con cuantización agresiva y contexto reducido.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se confirma en la información disponible soporte de vLLM, llama.cpp, Ollama ni TGI más allá de la compatibilidad declarada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (prelude-9b-sft-v2-hallucination-r2) | 9,1 B | no disponible | Abstención y reducción de alucinación en 10 lenguas europeas | Apache 2.0 | Hugging Face, 109 descargas |
| marianna13/prelude-9b-sft-v2 (base) | 9,1 B | no disponible | Modelo base SFT multilingüe | no disponible en la información | Hugging Face |
| Qwen3 de tamaño similar | no disponible en la información | no disponible | Modelo generalista de la familia Qwen3 | no disponible en la información | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks comparables con otras alternativas de la misma categoría; la única comparación cuantitativa publicada es contra el modelo base.

## Limitaciones y advertencias

- No es un candidato a release general: el autor lo describe explícitamente como un checkpoint de investigación y solo se ha ejecutado el benchmark de alucinación.
- Exceso de cautela: se abstiene en 31 de 80 preguntas sobre personas conocidas, la mayoría fechas y lugares de nacimiento; 11 preguntas que el base respondía correcta o parcialmente ahora se declinan. Ejemplo: declina hablar de Josep Borrell pese a ser un político europeo conocido.
- Modo thinking más débil en hechos conocidos (40,0 % frente a 53,8 % del base) porque el entrenamiento se hizo solo en modo por defecto.
- Problema heredado del base: algunas preguntas en neerlandés se responden en alemán (por ejemplo, "Wie is Reimond Kimpe?").
- Riesgo de alucinación residual: aunque la fabricación ante sujetos inventados cae al 1,8 %, sigue existiendo en hechos de Wikidata y en entidades reales; no debe usarse como fuente de verdad sin verificación externa.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el entrenamiento se apoya en Wikidata y en un juez automático (gemma-4-31B-it), lo que puede introducir sesgos de cobertura y de etiquetado.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo base cuyas condiciones no se detallan en la información, conviene verificar la licencia del modelo base antes de producción.
- Idiomas: cubre diez lenguas europeas; no se garantiza comportamiento fuera de ellas. El español está incluido, pero el benchmark no desglosa resultados por idioma.
- Datos de entrenamiento y salidas del benchmark publicados por el autor, lo que facilita la auditoría pero no garantiza reproducibilidad completa sin el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/birgermoell/prelude-9b-sft-v2-hallucination-r2
- Modelo base: https://huggingface.co/marianna13/prelude-9b-sft-v2
- Dataset con datos de entrenamiento y salidas del benchmark: https://huggingface.co/datasets/birgermoell/prelude-9b-sft-v2-hallucination-r2-data
- Codigo, pipeline, benchmark y borrador de paper: https://github.com/BirgerMoell/oellm-hallucination
- Juez automatico utilizado: https://huggingface.co/google/gemma-4-31B-it
