# llm-jp/llm-jp-4.1-8b-thinking-gguf

## Resumen

llm-jp-4.1-8b-thinking es un modelo de lenguaje denso de 8.590.200.832 parametros desarrollado por el Research and Development Center for Large Language Models del National Institute of Informatics (NII) de Japon, dentro de la familia LLM-jp-4.1. Esta ficha corresponde a la version en formato GGUF del modelo,publicada en Hugging Face con licencia Apache 2.0. El modelo esta disenado para generacion de texto conversacional con modo de razonamiento explicito (thinking), con soporte nativo de ingles y japones y un contexto de 65.536 tokens.

El modelo se entrena en un pipeline de dos fases: pre-entrenamiento y mid-training con 11,7 billones de tokens, seguido de post-entrenamiento mediante SFT y DPO, sin uso de aprendizaje por refuerzo. Destaca por su enfoque en el ecosistema de lenguajes de programacion: la model card declara soporte para C, C++, C#, Go, Java, JavaScript, Lua, PHP, Python, Ruby, Rust, Scala y TypeScript, lo que lo hace relevante para tareas de generacion y analisis de codigo en entornos multilingues.

Su relevancia actual radica en que la publicacion en GGUF facilita su despliegue en entornos locales con llama.cpp y herramientas compatibles, mientras que la plantilla de conversacion sigue el formato OpenAI Harmony (aunque el tokenizador no es compatible con la libreria `openai-harmony`, por lo que debe usarse el tokenizador propio del modelo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 32 capas, hidden size 4.096, 32 cabezas |
| Parametros totales | 8.590.200.832 (8,59B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | No disponible (formato GGUF; no se especifican las cuantizaciones incluidas en el repo) |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con library_name transformers e inference: false) |
| Parametros de embedding | 805.306.368 |
| Parametros no-embedding | 7.784.894.464 |
| Tokenizer | Unigram byte-fallback de huggingface/tokenizers, vocabulario derivado de llm-jp-tokenizer v4.0 |
| Tamano del repo | 45,4 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Transformer densa con 32 capas, dimension oculta de 4.096 y 32 cabezas de atencion. La serie LLM-jp-4.1 incluye tambien un modelo denso de 33B y un modelo MoE 32B-A3B (128 expertos enrutados, 8 activados, 3.827.476.992 parametros activos), pero esta ficha corresponde exclusivamente al 8B denso.

El entrenamiento se estructura en una fase de pre-entrenamiento y mid-training que consume un total de 11,7T tokens. Los corpus estan publicados en GitLab del NII (llm-jp-corpus-v4.1 y llm-jp-corpus-midtraining-v2), aunque algunas porciones quedan excluidas por restricciones de licencia. El post-entrenamiento combina SFT y DPO, sin RLHF ni aprendizaje por refuerzo, y los datasets de SFT y DPO son publicos en el Hub de Hugging Face. El tokenizador es un modelo Unigram con byte-fallback implementado con `huggingface/tokenizers`, cuyo vocabulario proviene de llm-jp-tokenizer v4.0; la model card advierte que el entrenamiento puro de SentencePiece no reproduce este vocabulario.

Una innovacion destacable es la plantilla de chat disenada para ser compatible con el formato OpenAI Harmony, lo que facilita integrar el modelo en infraestructuras que esperan dicho formato. No obstante, se advierte explicitamente de que el tokenizador difiere del asumido por `openai-harmony`, por lo que la tokenizacion directa con esa libreria no funciona y debe usarse el tokenizador del propio modelo.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y japones.
- Modo de razonamiento explicito (thinking mode), indicado por el sufijo `thinking` del nombre y por la inclusion de `reasoning_effort` en la configuracion de evaluacion.
- Generacion y analisis de codigo en 13 lenguajes: C, C++, C#, Go, Java, JavaScript, Lua, PHP, Python, Ruby, Rust, Scala y TypeScript.
- Razonamiento matematico, evaluado en Math 500, AIME 2024/2025/2026, MCLM Math 100 y PolyMath JA.
- Conocimiento cientifico, evaluado en GPQA Diamond y JGPQA Diamond.
- Conocimiento y QA evaluado en JAM-CQA, JEMHopQA, JMMLU y MMLU-ProX (JA y EN).
- Instruction following, evaluado en MIFEval JA e IFBench.
- Traduccion automatica EN-JA y JA-EN, evaluada en WMT20.
- Compatibilidad de plantilla de chat con OpenAI Harmony para despliegues que usen ese formato.

## Casos de uso

- Atencion al cliente en japones e ingles: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, permitiendo mantener el historial completo de una sesion larga sin truncamiento y con la plantilla de chat compatible con OpenAI Harmony.
- Generacion de codigo en pipelines de CI/CD: el soporte de 13 lenguajes lo hace util para revision automatica de codigo, generacion de tests y sugerencias de correccion en repositorios poliglotas, siempre que se integre en un entorno con GPU suficiente para el modelo GGUF.
- Asistente de programacion en local: al estar disponible en GGUF, puede ejecutarse con llama.cpp u Ollama en una estacion de trabajo con GPU consumer, ofreciendo autocompletado y explicacion de codigo sin dependencia de APIs externas.
- Razonamiento matematico y cientifico asistido: el modo thinking permite resolver problemas de varios pasos, adecuado para herramientas educativas de apoyo en japones donde los benchmarks AIME y PolyMath JA son relevantes.
- Traduccion tecnica EN-JA y JA-EN: util para localizar documentacion tecnica o comentarios de codigo, con evaluacion declarada en WMT20.
- QA sobre documentacion extensa: con 65.536 tokens de contexto puede ingerir manuales tecnicos o ficheros de especificacion y responder preguntas sobre ellos en ingles o japones.
- Evaluacion de instruction following en entornos japoneses: el rendimiento declarado en MIFEval JA e IFBench lo hace candidato para tareas de agentes con instrucciones complejas en japones.
- Investigacion academica: los datasets de pre-entrenamiento, mid-training, SFT y DPO son publicos, lo que permite reproducir o auditar gran parte del pipeline en un contexto de investigacion.

## Benchmarks y rendimiento

La model card describe los benchmarks empleados en la evaluacion `swallow-evaluation-instruct` (Math, Science, Knowledge & QA, Code, Instruction Following, Machine Translation), pero los resultados numericos no aparecen en la informacion proporcionada; se remite a un blog tecnico en japones para los valores detallados. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

| Categoria | Benchmarks evaluados | Resultados |
|---|---|---|
| Math | Math 500, AIME 2024/2025/2026, MCLM Math 100, PolyMath JA High/Top | No disponible |
| Science | GPQA Diamond, JGPQA Diamond | No disponible |
| Knowledge & QA | JAM-CQA, JEMHopQA, JMMLU, MMLU-ProX JA/EN | No disponible |
| Code | LiveCodeBench v6, JHumanEval, HumanEval+ | No disponible |
| Instruction Following | MIFEval JA, IFBench | No disponible |
| Machine Translation | WMT20 EN-JA, WMT20 JA-EN | No disponible |

Nota: la evaluacion configura `reasoning_effort` en `high` para los modelos LLM-jp y gpt-oss, y `enable_thinking` en `True` para Olmo-3-7B-Think, Olmo-3.1-32B-Think, Qwen3, Qwen3.5, Qwen3.6 y Gemma 4.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,59B parametros, en FP16 se requieren aproximadamente 17 GB solo para pesos; en cuantizacion de 4 bits (GGUF Q4_K_M) se situa en torno a 5-6 GB, y en 8 bits alrededor de 9-10 GB (estimaciones derivadas del tamano de parametros, no publicadas en la model card).
- GPU recomendadas: para FP16, GPU con 24 GB o mas (A100 40/80 GB, H100, RTX 4090). Para cuantizaciones de 4 bits, GPU consumer con 8-12 GB puede ser suficiente.
- Cabe en GPU consumer: si, en cuantizaciones de 4-6 bits, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090. El contexto de 65.536 tokens incrementa significativamente el consumo de KV cache, por lo que con contextos largos conviene reducir cuantizacion o usar GPU de mayor VRAM.
- Opciones de despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; la model card indica `inference: false` y library_name transformers, lo que sugiere que la inferencia con transformers requiere convertir o cargar el formato GGUF mediante soporte especifico. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- El repo ocupa 45,4 GB, coherente con multiples archivos GGUF de distintas cuantizaciones; el conjunto exacto de cuantizaciones no se detalla en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-jp-4.1-8b-thinking (esta ficha) | 8,59B denso | 65.536 | en, ja | Apache 2.0 | GGUF en Hugging Face |
| llm-jp-4.1-33b-thinking | 33,22B denso | 65.536 | en, ja (segun tags de la serie) | Apache 2.0 | Misma coleccion LLM-jp-4.1 |
| llm-jp-4.1-32b-a3b-thinking | 32,14B totales, 3,83B activos (MoE, 128 expertos, 8 activados) | 65.536 | en, ja (segun tags de la serie) | Apache 2.0 | Misma coleccion LLM-jp-4.1 |
| Olmo-3-7B-Think | No disponible | No disponible | No disponible | No disponible | Mencionado en la evaluacion de la model card |
| Qwen3 | No disponible en esta ficha | No disponible | No disponible | No disponible | Mencionado en la evaluacion de la model card |

Los modelos LLM-jp-4.1-33b y 32b-a3b comparten arquitectura base y contexto, por lo que son las alternativas directas dentro de la propia serie; el MoE 32B-A3B activa 3,83B parametros, lo que reduce el coste computacional por token frente al denso de 8B a cambio de mayor memoria total. No se ha encontrado en la informacion proporcionada una comparativa cuantitativa de rendimiento entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse mayoritariamente con corpus de Japones e Ingles, se esperan sesgos propios de esos dominios linguisticos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se reportan tasas concretas ni mecanismos de mitigacion especificos en la model card. El modo thinking no garantiza la veracidad de la salida.
- Limitaciones de contexto e idioma: el modelo esta oficialmente soportado solo en ingles y japones; el rendimiento en castellano u otros idiomas no esta evaluado. El contexto es de 65.536 tokens, pero las evaluaciones de benchmarks no detallan el comportamiento en el limite de la ventana.
- Compatibilidad de tokenizador: la plantilla de chat es compatible con OpenAI Harmony, pero la tokenizacion directa con `openai-harmony` no funciona; es obligatorio usar el tokenizador del modelo, lo que puede requerir ajustes en infraestructuras existentes.
- Post-entrenamiento sin RL: la alineacion se basa en SFT y DPO, sin aprendizaje por refuerzo, lo que puede limitar el comportamiento en tareas de razonamiento de multiples pasos o agenticas frente a modelos entrenados con RL.
- Licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, los corpus de pre-entrenamiento y mid-training excluyen algunas porciones por restricciones de licencia, por lo que la trazabilidad completa de los datos de entrenamiento no es total.
- Formato: el repositorio tiene `inference: false` y library_name transformers, por lo que no se garantiza la inferencia directa con transformers sin cargar el GGUF mediante una integracion compatible.
- Cifras de tamano: el repo pesa 45,4 GB para un modelo de 8,59B parametros, lo que sugiere multiples cuantizaciones; sin detallar el conjunto exacto, el despliegue requiere verificar los archivos disponibles antes de planificar el almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-gguf
- Coleccion LLM-jp-4.1 Models: https://huggingface.co/collections/llm-jp/llm-jp-41-models
- Blog tecnico (en japones): https://llm-jp.nii.ac.jp/blog/llm-jp-4-1/
- Cookbook: https://github.com/llm-jp/llm-jp-4-cookbook
- Tokenizer LLM-jp: https://github.com/llm-jp/llm-jp-tokenizer
- Centro de I+D de LLM (NII): https://llmc.nii.ac.jp/
- National Institute of Informatics: https://www.nii.ac.jp/en/
- Corpus de pre-entrenamiento: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-v4.1
- Corpus de mid-training: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-midtraining-v2
- Datos SFT: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
- Datos DPO (8B thinking): https://huggingface.co/datasets/llm-jp/llm-jp-4.1-8b-thinking-dpo-data
- Datos DPO (32B-A3B thinking): https://huggingface.co/datasets/llm-jp/llm-jp-4.1-32b-a3b-thinking-dpo-data
- Datos DPO (33B thinking): https://huggingface.co/datasets/llm-jp/llm-jp-4.1-33b-thinking-dpo-data
- Swallow evaluation instruct: https://github.com/swallow-llm/swallow-evaluation-instruct
- Encuesta de uso: https://forms.gle/AvbNXTNT2ADsssHq5
- huggingface/tokenizers: https://github.com/huggingface/tokenizers
