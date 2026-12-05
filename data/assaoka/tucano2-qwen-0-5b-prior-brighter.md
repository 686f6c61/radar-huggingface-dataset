# Assaoka/Tucano2-qwen-0.5B-Prior-Brighter

## Resumen

Tucano2-qwen-0.5B-Prior-Brighter es un modelo de lenguaje pequeno (SLM) de 490,8 millones de parametros, desarrollado por Assaoka, especializado en analisis de sentimiento y clasificacion de emociones en portugues de Brasil. Se construye mediante la fusion TIES-Merging de cuatro especialistas fuera de dominio (FinBERT, ReLiSA, Phrasebank y GoEmotions), todos ellos derivados de Qwen3-0.5B, seguida de un ajuste fino supervisado (SFT) sobre el conjunto BRIGHTER de categorias emocionales.

El modelo forma parte del trabajo de investigacion "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging", presentado en ENIAC 2026, y explora el uso de la fusion de modelos como inicializacion previa fuera de dominio antes del ajuste fino. Resuelve el problema de obtener un unico modelo compacto capaz de abordar multiples tareas de clasificacion afectiva en portugues sin multiplicar el coste de despliegue.

Su relevancia radica en su tamano reducido, su licencia Apache 2.0 y su capacidad de ejecutarse en hardware modesto, lo que lo hace atractivo para entornos de produccion con restricciones de recursos. La arquitectura subyacente es Qwen3, un transformer decoder-only, con un contexto que no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 490.799.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.5B y se construye en dos fases. Primero se realiza una fusion TIES-Merging de cuatro especialistas entrenados fuera de dominio: FinBERT (sentimiento financiero), ReLiSA (resenas de libros), Phrasebank (sentimiento financiero traducido) y GoEmotions (28 emociones). La fusion emplea `weight = 0.25` y `density = 0.50`. Posteriormente, el modelo fusionado se somete a un ajuste fino supervisado (SFT) sobre el conjunto BRIGHTER (ptbr), que contiene seis categorias emocionales multi-etiqueta.

El objetivo experimental es evaluar si la fusion de especialistas fuera de dominio sirve como inicializacion previa (prior) que mejore la transferencia hacia una tarea concreta. Los datos de entrenamiento incluyen ReLi-SA, BRIGHTER, Sentiments-FinBERT-PT-BR, Financial Phrasebank PT-BR y GoEmotions PT-BR (con un 50 % de split aleatorio de entrenamiento). No se especifica el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realizo con decodificacion guiada mediante vLLM y Pydantic.

## Capacidades

- Clasificacion de sentimiento en portugues (positivo, negativo, neutro) en dominios financiero y de resenas.
- Clasificacion de emociones multi-etiqueta (BRIGHTER: seis categorias; GoEmotions: 28 emociones).
- Generacion de texto conversacional heredada de la base Qwen3-0.5B.
- Soporte de decodificacion guiada para forzar salidas estructuradas en tareas de clasificacion.
- Capacidades multilingues limitadas al portugues de Brasil.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni modo thinking.

## Casos de uso

- Moderacion de comentarios en redes sociales: el modelo puede clasificar emociones multi-etiqueta en publicaciones en portugues, permitiendo filtrar contenido toxico o de riesgo con un coste computacional minimo.
- Analisis de sentimiento de resenas de productos: entrenado parcialmente con ReLi-SA, puede etiquetar resenas de libros y productos similares para sistemas de reputacion o recomendacion.
- Monitorizacion de sentimiento financiero: su especialista FinBERT y Phrasebank lo capacitan para procesar noticias y comunicados financieros en PT-BR y detectar polaridad positiva o negativa.
- Analisis de opinion en encuestas abiertas: clasificacion de respuestas de clientes en categorias emocionales para priorizar casos en atencion al cliente.
- Enriquecimiento de datasets de investigacion: etiquetado automatico de grandes volumenes de texto portugues para estudios de opinion publica o ciencias sociales.
- Despliegue en dispositivos con recursos limitados: con 490 millones de parametros, puede ejecutarse en CPU o GPU consumer para tareas de clasificacion en tiempo real dentro de pipelines de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index y en la model card. Las metricas de Macro F1 se comparan con el baseline zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y con el baseline Joint (SFT multi-tarea):

| Dataset / tarea | Metrica | Modelo | Baseline | Joint |
|---|---|---|---|---|
| ReLi-SA (sentimiento) | Macro F1 | 43,46 | 30,66 | 59,51 |
| ReLi-SA | Micro F1 | 63,35 | 37,07 | 74,51 |
| ReLi-SA | Accuracy | 63,35 | 37,07 | 74,51 |
| ReLi-SA | Hamming Loss | 0,3665 | 0,6293 | 0,2549 |
| BRIGHTER (emociones) | Macro F1 | 43,35 | no disponible | no disponible |
| BRIGHTER | Micro F1 | 60,99 | no disponible | no disponible |
| Sentiments-FinBERT-PT-BR | Macro F1 | 71,04 | no disponible | no disponible |
| Financial Phrasebank PT-BR | Macro F1 | 69,41 | no disponible | no disponible |
| GoEmotions PT-BR | Macro F1 | 16,08 | no disponible | no disponible |

Fuente: ENIAC 2026 — United Experts (https://sol.sbc.org.br/index.php/eniac/article/view/47030).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en precision fp16/bf16 (490,8 M de parametros); el repo ocupa 1,0 GB.
- Cabe en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) y puede ejecutarse en CPU.
- GPU recomendadas para produccion: T4, L4, A10G o superiores para mayor throughput; A100/H100 no son necesarias.
- Opciones de despliegue: transformers, vLLM (usado por el autor para decodificacion guiada), text-generation-inference (el modelo esta etiquetado como compatible con endpoints), llama.cpp/Ollama si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 ReLi-SA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-Prior-Brighter | 490,8 M | no disponible | 43,46 | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct (baseline) | ~500 M | no disponible | 30,66 | no disponible | Hugging Face |
| Baseline Joint (SFT multi-tarea) | ~500 M | no disponible | 59,51 | no disponible | Hugging Face (coleccion del autor) |

El modelo supera al baseline zero-shot en ReLi-SA pero queda por debajo del baseline Joint multi-tarea, lo que sugiere que la inicializacion por fusion fuera de dominio no compensa completamente el entrenamiento conjunto multi-tarea en esta configuracion.

## Limitaciones y advertencias

- El rendimiento en GoEmotions PT-BR es bajo (Macro F1 de 16,08), lo que limita su uso fiable en clasificacion fina de 28 emociones.
- El modelo esta especializado en portugues de Brasil; no se garantiza un rendimiento adecuado en otros idiomas o variantes del portugues.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- Riesgo de alucinacion en tareas generativas, ya que la base es un modelo de generacion de texto; para clasificacion se recomienda usar decodificacion guiada.
- No se documentan sesgos especificos, pero los datasets de origen (resenas, noticias financieras, redes sociales) pueden introducir sesgos de dominio y de anotacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento y de los modelos padre.
- El modelo se conserva publicamente al menos un ano tras la finalizacion de la tesis (diciembre de 2026), sin garantia de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Prior-Brighter
- Paper ENIAC 2026: https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face: https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo padre FinBERT: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-FinBERT
- Modelo padre ReLiSA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-ReLiSA
- Modelo padre Phrasebank: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Phrasebank
- Modelo padre GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Dataset ReLi-SA: https://github.com/ruanchaves/reli
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset Financial Phrasebank PT-BR: https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
