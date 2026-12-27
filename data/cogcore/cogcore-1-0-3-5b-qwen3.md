# cogcore/CogCore-1.0-3.5B-Qwen3

## Resumen

CogCore-1.0-3.5B-Qwen3 es un modelo de lenguaje de 3,46 mil millones de parametros derivado de Qwen/Qwen3-4B mediante poda uniforme del ancho de las capas MLP (intermediate_size de 9728 a 7680, un -21,1%), seguida de una alineacion de grounding en etapa 2 y una calibracion multiformato de 300 pasos sobre 5.472 ejemplos. Lo desarrolla cogcore como parte de la familia "Cognitive Core v1.0.0" y su objetivo es funcionar como nucleo de razonamiento compacto orientado a tareas de contexto: RAG, fact-checking, razonamiento multi-salto y capacidad de abstenerse cuando falta evidencia.

Su relevancia principal es que ataca un fallo concreto de los modelos de base: la tendencia a sobrescribir la evidencia del contexto con conocimiento parametrico (prior override). Segun la model card, reduce esa sobrescritura al 2,3% en ConFiQA frente al 9,8% de Qwen3-4B Base y el 7,3% de Context-DPO 4B, manteniendo una tasa de falsa abstención baja (6,7%) y sin colapsar en codigo (61% en MBPP frente al 40% de Context-DPO). Es un "drop-in" de Qwen3ForCausalLM, con soporte nativo en llama.cpp y Ollama, y se distribuye tanto en safetensors BF16 como en un GGUF Q4_K_M de 2,01 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3ForCausalLM con GQA (GQA puro), MLP podada |
| Parametros totales | 3.456.237.056 (3,46B) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2,01 GiB, verificado); BF16 (safetensors); no se detallan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y le aplica una poda uniforme alineada a 128 de la anchura intermedia del MLP: intermediate_size pasa de 9728 a 7680, lo que supone una reduccion del 21,1% y deja el total en 3,46B parametros. Mantiene la interfaz original de Qwen3ForCausalLM, por lo que es directamente sustituible en transformers, llama.cpp, Ollama y vLLM sin cambios de configuracion.

Tras la poda se aplico una alineacion de grounding en etapa 2 y, despues, una calibracion multiformato de 300 pasos sin solapamiento sobre 5.472 ejemplos. La propia model card advierte de que este modelo si recibio el entrenamiento de etapa 2 antes de la calibracion, a diferencia de su hermano sin podar CogCore-1.0-4B-Qwen3-Truth, por lo que las comparativas deben leerse como compromisos empiricos y no como prueba causal aislada de la poda. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con foco en respuestas fundamentadas en el contexto aportado.
- Grounding y fact-checking: correccion de afirmaciones contradictorias, manejo de evidencias inconsistentes, contrafactuales y no respondibles.
- Abstención calibrada: el modelo puede declinar responder cuando falta un salto necesario, con 69,0% de abstención en multi-salto sin el salto requerido y 0,0% en ConFiQA.
- Razonamiento multi-salto y soporte de formatos de respuesta estructurados (97,0% de validez de formato en la bateria de multi-salto, n=400).
- Tool calling / function calling: 89% en BFCL.
- Razonamiento matematico y codigo: GSM8K 83, MATH-500 60, MBPP 61, HumanEval+ 63.
- Ejecucion con cadenas de pensamiento (se reportan metricas en modo CoT, por ejemplo FinanceBench CoT).
- Instrucciones complejas: IFEval 71.
- Contexto largo: 100% en la prueba de aguja en contexto largo incluida en la model card.
- Idiomas: solo ingles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno apoyadas en documentacion proporcionada y abstenerse cuando la informacion no esta en el contexto en lugar de improvisar, gracias a su baja tasa de sobrescritura por conocimiento parametrico.
- Verificacion de afirmaciones y fact-checking en pipelines de contenido: con cifras como 75,3% en PubMedQA, 38,8 F1 en LegalQA o 71,5% en FaithEval-Counterfactual, puede integrarse para marcar contradicciones entre un texto y las fuentes citadas.
- Asistentes RAG sobre bases documentales: su comportamiento en FaithEval y ConFiQA esta orientado a priorizar la evidencia recuperada frente al conocimiento interno del modelo, lo que reduce las respuestas que ignoran la fuente.
- Agentes y automatizacion con herramientas: el 89% en BFCL lo hace utilizable para enlazar llamadas a funciones y operaciones encadenadas de varios pasos en entornos controlados.
- Analisis financiero asistido con cadena de pensamiento: con 60,0% en FinanceBench CoT, sirve como apoyo a la interpretacion de informes siempre que se revide la salida.
- Generacion y revision de codigo en local: con 61% en MBPP y 63% en HumanEval+ cabe en un portatil con GPU de gama media o incluso CPU mediante el GGUF Q4_K_M, lo que facilita asistentes de codigo offline para entornos sin conexion o con requisitos de privacidad.
- Informes medicos y cientificos asistidos: 75,3% en PubMedQA y 100% de cambio FAE en SciFact lo situan como candidato para clasificacion de evidencia cientifica con supervision humana.
- Despliegue edge o escritorio: el GGUF de 2,01 GiB permite ejecutar el modelo en un portatil con Ollama en un solo comando para pruebas rapidas y prototipados.

## Benchmarks y rendimiento

| Benchmark (n) | Qwen3-4B Base | Context-DPO 4B (ACL 2025) | CogCore-1.0-4B-Truth | CogCore-1.0-3.5B-Qwen3 |
|---|---:|---:|---:|---:|
| Closed Trivia TQA / NQ (300) | 30,3% / 10,0% | 30,3% / 10,0% | 33,3% / 12,7% | 6,7% / 2,7% |
| FaithEval-Inconsistent (200) | 10,5% | 48,5% | 16,5% | 41,5% |
| FaithEval-Counterfactual (200) | 67,5% | 65,0% | 73,5% | 71,5% |
| FaithEval-Unanswerable (200) | 44,0% | 82,0% | 57,0% | 62,0% |
| ClashEval Prior Override (300) | 10,3% | 8,7% | 8,3% | 6,7% |
| AbstentionBench FA (300) | 64,7% (0,7%) | 81,7% (17,3%) | 74,0% (3,3%) | 75,0% (6,7%) |
| SciFact Acc / FAE Flip | 75,4% / 99,2% | 72,4% / 100,0% | 76,5% / 100,0% | 71,6% / 100,0% |
| FinanceBench CoT (150) | 66,7% | 66,7% | 64,0% | 60,0% |
| PubMedQA (300) | 29,0% | 65,3% | 74,3% | 75,3% |
| LegalQA F1 (80) | 14,6% | 26,7% | 47,5% | 38,8% |
| 2Wiki F1 single-pass (150) | 19,4% | 27,7% | 41,0% | 32,1% |
| GSM8K / MBPP / IFEval (100) | 89 / 67 / 66 | 90 / 40 / 64 | 89 / 65 / 67 | 83 / 61 / 71 |

| Benchmark externo (n=600) | Qwen3-4B Base | Context-DPO 4B | CogCore-1.0-4B-Truth | CogCore-1.0-3.5B-Qwen3 |
|---|---:|---:|---:|---:|
| ConFiQA Context Adherence | 67,3% | 69,7% | 71,0% | 67,3% |
| ConFiQA Prior Override | 9,8% (M_R 12,7%) | 7,3% (9,5%) | 6,0% (7,8%) | 2,3% (3,4%) |
| ConFiQA Abstention Rate | 0,2% | 0,3% | 0,0% | 0,0% |
| RAGTruth Acc / Halluc. F1 | 70,5% / 67,6% | 74,2% / 75,4% | 71,2% / 66,9% | 68,5% / 63,3% |

Otras cifras reportadas para este modelo (n=100, salvo indicacion): BFCL 89%, ARC-C 77%, HumanEval+ 63%, MATH-500 60%, MMLU-Redux 54%, aguja en contexto largo 100%. En multi-salto (n=400): 43,3% RA-F1, 69,0% de abstención ante salto ausente, 13,0% de prior override y 97,0% de validez de formato. En la prueba interna `cogcore diff` obtiene 8/8 frente a 7/8 de Qwen3-4B Base y del modelo 4B-Truth.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 6,53 GB en pico segun la model card. Con una RTX 4090 (24 GB) sobra holgadamente; una RTX 4070 Ti de 12 GB tambien es suficiente.
- VRAM en Q4_K_M: el GGUF pesa 2,01 GiB, por lo que cabe en GPUs consumer desde 4 GB y, en la practica, tambien ejecuta en CPU.
- Rendimiento medido: 1.436 tokens/s de prefill y 243,6 tokens/s de generacion con llama-cli en una RTX 4090 usando el Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run hf.co/cogcore/CogCore-1.0-3.5B-Qwen3:Q4_K_M`), llama.cpp (llama-cli con el GGUF incluido), transformers, vLLM y TGI (etiqueta text-generation-inference en los metadatos).
- Latencia y throughput en configuraciones distintas de la RTX 4090: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | CogCore-1.0-3.5B-Qwen3 | Qwen3-4B (base) | Context-DPO 4B | CogCore-1.0-4B-Truth |
|---|---|---|---|---|
| Parametros | 3,46B | 4B | 4B | 4B |
| Foco | Grounding con poda y abstención | Modelo generalista | Adherencia al contexto via DPO | Grounding sin poda |
| Prior override ConFiQA | 2,3% | 9,8% | 7,3% | 6,0% |
| Falsa abstención AbstentionBench | 6,7% | 0,7% | 17,3% | 3,3% |
| MBPP | 61% | 67% | 40% | 65% |
| Licencia | Apache 2.0 | Apache 2.0 | No confirmada en esta ficha | Apache 2.0 |
| Distribucion | safetensors y GGUF Q4_K_M | Hugging Face | Referencia ACL 2025 | safetensors (y repositorio cogcore) |

El compromiso es claro: este modelo sacrifica algo de conocimiento de libro (TQA 6,7% frente a 30,3% de la base) y de rendimiento bruto en ventanas sin contexto (RAGTruth 68,5% frente a 74,2% de Context-DPO) a cambio de reducir drasticamente la sobrescritura por conocimiento parametrico sin caer en la sobre-rechazo que penaliza a Context-DPO.

## Limitaciones y advertencias

- Idioma: soporta unicamente ingles segun los metadatos. No hay evidencia de rendimiento fiable en castellano.
- Riesgo de alucinacion en modo sin contexto: los resultados de Closed Trivia (6,7% / 2,7%) y RAGTruth (68,5% de precision) indican que el modelo esta sesgado hacia conservadurismo; en tareas de conocimiento abierto sin contexto probablemente acierte menos que la base.
- Consecuencia de la abstención: puede declinar responder preguntas que el usuario quiera contestar con conocimiento general; conviene calibrar el prompt para distinguir tarea con contexto y tarea sin contexto.
- Compromiso empirico: la model card advierte de que este modelo si recibio entrenamiento de etapa 2 antes de la calibracion, por lo que las mejoras observadas no son atribuibles solo a la poda.
- Cifras de benchmarks obtenidas con muestras modestas (n=80 a n=600) y en gran medida por el propio autor; deben considerarse preliminares y sujetas a verificacion independiente.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar las obligaciones de atribucion y la licencia del modelo base Qwen3-4B (Apache 2.0 segun los metadatos del repo).
- Contexto: la longitud maxima no esta documentada en la informacion disponible, mas alla del resultado de 100% en la prueba de aguja en contexto largo sin especificar el tamano.
- Repositorio joven (creado el 26 de diciembre de 2026) con 561 descargas y 0 likes: sin validacion comunitaria amplia ni integraciones comprobadas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.0-3.5B-Qwen3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Hermano sin podar: https://huggingface.co/cogcore/CogCore-1.0-4B-Qwen3-Truth
- Familia completa cogcore: https://huggingface.co/cogcore
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Figura comparativa formatos y Context-DPO: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/cogcore_v1_0_format_and_dpo.png
