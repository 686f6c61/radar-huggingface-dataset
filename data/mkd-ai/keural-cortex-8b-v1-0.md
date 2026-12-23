# mkd-ai/Keural-Cortex-8B-v1.0

## Resumen

Keural Cortex 8B v1.0 es un modelo de generacion de texto de 8.190.735.360 parametros desarrollado por MKD AI, orientado a tareas de conversacion y generacion en ingles y coreano. Se distribuye en formato BF16 SafeTensors bajo licencia Apache-2.0 y esta construido sobre Qwen3-8B-Base, lo que lo hace compatible con el ecosistema Transformers, vLLM y text-generation-inference.

El modelo emplea una arquitectura transformer decoder-only con 36 capas y un tamano de hidden de 4.096, con un vocabulario ampliado de 151.936 tokens que cubre tanto ingles como coreano. Su relevancia actual radica en que ofrece una alternativa abierta y de licencia permisiva para despliegues bilingues en ingles-coreano, un nicho con relativamente pocas opciones publicadas.

El desarrollo y entrenamiento contaron con el apoyo del programa de computacion de alto rendimiento en la nube de Busan (Corea del Sur) a traves de BIPA en 2026. El modelo reporta resultados de evaluacion con lm-evaluation-harness en MMLU, KMMLU y ARC-Challenge, aunque no se detallan los datos de entrenamiento ni el proceso de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (BF16, ~16 GB) |

Datos adicionales de arquitectura: 36 capas, hidden size de 4.096 y vocabulario de 151.936 tokens. El tamano del repositorio es de 16,4 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3-8B-Base, con 36 capas y hidden size de 4.096. El vocabulario de 151.936 tokens esta dimensionado para cubrir de forma eficiente tanto ingles como coreano. No se especifica en la informacion disponible si se trata de un modelo denso o si incorpora alguna variante de atencion o decodificacion especulativa.

No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otros ajustes posteriores al preentrenamiento. Tampoco se indica si el modelo dispone de modo de razonamiento extendido o etiquetas think. La unica informacion sobre el proceso es el reconocimiento al programa de computacion en la nube de Busan (BIPA, 2026) como apoyo al entrenamiento.

## Capacidades

- Generacion de texto en ingles y coreano.
- Conversacion multi-turno (tag `conversational`).
- Razonamiento general y conocimiento factual, medido en MMLU (74,2) y ARC-Challenge (51,9).
- Conocimiento especifico de coreano, medido en KMMLU (54,1).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente bilingue ingles-coreano: el modelo puede gestionar conversaciones multi-turno en ambos idiomas, lo que resulta adecuado para empresas que atienden a usuarios coreanos y angloparlantes con un unico modelo.
- Generacion de contenido en coreano: redaccion de articulos, resumenes y respuestas en coreano con calidad superior a la de modelos entrenados solo en ingles, segun refleja su resultado en KMMLU.
- Asistentes de documentacion tecnica: generacion y traduccion de documentacion entre ingles y coreano en entornos de desarrollo.
- Clasificacion y extraccion de informacion: procesamiento de textos en ambos idiomas para tareas de analisis de sentimiento, extraccion de entidades o categorizacion, aprovechando su ventana de contexto (longitud no especificada).
- Chatbots de soporte interno: despliegue via vLLM o TGI en infraestructura propia para asistencia a empleados en empresas con presencia en Corea del Sur.
- Prototipado de aplicaciones conversacionales: gracias a su licencia Apache-2.0 y su compatibilidad con el ecosistema Transformers, es adecuado para experimentacion academica e industrial sin restricciones comerciales.
- Evaluacion comparativa de modelos bilingues: util como referencia en investigacion sobre modelos abiertos para idiomas distintos del ingles.

## Benchmarks y rendimiento

| Benchmark | Precision | Metodo |
|---|---|---|
| MMLU | 74,2 | lm-evaluation-harness, multiple-choice log-likelihood |
| KMMLU | 54,1 | lm-evaluation-harness, multiple-choice log-likelihood |
| ARC-Challenge | 51,9 | lm-evaluation-harness, multiple-choice log-likelihood |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible. No se proporcionan datos comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16-18 GB (pesos de 16,4 GB mas overhead de activaciones y KV cache).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9-10 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones orientativas; el autor no publica versiones cuantizadas).
- GPU recomendadas para BF16: A100 40GB, H100, L40S, RTX 4090 (24 GB) o superiores.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o GPUs con 24 GB o mas en BF16; en GPUs de 12-16 GB requeriria cuantizacion.
- Opciones de despliegue: vLLM (comando `vllm serve mkd-ai/Keural-Cortex-8B-v1.0` documentado por el autor), text-generation-inference, Transformers. No se menciona soporte de llama.cpp, Ollama ni GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Keural Cortex 8B v1.0 | 8,19B | no disponible | Apache-2.0 | en, ko | Basado en Qwen3-8B-Base; MMLU 74,2, KMMLU 54,1 |
| Qwen3-8B-Base | ~8B | no disponible | Apache-2.0 | multilingue | Modelo base del que deriva; referencia directa |
| Otros modelos 8B bilingues coreano-ingles | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada. El referente mas directo es Qwen3-8B-Base, del que Keural Cortex hereda la arquitectura y los pesos base.

## Limitaciones y advertencias

- El propio autor advierte de que las salidas pueden ser inexactas y recomienda verificar la informacion importante.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- Cobertura linguistica limitada a ingles y coreano; no se garantiza un rendimiento adecuado en otros idiomas.
- La longitud de contexto no esta especificada, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- No se han publicado datos sobre el dataset de entrenamiento, lo que limita la evaluacion de riesgos de contaminacion o sesgos de origen.
- La licencia Apache-2.0 permite uso comercial, pero el autor exige conservar los avisos de atribucion de los componentes upstream (Qwen3-8B-Base).
- No se ofrecen versiones cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que obliga al usuario a generarlas por su cuenta para despliegues con recursos limitados.
- El modelo tiene un numero muy bajo de descargas (103) y ningun like en el momento de la consulta, lo que sugiere una validacion comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/mkd-ai/Keural-Cortex-8B-v1.0
- Modelo base de referencia (Qwen3-8B-Base): no se proporciona enlace en la informacion disponible
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
