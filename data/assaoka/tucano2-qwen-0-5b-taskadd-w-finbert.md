# Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-FinBERT

## Resumen

Tucano2-qwen-0.5B-TaskAdd-W-FinBERT es un modelo de lenguaje pequeno (SLM) de 490.799.104 parametros, derivado de la familia Qwen3 y especializado en analisis de sentimiento y clasificacion de emociones en portugues de Brasil. Lo desarrolla el autor independiente Assaoka como parte de una linea de investigacion sobre fusion de modelos (model merging) aplicada a tareas multiples de PLN en portugues, en el marco del articulo "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging" presentado en ENIAC 2026.

El modelo es el quinto paso de un pipeline iterativo de adicion de tareas (Task-Addition) que combina mediante TIES merging cuatro checkpoints previos —GoEmotions, Brighter, ReLiSA y Phrasebank— con un ajuste fino supervisado (SFT) final sobre el corpus financiero FinBERT-PT-BR. El resultado es un unico checkpoint capaz de cubrir cinco benchmarks distintos de sentimiento y emocion, algo relevante porque evita mantener cinco modelos separados en produccion y demuestra que la fusion de pesos puede preservar capacidades multi-tarea en modelos de menos de 500 millones de parametros.

Su interes practico radica en la eficiencia: cabe en cualquier GPU consumer, se sirve con vLLM o transformers y ofrece un rendimiento en la tarea financiera (86,78 de Macro F1 en Sentiments-FinBERT-PT-BR) que supera ampliamente al baseline zero-shot. Es, por tanto, una pieza util para pipelines de analisis de sentimiento en portugues con requisitos de coste y latencia bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajustado para clasificacion via generacion guiada |
| Parametros totales | 490.799.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en BF16/FP16; no se listan GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Tucano2-qwen-0.5B, un decoder-only transformer de la familia Qwen3 con aproximadamente 490 millones de parametros, adaptado al portugues. Sobre esa base se aplica un pipeline iterativo de adicion de tareas: cada paso fusiona el checkpoint acumulado con un nuevo modelo especializado mediante TIES merging (trim, elect sign y merge), una tecnica que reduce interferencia entre pesos al resolver conflictos de signo y descartar parametros de baja magnitud. En este paso concreto, el reparto de pesos es 0,50 para el checkpoint TaskAdd-W-Phrasebank y 0,50/3 para los tres checkpoints anteriores (GoEmotions, Brighter y ReLiSA), seguido de un SFT sobre FinBERT-PT-BR.

Los datos de entrenamiento provienen de cinco corpus en portugues: ReLi-SA (resenas de libros), BRIGHTER ptbr (6 emociones multi-etiqueta), Sentiments-FinBERT-PT-BR (noticias financieras), Financial Phrasebank PT-BR (traduccion al portugues) y GoEmotions PT-BR (28 emociones, con un 50% del split de entrenamiento muestreado aleatoriamente). No se especifica el numero total de tokens ni si hubo RLHF o DPO; el ajuste es supervisado. La evaluacion se realizo con decodificacion guiada mediante vLLM y Pydantic, forzando la salida a las etiquetas validas de cada tarea.

## Capacidades

- Clasificacion de sentimiento en portugues (positivo, negativo, neutral) en dominios general, de resenas y financiero.
- Clasificacion de emociones multi-etiqueta: 6 categorias en BRIGHTER y 28 en GoEmotions PT-BR.
- Generacion de texto conversacional en portugues, heredada de la base instructiva Tucano2-qwen-0.5B.
- Salida estructurada mediante decodificacion guiada (restriccion a un conjunto cerrado de etiquetas con vLLM y Pydantic).
- Capacidad multi-tarea en un unico checkpoint: cubre cinco benchmarks distintos sin cambiar de modelo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el modelo esta orientado a clasificacion, no a razonamiento complejo.
- Capacidades multilingues: limitadas al portugues de Brasil segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Analisis de sentimiento financiero: el modelo alcanza 86,78 de Macro F1 en Sentiments-FinBERT-PT-BR y 79,41 en Financial Phrasebank PT-BR, por lo que es adecuado para monitorizar noticias economicas y comunicados de resultados en portugues y clasificar su tono a escala.
- Moderacion de comunidades y redes sociales: con 28 emociones en GoEmotions PT-BR puede etiquetar comentarios de usuarios para detectar toxicidad o frustracion, aunque su Macro F1 en esta tarea (24,01) exige umbrales conservadores y revision humana.
- Analisis de resenas de productos o libros: el checkpoint ReLi-SA le permite clasificar resenas largas por polaridad; util para dashboards de reputacion en comercio electronico brasileño.
- Enrutamiento de tickets de soporte: clasificar el tono emocional de una consulta entrante (enfado, satisfaccion, neutralidad) para priorizar casos y derivarlos al equipo adecuado, con un coste de inferencia minimo al caber en una sola GPU consumer.
- Investigacion academica sobre model merging: sirve como referencia reproducible para estudiar como la fusion TIES preserva o degrada tareas al acumular especializaciones, comparandolo con el baseline zero-shot y el SFT conjunto.
- Despliegue en entornos con recursos limitados: al tener 490 millones de parametros, puede ejecutarse en CPU o en GPUs de gama baja para procesar lotes grandes de textos portugueses sin depender de APIs externas.
- Preetiquetado para anotacion humana: generar etiquetas preliminares de sentimiento y emocion que los anotadores revisan, reduciendo el coste de construir corpus en portugues.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), con decodificacion guiada via vLLM y Pydantic. Se comparan con el baseline zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y el SFT multi-tarea conjunto (Joint).

| Dataset / tarea | Metrica | Modelo | Baseline | Joint |
|---|---|---|---|---|
| ReLi-SA (sentimiento) | Macro F1 | 47,84 | 30,66 | no disponible |
| ReLi-SA (sentimiento) | Micro F1 | 66,12 | 37,07 | no disponible |
| ReLi-SA (sentimiento) | Accuracy | 66,12 | 37,07 | no disponible |
| ReLi-SA (sentimiento) | Hamming Loss | 0,3388 | no disponible | no disponible |
| BRIGHTER ptbr (emocion) | Macro F1 | 42,34 | no disponible | no disponible |
| Sentiments-FinBERT-PT-BR (sentimiento) | Macro F1 | 86,78 | no disponible | no disponible |
| Financial Phrasebank PT-BR (sentimiento) | Macro F1 | 79,41 | no disponible | no disponible |
| GoEmotions PT-BR (emocion) | Macro F1 | 24,01 | no disponible | no disponible |

La model card indica que la tabla completa incluye media no ponderada y media normalizada min-max sobre las cinco tareas, pero los valores del baseline y del Joint para la mayoria de filas no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en BF16/FP16 (490 millones de parametros); en torno a 0,5 GB con cuantizacion de 8 bits y 0,25-0,3 GB en 4 bits, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas pero validas para servir lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria nativa), vLLM (usado por el autor para la evaluacion con decodificacion guiada), text-generation-inference (el repo es compatible con endpoints) y llama.cpp/Ollama si se generan pesos GGUF, aunque no se ofrecen de serie.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en GPU y viable en CPU para lotes moderados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-TaskAdd-W-FinBERT | 490,8 M | no disponible | Multi-tarea por TIES merging + SFT | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct (baseline) | ~490 M | no disponible | Instructivo zero-shot en portugues | no disponible | Hugging Face |
| Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-Phrasebank (checkpoint previo) | ~490 M | no disponible | Fusion previa del pipeline | Apache 2.0 | Hugging Face |
| Assaoka/Tucano2-qwen-0.5B-GoEmotions (checkpoint previo) | ~490 M | no disponible | Especializado en 28 emociones | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la misma familia porque no se dispone de datos de benchmarks de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en GoEmotions PT-BR es bajo (24,01 de Macro F1), por lo que la clasificacion fina de 28 emociones no es fiable para produccion sin revision.
- El modelo solo soporta portugues de Brasil; cualquier uso en otros idiomas producira resultados degradados.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo verified: false en el model-index).
- Riesgo de alucinacion en generacion libre: al ser un modelo de 0,5 B, las respuestas conversacionales fuera de las tareas de clasificacion pueden ser imprecisas; conviene restringir la salida con decodificacion guiada.
- La evaluacion se realizo con Guided Decoding; sin esa restriccion los resultados pueden diferir notablemente.
- Sesgos: no se documentan analisis de sesgo; los corpus de origen (resenas, noticias financieras, redes sociales) pueden introducir sesgos de dominio y de registro linguistico.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; se recomienda citar el paper de ENIAC 2026.
- Retencion: el autor garantiza el alojamiento publico durante al menos un ano tras la finalizacion de la tesis (diciembre de 2026), sin compromiso mas alla.
- No se publican cuantizaciones oficiales ni datos de contexto maximo, lo que dificulta planificar despliegues con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-FinBERT
- Paper ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del paper: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face "United Experts": https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Checkpoint previo GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Checkpoint previo Brighter: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-Brighter
- Checkpoint previo ReLiSA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-ReLiSA
- Checkpoint previo Phrasebank: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-Phrasebank
- Dataset ReLi-SA: https://github.com/ruanchaves/reli
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset Financial Phrasebank PT-BR: https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
