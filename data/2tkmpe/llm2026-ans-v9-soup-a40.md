# 2tkmpe/llm2026-ans-v9-soup-a40

## Resumen

2tkmpe/llm2026-ans-v9-soup-a40 es un modelo de generacion de respuestas para RAG (retrieval-augmented generation) en japones, desarrollado por el usuario 2tkmpe como trabajo final del curso LLM講座2 2026. Parte de Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) y se construye mediante la fusion por media de pesos (model soup) de dos adaptadores LoRA entrenados de forma independiente sobre ese modelo base: ans_v5_soup_ac4_best con peso 0.60 y ans_v9_fresh con peso 0.40. El resultado es un modelo denso de 873.438.784 parametros (aproximadamente 0,87 mil millones) con licencia Apache-2.0.

El modelo esta especializado en responder preguntas a partir de fragmentos de Wikipedia japonesa, es decir, en la fase de generacion de un pipeline RAG. No es un modelo de proposito general: su entrenamiento se limita a tareas de question answering extractivo y generativo sobre contexto recuperado, incluyendo preguntas de comparacion y de multiples saltos (multi-hop) generadas de forma sintetica mediante reglas. Su relevancia es acotada y experimental: sirve como referencia de como combinar LoRA y model soup en un modelo pequeno para dominios concretos, no como sustituto de modelos de mayor escala.

La informacion publicada es escasa: no hay model card extendida, pipeline declarado ni resultados de benchmarks. El repositorio ocupa 1,8 GB y acumula 31 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado fuera del contexto academico del curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-0.8B; detalles internos no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso heredado de Qwen3.5-0.8B. El autor no documenta cambios estructurales sobre la arquitectura base; la unica modificacion es el ajuste fino mediante LoRA sobre dos ramas independientes, seguidas de una media ponderada de pesos (model soup) con coeficientes 0.60 y 0.40. Esta tecnica busca combinar especializaciones complementarias sin coste de inferencia adicional, ya que el resultado es un unico conjunto de pesos del mismo tamano que el modelo base.

Los datos de entrenamiento son exclusivamente japoneses y provienen de seis fuentes: JSQuAD (JGLUE, Yahoo Japan), JaQuAD (Skelter Labs), NIILC QA, JEMHopQA (RIKEN), auto-wiki-qa (CL Research Group, Nagoya) y una coleccion de fragmentos de Wikipedia japonesa distribuida para el curso. Todos los conjuntos estan bajo CC BY-SA 4.0 y fueron filtrados y reformateados mecanicamente en prompts de QA para RAG; en JEMHopQA y auto-wiki-qa se generaron ademas preguntas sinteticas de comparacion y de multiples saltos mediante reglas. Todo el procesamiento, entrenamiento y fusion se ejecuto en Google Colab sin intervencion manual en la creacion de datos. No se documentan numero de tokens, hiperparametros de LoRA, regimen de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de respuestas en japones condicionadas a contexto recuperado (RAG QA).
- Respuesta a preguntas extractivas y generativas sobre fragmentos de Wikipedia.
- Manejo de preguntas de comparacion y de multiples saltos, segun los datos sinteticos de entrenamiento.
- Generacion de texto basica heredada del modelo base Qwen3.5-0.8B.
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible (no documentado).
- Capacidades multilingues: limitadas al japones segun la model card; el resto de idiomas no esta garantizado.
- Vision, audio o modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Generacion de respuestas en un pipeline RAG sobre Wikipedia japonesa: el modelo recibe los fragmentos recuperados y produce la respuesta final; es su proposito declarado y el escenario para el que fue entrenado.
- Busqueda documental interna en japones: integrado tras un recuperador (por ejemplo, BM25 o embeddings) para responder consultas sobre manuales o bases de conocimiento corporativas en japones.
- Asistente de consulta de articulos enciclopedicos: respuestas concisas citando el contexto proporcionado, adecuado por su entrenamiento con JSQuAD y JaQuAD.
- Preguntas de comparacion entre entidades: el entrenamiento con preguntas sinteticas de comparacion lo hace util para consultas del tipo "que diferencia hay entre X e Y" dentro de un corpus japones.
- Preguntas de multiples saltos sobre un corpus conectado: los datos de JEMHopQA y auto-wiki-qa permiten abordar consultas que requieren encadenar dos hechos del contexto.
- Prototipado y docencia: modelo pequeno (0,87 B parametros) que cabe en GPU de consumo y permite experimentar con pipelines RAG, LoRA y model soup a bajo coste.
- Evaluacion de tecnicas de fusion de modelos: sirve como caso de estudio reproducible de model soup sobre adaptadores LoRA en un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB para pesos; en 4 bits, en torno a 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoria de casos sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas; tambien es viable en CPU para cargas bajas.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp u Ollama (previa conversion a GGUF, no publicada por el autor), siempre que la arquitectura Qwen3.5-0.8B este soportada por la herramienta.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| 2tkmpe/llm2026-ans-v9-soup-a40 | 873 M | No disponible | Ja | Apache-2.0 | Especializado en RAG QA japones; fusion LoRA + model soup |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Multilingue | Apache-2.0 | Modelo generalista del que deriva; sin especializacion en RAG |
| Otros ajustes LoRA de Qwen3.5-0.8B para japones | ~0,8 B | No disponible | Ja | Variable | No disponible comparativa publica de rendimiento |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo muy pequeno (0,87 B parametros): su capacidad de razonamiento y conocimiento general es limitada en comparacion con modelos de mayor escala.
- Especializado en japones y en QA sobre contexto: fuera de ese dominio su rendimiento cae y no esta garantizado en otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar respuestas si el contexto recuperado no contiene la informacion; no se documenta mecanismo de abstención.
- Entrenado con datos reformateados mecanicamente y preguntas sinteticas generadas por reglas: puede presentar sesgos derivados de Wikipedia y de los conjuntos JGLUE, JaQuAD, NIILC, JEMHopQA y auto-wiki-qa.
- Licencia Apache-2.0 para los pesos, pero los datos de entrenamiento estan bajo CC BY-SA 4.0; conviene revisar obligaciones de atribucion si se redistribuye o se usa comercialmente en contextos que exijan cumplimiento estricto de la licencia de los datos.
- No hay informacion sobre longitud de contexto efectiva, soporte de tool calling, plantilla de chat ni formato de prompt; es necesario consultar el modelo base Qwen3.5-0.8B para esos detalles.
- Sin benchmarks publicados ni validacion externa: no se recomienda su uso en produccion sin una evaluacion propia sobre el dominio objetivo.
- Repositorio con muy poca traccion (31 descargas, 0 likes): soporte y mantenimiento no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2tkmpe/llm2026-ans-v9-soup-a40
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- NIILC QA: https://github.com/mynlp/niilc-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Corpus de fragmentos de Wikipedia del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
