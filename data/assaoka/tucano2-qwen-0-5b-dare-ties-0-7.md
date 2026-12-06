# Assaoka/Tucano2-qwen-0.5B-DARE-Ties-0.7

## Resumen

Tucano2-qwen-0.5B-DARE-Ties-0.7 es un modelo de lenguaje pequeno (SLM) en portugues de Brasil, obtenido mediante la fusion de cinco especialistas de dominio derivados de la familia Tucano2 sobre la base Qwen3 de 0,5B parametros. Lo desarrolla Assaoka como parte del articulo "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging" presentado en ENIAC 2026, y su proposito es unificar en un unico checkpoint tareas de analisis de sentimiento y clasificacion de emociones en portugues que normalmente requeririan cinco modelos separados.

El modelo resuelve el problema de la multiplicacion de especialistas: en lugar de desplegar cinco SLM independientes (uno por dataset), la fusion DARE-TIES con densidad 0,7 combina los pesos de los cinco modelos padres en un solo artefacto de 490.799.104 parametros. Esto reduce costes de inferencia y mantenimiento, y permite abordar multiples tareas de clasificacion con un unico endpoint compatible con text-generation-inference.

Es relevante ahora porque demuestra que la fusion de modelos (model merging) es una alternativa practica al entrenamiento multi-tarea conjunto en el ambito de los SLM en portugues: el modelo reporta resultados en cinco benchmarks (ReLi-SA, BRIGHTER, Sentiments-FinBERT-PT-BR, Financial Phrasebank PT-BR y GoEmotions PT-BR) con licencia Apache 2.0, lo que facilita su adopcion comercial y su reproduccion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fusion de pesos mediante DARE-TIES |
| Parametros totales | 490.799.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion de pesos, no de un entrenamiento desde cero. Parte de cinco especialistas Tucano2-qwen-0.5B (FinBERT, ReLiSA, Brighter, Phrasebank y GoEmotions), cada uno afinado sobre un dataset concreto de sentimiento o emociones en portugues, y los combina con la tecnica DARE-TIES implementada en mergekit. La densidad de poda se fija en 0,7 y todos los especialistas reciben el mismo peso de 0,20. DARE elimina deltas redundantes antes de la fusion y TIES resuelve los conflictos de signo entre los parametros de los modelos padres.

La base subyacente es Qwen3 de 0,5B parametros, un transformer decoder-only. Los datos de entrenamiento indirectos son los cinco corpus usados por los especialistas: ReLi-SA (resenas de libros), BRIGHTER ptbr (6 emociones multi-etiqueta), Sentiments-FinBERT-PT-BR (noticias financieras), Financial Phrasebank PT-BR y GoEmotions PT-BR (28 emociones, con un 50% de split aleatorio de entrenamiento). No se detalla en la informacion disponible el numero de tokens de preentrenamiento de la base ni si hubo RLHF o DPO en los especialistas.

La innovacion tecnica principal es la ablacion de densidad de poda: este checkpoint corresponde a densidad 0,7 dentro de un barrido experimental mas amplio del articulo ENIAC 2026, y se compara contra un baseline zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y contra un baseline multi-tarea conjunto (Joint SFT). La evaluacion se realizo con decodificacion guiada mediante vLLM y Pydantic.

## Capacidades

- Generacion de texto en portugues de Brasil sobre la base Qwen3 de 0,5B.
- Clasificacion de sentimiento en dominios de resenas, finanzas y texto general.
- Clasificacion de emociones multi-etiqueta (BRIGHTER, 6 categorias; GoEmotions, 28 categorias).
- Salida estructurada mediante decodificacion guiada (vLLM + Pydantic) para forzar esquemas de clasificacion.
- Capacidad conversacional heredada de la base instruct (tag conversacional en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modelo esta orientado a clasificacion.
- Capacidades multilingues: limitadas al portugues (PT-BR) segun la model card.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Analisis de sentimiento de resenas de productos o libros: el modelo puede clasificar resenas en positivo, negativo o neutro aprovechando el especialista ReLiSA fusionado, con la ventaja de no necesitar un modelo distinto por dominio.
- Monitorizacion de sentimiento financiero: clasificacion de noticias y comunicados economicos en portugues usando el conocimiento de FinBERT y Financial Phrasebank, adecuado para paneles de riesgo de medios.
- Moderacion de comunidades y redes sociales: deteccion de emociones en comentarios de usuarios (GoEmotions, 28 categorias) para priorizar revision humana o activar respuestas automaticas.
- Analisis de experiencia de cliente: clasificacion multi-etiqueta de emociones en encuestas abiertas y tickets de soporte, con un unico endpoint en lugar de cinco especialistas.
- Investigacion academica en PLN portugues: reproduccion de la ablacion DARE-TIES y comparacion contra baselines zero-shot y multi-tarea, gracias a la licencia Apache 2.0 y a los pesos publicos.
- Clasificacion por lotes en pipelines de datos: al ser un modelo de 0,5B, permite procesar grandes volumenes de texto portugues con coste de GPU bajo, integrable en flujos ETL o de anotacion automatica.
- Enrutamiento previo en sistemas RAG o de atencion al cliente: usar la salida de sentimiento o emocion como señal para decidir la respuesta o escalado, con latencia baja por el tamano reducido del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (Macro F1, no verificados de forma independiente):

| Dataset / tarea | Metrica | Tucano2-qwen-0.5B-DARE-Ties-0.7 |
|---|---|---|
| ReLi-SA (sentimiento) | Macro F1 | 46,27 |
| BRIGHTER ptbr (emociones) | Macro F1 | 38,00 |
| Sentiments-FinBERT-PT-BR (sentimiento) | Macro F1 | 56,96 |
| Financial Phrasebank PT-BR (sentimiento) | Macro F1 | 62,56 |
| GoEmotions PT-BR (emociones) | Macro F1 | 22,75 |

La model card menciona ademas una comparacion completa contra el baseline zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y el baseline Joint SFT, con filas de media no ponderada y media normalizada min-max, pero los valores completos de esa tabla no estan disponibles en la informacion proporcionada. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los 490,8M parametros, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: en torno a 0,5 GB; en 4 bits: en torno a 0,3 GB (estimacion a partir del numero de parametros; no se publican GGUF oficiales).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100 o H100 para despliegues por lotes de alto throughput.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers, vLLM (usado por el autor con decodificacion guiada), text-generation-inference (el repo es endpoints_compatible). No se confirma soporte de llama.cpp u Ollama al no haber pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Tucano2-qwen-0.5B-DARE-Ties-0.7 | 490,8M | no disponible | Fusion DARE-TIES de 5 especialistas PT-BR | Apache 2.0 |
| Polygl0t/Tucano2-qwen-0.5B-Instruct | ~0,5B | no disponible | Base instruct zero-shot en portugues | no disponible en la informacion |
| Baseline Joint (SFT multi-tarea) | ~0,5B | no disponible | Entrenamiento conjunto sobre los 5 datasets | no disponible en la informacion |
| Especialistas individuales Tucano2-qwen-0.5B (FinBERT, ReLiSA, Brighter, Phrasebank, GoEmotions) | ~0,5B cada uno | no disponible | Un modelo por tarea | Apache 2.0 (segun repositorio del autor) |

La comparacion cuantitativa contra el baseline zero-shot y el Joint SFT esta referenciada en la model card, pero los valores completos no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en portugues de Brasil; su rendimiento fuera de ese idioma no esta documentado y probablemente sea deficiente.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (campo "verified": false).
- El Macro F1 en GoEmotions PT-BR (22,75) y en BRIGHTER (38,00) es bajo, lo que sugiere dificultades con clasificaciones de emociones finas o multi-etiqueta.
- Al ser una fusion de pesos, puede heredar sesgos de los cinco especialistas y de la base Qwen3; no se documenta una evaluacion de sesgos.
- Riesgo de alucinacion en generacion libre: el modelo esta pensado para clasificacion con decodificacion guiada, no como asistente conversacional general.
- No se especifica la longitud de contexto soportada, lo que limita su uso en documentos largos sin validacion previa.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (por ejemplo, GoEmotions y Financial Phrasebank) antes de un despliegue productivo.
- El autor mantiene los pesos publicos al menos un ano tras la finalizacion de la tesis (diciembre de 2026); no hay garantia de disponibilidad a largo plazo mas alla de ese periodo.
- No se publican pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que puede complicar el despliegue en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-DARE-Ties-0.7
- Articulo ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del articulo: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face "United Experts": https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo padre FinBERT: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-FinBERT
- Modelo padre ReLiSA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-ReLiSA
- Modelo padre Brighter: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Brighter
- Modelo padre Phrasebank: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Phrasebank
- Modelo padre GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Dataset ReLi-SA: https://github.com/ruanchaves/reli
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset Financial Phrasebank PT-BR: https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
- Baseline zero-shot: https://huggingface.co/Polygl0t/Tucano2-qwen-0.5B-Instruct
