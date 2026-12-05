# Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-Merge

## Resumen

Tucano2-qwen-0.5B-TaskAdd-W-Merge es un modelo de lenguaje pequeno (SLM) de aproximadamente 490 millones de parametros, desarrollado por Assaoka como parte de un estudio academico presentado en ENIAC 2026. Se trata de un checkpoint resultante de la fusion por TIES-Merging de cinco modelos especializados, todos ellos derivados de la familia Tucano2 basada en Qwen3, y esta orientado especificamente a tareas de analisis de sentimiento y clasificacion de emociones en portugues de Brasil.

El modelo no es un modelo generativo de proposito general, sino un artefacto de investigacion que demuestra como la fusion de modelos (model merging) puede consolidar multiples tareas especializadas en un unico conjunto de pesos sin necesidad de reentrenamiento conjunto. Resuelve el problema de mantener cinco clasificadores de sentimiento y emociones en produccion mediante un solo modelo multi-tarea, reduciendo costes de despliegue e inferencia.

Su relevancia actual radica en que forma parte del estudio "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging", que explora tecnicas de fusion con pesos balanceados e iterativos. La arquitectura subyacente es un transformer decoder-only de la familia Qwen3, con un tamano de contexto no especificado en la informacion disponible, y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 490.799.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es el resultado de un proceso de fusion TIES-Merging aplicado sobre cinco checkpoints especializados: Tucano2-qwen-0.5B-GoEmotions, Tucano2-qwen-0.5B-TaskAdd-Brighter, Tucano2-qwen-0.5B-TaskAdd-W-ReLiSA, Tucano2-qwen-0.5B-TaskAdd-W-Phrasebank y Tucano2-qwen-0.5B-TaskAdd-W-FinBERT. La fusion se realizo en el paso 6 del pipeline "Balanced-Weight Iterative Task-Addition", con una ponderacion de 0.50 para el checkpoint FinBERT y 0.125 para cada uno de los cuatro anteriores, con una densidad de 0.50 en el algoritmo TIES.

Los datos de entrenamiento subyacentes provienen de cinco conjuntos en portugues: ReLi-SA (resenas de libros), BRIGHTER ptbr (6 emociones multi-etiqueta), Sentiments-FinBERT-PT-BR (noticias financieras), Financial Phrasebank PT-BR (Kaggle) y GoEmotions PT-BR (28 emociones, con un 50% de split aleatorio de entrenamiento). No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovacion tecnica principal es el propio metodo de fusion iterativa con pesos balanceados, que permite anadir tareas progresivamente sin degradar las anteriores.

## Capacidades

- Clasificacion de sentimiento en portugues de Brasil (positivo, negativo, neutro) en dominios como resenas de libros, noticias financieras y frases financieras.
- Clasificacion de emociones multi-etiqueta: 6 categorias en BRIGHTER y 28 categorias en GoEmotions PT-BR.
- Generacion de texto basica heredada del modelo base Qwen3, aunque el ajuste esta orientado a clasificacion.
- Inferencia con decodificacion guiada (guided decoding) mediante vLLM y Pydantic, segun la metodologia de evaluacion del autor.
- Capacidad multi-tarea: un unico modelo cubre cinco tareas de clasificacion que originalmente requerian cinco checkpoints separados.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: limitadas al portugues (PT-BR) segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Moderacion de comunidades en portugues: el modelo puede clasificar emociones en comentarios de usuarios (alegria, tristeza, ira, etc.) gracias a su entrenamiento en GoEmotions PT-BR, lo que permite priorizar revisiones humanas en funcion de la intensidad emocional detectada.
- Analisis de sentimiento de resenas de productos o libros: entrenado especificamente en ReLi-SA, puede procesar resenas en portugues para extraer polaridad y alimentar dashboards de reputacion online.
- Monitorizacion de sentimiento financiero: su ajuste sobre Sentiments-FinBERT-PT-BR y Financial Phrasebank PT-BR lo hace adecuado para procesar noticias economicas en portugues y generar senales de sentimiento de mercado.
- Enrutamiento de tickets de soporte: clasificando la emocion del mensaje entrante, el modelo permite derivar casos de frustracion o enfado a agentes especializados, con un coste de inferencia muy bajo por su tamano reducido.
- Investigacion academica en fusion de modelos: sirve como punto de partida reproducible para experimentos de model merging en tareas de NLP en portugues, dado que el pipeline completo esta documentado en el paper ENIAC 2026.
- Preprocesamiento en pipelines de NLP: puede actuar como clasificador ligero en etapas previas a un LLM mayor, etiquetando grandes volumenes de texto en portugues con requisitos minimos de hardware.
- Despliegue en entornos con recursos limitados: al tener menos de 500 millones de parametros, es viable en CPU o GPUs de gama baja para clasificacion por lotes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), evaluados con decodificacion guiada via vLLM y Pydantic:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Analisis de sentimiento | ReLi-SA | Macro F1 | 48.26 |
| Clasificacion de emociones | BRIGHTER (ptbr) | Macro F1 | 42.55 |
| Analisis de sentimiento | Sentiments-FinBERT-PT-BR | Macro F1 | 86.07 |
| Analisis de sentimiento | Financial Phrasebank PT-BR | Macro F1 | 80.87 |
| Clasificacion de emociones | GoEmotions PT-BR | Macro F1 | 24.94 |

No se han publicado en la informacion disponible resultados comparativos con el baseline zero-shot ni con el baseline Joint multi-task SFT, aunque la model card menciona que existen en la tabla completa del paper.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los 490 millones de parametros.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0.5 GB; en 4 bits, en torno a 0.3 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado por el autor para la evaluacion con decodificacion guiada), text-generation-inference (tag presente). Compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-TaskAdd-W-Merge | 490,8 M | no disponible | 5 tareas de clasificacion PT-BR | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct | no disponible | no disponible | Generacion zero-shot (baseline del estudio) | no disponible | Hugging Face |
| Baseline Joint multi-task SFT | no disponible | no disponible | 5 tareas de clasificacion PT-BR | no disponible | Referenciado en el paper |

La comparativa cuantitativa con estos baselines no esta disponible en la informacion proporcionada; la model card remite al paper ENIAC 2026 para la tabla completa.

## Limitaciones y advertencias

- Modelo especializado en clasificacion de sentimiento y emociones en portugues de Brasil; su uso como generador de texto de proposito general no esta validado.
- El rendimiento en GoEmotions PT-BR es bajo (Macro F1 de 24,94), lo que sugiere dificultades con la clasificacion de 28 emociones.
- El rendimiento en ReLi-SA (48,26) y BRIGHTER (42,55) indica margen de mejora considerable en esas tareas.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinacion inherente a los modelos generativos, aunque el uso previsto es clasificacion con decodificacion guiada, lo que mitiga parcialmente este riesgo.
- Sesgos desconocidos: no se documenta analisis de sesgos en la informacion disponible.
- Limitacion idiomatica: entrenado exclusivamente en portugues; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los datasets de origen (especialmente GoEmotions y Financial Phrasebank) para uso comercial en produccion.
- Es un artefacto de investigacion academica; no hay garantias de soporte ni mantenimiento mas alla del compromiso de hosting permanente declarado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-Merge
- Paper ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del paper: https://doi.org/10.5753/eniac.2026.31064
- Coleccion de Hugging Face del estudio: https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo base GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Modelo base Brighter: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-Brighter
- Modelo base ReLiSA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-ReLiSA
- Modelo base Phrasebank: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-Phrasebank
- Modelo base FinBERT: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-FinBERT
- Dataset ReLi-SA: https://github.com/ruanchaves/reli
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
- Dataset Financial Phrasebank PT-BR: https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
