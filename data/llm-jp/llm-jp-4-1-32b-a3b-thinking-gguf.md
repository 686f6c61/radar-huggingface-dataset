# llm-jp/llm-jp-4.1-32b-a3b-thinking-gguf

## Resumen

llm-jp-4.1-32b-a3b-thinking es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el centro de I+D de modelos de lenguaje del Instituto Nacional de Informatica de Japon (NII). Pertenece a la serie LLM-jp-4.1 y esta en la variante "thinking", lo que implica una fase de razonamiento extendido en la generacion de respuestas. Cuenta con 32.139.028.992 parametros totales, de los cuales 3.827.476.992 estan activos por token, lo que le permite ofrecer una capacidad cercana a un modelo de 32B con un coste de computo mas cercano a 3B-4B.

El modelo se distribuye en este repositorio en formato GGUF, pensado para su ejecucion en entornos con menos recursos y para motores de inferencia que soportan cuantizacion. Su contexto maximo declarado es de 65.536 tokens, cubre ingles y japones, y esta licenciado bajo Apache 2.0 sin restricciones comerciales. Destaca por su enfoque abierto en todo el pipeline: corpus de preentrenamiento, mid-training, SFT y DPO publicados, lo que lo convierte en una referencia util para investigacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 32.139.028.992 |
| Parametros activos | 3.827.476.992 |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | formato GGUF (el repositorio incluye cuantizaciones; no se detalla la lista de variantes) |
| Idiomas soportados | en, ja (ingles y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible la serie en formato transformers) |

Detalles adicionales de arquitectura MoE por capa: 32 capas, hidden size 2.560, 40 cabezas de atencion, 128 expertos enrutados y 8 expertos activados. Parametros de embedding: 503.316.480. Parametros no-embedding: 31.635.712.512.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer con capas de mezcla de expertos: 128 expertos enrutados por capa con 8 activos, lo que da lugar a una ratio de activacion reducida (3,8B frente a 32,1B totales). La tokenizacion se basa en un modelo Unigram con byte-fallback implementado con huggingface/tokenizers, cuyas entradas de vocabulario derivan de llm-jp-tokenizer v4.0. La plantilla de chat esta disenada para ser compatible con el formato de respuesta OpenAI Harmony, aunque el tokenizer no coincide con el que asume la libreria openai-harmony, por lo que es necesario usar el tokenizer propio del modelo.

El entrenamiento se realizo en un pipeline multi-etapa de preentrenamiento mas mid-training con un total de 11,7 billones de tokens (11,7T). Los corpus estan publicados (pre-training y mid-training), con algunas porciones excluidas por restricciones de licencia. El post-entrenamiento se realizo con supervisicion fine-tuning (SFT) y alineacion mediante DPO, sin refuerzo por recompensa (no RLHF). Los datasets de SFT y DPO tambien estan publicados. La variante "thinking" esta orientada a generar razonamiento explicito antes de la respuesta final; en la model card se mencionan "etiquetas think" como parte del formato.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Modo de razonamiento extendido (variante thinking), con pasos intermedios.
- Capacidades de codigo en multiples lenguajes declarados en la model card: C, C++, C#, Go, Java, JavaScript, Lua, PHP, Python, Ruby, Rust, Scala y TypeScript.
- Capacidades matematicas (la evaluacion incluye Math 500, AIME, PolyMath JA).
- Capacidades de ciencias (GPQA Diamond, JGPQA).
- Capacidades de instrucciones (IFBench, MIFEval JA).
- Traduccion automatica EN-JA y JA-EN (evaluacion WMT20).
- Compatibilidad con tool calling (evaluacion de tool calling mencionada en la model card, sin datos concretos en la informacion proporcionada).
- Capacidad de atender ventanas de 65.536 tokens para conversaciones y documentos largos.

## Casos de uso

- Atencion al cliente en japones e ingles: el modelo puede mantener dialogos multi-turno con hasta 65.536 tokens de contexto, adecuado para consultas que requieren revisar historicos largos o documentacion de soporte previa.
- Generacion y revision de codigo en produccion: cubre 13 lenguajes de programacion declarados y puede integrarse en pipelines de revision automatizada, explicacion de errores y generacion de tests.
- Tutoria y asistencia educativa en matematicas y ciencias: los benchmarks de evaluacion se centran en razonamiento matematico (AIME, Math 500) y cientifico (GPQA), lo que lo hace adecuado para resolver problemas paso a paso.
- Traduccion especializada EN-JA y JA-EN: util para localizacion de contenido tecnico entre ingles y japones, dado el soporte nativo de ambos idiomas y la evaluacion en WMT20.
- Procesamiento de documentos largos: con 65.536 tokens de contexto puede resumir, extraer informacion o responder preguntas sobre informes extensos en japones o ingles.
- Investigacion reproducible en IA: al publicarse los corpus de preentrenamiento, mid-training, SFT y DPO, es un candidato solido para validar tecnicas de post-entrenamiento o replicar experimentos MoE.
- Asistentes conversacionales en productos japoneses: por la licencia Apache 2.0 y el soporte nativo del idioma japones, es util en despliegues comerciales orientados al mercado japones.
- Razonamiento en agentes de codigo: la variante thinking permite generar planes de ejecucion antes de emitir acciones, util en flujos multi-paso con tool calling.

## Benchmarks y rendimiento

La model card indica que se han realizado evaluaciones extensas cubriendo seis categorias: matematicas (Math 500, AIME 2024/2025/2026, MCLM Math 100, PolyMath JA High/Top), ciencias (GPQA Diamond, JGPQA Diamond), conocimiento y QA (JAM-CQA, JEMHopQA, JMMLU, MMLU-ProX JA/EN), codigo (LiveCodeBench v6, JHumanEval, HumanEval+), seguimiento de instrucciones (MIFEval JA, IFBench) y traduccion automatica (WMT20 EN-JA y JA-EN). Sin embargo, en la informacion proporcionada no aparecen las cifras numericas concretas de esos benchmarks, solo se menciona que existen figuras y analisis en el blog tecnico del proyecto.

No se han publicado resultados numericos de benchmarks en la informacion disponible. Para obtenerlos, consultar el blog tecnico enlazado en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 64 GB en cuantizacion de 16 bits, ~34 GB en 8 bits (Q8) y ~18-20 GB en cuantizaciones de 4 bits (Q4_K_M) para los 32.139.028.992 parametros totales. Al ser MoE con 3.827.476.992 parametros activos, el throughput en generacion no escala con los 32B activos completos, lo que mejora la velocidad frente a un modelo denso de 32B.
- GPU recomendadas: una A100 80GB, H100 80GB o dos GPUs de 48 GB permiten ejecutar la version de 16 bits completa. En cuantizacion Q4 o Q8 es viable en una RTX 4090 (24 GB) para Q4 y en RTX A6000 (48 GB) o L40S para Q8.
- Consumidor: si cabe en GPUs de consumo de 24 GB con cuantizacion Q4_K_M y en 16 GB con cuantizaciones mas agresivas (Q3/Q2), a costa de calidad.
- Opciones de despliegue: el repositorio distribuye GGUF, por lo que llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF son las vias directas. La serie LLM-jp-4.1 en formato transformers permite tambien vLLM y TGI, si bien la model card incluye `inference: false`, por lo que la variante GGUF es la indicada para inferencia directa.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de MoE con 8 expertos activos de 128 sugiere un throughput notablemente superior al de un denso de 32B, aunque depende del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato principal |
|---|---|---|---|---|---|
| llm-jp-4.1-32b-a3b-thinking | 32,1B totales / 3,8B activos | 65.536 | en, ja | Apache 2.0 | GGUF, transformers |
| llm-jp-4.1-33b | 33,2B denso | 65.536 | en, ja | Apache 2.0 | transformers |
| llm-jp-4.1-8b-thinking | 8,6B denso | 65.536 | en, ja | Apache 2.0 | transformers |
| Olmo-3.1-32B-Think | 32B denso | no disponible | en (principalmente) | open (no detallada en la fuente) | transformers |

Dentro de la propia serie LLM-jp-4.1 convive con una variante densa de 33B (33.219.548.160 parametros, 64 capas, hidden size 5.120, 40 cabezas, 65.536 de contexto) y una densa de 8B (8.590.200.832 parametros, 32 capas, hidden size 4.096). La model card menciona comparaciones con Olmo-3-7B-Think, Olmo-3.1-32B-Think, Qwen3, Qwen3.5, Qwen3.6, Gemma 4, Qwen3.8-27B y Muse-Glimmer-30B en su evaluacion, aunque los resultados numericos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion publicada no detalla sesgos especificos; los modelos entrenados con corpus web en ingles y japones tienden a heredar sesgos culturales y linguisticos de esas fuentes.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido factible pero incorrecto; en modo thinking conviene revisar las cadenas de razonamiento intermedias en aplicaciones criticas.
- Cobertura idiomatica limitada a ingles y japones: el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto de 65.536 tokens: aunque amplio, no es suficiente para libros enteros sin tecnicas de chunking; el rendimiento en los extremos de la ventana puede degradarse respecto a posiciones centrales.
- Restricciones de licencia: Apache 2.0 permite uso comercial; sin embargo, el propio autor indica que algunas porciones del corpus de entrenamiento no se han publicado por restricciones de licencia, lo cual conviene tener en cuenta si se realizan auditorias de trazabilidad de datos.
- Compatibilidad con OpenAI Harmony: la plantilla de chat approxima el formato, pero el tokenizer es distinto y `openai-harmony` no puede tokenizar directamente; es imprescindible usar el tokenizer propio del modelo.
- El repositorio incluye `inference: false` en la model card original, por lo que la inferencia directa se recomienda en la version GGUF y mediante los motores indicados en el cookbook.
- Variante thinking: los modelos de razonamiento extendido consumen mas tokens por respuesta, lo que incrementa la latencia y el coste de generacion frente a la variante no-thinking.

## Enlaces

- Hugging Face: https://huggingface.co/llm-jp/llm-jp-4.1-32b-a3b-thinking-gguf
- Coleccion LLM-jp-4.1: https://huggingface.co/collections/llm-jp/llm-jp-41-models
- Blog tecnico (en japones): https://llm-jp.nii.ac.jp/blog/llm-jp-4-1/
- Cookbook: https://github.com/llm-jp/llm-jp-4-cookbook
- Tokenizer: https://github.com/llm-jp/llm-jp-tokenizer
- Corpus de preentrenamiento: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-v4.1
- Corpus de mid-training: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-midtraining-v2
- Dataset SFT: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
- Dataset DPO (32b-a3b-thinking): https://huggingface.co/datasets/llm-jp/llm-jp-4.1-32b-a3b-thinking-dpo-data
- Evaluacion swallow-evaluation-instruct: https://github.com/swallow-llm/swallow-evaluation-instruct
- Centro de investigacion LLM del NII: https://llmc.nii.ac.jp/
- Instituto Nacional de Informatica de Japon: https://www.nii.ac.jp/en/
