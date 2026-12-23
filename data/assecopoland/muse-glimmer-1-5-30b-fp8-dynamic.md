# AssecoPoland/Muse-Glimmer-1.5-30B-FP8-dynamic

## Resumen

Muse-Glimmer-1.5-30B-FP8-dynamic es una version cuantizada en FP8 del modelo multimodal Muse-Glimmer-1.5-30B, desarrollada por Asseco Poland sobre el modelo base de meta-models. Se trata de un modelo de tipo image-text-to-text (entrada de texto, imagen y video; salida de texto) con arquitectura MuseGlimmerForConditionalGeneration, pensado para generacion de texto, razonamiento, vision y tool calling.

La cuantizacion se ha realizado con LLM Compressor aplicando el esquema FP8_DYNAMIC sin datos de calibracion, reduciendo el tamano del repositorio de 59,6 GB a 34,4 GB (unos 29.776 millones de parametros en los metadatos del Hub). El modelo conserva pesos en FP8 estatico con una escala por canal en las capas lineales del transformer, mientras que el codificador de vision, los embeddings, la cabeza de salida y las capas de normalizacion permanecen en su precision original.

Su relevancia actual radica en que ofrece una alternativa de despliegue mas eficiente en memoria para vLLM con una perdida de calidad muy reducida: en la evaluacion publicada sobre 9 benchmarks en polaco y 7 en ingles, la recuperacion media frente al modelo sin cuantizar se situa en torno al 99-100 %, con una unica diferencia estadisticamente significativa en MMLU-Pro (-1,43 puntos, p < 0,001). Esta validado especificamente para polaco e ingles, con soporte de razonamiento configurable (reasoning_effort) y parsers de tool calling en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (transformer multimodal con codificador de vision) |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de despliegue con vLLM, `--max-model-len 65536`) |
| Tipos de cuantizacion | FP8_DYNAMIC: pesos FP8 estaticos (una escala por canal) y activaciones FP8 dinamicas (una escala por token) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, con arquitectura MuseGlimmerForConditionalGeneration, que acepta texto, imagen y video como entrada y produce texto como salida. La version FP8-dynamic no modifica la arquitectura: aplica cuantizacion FP8 sin datos de calibracion (data-free) mediante LLM Compressor 0.16.0, con el esquema FP8_DYNAMIC, ignorando explicitamente el codificador de vision (`re:.*vision.*`), `lm_head` y los embeddings (`re:.*embed_tokens.*`), que se mantienen en precision original. Las capas cuantizadas son todas las capas lineales de los bloques transformer del modelo de lenguaje.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card si referencia varios articulos de arXiv (entre ellos 2501.02266, 2411.19799, 2507.11882, 2502.17407, 2406.01574, 2311.12022, 2502.03461, 2110.14168, 2305.20050, 2103.03874 y 2311.07911), pero no se detalla en el texto que tecnica concreta corresponde a cada uno. La cuantizacion se realizo en CPU con `model_free_ptq` y `max_workers=4`.

## Capacidades

- Generacion de texto y razonamiento en polaco e ingles, con modo de razonamiento configurable mediante `reasoning_effort` (por ejemplo, `xhigh` en el ejemplo de la model card) y parser de razonamiento `muse_glimmer` en vLLM.
- Comprension multimodal: entrada de texto, imagen y video, con salida de texto (pipeline `image-text-to-text`).
- Tool calling / function calling: soporte nativo en vLLM con `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer`; validado con BFCL en ingles y PolAgentBench en polaco.
- Razonamiento matematico de alto rendimiento: resultados publicados de 99,42 en GSM8K Platinum, 99,73 en MATH-500 y 100,00 en AIME 2025 (version cuantizada).
- Seguimiento de instrucciones estricto (IFEval prompt-level strict: 96,36 en ingles; Marco-Bench-MIF en polaco: 74,43).
- Capacidades RAG: evaluado con RAG-IFEval (91,82 en la version FP8).
- Comprension lectora y QA en polaco: PoQuAD (F1 81,91) y PolQA (F1 86,36).
- Conocimiento general y cientifico: LLMzSzL (83,07), GPQA-pl (85,86), INCLUDE Polish (84,67), MMLU-Pro (81,41), GPQA Diamond (82,32).
- Compatible con la API OpenAI a traves del servidor vLLM (`vllm/vllm-openai:muse-glimmer-15`).
- No se mencionan capacidades de audio ni de generacion de imagen.

## Casos de uso

- Atencion al cliente automatizada en polaco e ingles: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto y un rendimiento alto en seguimiento de instrucciones (IFEval 96,36), lo que permite mantener politicas de respuesta estrictas en produccion.
- Agentes con tool calling: con el parser `muse_glimmer` y `--enable-auto-tool-choice` en vLLM, el modelo puede invocar funciones externas; los resultados de PolAgentBench (97,92) y BFCL (71,12) indican buen comportamiento en escenarios de agentes en polaco y aceptable en ingles.
- Analisis de documentos e imagenes en flujos RAG: al aceptar imagen y texto y obtener 91,82 en RAG-IFEval, es adecuado para pipelines que combinan recuperacion documental con preguntas sobre capturas, diagramas o paginas escaneadas.
- Asistencia matematica y cientifica: los resultados en MATH-500 (99,73), AIME 2025 (100,00) y GPQA-pl (85,86) lo hacen util para tutoria o resolucion asistida de problemas tecnicos en ambos idiomas.
- Procesamiento de video para extraccion de informacion textual: el pipeline image-text-to-text admite video como entrada, lo que permite generar resumenes o descripciones de clips en aplicaciones de monitorizacion o accesibilidad.
- Generacion de codigo y asistencia tecnica en entornos con vLLM: al ser compatible con la API OpenAI, se integra en herramientas de desarrollo y pipelines de CI/CD que ya consuman endpoints compatibles con OpenAI.
- Despliegue en infraestructura con memoria limitada: la reduccion de 59,6 GB a 34,4 GB permite servir el modelo en una unica GPU de 40-48 GB (por ejemplo, A100 40GB con margen ajustado o L40S/A6000 de 48 GB) con perdida de calidad minima.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados con Inspect y servidos con vLLM en NVIDIA H200, entrada solo de texto, datasets completos, `temperature=1.0`, `top_p=0.95`).

Polaco:

| Categoria | Benchmark | Base (30B) | FP8-dynamic | Recuperacion |
|---|---|---:|---:|---:|
| Conocimiento | LLMzSzL | 83,49 | 83,07 | 99,5 % |
| Conocimiento | GPQA-pl | 86,09 | 85,86 | 99,7 % |
| Conocimiento | INCLUDE (Polish) | 84,43 | 84,67 | 100,3 % |
| Lectura y QA | PoQuAD (F1) | 81,92 | 81,91 | 100,0 % |
| Lectura y QA | PolQA (F1) | 86,18 | 86,36 | 100,2 % |
| RAG | RAG-IFEval | 92,07 | 91,82 | 99,7 % |
| Seguimiento de instrucciones | Marco-Bench-MIF (prompt-level strict) | 73,81 | 74,43 | 100,8 % |
| Tool calling | PolAgentBench | 97,92 | 97,92 | 100,0 % |
| Matematicas | MCLM MATH-100 (Polish) | 98,99 | 98,65 | 99,7 % |

Ingles:

| Categoria | Benchmark | Base (30B) | FP8-dynamic | Recuperacion |
|---|---|---:|---:|---:|
| Razonamiento | MMLU-Pro | 82,84 | 81,41 | 98,3 % |
| Razonamiento | GPQA Diamond | 85,19 | 82,32 | 96,6 % |
| Razonamiento | GSM8K Platinum | 99,39 | 99,42 | 100,0 % |
| Razonamiento | MATH-500 | 99,53 | 99,73 | 100,2 % |
| Razonamiento | AIME 2025 | 99,58 | 100,00 | 100,4 % |
| Seguimiento de instrucciones | IFEval (prompt-level strict) | 95,87 | 96,36 | 100,5 % |
| Tool calling | BFCL | 70,82 | 71,12 | 100,4 % |

La model card indica que la diferencia en MMLU-Pro es estadisticamente significativa (-1,43 puntos porcentuales, p < 0,001) y que el resto de diferencias no lo son al nivel del 5 %. No se han publicado datos de throughput ni latencia en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el repositorio ocupa 34,4 GB en FP8, por lo que se necesita al menos una GPU con 40 GB o mas para cargar los pesos completos; con overhead de KV cache para 65.536 tokens conviene reservar 48 GB o mas.
- GPU recomendadas: NVIDIA H200 (entorno de evaluacion oficial), A100 80GB, H100 80GB, L40S 48GB o A6000 48GB.
- Cabe en GPU de consumo: no de forma comoda; las RTX 4090 (24 GB) no pueden cargar los 34,4 GB de pesos FP8. No se mencionan versiones GGUF ni cuantizaciones de 4 bits en la informacion disponible.
- Opciones de despliegue: vLLM, validado con la imagen `vllm/vllm-openai:muse-glimmer-15` y vLLM `0.36.0rc1.dev265+g07131eeac`. La model card no menciona llama.cpp, Ollama ni TGI; el formato safetensors con compressed-tensors es compatible con vLLM y transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el propio modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento relativo |
|---|---|---|---|---|---|
| meta-models/Muse-Glimmer-1.5-30B | ~29,8 B | no disponible | Apache 2.0 | safetensors (59,6 GB) | Referencia (100 %) |
| AssecoPoland/Muse-Glimmer-1.5-30B-FP8-dynamic | ~29,8 B | 65.536 | Apache 2.0 | safetensors FP8 (34,4 GB) | ~99-100 % de recuperacion; -1,43 pp en MMLU-Pro |

## Limitaciones y advertencias

- La cuantizacion FP8 introduce una perdida medible aunque pequena: la mayor caida se observa en MMLU-Pro (-1,43 pp, estadisticamente significativa) y GPQA Diamond (recuperacion del 96,6 %).
- El modelo solo declara soporte para polaco e ingles; el rendimiento en otros idiomas no esta validado.
- El codificador de vision no se ha cuantizado, pero la evaluacion publicada se realizo unicamente con entrada de texto, por lo que el rendimiento multimodal no esta respaldado por los benchmarks mostrados.
- No se proporcionan datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de meta-models y la model card enlaza a la licencia del repositorio original; conviene verificar los terminos del modelo base antes de un despliegue comercial.
- El despliegue requiere vLLM con una version concreta (`0.36.0rc1.dev265+g07131eeac` o la imagen `muse-glimmer-15`); versiones distintas pueden no soportar el parser `muse_glimmer`.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La longitud de contexto de 65.536 tokens aparece en el ejemplo de despliegue, no como especificacion formal del modelo base; el limite real del modelo base no se indica.

## Enlaces

- Hugging Face: https://huggingface.co/AssecoPoland/Muse-Glimmer-1.5-30B-FP8-dynamic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- Inspect: https://github.com/UKGovernmentBEIS/inspect_ai
- RAG-IFEval: https://github.com/OPI-PIB/rag-ifeval
- PolAgentBench: https://github.com/JakubPrejzner/PolAgentBench
- BFCL: https://github.com/ShishirPatil/gorilla
- Articulos referenciados en los tags: arxiv:2501.02266, arxiv:2411.19799, arxiv:2507.11882, arxiv:2502.17407, arxiv:2406.01574, arxiv:2311.12022, arxiv:2502.03461, arxiv:2110.14168, arxiv:2305.20050, arxiv:2103.03874, arxiv:2311.07911
