# labadain/Labadain-MedQA-QLoRA-Gemma-4-E4B-it-Tetun

## Resumen

Labadain-MedQA-QLoRA-Gemma-4-E4B-it-Tetun es un adaptador LoRA entrenado con QLoRA sobre el checkpoint instruction-tuned unsloth/gemma-4-E4B-it, orientado a pregunta-respuesta medica en tetun (tdt/tet), lengua de Timor-Leste considerada de bajos recursos. Lo desarrolla el Labadain Research Center (Dili, Timor-Leste) en colaboracion con INESC TEC (HumaNISE, Porto), y resuelve el problema de la escasez de asistentes medicos funcionales en tetun: parte de un modelo base multilingue y lo especializa con un corpus traducido de 39.077 pares de pregunta-respuesta medicos.

El artefacto publicado es un adaptador PEFT (repo de 0,2 GB), no un modelo completo: requiere cargar el base en 4 bits y adjuntar el adaptador. La tarea principal es QA medica e instrucciones en tetun, con ingles presente en los recursos de origen. Su relevancia actual es doble: demuestra un flujo reproducible de adaptacion QLoRA para lenguas de bajos recursos con evaluacion cuantitativa en USMLE traducido, y publica los datasets de entrenamiento y evaluacion junto al adaptador.

La evaluacion reportada sobre 325 preguntas USMLE traducidas al tetun da una precision macro-media del 45,95 % (43,62 % en Step 1, 45,87 % en Step 2, 48,36 % en Step 3) en configuracion de 4 bits. No se documentan en la informacion disponible la arquitectura interna del base, el numero de parametros ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Gemma 4 E4B instruction-tuned (detalle interno no disponible) |
| Parametros totales | no disponible (el adaptador no contiene los pesos del base; el repo ocupa 0,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso fija max_seq_length=2048) |
| Tipos de cuantizacion | Base cargado en 4 bits (QLoRA, bitsandbytes); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Tetun (tdt, tet); ingles presente en los recursos de origen |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + adapter_config.json + chat_template.jinja |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con QLoRA: el base se carga cuantizado en 4 bits y solo se entrenan los parametros del adaptador, que se publican por separado. El repositorio incluye configuracion del adaptador, pesos y ficheros de tokenizer/chat template. El rango, alpha y modulos objetivo del LoRA deben consultarse en adapter_config.json; no se detallan en la informacion disponible. El entrenamiento uso Unsloth, Transformers y PEFT.

El corpus de entrenamiento se construyo traduciendo material medico ingles al tetun: 33.135 pares del dataset Labadain-MedQA Flashcards y 5.942 del Labadain-MedQA WikiDoc Patient Information, con campos input_en, input_tdt, output_en y output_tdt. La traduccion se hizo con Gemini 2.5 Flash con refinamiento iterativo de prompts y revision ortografica posterior; un estudio independiente de calidad evaluo 100 documentos con profesionales sanitarios nativos en precision medica y fluidez en tetun. No se documentan tokens de entrenamiento, composicion completa del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas medicas en tetun.
- Seguimiento de instrucciones en formato chat mediante plantilla de conversacion.
- Razonamiento medico basico en formato de preguntas de opcion multiple estilo USMLE (evaluado en Steps 1, 2 y 3 traducidos).
- Capacidad multilingue heredada del base Gemma 4, con especializacion en tetun e ingles en el corpus.
- Inferencia en 4 bits con Unsloth/PEFT, apta para entornos con VRAM limitada.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje informativo en tetun: el adaptador responde preguntas frecuentes de salud (por ejemplo, "Saida mak diabetes?") en la lengua local, util para orientar a pacientes antes de consultar a un profesional.
- Formacion de personal sanitario: banco de preguntas y explicaciones medicas en tetun para estudio de casos y repaso de conceptos, alineado con el formato USMLE usado en la evaluacion.
- Investigacion en lenguas de bajos recursos: punto de partida reproducible para experimentos de adaptacion QLoRA y evaluacion cross-lingue en tetun.
- Prototipos de acceso a informacion sanitaria: integracion en interfaces conversacionales de bajo coste gracias a la carga en 4 bits y al tamano reducido del adaptador (0,2 GB).
- Traduccion y adaptacion de material medico: uso del modelo para reformular contenido ingles en tetun con terminologia medica, siempre con revision humana.
- Evaluacion comparativa de modelos: el adaptador y los datasets USMLE traducidos permiten medir el rendimiento de variantes del base en tetun bajo un protocolo comun.

## Benchmarks y rendimiento

Evaluacion sobre 325 preguntas USMLE traducidas al tetun, configuracion QLoRA 4 bits:

| Conjunto de evaluacion | Preguntas | Precision |
|---|---:|---:|
| USMLE Step 1 (tetun) | 94 | 43,62 % |
| USMLE Step 2 (tetun) | 109 | 45,87 % |
| USMLE Step 3 (tetun) | 122 | 48,36 % |
| Media macro entre steps | 325 | 45,95 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con carga en 4 bits y max_seq_length=2048 el ejemplo del autor esta pensado para GPUs de consumo, pero no se especifica una cifra.
- GPU recomendadas: no disponible; el flujo de Unsloth con load_in_4bit sugiere GPUs consumer recientes (familia RTX 30/40) o superiores, sin confirmacion del autor.
- Cabe en GPU consumer: probable segun el ejemplo de 4 bits, sin cifra oficial de VRAM.
- Despliegue: Unsloth + PEFT + Transformers + bitsandbytes (flujo documentado); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye comparaciones con otros adaptadores o modelos de QA medica en tetun ni con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo completo: requiere el base unsloth/gemma-4-E4B-it (o google/gemma-4-E4B-it) y dependencias compatibles de Unsloth, Transformers y PEFT; pueden ser necesarias APIs actualizadas de modelo/procesador multimodal segun versiones.
- Precision limitada: 45,95 % de media macro en USMLE traducido implica un riesgo alto de respuestas incorrectas en contexto clinico; no debe usarse como herramienta diagnostica ni de decision medica.
- Riesgo de alucinacion en terminologia medica y dosis, agravado por la traduccion automatica del corpus con Gemini 2.5 Flash.
- Sesgos potenciales derivados de la traduccion automatica y de la revision limitada a 100 documentos por profesionales nativos.
- Cobertura linguistica restringida a tetun e ingles; el rendimiento en otras lenguas no esta documentado.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, el uso queda sujeto a los terminos del modelo base Gemma.
- Longitud de contexto no documentada; el ejemplo de uso limita a 2048 tokens.
- El ejemplo de inferencia es ilustrativo y debe probarse en el entorno de produccion previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labadain/Labadain-MedQA-QLoRA-Gemma-4-E4B-it-Tetun
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Dataset Flashcards: https://huggingface.co/datasets/labadain/Labadain-MedQA-MedAlpaca-Medical-Flashcards-English-Tetun
- Dataset WikiDoc Patient Information: https://huggingface.co/datasets/labadain/Labadain-MedQA-MeadAlpaca-WikiDoc-Patient-Information-English-Tetun
- Dataset USMLE Step 1 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-1-English-Tetun
- Dataset USMLE Step 2 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-2-English-Tetun
- Dataset USMLE Step 3 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-3-English-Tetun
- Referencia arXiv indicada en los tags: arxiv:2611.00935 (no verificada en la informacion disponible)
