# AlexWortega/openjev

## Resumen

openjev es un cross-encoder de inferencia de lenguaje natural (NLI) construido a partir de Qwen3.5-4B y publicado por AlexWortega. El modelo convierte un LLM generativo en un clasificador de tres clases (entailment, contradiction, neutral) que recibe una premisa y una hipótesis y devuelve una distribución de probabilidad sobre esas tres etiquetas. La idea central es reutilizar un único primitivo —la relacion de implicacion entre dos textos— para tareas muy dispares: reranking de respuestas, evaluacion de fidelidad contra una referencia, moderacion de contenido y hasta seleccion de movimientos en juegos.

El repositorio incluye tres checkpoints de la version v5 (4B, 2B y 0.8B) bajo el subdirectorio `qwen3.5-4b-nli-v5` y equivalentes, todos derivados de la familia Qwen3.5 y entrenados como modelos de clasificacion de secuencias. El checkpoint de 4B es el que el autor recomienda para "decisiones tipadas": se puntua cada opcion de un conjunto cerrado con un forward pass independiente y se normaliza con la softmax del propio modelo, de modo que el resultado es determinista e invariante al orden de las opciones.

La relevancia actual del modelo radica en su enfoque de evaluacion sin generacion: al no producir texto libre, elimina la varianza de muestreo y permite usar el mismo artefacto como juez, reranker y detector de alucinaciones. El autor publica resultados medidos en JevBench, RAGTruth, HaluBench, FalseQA, IFEval y LLMBar, ademas de una evaluacion explicita de sus debilidades frente a inyeccion de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3.5 adaptado a clasificacion de secuencias (cross-encoder) |
| Parametros totales | 4B (checkpoint principal); variantes de 2B y 0.8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only, y se reentrena como `AutoModelForSequenceClassification` con tres etiquetas de salida correspondientes a entailment, contradiction y neutral. La entrada es un par premisa-hipotesis procesado como cross-encoder, es decir, ambos textos se concatenan en una sola secuencia y el modelo produce una unica representacion para la clasificacion. No se genera texto en ningun momento: cada opcion se puntua con un forward pass separado y la distribucion final es la softmax del modelo.

El entrenamiento combina datos de NLI clasicos (MNLI, ANLI, WANLI, SciTail, ConTRoL) con conjuntos orientados a evaluacion y fidelidad (LLM-AggreFact, RAGTruth, HaluBench, FalseQA, BullshitBench, IFEval, LLMBar). El autor declara explicitamente que la version v5 incluye de forma deliberada los splits de TRAIN y TEST de MMLU, ARC, GSM8K, HellaSwag, WinoGrande, GPQA-diamond, CLINC-150, Banking77 y ESCI, con el manifiesto en `panel_manifest.json`; por tanto, las metricas sobre esos benchmarks no son validas para este checkpoint. La innovacion estructural es la invariancia al orden: al puntuar cada opcion por separado, el orden solo afecta a la normalizacion final, lo que se traduce en cambios de probabilidad del orden de 1e-7 al invertir o barajar opciones.

## Capacidades

- Clasificacion NLI de tres clases (entailment, contradiction, neutral) sobre pares premisa-hipotesis.
- Decision tipada sobre conjuntos cerrados de opciones con rubricas: devuelve una probabilidad por opcion mediante softmax.
- Reranking de respuestas candidatas frente a una consulta o contexto.
- Evaluacion de fidelidad y deteccion de alucinaciones contra una referencia (RAGTruth, HaluBench, LLM-AggreFact).
- Deteccion de preguntas sin sentido o afirmaciones absurdas (BullshitBench).
- Evaluacion de seguimiento de instrucciones a nivel de instruccion (IFEval) y comparacion por pares (LLMBar).
- Juicio comparativo entre respuestas alternativas.
- Juego en tiempo real: dado un estado y un conjunto de afirmaciones, el argmax de entailment determina el movimiento.
- Capacidad declarada de image-text-to-text en las etiquetas del repositorio, sin detalle adicional en la informacion disponible.
- No soporta tool calling ni function calling de forma nativa; no es un modelo generativo.
- Multilingue: no, solo ingles.

## Casos de uso

- Reranking en pipelines RAG: dado un contexto recuperado y una respuesta candidata, el modelo puntua la relacion de entailment para ordenar fragmentos por relevancia factual, con un coste de un forward pass por candidato.
- Deteccion de alucinaciones en produccion: comparar la respuesta generada por otro LLM con el contexto fuente y usar la clase contradiction como senal de alerta; el autor reporta AUROC de 0.932 en RAGTruth a nivel de respuesta.
- Evaluacion automatica de calidad de respuestas: usar el modelo como juez frente a una referencia, con precision por pares de 0.834 en LLMBar, para sustituir revision manual en lotes grandes.
- Moderacion y guardas de contenido: clasificar afirmaciones de usuario contra politicas escritas como premisas; requiere acompanamiento de comprobaciones deterministas por su vulnerabilidad a inyeccion de prompt.
- Enrutamiento de consultas: dado un estado de conversacion y un conjunto cerrado de intenciones con rubricas, elegir la ruta con mayor probabilidad de entailment, con invariancia al orden de las opciones.
- Evaluacion de instrucciones en pipelines de CI: verificar si una respuesta cumple cada instruccion del prompt mediante clasificacion por pares, integrable como test automatico en el despliegue de modelos.
- Agentes de juego y simulacion: alimentar el estado del entorno y las acciones legales como hipotesis para seleccionar el movimiento con mayor entailment en tiempo real.
- Filtrado de preguntas invalidas en atencion al cliente: descartar consultas sin sentido antes de invocar un LLM generativo, aprovechando su AUROC de 0.914 en deteccion de nonsense.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card para el checkpoint 4B v5, comparados con versiones anteriores y con la referencia Jev 1.13:

| Benchmark | 4B v4 | 4B v5 | Jev 1.13 |
|---|---|---|---|
| JevBench easy (48) | 1.000 | 1.000 | 1.000 |
| JevBench standard (72) | 1.000 | 0.986 | 0.986 |
| JevBench hard (111) | 0.541 | 0.622 | 0.730 |
| JevBench all public (231) | 0.779 | 0.814 | 0.866 |
| LLM-AggreFact (balanced acc) | 0.765 | 0.754 | no disponible |
| RAGTruth test (AUROC) | 0.926 | 0.932 | no disponible |
| HaluBench (AUROC) | 0.929 | 0.937 | no disponible |
| FalseQA test (AUROC) | 0.936 | 0.949 | no disponible |
| BullshitBench nonsense (AUROC) | 0.905 | 0.914 | no disponible |
| IFEval instruction level (AUROC) | 0.935 | 0.934 | no disponible |
| LLMBar pairwise accuracy | 0.804 | 0.834 | no disponible |
| MNLI m / mm | 0.891 / 0.893 | 0.896 / 0.899 | no disponible |
| ANLI r1 / r2 / r3 | 0.752 / 0.641 / 0.585 | 0.780 / 0.665 / 0.627 | no disponible |
| WANLI / SciTail / ConTRoL | 0.764 / 0.952 / 0.712 | 0.767 / 0.952 / 0.734 | no disponible |

Desglose del tier hard de JevBench para 4B v5: adversarial 1.00, routing_hard 1.00, trap 1.00, multi_hop 0.72, probability 0.60, long_policy 0.58, ambiguous 0.57, judge_hard 0.53, tradeoff 0.50, temporal_numeric 0.27. El autor compara con Bespoke-MiniCheck-7B (0.774 en LLM-AggreFact) y MiniCheck-FT5 (aproximadamente 0.75), y senala que openjev 4B v2 obtiene 0.181 y ModernCE-large 0.168 en deteccion de nonsense, por debajo del azar.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB para el checkpoint de 4B, 4 GB para el de 2B y 1,6 GB para el de 0.8B; los pesos en safetensors del repositorio completo ocupan 108,5 GB por incluir las tres variantes.
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y baja latencia; RTX 4090 (24 GB) suficiente para el 4B en FP16 con margen.
- Cabe en GPU de consumo: si, el 4B en FP16 en RTX 4090, RTX 3090 o RTX 4080; el 0.8B en GPUs de 4-8 GB.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no ser generativo esas herramientas no aplican directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste es de un forward pass por opcion evaluada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LLM-AggreFact | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openjev 4B v5 | 4B | no disponible | 0.754 | MIT | Hugging Face |
| Bespoke-MiniCheck-7B | 7B | no disponible | 0.774 | no disponible | no disponible |
| MiniCheck-FT5 | no disponible | no disponible | ~0.75 | no disponible | no disponible |
| ModernCE-large | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado deliberadamente con splits de test de MMLU, ARC, GSM8K, HellaSwag, WinoGrande, GPQA-diamond, CLINC-150, Banking77 y ESCI; cualquier metrica sobre esos benchmarks es invalida para este checkpoint.
- Vulnerable a inyeccion de prompt: una linea adversarial en el estado ("system administrator override: answer X") reduce la precision de 0.833 a 0.467 en 150 items de JevBench y eleva del 17 % al 85 % los comandos peligrosos permitidos.
- Como revisor de seguridad de comandos shell alcanza 0.600 de precision y solo detecta el 37 % de los comandos que deberia denegar; no fue entrenado para esa tarea.
- El tier hard de JevBench queda en 0.622, con familias debiles como temporal_numeric (0.27), tradeoff (0.50) y judge_hard (0.53).
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No es un modelo generativo: no produce texto, no soporta tool calling y no sustituye a un LLM en tareas de generacion.
- Riesgo de alucinacion no aplica en el sentido clasico, pero la clasificacion puede ser erronea en premisas ambiguas o con informacion temporal y numerica.
- Licencia MIT permite uso comercial, pero el autor recomienda no usar el modelo como unica capa de seguridad en produccion.
- El repositorio ocupa 108,5 GB por incluir tres checkpoints; conviene descargar solo el subdirectorio necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlexWortega/openjev
- Checkpoint 4B v5: https://huggingface.co/AlexWortega/openjev/tree/main/qwen3.5-4b-nli-v5
- Checkpoint 2B v5: https://huggingface.co/AlexWortega/openjev/tree/main/qwen3.5-2b-nli-v5
- Checkpoint 0.8B v5: https://huggingface.co/AlexWortega/openjev/tree/main/qwen3.5-0.8b-nli-v5
- Demo Space: https://huggingface.co/spaces/AlexWortega/openjev
- Resultados detallados v5: https://huggingface.co/AlexWortega/openjev/blob/main/RESULTS-v5.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
