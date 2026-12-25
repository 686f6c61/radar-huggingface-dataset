# llm-jp/llm-jp-4.1-33b-thinking-gguf

## Resumen

llm-jp-4.1-33b-thinking es un modelo de lenguaje denso de 33.219.548.160 parámetros desarrollado por el Research and Development Center for Large Language Models del National Institute of Informatics (NII) de Japón. Forma parte de la serie LLM-jp-4.1, que incluye variantes densas de 8B y 33B y una variante MoE de 32B-A3B. Esta ficha corresponde a la distribución en formato GGUF del checkpoint de 33B en su versión "thinking", orientada a razonamiento explícito.

El modelo está entrenado sobre 11,7 billones de tokens en un pipeline de pre-entrenamiento y mid-entrenamiento, seguido de SFT y DPO (sin refuerzo por aprendizaje). Su ventana de contexto es de 65.536 tokens y su tokenizador es un modelo Unigram con byte-fallback basado en llm-jp-tokenizer v4.0. Está especializado en inglés y japonés, aunque declara soporte para numerosos lenguajes de programación.

Su relevancia actual reside en que ofrece una alternativa abierta, con licencia Apache 2.0, a modelos cerrados de razonamiento de tamaño medio, con contexto largo y capacidades multilingües centradas en japonés e inglés. La versión GGUF en este repositorio facilita el despliegue en entornos con llama.cpp y Ollama, sin depender de infraestructura de entrenamiento original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (64 capas, hidden size 5.120, 40 cabezas) |
| Parametros totales | 33.219.548.160 (32.212.915.200 no de embedding + 1.006.632.960 de embedding) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | GGUF (el repositorio contiene múltiples cuantizaciones; tamaños exactos no disponibles) |
| Idiomas soportados | Inglés y japonés (la model card declara además lenguajes de programación: C, C++, C#, Go, Java, JavaScript, Lua, PHP, Python, Ruby, Rust, Scala, TypeScript) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 173,7 GB; también existe checkpoint en safetensors en el repositorio principal del modelo) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 64 capas con hidden size de 5.120 y 40 cabezas de atención, con 32.212.915.200 parámetros no de embedding y 1.006.632.960 parámetros de embedding, lo que suma 33.219.548.160 parámetros totales. La ventana de contexto es de 65.536 tokens. El tokenizador se basa en un modelo Unigram con byte-fallback implementado con huggingface/tokenizers, con vocabulario derivado de llm-jp-tokenizer v4.0. La plantilla de chat es compatible con el formato de respuesta OpenAI Harmony, aunque el tokenizador no es compatible con la tokenización directa de openai-harmony.

El pre-entrenamiento y mid-entrenamiento se realizaron sobre un total de 11,7T tokens, con corpus parcialmente públicos (llm-jp-corpus-v4.1 y llm-jp-corpus-midtraining-v2; algunas porciones quedan excluidas por restricciones de licencia). El post-entrenamiento consistió en SFT y posterior alineamiento con DPO, sin aprendizaje por refuerzo. Los datasets de SFT y DPO están publicados: llm-jp-4.1-thinking-sft-data y llm-jp-4.1-33b-thinking-dpo-data. La versión "thinking" añade comportamiento de razonamiento explícito mediante etiquetas think en la salida.

## Capacidades

- Generación de texto conversacional en inglés y japonés, con plantilla de chat preparada para uso multi-turno.
- Modo de razonamiento explícito ("thinking") con etiquetas think, activable por instrucción.
- Razonamiento matemático y científico, evaluado en benchmarks como Math 500, AIME 2024/2025/2026, MCLM Math 100, PolyMath JA, GPQA Diamond y JGPQA Diamond.
- Generación y razonamiento sobre código, con soporte declarado para C, C++, C#, Go, Java, JavaScript, Lua, PHP, Python, Ruby, Rust, Scala y TypeScript; evaluado en LiveCodeBench v6, JHumanEval y HumanEval+.
- Conocimiento y QA evaluado en JAM-CQA, JEMHopQA, JMMLU, MMLU-ProX JA y MMLU-ProX EN.
- Seguimiento de instrucciones (MIFEval JA, IFBench).
- Traducción automática EN-JA y JA-EN (WMT20).
- Compatibilidad anunciada con tool calling y evaluación en seguridad, según el pipeline de evaluación del autor.
- Contexto largo de 65.536 tokens adecuado para documentos extensos y conversaciones multi-turno.

## Casos de uso

- Atención al cliente en japonés e inglés: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, suficiente para mantener historial extenso y documentación de referencia en la misma ventana.
- Generación de código en producción para equipos con requisitos de soberanía de datos: al estar disponible en GGUF bajo Apache 2.0, puede desplegarse en infraestructura propia y usarse con tool calling para autocompletar, revisar y reparar código en pipelines de CI/CD.
- Traducción automática EN-JA y JA-EN en herramientas internas: el modelo fue evaluado en WMT20 en ambos sentidos y su contexto largo permite traducir documentos completos preservando coherencia terminológica.
- Tutoría y resolución de problemas matemáticos: el modo thinking y las evaluaciones en Math 500, AIME y PolyMath JA lo hacen adecuado para explicar paso a paso la resolución de problemas con etiquetas think.
- Asistentes de análisis documental en japonés: su vocabulario especializado en japonés (llm-jp-tokenizer v4.0) y su ventana de 65.536 tokens facilitan la extracción y resumen de contratos, informes técnicos o artículos.
- Agentes multi-paso con tool calling: la plantilla de chat compatible con OpenAI Harmony y las evaluaciones de tool calling permiten integrarlo en agentes que encadenan búsqueda, cálculo y ejecución de código.
- Evaluación de seguridad y moderación en entornos académicos: al ser un modelo desarrollado por NII con datasets y corpus públicos, es útil como referencia reproducibilidad en estudios sobre sesgos y seguridad en modelos japoneses.

## Benchmarks y rendimiento

La model card menciona la evaluación en swallow-evaluation-instruct (Math, Science, Knowledge & QA, Code, Instruction Following y Machine Translation), pero los resultados numéricos detallados no están incluidos en la información proporcionada y remiten al blog técnico y al repositorio de evaluación.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como orientación general, un modelo denso de 33B suele requerir del orden de 60-70 GB en FP16/BF16, 20-30 GB en cuantización de 4 bits y 35-45 GB en cuantización de 8 bits; estos valores son estimaciones generales y no provienen de la documentación del modelo.
- GPU recomendadas: no disponibles en la documentación proporcionada. Por tamaño del modelo, serían esperables GPUs de segmento profesional (A100 80 GB, H100 80 GB) o configuraciones multi-GPU para precisiones altas.
- Cabe en GPU de consumo: no disponible; en cuantizaciones de 4 bits podría caber en GPUs de 24 GB, pero no hay confirmación oficial.
- Opciones de despliegue: el repositorio es GGUF, por lo que las vías naturales son llama.cpp, Ollama y otros motores compatibles con GGUF; también existe checkpoint en safetensors para vLLM, TGI o transformers si se dispone de memoria suficiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-jp-4.1-33b-thinking | 33,22B denso | 65.536 | EN, JA | Apache 2.0 | GGUF y safetensors publicados |
| llm-jp-4.1-8b-thinking | 8,59B denso | 65.536 | EN, JA | Apache 2.0 | Colección LLM-jp-4.1 |
| llm-jp-4.1-32b-a3b-thinking | 32,14B totales / 3,83B activos (MoE, 128 expertos, 8 activados) | 65.536 | EN, JA | Apache 2.0 | Colección LLM-jp-4.1 |
| Modelos citados en la evaluación: gpt-oss, Olmo-3, Qwen3, Gemma 4, Muse-Glimmer-30B | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente |

La model card menciona que la evaluación comparativa incluyó gpt-oss, Olmo-3-7B-Think, Olmo-3.1-32B-Think, Qwen3, Qwen3.5, Qwen3.6, Qwen3.8-27B, Gemma 4 y Muse-Glimmer-30B, con configuraciones de "reasoning_effort" o "enable_thinking" variables, pero no se proporcionan sus resultados numéricos ni sus especificaciones completas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; su entrenamiento con corpus parcialmente público y excluido por licencias puede introducir cobertura desigual.
- Riesgo de alucinación: no se reporta información específica; el modo thinking no elimina el riesgo inherente a los modelos de lenguaje.
- Limitaciones de contexto o idioma: el soporte de idiomas se limita a inglés y japonés (aunque la model card lista numerosos lenguajes de programación); otros idiomas pueden tener rendimiento degradado.
- Restricciones de licencia: licencia Apache 2.0, permisiva para uso comercial con atribución; los corpus de pre-entrenamiento excluyen algunas porciones por restricciones de licencia, lo que no afecta a la licencia del modelo pero sí a la reproducibilidad total del entrenamiento.
- Compatibilidad del tokenizador: la plantilla de chat sigue el formato OpenAI Harmony, pero el tokenizador no es compatible con openai-harmony; es obligatorio usar el tokenizador incluido en el modelo.
- Uso en producción: no se han publicado resultados detallados de benchmarks en esta ficha; antes de desplegar en producción conviene revisar el blog técnico y el cookbook oficial.
- Para otros modelos de la misma serie, los datasets de DPO están publicados por separado (por ejemplo llm-jp-4.1-8b-thinking-dpo-data y llm-jp-4.1-32b-a3b-thinking-dpo-data), lo que debe tenerse en cuenta si se quiere reproducir el alineamiento de esta variante de 33B.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/llm-jp/llm-jp-4.1-33b-thinking-gguf
- Colección LLM-jp-4.1 Models: https://huggingface.co/collections/llm-jp/llm-jp-41-models
- Blog técnico (en japonés): https://llm-jp.nii.ac.jp/blog/llm-jp-4-1/
- Cookbook de uso: https://github.com/llm-jp/llm-jp-4-cookbook
- Tokenizador llm-jp: https://github.com/llm-jp/llm-jp-tokenizer
- Corpus de pre-entrenamiento: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-v4.1
- Corpus de mid-entrenamiento: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-midtraining-v2
- Datos de SFT: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
- Datos de DPO (33B thinking): https://huggingface.co/datasets/llm-jp/llm-jp-4.1-33b-thinking-dpo-data
- Datos de DPO (8B thinking): https://huggingface.co/datasets/llm-jp/llm-jp-4.1-8b-thinking-dpo-data
- Datos de DPO (32B-A3B thinking): https://huggingface.co/datasets/llm-jp/llm-jp-4.1-32b-a3b-thinking-dpo-data
- Repositorio de evaluación swallow-evaluation-instruct: https://github.com/swallow-llm/swallow-evaluation-instruct
- Centro de I+D de LLM (NII): https://llmc.nii.ac.jp/
- National Institute of Informatics: https://www.nii.ac.jp/en/
- Formulario de uso de LLM-jp: https://forms.gle/AvbNXTNT2ADsssHq5
