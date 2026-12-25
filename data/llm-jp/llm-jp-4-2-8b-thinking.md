# llm-jp/llm-jp-4.2-8b-thinking

## Resumen

llm-jp-4.2-8b-thinking es un modelo de lenguaje de 8.590.200.832 par\u00e1metros desarrollado por el Research and Development Center for Large Language Models del National Institute of Informatics (NII) de Jap\u00f3n, dentro de la serie LLM-jp-4.2. Es la variante "thinking" del modelo denso de 8B de la familia, orientada a razonamiento expl\u00edcito mediante etiquetas think, y con soporte nativo de ingl\u00e9s y japon\u00e9s.

El modelo emplea una arquitectura transformer densa de 32 capas, hidden size de 4.096 y 32 cabezas de atenci\u00f3n, con una longitud de contexto de 65.536 tokens. Se entren\u00f3 sobre 11,7 billones de tokens en fases de pre-entrenamiento y mid-training, y se aline\u00f3 posteriormente con SFT, DPO, RL para expertos especializados, model merging y destilaci\u00f3n on-policy multi-profesor (MOPD).

Su relevancia actual radica en que combina un contexto muy largo (65.536 tokens) con un tama\u00f1o de 8B que permite despliegue en hardware relativamente modesto, bajo licencia Apache 2.0 y con datasets de entrenamiento publicados, lo que facilita la reproducibilidad y la investigaci\u00f3n en modelos para japon\u00e9s e ingl\u00e9s.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | Transformer denso (32 capas, hidden size 4.096, 32 cabezas) |
| Par\u00e1metros totales | 8.590.200.832 (8,59B) |
| Par\u00e1metros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizaci\u00f3n | No disponible en la informaci\u00f3n proporcionada |
| Idiomas soportados | Ingl\u00e9s (en) y japon\u00e9s (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librer\u00eda transformers) |

Datos adicionales de la model card: par\u00e1metros de embedding 805.306.368 y par\u00e1metros no-embedding 7.784.894.464. El tokenizador es un modelo Unigram byte-fallback implementado con huggingface/tokenizers, con vocabulario derivado de llm-jp-tokenizer v4.0. Tama\u00f1o del repositorio en el Hub: 120,3 GB.

## Arquitectura y entrenamiento

El modelo es un transformer denso de 32 capas con hidden size de 4.096 y 32 cabezas de atenci\u00f3n, con 65.536 tokens de contexto. La serie LLM-jp-4.2 incluye tambi\u00e9n variantes de 33B densa y 32B-A3B MoE (32 capas, hidden size 2.560, 40 cabezas, 128 expertos enrutados con 8 activados, 3.827.476.992 par\u00e1metros activados y 32.139.028.992 totales), pero esta ficha corresponde al 8B denso en su variante thinking.

El pre-entrenamiento y el mid-training suman 11,7 billones de tokens, con corpus p\u00fablicamente disponibles (llm-jp-corpus-v4.1 y llm-jp-corpus-midtraining-v2), aunque algunas porciones quedaron excluidas de la publicaci\u00f3n por restricciones de licencia. El post-entrenamiento incluy\u00f3 SFT, DPO, RL para expertos especializados, model merging y destilaci\u00f3n on-policy multi-profesor (MOPD). Los datasets de SFT, DPO y RL para esta variante est\u00e1n publicados en el Hub. La plantilla de chat est\u00e1 dise\u00f1ada para ser compatible con el formato de respuesta OpenAI Harmony, aunque el tokenizador difiere del asumido por la librer\u00eda openai-harmony, por lo que no se soporta la tokenizaci\u00f3n directa con esa librer\u00eda.

## Capacidades

- Generaci\u00f3n de texto conversacional en ingl\u00e9s y japon\u00e9s.
- Modo de razonamiento expl\u00edcito ("thinking") con etiquetas think; la evaluaci\u00f3n se realiz\u00f3 con reasoning_effort=high.
- Razonamiento matem\u00e1tico y de conocimiento, evaluado con benchmarks como MATH-500, AIME, GPQA Diamond, JMMLU y MMLU-ProX.
- Generaci\u00f3n de c\u00f3digo en m\u00faltiples lenguajes: C, C++, C#, Go, Java, JavaScript, Lua, PHP, Python, Ruby, Rust, Scala y TypeScript, seg\u00fan los metadatos de la model card.
- Seguimiento de instrucciones, evaluado con M-IFEval JA e IFBench.
- Capacidades de agente: la model card reporta evaluaci\u00f3n en Terminal-Bench 2.1, SWE-bench Verified y BFCL V4, lo que indica soporte para tareas de agente y uso de herramientas.
- Contexto largo de 65.536 tokens, \u00fatil para documentos extensos y conversaciones multi-turno.
- No se mencionan capacidades de visi\u00f3n ni audio en la informaci\u00f3n disponible.

## Casos de uso

- Atenci\u00f3n al cliente en japon\u00e9s e ingl\u00e9s: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite mantener el historial completo de una sesi\u00f3n y referencias a documentaci\u00f3n de producto sin truncar.
- Asistente de razonamiento para tareas matem\u00e1ticas y cient\u00edficas: la variante thinking est\u00e1 orientada a problemas de razonamiento complejo, evaluada en MATH-500, AIME y GPQA Diamond, adecuada para tutores o validadores de c\u00e1lculos.
- Generaci\u00f3n y revisi\u00f3n de c\u00f3digo en pipelines de desarrollo: soporta m\u00faltiples lenguajes (Python, Java, Rust, TypeScript, entre otros) y se evalu\u00f3 en HumanEval+, JHumanEval y LiveCodeBench v6, por lo que puede integrarse en flujos de revisi\u00f3n o generaci\u00f3n de tests.
- Agentes de automatizaci\u00f3n de tareas de software: los resultados en SWE-bench Verified, Terminal-Bench 2.1 y BFCL V4 indican capacidad para resolver tareas de repositorio y llamadas a funciones, \u00fatil en agentes de CI/CD o mantenimiento de c\u00f3digo.
- Procesamiento de documentos largos en japon\u00e9s: con 65.536 tokens de contexto y soporte nativo de japon\u00e9s, es adecuado para resumen, extracci\u00f3n de informaci\u00f3n y QA sobre informes o contratos extensos.
- Investigaci\u00f3n reproducible en NLP japon\u00e9s: al publicarse los corpus de pre-entrenamiento, mid-training y los datasets de SFT, DPO y RL, el modelo sirve como base para experimentos acad\u00e9micos y comparativas bajo licencia Apache 2.0.
- Despliegue en entornos con recursos limitados: al ser un modelo denso de 8,59B, puede servirse en una \u00fanica GPU de gama alta o en configuraciones cuantizadas, lo que facilita prototipos y despliegues on-premise.

## Benchmarks y rendimiento

La model card describe la configuraci\u00f3n de evaluaci\u00f3n (cinco categor\u00edas: conocimiento, razonamiento, c\u00f3digo, seguimiento de instrucciones y agente; evaluaci\u00f3n zero-shot con el fork de LLM-jp de Swallow Evaluation Instruct; cuatro ejecuciones con semillas distintas para los benchmarks de agente; reasoning_effort=high, temperature=0.8, top_p=1.0 y top_k=64 para esta variante). Sin embargo, los valores num\u00e9ricos de los benchmarks no est\u00e1n incluidos en la informaci\u00f3n proporcionada: solo se referencia una imagen de resultados generales y el blog t\u00e9cnico.

| Categor\u00eda | Benchmarks evaluados |
|---|---|
| Conocimiento | JamC-QA, JMMLU, MMLU-ProX (JA, EN), HellaSwag, JEMHopQA (CoT) |
| Razonamiento | JGPQA Diamond, GPQA Diamond, MCLM MATH-100 (JA), PolyMath JA (high, top), MATH-500, AIME (2024, 2025, 2026) |
| C\u00f3digo | JHumanEval, HumanEval+, LiveCodeBench v6 |
| Seguimiento de instrucciones | M-IFEval JA, IFBench |
| Agente | Terminal-Bench 2.1, SWE-bench Verified, BFCL V4 |

No se han publicado resultados num\u00e9ricos de benchmarks en la informaci\u00f3n disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisi\u00f3n completa (fp16/bf16): aproximadamente 17-18 GB solo para pesos, m\u00e1s memoria para KV cache; con 65.536 tokens de contexto el KV cache puede ser considerable y requerir\u00e1 atenci\u00f3n a la configuraci\u00f3n de batch y longitud efectiva.
- GPU recomendadas: A100 40GB/80GB, H100, o GPUs consumer de gama alta como RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU consumer: s\u00ed, en RTX 4090 (24 GB) en bf16 para contexto moderado; en GPUs con menos VRAM ser\u00e1 necesaria cuantizaci\u00f3n, aunque los tipos de cuantizaci\u00f3n soportados no est\u00e1n detallados en la informaci\u00f3n proporcionada.
- Opciones de despliegue: la model card etiqueta text-generation-inference y transformers; no se mencionan expl\u00edcitamente vLLM, llama.cpp ni Ollama en la informaci\u00f3n disponible.
- Latencia y throughput: no disponibles en la informaci\u00f3n proporcionada.

## Comparativa con modelos similares

La informaci\u00f3n proporcionada solo permite comparar con las otras variantes de la propia serie LLM-jp-4.2:

| Modelo | Par\u00e1metros totales | Par\u00e1metros activos | Contexto | Licencia |
|---|---|---|---|---|
| llm-jp-4.2-8b-thinking | 8.590.200.832 | No aplica (denso) | 65.536 | Apache 2.0 |
| llm-jp-4.2-33B (denso) | 33.219.548.160 | No aplica (denso) | 65.536 | Apache 2.0 |
| llm-jp-4.2-32B-A3B (MoE) | 32.139.028.992 | 3.827.476.992 | 65.536 | Apache 2.0 |

No se dispone en la informaci\u00f3n proporcionada de datos de benchmarks ni de comparativas con modelos de otros desarrolladores.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingl\u00e9s y japon\u00e9s; el rendimiento en castellano u otros idiomas no est\u00e1 garantizado ni evaluado.
- Riesgo de alucinaci\u00f3n: no se reportan tasas de alucinaci\u00f3n en la informaci\u00f3n disponible; como todo LLM, requiere verificaci\u00f3n en usos de alta fiabilidad.
- Sesgos: no se documentan an\u00e1lisis de sesgo en la informaci\u00f3n proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los corpus y datasets asociados, ya que algunas porciones del corpus de pre-entrenamiento no se publicaron por restricciones de licencia.
- Tokenizador: la plantilla de chat es compatible con OpenAI Harmony, pero el tokenizador no es compatible con la tokenizaci\u00f3n directa de openai-harmony; es obligatorio usar el tokenizador del modelo para un comportamiento correcto.
- Contexto: aunque la ventana es de 65.536 tokens, el coste de memoria del KV cache crece con la longitud, lo que puede limitar el batch en GPUs consumer.
- Estado del repositorio: la model card indica inference: false y el repositorio tiene un tama\u00f1o de 120,3 GB, lo que puede complicar la descarga y el despliegue r\u00e1pido.
- Evaluaci\u00f3n: los resultados num\u00e9ricos de benchmarks no est\u00e1n disponibles en la informaci\u00f3n proporcionada; las conclusiones sobre rendimiento deben contrastarse con el blog t\u00e9cnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Colecci\u00f3n LLM-jp-4.2 Models: https://huggingface.co/collections/llm-jp/llm-jp-42-models
- Blog t\u00e9cnico (en japon\u00e9s): https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-2-8b/
- Cookbook: https://github.com/llm-jp/llm-jp-4-cookbook
- Tokenizador llm-jp-tokenizer: https://github.com/llm-jp/llm-jp-tokenizer
- Corpus de pre-entrenamiento: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-v4.1
- Corpus de mid-training: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-midtraining-v2
- Datos SFT: https://huggingface.co/datasets/llm-jp/llm-jp-4.2-thinking-sft-data
- Datos DPO: https://huggingface.co/datasets/llm-jp/llm-jp-4.2-8b-thinking-dpo-data
- Datos RL: https://huggingface.co/datasets/llm-jp/llm-jp-4.2-8b-thinking-rl-data
- Fork de Swallow Evaluation Instruct: https://github.com/llm-jp/swallow-evaluation-instruct/tree/125ba25699f5034259be676d2754799f654c89d4
- Centro de I+D de LLM (NII): https://llmc.nii.ac.jp/
- National Institute of Informatics: https://www.nii.ac.jp/en/
- Formulario de encuesta de uso: https://forms.gle/AvbNXTNT2ADsssHq5
