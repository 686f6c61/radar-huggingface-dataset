# kanippa/llm2026-g6-full-nemotron653-d6-qwen35-08b

## Resumen

`kanippa/llm2026-g6-full-nemotron653-d6-qwen35-08b` es un modelo derivado de Qwen3.5-0.8B, afinado mediante dos etapas de LoRA y posteriormente fusionado en FP16. Lo publica el usuario kanippa en Hugging Face y esta especializado en generacion de respuestas de tipo RAG (retrieval-augmented generation) en japones: recibe seis pasajes de un corpus de cursos ordenados por relevancia y produce una respuesta con citas a las fuentes. El modelo resuelve el problema concreto de responder preguntas en japones fundamentadas en un corpus documental cerrado, no como un asistente generalista.

La arquitectura subyacente es la de Qwen3.5-0.8B, un transformer denso de aproximadamente 853 millones de parametros (852.985.920 segun los pesos en safetensors), con licencia Apache 2.0. El autor documenta que la etapa padre (`full_nemotron653`) se entreno desde Qwen3.5-0.8B con una etapa LoRA sobre 53.335 ejemplos (52.682 preguntas-respuesta existentes y 653 preguntas enlazadas adicionales generadas con Nemotron QA, 3.334 actualizaciones del optimizador). La etapa D6 objeto de esta ficha anade un segundo LoRA de 448 ejemplos durante una epoca y 28 actualizaciones.

Es relevante ahora porque ejemplifica el patron de "modelo pequeno + corpus cerrado + citas" para RAG japones, una alternativa de bajo coste computacional a modelos mucho mayores cuando el dominio esta acotado y se exige trazabilidad de fuentes. Su tamano permite despliegue en hardware modesto, aunque su alcance queda restringido al idioma japones y a la tarea de QA con pasajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en FP16 y safetensors) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,7 GB |
| Pipeline | text-generation / image-text-to-text (tag) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer denso de aproximadamente 853 millones de parametros. Sobre esa base se aplico una primera etapa LoRA que produjo el modelo padre `full_nemotron653`, entrenado con 53.335 ejemplos y 3.334 actualizaciones del optimizador, combinando 52.682 preguntas-respuesta docentes preexistentes con 653 preguntas enlazadas adicionales generadas mediante Nemotron QA. El manifiesto de ficheros del padre tiene SHA-256 `2d9e176107530f127cf9e42ca976e899cdd8aa61d9d5425ec7384414096ee678`.

La etapa D6, que da lugar a este modelo, entrena un LoRA separado sobre 448 ejemplos durante una epoca y 28 actualizaciones del optimizador, todos ellos con la politica de recuperacion D6 y seis pasajes completos por prompt. La composicion de esos 448 ejemplos es: 112 de tres saltos enlazados, 112 de dos saltos enlazados, 130 de JSQuAD, 45 de JaQuAD, 15 de NIILC y 34 de JEMHopQA. Los datos se filtraron, enlazaron y formatearon como prompts de QA en japones con objetivos de cita. Las fuentes incluyen auto-wiki-qa-nemotron, auto-wiki-qa, JSQuAD de JGLUE, JEMHopQA, NIILC QA, JaQuAD y un corpus de cursos de contribuyentes de Wikipedia en japones (CC BY-SA 4.0; JaQuAD bajo CC BY-SA 3.0). El manifiesto del modelo fusionado tiene SHA-256 `c3388bb89655027463977ebb5044e02b7eb37b311e076490a58c40d479195d31`.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modo de razonamiento explicito. El modelo se distribuye fusionado en FP16, sin cuantizaciones publicadas.

## Capacidades

- Generacion de texto en japones orientada a respuesta de preguntas sobre pasajes documentales.
- RAG con seis pasajes ordenados por relevancia como entrada y produccion de respuestas con citas a las fuentes.
- Manejo de preguntas multi-salto (two-hop y three-hop) segun la composicion del dataset de entrenamiento.
- Respuesta fundamentada en corpus: el formato de entrenamiento incluye objetivos de cita, lo que favorece la trazabilidad.
- Capacidad multimodal declarada en los tags (`image-text-to-text`), heredada de la base Qwen3.5; no se detalla en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el multi-salto documentado es el de recuperacion, no razonamiento libre.
- Capacidades multilingues: limitadas al japones segun el campo `language`.

## Casos de uso

- Atencion al cliente en japones sobre base documental: el modelo recibe los seis pasajes mas relevantes de un corpus de productos o politicas y devuelve una respuesta con citas, lo que permite auditar el origen de cada afirmacion.
- Busqueda aumentada en documentacion interna: integrado en un pipeline RAG japones, responde consultas de empleados sobre manuales y procedimientos citando los fragmentos exactos del corpus.
- Preguntas multi-salto sobre knowledge base: adecuado para consultas que requieren combinar informacion de dos o tres documentos, gracias a su entrenamiento especifico con ejemplos two-hop y three-hop.
- Soporte academico o educativo: responde preguntas sobre un corpus de cursos (el propio dataset de entrenamiento incluye un corpus de cursos) citando las lecciones de origen.
- Verificacion de respuestas con trazabilidad: en entornos donde se exige justificar cada afirmacion, el formato de citas permite validar la respuesta contra los pasajes recuperados.
- Prototipado de bajo coste: su tamano de 853 millones de parametros permite iterar rapidamente en local o en una unica GPU consumer antes de escalar a modelos mayores.
- Despliegue en entornos con restricciones de privacidad: al caber en hardware modesto, puede ejecutarse on-premise sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, del orden de 3-4 GB para contextos moderados (estimacion, no dato del autor).
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; seria necesario generarlas a partir de los pesos safetensors.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: si, con holgura en modelos de 8 GB o mas en FP16.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp/Ollama tras conversion a GGUF. Los tags incluyen `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kanippa/llm2026-g6-full-nemotron653-d6-qwen35-08b | 853 M | No disponible | Japones | Apache 2.0 | Afinado para RAG japones con citas |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Multilingue | Apache 2.0 | Modelo generalista del que deriva |
| Modelos QA japoneses de la familia cl-nagoya (p. ej. basados en auto-wiki-qa) | Variable | No disponible | Japones | Variable | Fuente de parte de los datos de entrenamiento; no se dispone de comparativa directa de rendimiento |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, licencia y proposito.

## Limitaciones y advertencias

- El modelo esta especializado en RAG japones con seis pasajes; fuera de ese formato de entrada es probable que su rendimiento decaiga frente a la base Qwen3.5-0.8B.
- Idioma restringido al japones; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinacion: aunque el entrenamiento con citas reduce el riesgo, el modelo puede generar afirmaciones no respaldadas por los pasajes; conviene validar las citas en produccion.
- El volumen de la etapa D6 es muy reducido (448 ejemplos, 28 actualizaciones), lo que limita la robustez de la especializacion y puede provocar sobreajuste a la politica de recuperacion D6.
- Sesgos conocidos: no documentados por el autor; los datos provienen de Wikipedia en japones y de datasets academicos, con los sesgos inherentes a esas fuentes.
- Restricciones de licencia: el modelo es Apache 2.0, pero parte de los datos de entrenamiento son CC BY-SA 4.0 y CC BY-SA 3.0, lo que puede imponer obligaciones de atribucion y compartir-igual sobre obras derivadas del corpus.
- No se publican cuantizaciones ni resultados de evaluacion; el autor no ofrece metricas de calidad.
- El tag `image-text-to-text` sugiere capacidades multimodales heredadas, pero no se documentan ni se validan en la model card.
- Uso comercial: permitido por Apache 2.0, sujeto a las condiciones de las licencias de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanippa/llm2026-g6-full-nemotron653-d6-qwen35-08b
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Dataset auto-wiki-qa-nemotron: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa-nemotron/tree/5d7cfe57c4d3a91243f4988d188760444758f542
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa/tree/672dd0d496352282b4064e944a16e00315b796a8
- JSQuAD en JGLUE: https://huggingface.co/datasets/yahoojapan/JGLUE/tree/6f071c09316baae89c3d083a90985b4b1cb9968c
- JEMHopQA: https://github.com/aiishii/JEMHopQA/tree/fed5024f4f39f02727e699cb7ccb67935a779a5a
- NIILC QA: https://github.com/mynlp/niilc-qa/tree/b6d47968b2e301a5e953fb1922a08ed56099646b
- Corpus de cursos: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026/tree/e8041a0494e1583fac9eac42699df44619cf84a3
- JaQuAD: https://huggingface.co/datasets/SkelterLabsInc/JaQuAD/tree/23f5d72cc273c49b35e2d9efe0f51757aa1770bd
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
