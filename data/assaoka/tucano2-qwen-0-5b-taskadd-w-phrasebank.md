# Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-Phrasebank

## Resumen

Tucano2-qwen-0.5B-TaskAdd-W-Phrasebank es un modelo de lenguaje pequeno (SLM) de 0,5 mil millones de parametros, ajustado para analisis de sentimiento y clasificacion de emociones en portugues de Brasil. Lo desarrolla Assaoka como parte del paper "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging", presentado en ENIAC 2026. El modelo parte de la familia Tucano2 (basada en Qwen3-0.5B) y se construye mediante un pipeline iterativo de adicion de tareas que combina TIES merging con ajuste fino supervisado (SFT).

El checkpoint que nos ocupa es el paso 4 del pipeline, con pesos balanceados: se aplica un TIES merge que asigna el 50% del peso al checkpoint anterior (TaskAdd-W-ReLiSA) y el 25% a cada uno de los dos checkpoints previos, seguido de un SFT sobre Financial Phrasebank PT-BR. El resultado es un unico modelo capaz de cubrir cinco tareas de clasificacion de sentimiento y emocion sin multiplicar el coste de inferencia.

Su relevancia practica reside en la eficiencia: con menos de 500 millones de parametros y licencia Apache 2.0, ofrece un rendimiento competitivo frente a un baseline zero-shot y a un baseline multi-tarea conjunto, lo que lo hace atractivo para despliegues en produccion con recursos limitados o en entornos de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, Tucano2) |
| Parametros totales | 490.799.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, concretamente la variante Tucano2 de 0,5B parametros, adaptada al portugues. Sobre esa base se aplica un pipeline de adicion iterativa de tareas: en cada paso se combinan checkpoints especializados mediante TIES merging (que resuelve conflictos de signo entre pesos y reduce interferencia entre tareas) y posteriormente se realiza un ajuste fino supervisado sobre el nuevo conjunto de datos.

En este checkpoint concreto, el TIES merge asigna 0,50 de peso a TaskAdd-W-ReLiSA y 0,25 a cada uno de los dos checkpoints anteriores (GoEmotions y TaskAdd-Brighter), y despues se ejecuta SFT sobre Financial Phrasebank PT-BR. Los datos de entrenamiento provienen de GoEmotions PT-BR (50% del split de entrenamiento, 28 emociones), BRIGHTER ptbr (6 emociones multi-etiqueta), ReLi-SA (resenas de libros) y Financial Phrasebank PT-BR. La evaluacion se realizo con decodificacion guiada mediante vLLM y Pydantic para forzar salidas estructuradas validas.

## Capacidades

- Generacion de texto y clasificacion de sentimiento en portugues de Brasil.
- Clasificacion de emociones multi-etiqueta (28 emociones en GoEmotions, 6 en BRIGHTER).
- Analisis de sentimiento financiero (Financial Phrasebank PT-BR).
- Analisis de sentimiento en resenas de libros (ReLi-SA).
- Salidas estructuradas mediante decodificacion guiada (compatible con vLLM y validacion Pydantic).
- Capacidad conversacional heredada de la base instruct (Tucano2-qwen-0.5B-Instruct).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al portugues (PT-BR) segun la model card.

## Casos de uso

- Moderacion de comunidades y redes sociales: clasificacion de comentarios en portugues en las 28 categorias emocionales de GoEmotions, util para priorizar revision humana o activar respuestas automaticas ante contenido negativo.
- Analisis de sentimiento de resenas de productos o libros: el modelo esta entrenado sobre ReLi-SA y puede etiquetar resenas con polaridad y emociones asociadas, integrable en pipelines de analitica de opinion.
- Monitorizacion de sentimiento financiero: con el ajuste sobre Financial Phrasebank PT-BR, puede procesar noticias y comunicados economicos en portugues para alimentar indicadores de mercado.
- Enrutamiento de tickets de atencion al cliente: clasificacion automatica de la emocion del usuario (frustracion, satisfaccion, neutralidad) para derivar el caso al equipo adecuado.
- Etiquetado a gran escala de corpus en portugues: su tamano reducido permite procesar millones de documentos con coste bajo, generando datasets etiquetados para entrenar modelos mayores.
- Despliegue en entornos con recursos limitados: al caber en CPU y GPUs de consumo, puede ejecutarse en dispositivos edge o en contenedores sin GPU para tareas de clasificacion en tiempo real.
- Investigacion en model merging: sirve como referencia reproducible del pipeline Task-Addition para estudiar tecnicas de TIES merging y su efecto en retencion multi-tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre cinco conjuntos de evaluacion en portugues, comparados con el baseline zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y un baseline multi-tarea conjunto (Joint):

| Dataset / tarea | Metrica | Modelo | Baseline | Joint |
|---|---|---|---|---|
| ReLi-SA (sentimiento) | Macro F1 | 48,90 | 30,66 | 59,51 |
| ReLi-SA | Micro F1 | 72,60 | 37,07 | 74,51 |
| ReLi-SA | Accuracy | 72,60 | 37,07 | 74,51 |
| ReLi-SA | Hamming Loss | 0,2740 | 0,6293 | 0,2549 |
| BRIGHTER ptbr (emocion) | Macro F1 | 42,05 | 33,47 | 40,83 |
| BRIGHTER ptbr | Micro F1 | 58,24 | 38,07 | 59,14 |
| BRIGHTER ptbr | Accuracy | 42,41 | 24,66 | 49,60 |
| BRIGHTER ptbr | Hamming Loss | 0,1310 | 0,2731 | 0,1174 |
| FinBERT-PT-BR (sentimiento) | Macro F1 | 78,35 | 54,77 | no disponible |
| FinBERT-PT-BR | Micro F1 | 78,22 | 66,30 | no disponible |
| FinBERT-PT-BR | Accuracy | 78,22 | no disponible | no disponible |
| FinBERT-PT-BR | Hamming Loss | 0,2178 | no disponible | no disponible |
| Financial Phrasebank PT-BR (sentimiento) | Macro F1 | 86,36 | no disponible | no disponible |
| GoEmotions PT-BR (emocion) | Macro F1 | 23,27 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 (490M parametros); en torno a 0,5 GB en cuantizacion de 8 bits y 0,3 GB en 4 bits (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona correctamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (libreria nativa), vLLM (usado por el autor con decodificacion guiada), TGI (tag text-generation-inference presente en el repo). llama.cpp y Ollama no estan confirmados por el autor.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 ReLi-SA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-TaskAdd-W-Phrasebank | 490,8 M | no disponible | 48,90 | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct (baseline zero-shot) | 0,5 B | no disponible | 30,66 | no disponible | Hugging Face |
| Baseline Joint multi-tarea (SFT conjunto) | 0,5 B | no disponible | 59,51 | no disponible | Referencia del paper |
| BERTimbau-base (referencia de clasificacion en portugues) | 110 M | 512 tokens | no disponible | no disponible | Hugging Face |

El modelo supera claramente al baseline zero-shot en las cinco tareas, aunque queda por debajo del baseline Joint en ReLi-SA y BRIGHTER. Su ventaja frente a alternativas como BERTimbau radica en la cobertura multi-tarea con un unico checkpoint y en la capacidad de generar salidas estructuradas mediante decodificacion guiada.

## Limitaciones y advertencias

- Resultados de benchmarks no verificados: los valores del model-index estan declarados por el autor y no han sido validados de forma independiente.
- Rendimiento inferior al baseline Joint en tareas de emocion y resenas (ReLi-SA y BRIGHTER), lo que sugiere cierta perdida de rendimiento por interferencia entre tareas en el merging.
- Macro F1 bajo en GoEmotions PT-BR (23,27) y en BRIGHTER (42,05), lo que limita su uso en escenarios con clases poco representadas o muy desbalanceadas.
- Idioma limitado al portugues de Brasil; no se garantiza un comportamiento correcto en portugues europeo ni en otros idiomas.
- Longitud de contexto no documentada: puede no ser adecuada para documentos largos sin truncado previo.
- Riesgo de alucinacion inherente a los modelos generativos, aunque mitigado en parte por la decodificacion guiada con vLLM y Pydantic.
- Sesgos potenciales heredados de los datasets de origen (GoEmotions, BRIGHTER, ReLi-SA y Financial Phrasebank), no analizados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento subyacentes.
- El modelo esta disenado para clasificacion, no como asistente general; su uso como chatbot conversacional puede dar resultados pobres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-Phrasebank
- Paper ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del paper: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face del proyecto: https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo base GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Modelo base TaskAdd-Brighter: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-Brighter
- Modelo base TaskAdd-W-ReLiSA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-ReLiSA
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Repositorio ReLi: https://github.com/ruanchaves/reli
- Dataset Financial Phrasebank PT-BR: https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
