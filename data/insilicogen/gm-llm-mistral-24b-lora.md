# insilicogen/GM-LLM-Mistral-24B-LoRA

## Resumen

GM-LLM (Mistral-24B) es un conjunto de dos adaptadores LoRA publicados por insilicogen que especializan el modelo base Mistral-Small-3.1-24B-Instruct-2503 para la interpretacion de variantes geneticas relacionadas con cancer a partir de literatura cientifica. El proyecto sigue un flujo de dos etapas: primero un ajuste fino (FT) sobre 42.918 pares de pregunta-respuesta extraidos de literatura oncologica, y despues un "retrieval-augmented fine-tuning" (RAFT) sobre 1.438 items que incluyen anotaciones de ClinVar y cinco documentos de contexto.

El modelo resuelve un problema concreto de genomica clinica: dar respuestas fundamentadas en literatura con citas explicitas a los documentos recuperados, en lugar de respuestas genericas. La relevancia practica esta en que el adaptador RAFT se entreno sobre el modelo base ya fusionado con el adaptador FT, por lo que hay que cargarlos en ese orden; el resultado se evalua con jueces LLM (Gemma4 y Claude Sonnet 5.5) sobre un conjunto de 548 items.

Los adaptadores ocupan 0,8 GB en el repositorio y se distribuyen bajo licencia Apache 2.0, aunque el uso queda sujeto tambien a la politica del modelo base. El modelo esta destinado a investigacion y no a decision clinica autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Mistral-Small-3.1-24B-Instruct-2503 (transformer decoder-only, segun modelo base) |
| Parametros totales | No disponible para los adaptadores; modelo base de 24B (no confirmado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como especificacion publicada; entrenamiento con max length 1024 (FT) y 4096 (RAFT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko), ingles (en); salida en coreano |
| Licencia | Apache 2.0 (sujeta a la licencia y politica de uso del modelo base) |
| Formato de pesos | safetensors / PEFT (adaptadores LoRA en subcarpetas `ft_adapter/` y `raft_adapter/`) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA con rango 16, alpha 32 y dropout 0,2, aplicados a las proyecciones de atencion y MLP. El ajuste fino (FT) uso el dataset `insilicogen/llm-mutation-ft-qa` (42.918 QA de literatura oncosanitaria), learning rate 5e-5, 1 epoca y longitud maxima 1024. La segunda etapa (RAFT) uso `insilicogen/llm-mutation-variant-qa` (`raft_train`, 1.438 items), learning rate 5e-5, 6 epocas y longitud maxima 4096, y se entreno sobre el modelo base con el adaptador FT ya fusionado. La revision del modelo base es `68faf511d618ef198fef186659617cfd2eb8e33a`.

La innovacion tecnica es el propio enfoque de especializacion en dos fases combinado con recuperacion: el adaptador RAFT aprende a producir respuestas en formato `<body> … </body> <citation>(Reference: doc_N, …)</citation>` en coreano, citando los cinco documentos de contexto y la anotacion ClinVar incluida en la entrada. No se menciona en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Interpretacion de variantes geneticas relacionadas con cancer fundamentada en literatura.
- Generacion de respuestas con citas estructuradas a documentos recuperados (`doc_N`).
- Integracion de anotaciones ClinVar presentes en la entrada.
- Rudimentos de RAG: el adaptador se entreno para operar con contexto documental recuperado.
- Salida en coreano con el formato especificado por el autor.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en genomica del cancer: cargar los adaptadores en el orden FT y luego RAFT para generar interpretaciones de variantes con citas a la literatura recuperada.
- Evaluacion comparativa de pipelines de RAG: usar el modelo como referencia especializada frente al modelo base en tareas de QA sobre variantes.
- Prototipado de asistentes de apoyo a curadores: presentar al experto una respuesta con citas y anotacion ClinVar para que la revise antes de cualquier decision.
- Estudio de tecnicas RAFT: el par de adaptadores permite aislar la contribucion del ajuste fino frente a la etapa de retrieval-augmented fine-tuning.
- Analisis de sensibilidad a la recuperacion: comparar el rendimiento con documentos oro y con recuperacion BM25 en entornos controlados.
- Generacion de conjuntos de evaluacion: usar el formato de respuesta estructurada para construir y revisar bancos de preguntas de genetica clinica.
- Docencia y formacion en genetica clinica: mostrar ejemplos trazables de respuestas con referencias documentales (siempre con revision experta).

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de 548 items con anotacion ClinVar en la entrada; la metrica de correccion es una puntuacion de juez LLM (correcto 1 / parcial 0,5 / incorrecto 0):

| Metrica | Modelo base | GM-LLM |
|---|---|---|
| Correccion, juez Gemma4 | 0,498 | 0,956 |
| Correccion, juez Claude Sonnet 5.5 | 0,491 | 0,657 |
| Correccion con recuperacion real (BM25, 127 items), juez Gemma4 | — | 0,835 |

No constan resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- Los adaptadores suman 0,8 GB en disco; la RAM/VRAM de inferencia viene determinada por el modelo base de 24B.
- Para el modelo base en bfloat16 se requiere aproximadamente 48-50 GB de VRAM; no esta confirmado en la informacion proporcionada, es una estimacion por el tamano del base.
- No hay datos publicados de latencia ni throughput en la informacion disponible.
- Opciones de despliegue: PEFT + transformers (flujo documentado por el autor con `PeftModel.from_pretrained`, fusion del adaptador FT y carga del adaptador RAFT). No se documentan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GM-LLM (Mistral-24B) LoRA | Base 24B + adaptadores | No disponible | Interpretacion de variantes con RAFT y citas | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Mistral-Small-3.1-24B-Instruct-2503 (base) | 24B | No disponible | Instruccion general, sin especializacion genomica | Apache 2.0 (segun modelo base) | Hugging Face |
| No disponible para otros comparables de genomica clinica en la informacion consultada | No disponible | No disponible | No disponible | No disponible | No disponible |

Los unicos datos cuantitativos de comparacion son las puntuaciones de jueces frente al modelo base (0,498 frente a 0,956 con Gemma4; 0,491 frente a 0,657 con Claude Sonnet 5.5).

## Limitaciones y advertencias

- Uso exclusivamente investigador: no es un dispositivo medico y no debe emplearse para decisiones clinicas autonomas; toda salida requiere revision por personal experto.
- Evaluado principalmente con documentos oro en el contexto; la precision baja con recuperacion real (BM25, 127 items, 0,835 frente a 0,956 en la evaluacion con anotaciones y contexto controlado).
- Las respuestas dependen de la correccion de la anotacion ClinVar introducida en la entrada; anotaciones erroneas se propagan a la salida.
- La evaluacion con distintos jueces muestra una brecha notable (0,956 con Gemma4 frente a 0,657 con Claude Sonnet 5.5), lo que indica sensibilidad al criterio del evaluador.
- La salida es en coreano con un formato especifico; el apego a ese formato puede degradarse fuera del dominio entrenado.
- El adaptador RAFT asume que el adaptador FT esta fusionado previamente; cargar solo RAFT produce un comportamiento no previsto.
- Licencia Apache 2.0 para los adaptadores, pero sujeta a la licencia y politica de uso del modelo base.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el articulo asociado esta en revision (2026).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/insilicogen/GM-LLM-Mistral-24B-LoRA
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Dataset FT: https://huggingface.co/datasets/insilicogen/llm-mutation-ft-qa
- Dataset RAFT: https://huggingface.co/datasets/insilicogen/llm-mutation-variant-qa
- Articulo citado: Cho S. et al., "Domain Specialization of Open-Source Large Language Models for Cancer-Related Genetic Variant Interpretation: Contributions of Individual Training Components", *Diagnostics* (MDPI), 2026, en revision. No se proporciona DOI en la informacion disponible.
