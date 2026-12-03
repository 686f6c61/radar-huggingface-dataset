# Assaoka/Tucano2-qwen-0.5B-TaskAdd-E-FinBERT

## Resumen

Tucano2-qwen-0.5B-TaskAdd-E-FinBERT es un modelo de lenguaje pequeno (SLM) de 490.799.104 parametros, resultado de un proceso de fusion de modelos (model merging) sobre la familia Tucano2 basada en Qwen3. Lo desarrolla el autor independiente Assaoka como parte del trabajo presentado en el paper "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging" para la conferencia ENIAC 2026. El modelo resuelve un problema concreto: obtener un unico checkpoint capaz de realizar multiples tareas de analisis de sentimiento y clasificacion de emociones en portugues de Brasil sin necesidad de desplegar un modelo distinto por tarea.

Tecnicamente es el paso 5 (Step 5, Equal Weights) de un pipeline iterativo de adicion de tareas. Se construye mediante una fusion TIES uniforme (peso 0,25 por checkpoint) de los cuatro checkpoints precedentes de la cadena, seguida de un ajuste fino supervisado (SFT) sobre el dataset FinBERT-PT-BR. El resultado es un modelo de generacion de texto con capacidad de clasificacion guiada (guided decoding) para sentimiento y emociones, orientado a un unico idioma: portugues.

Su relevancia radica en que demuestra que un modelo de solo 0,5B parametros, mediante merging y SFT, puede cubrir cinco benchmarks de sentimiento y emociones en portugues con un rendimiento competitivo frente a baselines zero-shot y frente a un baseline de SFT conjunto (Joint), con un coste computacional muy bajo y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), generacion de texto con guided decoding para clasificacion |
| Parametros totales | 490.799.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 en su variante de 0,5B parametros y se construye por fusion de modelos. El pipeline es iterativo: cada paso anade una tarea sobre el checkpoint anterior. El paso 5 aplica una fusion TIES uniforme con peso 0,25 sobre cada uno de los cuatro checkpoints padres (GoEmotions, TaskAdd-Brighter, TaskAdd-E-ReLiSA y TaskAdd-E-Phrasebank) y, a continuacion, realiza un ajuste fino supervisado sobre el dataset FinBERT-PT-BR. La relacion de modelo base es de tipo "merge".

Los datos de entrenamiento provienen de cinco fuentes en portugues: ReLi-SA (resenas de libros), BRIGHTER ptbr (6 emociones multi-etiqueta), Sentiments-FinBERT-PT-BR (noticias financieras), Financial Phrasebank PT-BR (traduccion al portugues, via Kaggle) y GoEmotions PT-BR (28 emociones, con un 50% de split de entrenamiento aleatorio). La evaluacion se realizo con decodificacion guiada mediante vLLM y Pydantic, lo que fuerza al modelo a emitir etiquetas validas. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en portugues de Brasil.
- Clasificacion de sentimiento (positivo, negativo, neutro) en dominios general, financiero y de resenas.
- Clasificacion de emociones multi-etiqueta (hasta 28 emociones en GoEmotions PT-BR y 6 en BRIGHTER).
- Clasificacion guiada mediante guided decoding con esquemas Pydantic, integrable en vLLM.
- Capacidad de cubrir multiples tareas de clasificacion en un unico checkpoint gracias a la fusion TIES.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al portugues segun los metadatos del modelo.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Analisis de sentimiento financiero en produccion: el modelo alcanza un Macro F1 de 83,38% en Sentiments-FinBERT-PT-BR y 73,73% en Financial Phrasebank PT-BR, por lo que es adecuado para clasificar noticias y comunicados financieros en portugues dentro de pipelines de monitorizacion de mercado.
- Moderacion de comunidades y redes sociales: con capacidad de clasificar 28 emociones en GoEmotions PT-BR, se puede usar para detectar tono emocional en comentarios de usuarios y priorizar revision humana.
- Analisis de resenas de productos o libros: el rendimiento en ReLi-SA (62,56% de accuracy) permite etiquetar resenas por sentimiento en plataformas de e-commerce o catalogos editoriales.
- Monitorizacion de reputacion de marca: al combinar clasificacion de sentimiento y emociones en un solo modelo, se puede procesar en lote grandes volumenes de menciones en portugues con un coste de inferencia bajo (0,5B parametros).
- Enriquecimiento de datasets para investigacion: sirve como etiquetador automatico de sentimiento y emociones en corpus en portugues, reduciendo el coste de anotacion manual antes de entrenar modelos mayores.
- Despliegue en entornos con recursos limitados: al ser un modelo de 0,5B con licencia Apache 2.0, puede ejecutarse en una sola GPU consumer o incluso en CPU para tareas de clasificacion por lotes, integrandose en servicios de bajo coste.
- Clasificacion multi-tarea en un unico endpoint: evita mantener cinco modelos separados, simplificando la infraestructura y el mantenimiento en equipos pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con decodificacion guiada via vLLM y Pydantic. Se comparan con el baseline zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y el baseline Joint (SFT multi-tarea conjunto).

| Dataset / tarea | Metrica | Modelo | Baseline zero-shot | Joint |
|---|---|---|---|---|
| ReLi-SA | Macro F1 | 43,52% | 30,66% | 59,51% |
| ReLi-SA | Micro F1 | 62,56% | 37,07% | 74,51% |
| ReLi-SA | Accuracy | 62,56% | 37,07% | 74,51% |
| ReLi-SA | Hamming Loss | 0,3744 | 0,6293 | no disponible |
| BRIGHTER (ptbr) | Macro F1 | 42,47% | no disponible | no disponible |
| Sentiments-FinBERT-PT-BR | Macro F1 | 83,38% | no disponible | no disponible |
| Financial Phrasebank PT-BR | Macro F1 | 73,73% | no disponible | no disponible |
| GoEmotions PT-BR | Macro F1 | 25,66% | no disponible | no disponible |

Los datos completos de la tabla comparativa (baseline y Joint para el resto de datasets) no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 490.799.104 parametros, en precision fp16 requiere aproximadamente 1 GB de pesos; en fp32 unos 2 GB. La VRAM total depende del contexto y del motor de inferencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente; se puede ejecutar en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria nativa), vLLM (usado por el autor con guided decoding y Pydantic), TGI (tag text-generation-inference presente), llama.cpp u Ollama si se dispone de pesos en GGUF (no confirmado en la informacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (ReLi-SA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-TaskAdd-E-FinBERT | 490.799.104 | no disponible | 43,52% | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct (baseline zero-shot) | ~0,5B | no disponible | 30,66% | no disponible | Hugging Face |
| Baseline Joint (SFT multi-tarea) | ~0,5B | no disponible | 59,51% | no disponible | no disponible |

El baseline Joint supera al modelo en ReLi-SA, pero el modelo fusionado ofrece un equilibrio entre tareas con menor coste de mantenimiento. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en portugues de Brasil; su rendimiento en otros idiomas no esta garantizado.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false).
- El Macro F1 en GoEmotions PT-BR es bajo (25,66%), lo que limita su uso en clasificacion fina de 28 emociones.
- El rendimiento en ReLi-SA (43,52% Macro F1) es notablemente inferior al baseline Joint (59,51%), lo que sugiere que la fusion TIES no compensa en todas las tareas.
- Riesgo de alucinacion inherente a los modelos generativos; en clasificacion se mitiga con guided decoding, pero no se elimina.
- No se dispone de informacion sobre sesgos demograficos o culturales del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo se mantiene publico al menos 1 ano tras la finalizacion de la tesis (diciembre de 2026), segun la model card.
- No se especifica la longitud de contexto soportada, lo que impide planificar su uso con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-E-FinBERT
- Paper ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del paper: https://doi.org/10.5753/eniac.2026.31064
- Coleccion en Hugging Face: https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo padre 1: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Modelo padre 2: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-Brighter
- Modelo padre 3: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-E-ReLiSA
- Modelo padre 4: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-E-Phrasebank
- Dataset ReLi-SA: https://github.com/ruanchaves/reli
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset Financial Phrasebank PT-BR: https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
