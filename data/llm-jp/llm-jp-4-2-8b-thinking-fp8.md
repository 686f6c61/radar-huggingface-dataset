# llm-jp/llm-jp-4.2-8b-thinking-FP8

## Resumen

llm-jp-4.2-8b-thinking-FP8 es la version cuantizada en FP8 del modelo llm-jp-4.2-8b-thinking, un modelo de lenguaje denso de 8.590.200.832 parametros desarrollado por el Research and Development Center for Large Language Models del National Institute of Informatics (NII) de Japon. Pertenece a la serie LLM-jp-4.2, que incluye tambien variantes densas de 33B y una variante MoE de 32B-A3B. El modelo esta disenado para generacion de texto conversacional con modo de razonamiento explicito (thinking) y soporte nativo de ingles y japones.

La arquitectura es un transformer denso de 32 capas, hidden size de 4.096 y 32 cabezas de atencion, con una longitud de contexto de 65.536 tokens. El entrenamiento se realizo en un pipeline multi-etapa con 11,7 billones (T) de tokens en pre-entrenamiento y mid-training, seguido de SFT, DPO, RL para expertos especializados, merging de modelos y destilacion on-policy multi-profesor (MOPD). La version FP8 reduce el peso del repositorio a 10,2 GB, lo que facilita el despliegue en GPUs con memoria limitada manteniendo la licencia Apache 2.0.

Su relevancia actual radica en que ofrece un modelo abierto con contexto muy largo (65.536 tokens), capacidades de razonamiento y agente, y un enfoque fuerte en japones e ingles, con todos los corpus de entrenamiento y post-entrenamiento publicados (salvo porciones excluidas por restricciones de licencia). Es una alternativa abierta y reproducible para investigacion y despliegue en produccion en entornos donde el soporte de japones es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (32 capas, hidden size 4.096, 32 cabezas) |
| Parametros totales | 8.590.200.832 (8.590.200.832 exactos segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | FP8 (compressed-tensors); no se indican otras variantes en la informacion disponible |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Parametros de embedding | 805.306.368 |
| Parametros no-embedding | 7.784.894.464 |
| Tokenizer | Unigram byte-fallback (llm-jp-tokenizer v4.0) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 32 capas con hidden size de 4.096, 32 cabezas de atencion y 65.536 tokens de contexto. Los parametros de embedding suman 805.306.368 y los no-embedding 7.784.894.464, para un total de 8.590.200.832. El tokenizer es un modelo Unigram byte-fallback implementado con huggingface/tokenizers, con vocabulario derivado de llm-jp-tokenizer v4.0.

El pre-entrenamiento y mid-training consumieron 11,7T tokens en un pipeline multi-etapa. Los corpus estan publicados en GitLab de llm-jp (llm-jp-corpus-v4.1 y llm-jp-corpus-midtraining-v2), aunque algunas porciones quedan excluidas por restricciones de licencia. El post-entrenamiento incluye SFT, DPO, RL para expertos especializados, merging de modelos y destilacion on-policy multi-profesor (MOPD). Los datasets de SFT, DPO y RL para la variante 8b-thinking estan publicados en Hugging Face. La plantilla de chat esta disenada para ser compatible con el formato OpenAI Harmony, pero el tokenizer difiere del asumido por la libreria openai-harmony, por lo que no se soporta la tokenizacion directa con esa libreria.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Modo de razonamiento explicito (thinking), con etiquetas think en la plantilla de chat.
- Razonamiento matematico y logico, evaluado con benchmarks como MATH-500, AIME, PolyMath JA y JGPQA Diamond.
- Generacion de codigo en multiples lenguajes: C, C++, C#, Go, Java, JavaScript, Lua, PHP, Python, Ruby, Rust, Scala y TypeScript.
- Seguimiento de instrucciones (instruction following), evaluado con M-IFEval JA e IFBench.
- Capacidades de agente: Terminal-Bench 2.1, SWE-bench Verified y BFCL V4.
- Soporte de tool calling / function calling mediante la plantilla de chat compatible con OpenAI Harmony.
- Razonamiento multi-paso y uso de agentes en entornos de terminal y edicion de codigo.
- Capacidad multilingue limitada a ingles y japones.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en japones e ingles: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncamiento agresivo.
- Generacion de codigo en produccion: soporta multiples lenguajes (Python, Rust, Go, TypeScript, etc.) y tool calling, por lo que puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion automatica de errores.
- Agentes de terminal y automatizacion de tareas de software: los benchmarks Terminal-Bench 2.1 y SWE-bench Verified indican que el modelo esta orientado a tareas de agente en entornos reales, como resolucion de issues en repositorios o ejecucion de comandos.
- Razonamiento matematico y analisis tecnico: el modo thinking y los resultados en MATH-500, AIME y PolyMath JA lo hacen adecuado para asistencia en problemas matematicos y analisis cuantitativo en japones e ingles.
- Asistencia a la investigacion en japones: al estar entrenado con corpus japoneses publicos y evaluado con JamC-QA, JMMLU y JEMHopQA, es util para tareas de QA y recuperacion de conocimiento en japones.
- Despliegue en entornos con VRAM limitada: la version FP8 reduce el peso a 10,2 GB, lo que permite servir el modelo en GPUs de gama alta de consumo o en instancias con memoria moderada, manteniendo el contexto de 65.536 tokens.
- Evaluacion y reproducibilidad de investigacion: al publicarse los corpus de pre-entrenamiento, mid-training, SFT, DPO y RL, el modelo sirve como base reproducible para estudios de alineacion y destilacion.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados agregados de benchmarks, pero no se proporcionan cifras numericas en texto en la informacion disponible. Los benchmarks evaluados son:

| Categoria | Benchmarks |
|---|---|
| Conocimiento | JamC-QA, JMMLU, MMLU-ProX (JA, EN), HellaSwag, JEMHopQA (CoT) |
| Razonamiento | JGPQA Diamond, GPQA Diamond, MCLM MATH-100 (JA), PolyMath JA (high, top), MATH-500, AIME (2024, 2025, 2026) |
| Codigo | JHumanEval, HumanEval+, LiveCodeBench v6 |
| Seguimiento de instrucciones | M-IFEval JA, IFBench |
| Agente | Terminal-Bench 2.1, SWE-bench Verified, BFCL V4 |

No se han publicado resultados numericos de benchmarks en texto en la informacion disponible. La evaluacion se realizo en zero-shot con el fork de LLM-jp de Swallow Evaluation Instruct, con reasoning_effort=high, temperature=0.8, top_p=1.0 y top_k=64 para el modelo 8b-thinking, y se reporta en escala 0-100 promediando por categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 pesa 10,2 GB, por lo que se requiere al menos ~12 GB de VRAM para cargar los pesos en FP8, mas overhead de KV cache para el contexto de 65.536 tokens.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para despliegue en produccion con contexto completo; RTX 4090 (24 GB) puede cargar los pesos FP8 pero el contexto maximo de 65.536 tokens puede requerir cuantizacion adicional o reduccion de contexto.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (RTX 4090, RTX 3090) en FP8, con contexto reducido si se quiere margen para KV cache.
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (tag incluido), compressed-tensors para la carga FP8. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| llm-jp-4.2-8b-thinking-FP8 | 8.590.200.832 | 65.536 | Apache 2.0 | en, ja | Hugging Face |
| llm-jp-4.2-8b (base, misma serie) | 8.590.200.832 | 65.536 | Apache 2.0 | en, ja | Hugging Face (coleccion LLM-jp-4.2) |
| llm-jp-4.2-33B (misma serie) | 33.219.548.160 | 65.536 | Apache 2.0 | en, ja | Hugging Face (coleccion LLM-jp-4.2) |
| llm-jp-4.2-32B-A3B (MoE, misma serie) | 32.139.028.992 totales, 3.827.476.992 activos | 65.536 | Apache 2.0 | en, ja | Hugging Face (coleccion LLM-jp-4.2) |

No se dispone de datos de rendimiento numerico para comparar con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion disponible; al estar entrenado con corpus publicos japoneses e ingleses, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: el soporte multilingue se limita a ingles y japones; no se indica soporte para otros idiomas. El contexto maximo es de 65.536 tokens, y superarlo requiere truncamiento o estrategias de ventana deslizante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero algunos corpus de pre-entrenamiento y mid-training quedan excluidos de la publicacion por restricciones de licencia, lo que puede afectar la reproducibilidad completa.
- Caveat de tokenizer: la plantilla de chat es compatible con OpenAI Harmony, pero el tokenizer difiere del asumido por openai-harmony, por lo que no se soporta la tokenizacion directa con esa libreria; debe usarse el tokenizer del modelo.
- Caveat de cuantizacion: la version FP8 puede introducir pequenas perdidas de precision frente a la version en BF16/FP16; no se documentan metricas de degradacion en la informacion disponible.
- Caveat de despliegue: la model card indica inference: false, por lo que no se garantiza inferencia directa sin configuracion adicional; se recomienda consultar el cookbook.

## Enlaces

- Hugging Face: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking-FP8
- Coleccion LLM-jp-4.2 Models: https://huggingface.co/collections/llm-jp/llm-jp-42-models
- Blog tecnico (en japones): https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-2-8b/
- Cookbook: https://github.com/llm-jp/llm-jp-4-cookbook
- Centro de I+D de LLM (NII): https://llmc.nii.ac.jp/
- National Institute of Informatics: https://www.nii.ac.jp/en/
- Tokenizer llm-jp-tokenizer: https://github.com/llm-jp/llm-jp-tokenizer
- Corpus de pre-entrenamiento: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-v4.1
- Corpus de mid-training: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-midtraining-v2
- Dataset SFT: https://huggingface.co/datasets/llm-jp/llm-jp-4.2-thinking-sft-data
- Dataset DPO: https://huggingface.co/datasets/llm-jp/llm-jp-4.2-8b-thinking-dpo-data
- Dataset RL: https://huggingface.co/datasets/llm-jp/llm-jp-4.2-8b-thinking-rl-data
- Swallow Evaluation Instruct (fork LLM-jp): https://github.com/llm-jp/swallow-evaluation-instruct/tree/125ba25699f5034259be676d2754799f654c89d4
- Formulario de encuesta: https://forms.gle/AvbNXTNT2ADsssHq5
