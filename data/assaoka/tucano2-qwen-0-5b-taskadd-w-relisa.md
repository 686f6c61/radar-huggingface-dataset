# Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-ReLiSA

## Resumen

Tucano2-qwen-0.5B-TaskAdd-W-ReLiSA es un modelo de lenguaje pequeno (SLM) de 490.799.104 parametros, desarrollado por Assaoka, especializado en analisis de sentimiento y clasificacion de emociones en portugues de Brasil. Se construye sobre la arquitectura Qwen3 y forma parte del trabajo presentado en el paper ENIAC 2026 "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging". El modelo es el tercer paso de un pipeline iterativo de adicion de tareas que combina fusion de modelos mediante TIES merging con ajuste fino supervisado (SFT) sobre el conjunto ReLi-SA.

La relevancia del modelo reside en su enfoque metodologico: demuestra que es posible construir un unico modelo multitarea competitivo para sentiment analysis y emotion classification en portugues mediante la fusion de checkpoints especializados, en lugar de entrenar un modelo conjunto desde cero. Con solo 0,5B de parametros, el modelo logra resultados notables en tareas dentro de dominio, superando ampliamente la linea base zero-shot en ReLi-SA (70,29% frente a 30,66% de Macro F1) y manteniendo un rendimiento competitivo en BRIGHTER.

El modelo esta disenado para generacion de texto con capacidades de clasificacion guiada mediante decodificacion restringida (Guided Decoding con vLLM y Pydantic). Su licencia Apache 2.0 y su reducido tamano lo hacen adecuado para despliegues con recursos limitados, aunque su rendimiento fuera de dominio en tareas financieras es significativamente inferior al de un modelo entrenado de forma conjunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 490.799.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 1.0 GB |
| Pipeline | text-generation |
| Libreria | transformers |
| Tarea principal | Clasificacion de sentimiento y emociones (via generacion guiada) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only de 0,5B de parametros. Se construye mediante un pipeline iterativo de adicion de tareas en tres pasos: parte de un checkpoint especializado en GoEmotions (Assaoka/Tucano2-qwen-0.5B-GoEmotions), se fusiona con TIES merging (con pesos de 0,50 para cada checkpoint padre) con un checkpoint especializado en BRIGHTER (Assaoka/Tucano2-qwen-0.5B-TaskAdd-Brighter), y finalmente se somete a un ajuste fino supervisado (SFT) sobre el conjunto ReLi-SA (resenas de libros).

Los datos de entrenamiento incluyen GoEmotions PT-BR (50% del split de entrenamiento aleatorio, 28 emociones), BRIGHTER ptbr (6 emociones multi-etiqueta) y ReLi-SA (resenas de libros). La innovacion tecnica principal es el uso de TIES merging para combinar checkpoints especializados en lugar de entrenar un modelo multitarea desde cero, lo que permite preservar el conocimiento de tareas previas mientras se anade una nueva. La evaluacion se realiza con decodificacion guiada mediante vLLM y Pydantic, lo que restringe la salida del modelo a las etiquetas validas de cada tarea.

## Capacidades

- Clasificacion de sentimiento en portugues (positivo, negativo, neutro) sobre resenas de libros y textos financieros.
- Clasificacion de emociones multi-etiqueta (28 emociones en GoEmotions, 6 en BRIGHTER).
- Generacion de texto condicionada a etiquetas mediante decodificacion guiada.
- Capacidad de operar como modelo multitarea unico para sentimiento y emociones sin necesidad de multiples modelos especializados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al portugues (PT-BR).
- Capacidades especiales: decodificacion restringida via vLLM + Pydantic para garantizar salidas validas en tareas de clasificacion.

## Casos de uso

- Analisis de sentimiento en resenas de libros: el modelo puede clasificar resenas de productos editoriales en positivo, negativo o neutro, aprovechando su ajuste especifico sobre ReLi-SA y su capacidad para manejar textos largos de resenas.
- Moderacion de contenido y deteccion de emociones en redes sociales: gracias a su entrenamiento en GoEmotions PT-BR, puede identificar 28 emociones distintas en comentarios de usuarios, util para sistemas de moderacion o analisis de comunidad.
- Analisis de sentimiento en el dominio financiero: aunque su rendimiento es limitado en este dominio (17,86% Macro F1 en FinBERT-PT-BR), puede usarse como primera capa de filtrado en pipelines de analisis de noticias financieras en portugues, combinado con modelos especializados.
- Clasificacion de emociones en encuestas de satisfaccion: el modelo puede procesar respuestas abiertas de clientes en portugues y clasificarlas en categorias emocionales, facilitando el analisis a escala de feedback cualitativo.
- Investigacion academica en PLN para portugues: el modelo sirve como baseline reproducible para experimentos de fusion de modelos y adicion de tareas, con licencia Apache 2.0 que permite su uso y modificacion.
- Despliegue en entornos con recursos limitados: con solo 0,5B de parametros y 1 GB de pesos, puede ejecutarse en GPUs de consumo o incluso en CPU para tareas de clasificacion por lotes, ideal para prototipos y aplicaciones edge.
- Generacion de datos etiquetados: el modelo puede usarse para pre-etiquetar grandes volumenes de texto en portugues con sentimiento y emociones, reduciendo el coste de anotacion manual en proyectos de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card), evaluados con Guided Decoding via vLLM + Pydantic. Se comparan con la linea base zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y el baseline Joint multi-task SFT.

| Dataset / Tarea | Metrica | Modelo | Baseline | Joint |
|---|---|---|---|---|
| ReLi-SA | Macro F1 | 70,29% | 30,66% | 59,51% |
| ReLi-SA | Micro F1 | 80,57% | 37,07% | 74,51% |
| ReLi-SA | Accuracy | 80,57% | 37,07% | 74,51% |
| ReLi-SA | Hamming Loss | 0,1943 | 0,6293 | 0,2549 |
| BRIGHTER | Macro F1 | 40,88% | 33,47% | 40,83% |
| BRIGHTER | Micro F1 | 59,16% | 38,07% | 59,14% |
| BRIGHTER | Accuracy | 51,37% | 24,66% | 49,60% |
| BRIGHTER | Hamming Loss | 0,1106 | 0,2731 | 0,1174 |
| FinBERT-PT-BR | Macro F1 | 17,86% | 54,77% | 85,91% |
| FinBERT-PT-BR | Micro F1 | 28,71% | 66,34% | 86,14% |
| FinBERT-PT-BR | Accuracy | 28,71% | 66,34% | 86,14% |
| FinBERT-PT-BR | Hamming Loss | 0,7129 | 0,3366 | 0,1386 |
| Financial-Phrasebank | Macro F1 | 25,33% | 38,14% | 82,18% |
| Financial-Phrasebank | Micro F1 | 59,24% | 39,32% | 83,69% |
| Financial-Phrasebank | Accuracy | 59,24% | 39,32% | 83,69% |
| Financial-Phrasebank | Hamming Loss | 0,4076 | 0,6068 | 0,1631 |
| GoEmotions | Macro F1 | 21,93% | 7,59% | 29,99% |
| GoEmotions | Micro F1 | 33,00% | 10,31% | 41,84 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en precision FP16 (0,5B parametros), y menos de 1 GB en cuantizacion de 8 bits o 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3050, etc.) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: vLLM (recomendado por el autor para Guided Decoding con Pydantic), transformers, llama.cpp, Ollama, TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de 0,5B, se espera un throughput alto en GPUs modernas, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 ReLi-SA | Macro F1 BRIGHTER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-TaskAdd-W-ReLiSA | 490,8M | no disponible | 70,29% | 40,88% | Apache 2.0 | Hugging Face |
| Tucano2-qwen-0.5B-Instruct (baseline) | 490,8M (aprox.) | no disponible | 30,66% | 33,47% | no disponible | Hugging Face |
| Joint multi-task SFT (baseline) | 490,8M (aprox.) | no disponible | 59,51% | 40,83% | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (SLM para portugues) en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy limitado fuera de dominio: en tareas financieras (FinBERT-PT-BR y Financial-Phrasebank), el modelo obtiene resultados significativamente inferiores al baseline Joint (17,86% y 25,33% de Macro F1 frente a 85,91% y 82,18%), lo que indica un grave olvido catastrofico en dominios no vistos durante el ajuste.
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion proporcionada, pero al entrenarse sobre datos de redes sociales y resenas, puede heredar sesgos presentes en esos corpus.
- Riesgo de alucinacion: aunque el modelo se usa con decodificacion guiada para restringir salidas, en generacion libre puede producir texto incoherente o incorrecto, especialmente fuera de las tareas para las que fue ajustado.
- Limitaciones de contexto: no se ha especificado la longitud de contexto en la informacion disponible; se recomienda precaucion con textos muy largos.
- Limitaciones de idioma: el modelo esta entrenado exclusivamente en portugues de Brasil; su rendimiento en otros idiomas o variantes del portugues no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos de los datasets de entrenamiento (GoEmotions, BRIGHTER, ReLi-SA) para cumplimiento normativo.
- Caveat para produccion: el modelo es un checkpoint experimental de un pipeline de investigacion (ENIAC 2026); no se han publicado datos de robustez, latencia o throughput en produccion, por lo que se recomienda validacion exhaustiva antes de desplegarlo en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-ReLiSA
- Paper ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face: https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo base 1: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Modelo base 2: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-Brighter
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset ReLi-SA: https://github.com/ruanchaves/reli
- Baseline zero-shot: https://huggingface.co/Polygl0t/Tucano2-qwen-0.5B-Instruct
