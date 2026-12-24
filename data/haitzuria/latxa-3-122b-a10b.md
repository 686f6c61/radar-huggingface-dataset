# haitzuria/Latxa-3-122B-A10B

## Resumen
Latxa 3 122B-A10B es un modelo instructivo multimodal (texto e imagen) adaptado al euskera por HiTZ Research Center y el grupo IXA de la Universidad del País Vasco (UPV/EHU), construido mediante ajuste fino sobre Qwen/Qwen3.5-122B-A10B. Se trata del modelo en euskera de mayor tamaño de la familia Latxa hasta la fecha, con 122.000 millones de parámetros totales y aproximadamente 10.000 millones activos por token gracias a su arquitectura Mixture-of-Experts.

El modelo sigue instrucciones, mantiene conversaciones en euskera, comprende imágenes y razona antes de responder mediante un modo de pensamiento (etiquetas think) que es el único soportado. Su contexto de 262.144 tokens lo sitúa en la gama alta para tareas de documentos largos y conversaciones multi-turno. La adaptación sigue la metodología de Sainz et al. (2025) y está financiada por el proyecto Ikergaitu del Gobierno Vasco.

La relevancia actual reside en que las lenguas de bajos recursos como el euskera reciben mucha menos atención que el inglés, y los modelos entrenados mayoritariamente en inglés rinden mal en ellas. Latxa 3 reduce esa brecha y se distribuye bajo licencia Apache 2.0, en pesos BF16 de precisión completa (unos 245 GB) y con una versión FP8 que reduce a la mitad los requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (256 expertos, 8 enrutados + 1 compartido por token), multimodal vision-language |
| Parametros totales | 122.562.817.776 (~122B) |
| Parametros activos | ~10B |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16 (pesos completos, ~245 GB) y FP8 (version aparte HiTZ/Latxa-3-122B-A10B-FP8) |
| Idiomas soportados | Euskera (eu) como foco; ingles (en) y otros idiomas del modelo base retenidos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
Latxa 3 emplea una arquitectura Mixture-of-Experts con 256 expertos, de los cuales 8 se enrutan más 1 compartido por token, sobre un transformer multimodal capaz de procesar texto e imagen. El modelo base es Qwen3.5-122B-A10B y el ajuste fino se realiza siguiendo la metodología descrita por Sainz et al. (2025), empleando el corpus HiTZ/latxa-corpus-v2 como dataset de adaptación. El número de tokens de entrenamiento y la composición detallada del dataset no están disponibles en la información proporcionada.

El modelo soporta únicamente el modo de razonamiento (thinking mode), por lo que genera etiquetas think antes de la respuesta final. No se detalla en la información disponible si hubo fases de RLHF, DPO u otras técnicas de alineamiento durante el ajuste, ni innovaciones técnicas adicionales más allá de la propia arquitectura MoE heredada del modelo base.

## Capacidades
- Generación de texto instructivo y conversacional en euskera, con comprensión de imágenes.
- Razonamiento explícito antes de responder mediante modo de pensamiento (etiquetas think), único modo soportado.
- Comprensión de imágenes (pipeline image-text-to-text, visión-lenguaje).
- Soporte de tool calling / function calling, con parser de llamadas a herramientas qwen3_coder en vLLM.
- Soporte de agentes y razonamiento multi-paso mediante reasoning parser qwen3.
- Capacidades multilingües que retienen el inglés y otros idiomas del modelo base, aunque el euskera es el foco.
- Traducción euskera-inglés y euskera-español evaluada en FLORES y ALIA DocMT.
- Respuestas validadas por benchmarks específicos de euskera (proficiencia, lectura, normas batua, exámenes, trivia, conocimientos culturales locales y globales).

## Casos de uso
- Atención al cliente en euskera: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historiales largos de cliente y documentación de referencia sin truncar.
- Traducción euskera-inglés y euskera-español en pipelines de CI/CD o servicios de localización, apoyándose en sus capacidades multilingües y en los resultados de FLORES y ALIA DocMT.
- Procesamiento de documentos extensos: su ventana de 262.144 tokens permite resumir, extraer información y responder preguntas sobre contratos, informes o normas en euskera sin trocear.
- Descripción y razonamiento sobre imágenes en entornos educativos o administrativos, combinando la entrada de imagen con instrucciones en euskera.
- Agentes automatizados: soporta tool calling y razonamiento multi-paso (parsers qwen3_coder y qwen3 en vLLM), adecuado para automatizar búsquedas, cálculos y llamadas a APIs.
- Generación de contenido cultural y divulgativo en euskera, aprovechando el rendimiento en BertaQA sobre conocimientos culturales locales y globales.
- Evaluación lingüística y educativa: redacción, corrección de normas batua y preparación de exámenes, con base en los resultados en BAT y EusExams v2.

## Benchmarks y rendimiento
Los resultados declarados por el autor (no verificados) son los siguientes:

| Tarea / Dataset | Metrica | Valor |
|---|---|---|
| EusProficiency | Accuracy | 82,4 |
| EusReading | Accuracy | 87,8 |
| BAT (normas batua) | Accuracy | 81,8 |
| EusExams v2 | Accuracy | 84,9 |
| EusTrivia | Accuracy (multiple choice) | 87,8 |
| EusTrivia | Accuracy (open, LLM judge) | 63,5 |
| MMLU-Pro-eus | Accuracy (multiple choice) | 77,2 |
| MMLU-Pro-eus | Accuracy (open, LLM judge) | 68,5 |
| BertaQA - Local, multiple choice, euskera | Accuracy | 85,8 |
| BertaQA - Local, multiple choice, ingles | Accuracy | 83,6 |
| BertaQA - Local, open-ended, euskera | Accuracy | 60,3 |
| BertaQA - Local, open-ended, ingles | Accuracy | 51,1 |
| BertaQA - Global, multiple choice, euskera | Accuracy | 94,4 |
| BertaQA - Global, multiple choice, ingles | Accuracy | 93,3 |
| BertaQA - Global, open-ended, euskera | Accuracy | 77,2 |
| BertaQA - Global, open-ended, ingles | Accuracy | 78,5 |
| FLORES | chrF eu-en | 61,4 |
| FLORES | chrF en-eu | 60,2 |
| FLORES | chrF eu-es | 51,1 |
| FLORES | chrF es-eu | 54,5 |
| ALIA DocMT | chrF eu-en | 67,3 |
| ALIA DocMT | chrF en-eu | 65,6 |
| ALIA DocMT | chrF eu-es | 73,6 |
| ALIA DocMT | chrF es-eu | 73,4 |

No se han publicado en la información disponible resultados comparativos directos con otros modelos en una misma tabla; los datos anteriores son los declarados por el autor para Latxa-3-122B-A10B.

## Requisitos de hardware
- VRAM para BF16: los pesos completos ocupan aproximadamente 245 GB; necesita al menos 4 GPUs de 80 GB (por ejemplo, 4×H100 o 4×A100 80GB).
- VRAM para FP8: la versión FP8 necesita aproximadamente la mitad de memoria y funciona en 2×A100 80GB o en una única H200.
- Capacidad en GPU de consumo: no cabe en GPU de consumo (RTX 4090, 24 GB) ni con cuantizaciones disponibles en la información proporcionada.
- Despliegue recomendado: vLLM con tensor-parallel-size 4, enable-expert-parallel, max-model-len 262144, gpu-memory-utilization 0.95, enable-auto-tool-choice, tool-call-parser qwen3_coder y reasoning-parser qwen3.
- Otras opciones de despliegue (llama.cpp, Ollama, TGI): no disponibles en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No hay comparativas directas publicadas en la información disponible. Como referencia del linaje y alternativas de la misma categoría:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Latxa-3-122B-A10B | 122B totales / ~10B activos | 262.144 | Apache 2.0 | Hugging Face (BF16 y FP8) |
| Qwen/Qwen3.5-122B-A10B (base) | 122B totales / ~10B activos | no disponible | no disponible | Hugging Face |
| Modelos Latxa anteriores | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento cuantitativo frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias
- El modelo soporta únicamente el modo de pensamiento (etiquetas think); no se ofrece modo directo sin razonamiento.
- Riesgo de alucinación: los resultados en tareas abiertas evaluadas por juez LLM caen respecto a opción múltiple (por ejemplo, EusTrivia 87,8 en opción múltiple frente a 63,5 en abierto), lo que indica mayor fragilidad en generación libre.
- Sesgos conocidos: no se detallan sesgos específicos en la información proporcionada; al estar adaptado sobre un modelo base entrenado mayoritariamente en inglés, persisten los sesgos heredados de dicho modelo.
- Limitación de idioma: el foco es el euskera; otros idiomas se retienen pero no son el objetivo del ajuste, por lo que su rendimiento puede degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen y del dataset latxa-corpus-v2.
- Caveat para producción: los benchmarks declarados no están verificados (verified: false) y no se han publicado comparativas directas.
- Requisitos de memoria elevados: BF16 necesita al menos 4 GPUs de 80 GB; la versión FP8 reduce esto a 2×A100 80GB o 1×H200.
- Los campos no especificados (tokens de entrenamiento, dataset exacto, proceso de alineamiento) no están disponibles en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/haitzuria/Latxa-3-122B-A10B
- Versión FP8: https://huggingface.co/HiTZ/Latxa-3-122B-A10B-FP8
- Modelo base Qwen3.5-122B-A10B: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Demo y sitio del proyecto: https://latxa.hitz.eus
- Paper de metodología Sainz et al. (2025): https://aclanthology.org/2025.emnlp-main.1484/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Contacto: hitz@ehu.eus
