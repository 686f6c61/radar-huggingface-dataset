# labadain/Labadain-MedQA-QLoRA-Gemma-4-E2B-it-Tetun

## Resumen

Labadain-MedQA-QLoRA-Gemma-4-E2B-it-Tetun es un adaptador LoRA (PEFT) para el modelo base Gemma 4 E2B-it, especializado en respuesta a preguntas medicas en tetun, la lengua oficial de Timor-Leste y un recurso linguistico de baja disponibilidad. Lo desarrolla el Labadain Research Center (Dili, Timor-Leste) en colaboracion con INESC TEC (HumaNISE, Porto, Portugal), y resuelve el problema de acceso a informacion medica en una lengua practicamente ausente de los corpus de entrenamiento de los grandes modelos.

El adaptador se entrena mediante QLoRA sobre el checkpoint instruction-tuned de Unsloth, de modo que el repo publicado (0,1 GB) contiene unicamente los pesos del adaptador y la configuracion PEFT, no una copia completa del modelo base. La tarea principal es el question answering medico e instruccional en tetun, con material de origen en ingles traducido automaticamente y revisado ortograficamente.

Su relevancia actual es doble: por un lado, demuestra la viabilidad del ajuste eficiente de parametros para lenguas de bajos recursos; por otro, publica un corpus traducido de 39.077 pares de QA medico y un conjunto de evaluacion USMLE traducido al tetun, lo que facilita la reproducibilidad y la investigacion en transferencia cross-lingue de conocimiento medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B-it), adaptacion QLoRA/PEFT |
| Parametros totales | no disponible (adaptador LoRA; el base es Gemma 4 E2B-it) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (segun el ejemplo de inferencia de la model card) |
| Tipos de cuantizacion | carga en 4 bits (QLoRA) para el modelo base; pesos del adaptador en safetensors |
| Idiomas soportados | tetun (tdt, tet); ingles presente en los recursos de origen |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repo | 0,1 GB |
| Framework de entrenamiento | Unsloth, Transformers, PEFT |
| Modelo base | unsloth/gemma-4-E2B-it (relacion: adapter) |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre Gemma 4 E2B-it, un transformer decoder-only instruction-tuned. El entrenamiento usa QLoRA: el modelo base se carga en forma cuantizada a 4 bits y solo se entrenan los parametros del adaptador, lo que reduce drasticamente los requisitos de memoria. La model card no detalla el rango, alpha ni los modulos objetivo del LoRA; esos datos deben consultarse en el `adapter_config.json` del repositorio.

Los datos de entrenamiento proceden de dos colecciones traducidas del ingles al tetun: el dataset de flashcards medicas (33.135 pares de QA) y el dataset de informacion al paciente basado en WikiDoc (5.942 pares), sumando 39.077 pares. La traduccion se realizo con Gemini 2.5 Flash mediante refinamiento iterativo de prompts y revision ortografica posterior; un estudio independiente de calidad evaluo 100 documentos con profesionales sanitarios nativos en tetun, considerando precision medica y fluidez. No se documenta en la informacion disponible el uso de RLHF o DPO, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional e instruccional en tetun.
- Respuesta a preguntas medicas de estilo USMLE (opcion multiple) y de conocimiento clinico general.
- Seguimiento de instrucciones en formato chat mediante plantilla de conversacion (`chat_template.jinja`).
- Transferencia cross-lingue de conocimiento medico desde el ingles al tetun.
- Inferencia en 4 bits sobre el modelo base, apta para entornos con VRAM limitada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en QA medico en lenguas de bajos recursos: el adaptador sirve como linea base reproducible para experimentos de transferencia cross-lingue, con un corpus y un conjunto de evaluacion publicados.
- Educacion sanitaria en tetun: generacion de explicaciones divulgativas sobre enfermedades o tratamientos (por ejemplo, "Saida mak diabetes?") para materiales formativos dirigidos a poblacion de Timor-Leste.
- Evaluacion de PEFT sobre modelos instruction-tuned: permite medir el impacto de QLoRA en tareas de dominio especifico y en idiomas de bajos recursos frente al modelo base sin ajustar.
- Prototipado de asistentes medicos de bajo coste: al requerir solo un adaptador de 0,1 GB sobre un base cargado en 4 bits, se puede desplegar en hardware modesto para pruebas de concepto.
- Traduccion y adaptacion de material clinico: apoyo en la revision de traducciones de preguntas tipo USMLE y documentacion de pacientes, comparando la salida del modelo con el corpus de referencia.
- Estudio de calidad de traduccion automatica: el modelo y los datasets asociados permiten analizar errores de fluidez y precision medica en tetun generado por LLM.

## Benchmarks y rendimiento

Evaluacion sobre 325 preguntas USMLE traducidas al tetun (configuracion QLoRA 4 bits):

| Conjunto de evaluacion | Preguntas | Precision |
|---|---:|---:|
| USMLE Step 1 (tetun) | 94 | 27,66% |
| USMLE Step 2 (tetun) | 109 | 25,69% |
| USMLE Step 3 (tetun) | 122 | 25,41% |
| Media macro entre pasos | 325 | 26,25% |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos ni metricas adicionales (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con el base cargado en 4 bits y `max_seq_length=2048`, el adaptador anade solo 0,1 GB. Un modelo E2B en 4 bits es compatible con GPU de consumo de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores), aunque la cifra exacta no se documenta.
- GPU recomendadas: no disponible; por el tamano del base, cabria esperar viabilidad en RTX 4090, A100 y H100, pero sin datos publicados de latencia o throughput.
- Despliegue: el ejemplo oficial usa Unsloth (`FastModel`) junto con PEFT y PyTorch; la model card advierte que pueden requerirse APIs actualizadas de modelo/processor multimodal segun las versiones de Unsloth/Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros adaptadores o modelos de QA medico en tetun, ni resultados de modelos alternativos sobre los mismos conjuntos de evaluacion.

## Limitaciones y advertencias

- Precision limitada: la media macro del 26,25% en USMLE traducido esta proxima al azar en preguntas de cuatro opciones, por lo que no es apta para uso clinico real.
- Riesgo elevado de alucinacion en contenido medico: el modelo puede generar afirmaciones plausibles pero incorrectas; requiere validacion por profesionales sanitarios.
- Traduccion automatica del corpus con Gemini 2.5 Flash y revision ortografica, con control de calidad limitado a 100 documentos; pueden persistir errores de fluidez o terminologia medica.
- Contexto corto (2048 tokens en el ejemplo) e idiomas cubiertos unicamente tetun e ingles; el rendimiento fuera de tetun no esta documentado.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni las condiciones heredadas del modelo base Gemma 4 E2B-it.
- Es un adaptador, no un modelo completo: requiere descargar y cargar el base `unsloth/gemma-4-E2B-it` (o `google/gemma-4-E2B-it`) y aplicar la plantilla de chat correcta.
- La model card advierte que el ejemplo de inferencia es ilustrativo y debe probarse en el entorno de ejecucion previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labadain/Labadain-MedQA-QLoRA-Gemma-4-E2B-it-Tetun
- Modelo base (Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it
- Dataset de flashcards medicas: https://huggingface.co/datasets/labadain/Labadain-MedQA-MedAlpaca-Medical-Flashcards-English-Tetun
- Dataset WikiDoc de informacion al paciente: https://huggingface.co/datasets/labadain/Labadain-MedQA-MeadAlpaca-WikiDoc-Patient-Information-English-Tetun
- Evaluacion USMLE Step 1 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-1-English-Tetun
- Evaluacion USMLE Step 2 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-2-English-Tetun
- Evaluacion USMLE Step 3 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-3-English-Tetun
- Paper de referencia (arXiv): 2611.00935
