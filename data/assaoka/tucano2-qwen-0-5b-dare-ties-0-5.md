# Assaoka/Tucano2-qwen-0.5B-DARE-Ties-0.5

## Resumen

Tucano2-qwen-0.5B-DARE-Ties-0.5 es un modelo de lenguaje pequeno (SLM) en portugues de Brasil obtenido mediante fusion de modelos (model merging) a partir de cinco especialistas de sentimiento y emocion, todos ellos derivados de la familia Tucano2 basada en Qwen3-0.5B. Lo desarrolla Assaoka y forma parte del articulo "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging" presentado en ENIAC 2026. El problema que aborda es el coste de mantener cinco cabezas especializadas separadas para distintas tareas de clasificacion de sentimiento y emocion en portugues: en lugar de desplegar cinco modelos, se fusionan en uno solo que conserva capacidades de las cinco tareas.

La tecnica empleada es DARE-TIES con densidad 0.5, aplicada con mergekit sobre cinco checkpoints afinados desde la misma base (Assaoka/Tucano2-qwen-0.5B-*: FinBERT, ReLiSA, Brighter, Phrasebank y GoEmotions). El resultado tiene 490.799.104 parametros (unos 0,49 mil millones) y se distribuye en formato safetensors bajo licencia Apache 2.0. Aunque el pipeline declarado es text-generation, el uso real es clasificacion de sentimiento y emocion mediante decodificacion guiada.

Es relevante ahora porque demuestra que la fusion de especialistas de 0,5B puede igualar o superar a un baseline zero-shot y acercarse a un entrenamiento multi-tarea conjunto, con un coste de inferencia muy bajo y en un idioma (portugues) con menos recursos que el ingles. La model card reporta resultados en cinco benchmarks en dominio y fuera de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.5B) |
| Parametros totales | 490.799.104 (aprox. 0,49B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF declarado) |
| Idiomas soportados | portugues (pt, PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una fusion (merge) de cinco checkpoints especializados, todos ellos construidos sobre la misma base Tucano2-qwen-0.5B, que a su vez deriva de Qwen3-0.5B. No se entrena desde cero: se parte de cinco especialistas afinados de forma supervisada (SFT) sobre datasets distintos y se combinan con la tecnica DARE-TIES, con densidad 0,5 y pesos iguales de 0,20 para cada uno de los cinco padres, aplicada mediante mergekit. DARE poda deltas de tarea de baja magnitud antes de la fusion y TIES resuelve los conflictos de signo entre deltas, lo que permite combinar especialistas sin que se anulen mutuamente.

Los cinco especialistas cubren tareas complementarias: FinBERT (noticias financieras), ReLiSA (resenas de libros), Brighter (6 emociones multilabel), Phrasebank (frases financieras) y GoEmotions (28 emociones, con un 50 % de split de entrenamiento aleatorio). El modelo resultante agrupa el conocimiento de las cinco tareas en un unico conjunto de pesos. La evaluacion se realizo con decodificacion guiada mediante vLLM y Pydantic, lo que sugiere que el modelo se usa como generador restringido a etiquetas validas en lugar de como clasificador de cabeza fija.

## Capacidades

- Clasificacion de sentimiento en portugues (positivo, negativo, neutro) sobre dominios diversos: resenas, noticias financieras y frases financieras.
- Clasificacion de emociones, incluyendo escenarios multilabel (BRIGHTER con 6 emociones, GoEmotions PT-BR con 28 emociones).
- Generacion de texto condicionada por decodificacion guiada: el modelo emite la etiqueta como texto restringido a un conjunto valido, lo que permite integrarlo en pipelines con validacion de esquema (Pydantic).
- Capacidad multilingue limitada: aunque la base Qwen3 es multilingue, el modelo esta afinado y evaluado exclusivamente en portugues de Brasil.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de sentimiento de resenas de productos o libros en portugues: el modelo clasifica resenas de forma masiva con un coste de inferencia minimo gracias a sus 0,49B de parametros, adecuado para procesar grandes volumenes en CPU o GPU modesta.
- Monitorizacion de reputacion en redes sociales: clasificacion de emociones (alegria, tristeza, enfado, etc.) en publicaciones en PT-BR, usando decodificacion guiada para restringir la salida a las etiquetas de emocion definidas.
- Analisis de sentimiento financiero: procesamiento de noticias y frases financieras en portugues para senales de mercado, aprovechando el especialista FinBERT fusionado.
- Moderacion de comunidades y foros: deteccion de emociones negativas o toxicas en comentarios, con la ventaja de que un unico modelo cubre varias taxonomias de emocion.
- Enriquecimiento de datos para entrenamiento: etiquetado automatico de grandes corpus en portugues con sentimiento y emocion antes de usarlos en otros pipelines de ML.
- Backend de bajo coste en produccion: al ser un SLM de 0,49B con licencia Apache 2.0, se puede desplegar en entornos con recursos limitados (edge, contenedores pequenos) sin dependencias de API externas.
- Investigacion en model merging: sirve como referencia reproducible para estudiar el comportamiento de DARE-TIES en modelos pequenos y multilingues.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), evaluados con decodificacion guiada via vLLM y Pydantic, comparados con el baseline zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y un baseline multi-tarea conjunto (Joint):

| Dataset / tarea | Metrica | Modelo | Baseline | Joint |
|---|---|---|---|---|
| ReLi-SA (sentimiento) | Macro F1 | 43,61 % | 30,66 % | 59,51 % |
| ReLi-SA | Micro F1 | 72,02 % | 37,07 % | 74,51 % |
| ReLi-SA | Accuracy | 72,02 % | 37,07 % | 74,51 % |
| ReLi-SA | Hamming Loss | 0,2798 | 0,6293 | 0,2549 |
| BRIGHTER (ptbr) (emocion) | Macro F1 | 37,29 % | no disponible | no disponible |
| Sentiments-FinBERT-PT-BR (sentimiento) | Macro F1 | 27,86 % | no disponible | no disponible |
| Financial Phrasebank PT-BR (sentimiento) | Macro F1 | 51,86 % | no disponible | no disponible |
| GoEmotions PT-BR (emocion) | Macro F1 | 22,49 % | no disponible | no disponible |

El modelo supera claramente al baseline zero-shot en ReLi-SA (43,61 % frente a 30,66 % de Macro F1) y se queda por debajo del baseline Joint en esa misma tarea (59,51 %). El resto de comparaciones con baseline y Joint no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1 GB para los pesos (0,49B x 2 bytes) mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, alrededor de 0,5 GB; en 4 bits, en torno a 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien cabe en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs integradas o en CPU para lotes pequenos.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en la evaluacion del autor con decodificacion guiada), text-generation-inference (tag endpoints_compatible). No se declara soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera throughput alto en GPU y latencia de decenas de milisegundos por peticion corta, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 ReLi-SA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-DARE-Ties-0.5 | 0,49B | no disponible | 43,61 % | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct (baseline zero-shot) | 0,5B aprox. | no disponible | 30,66 % | no disponible | Hugging Face |
| Baseline Joint multi-tarea (SFT) | 0,5B aprox. | no disponible | 59,51 % | no disponible | no disponible como checkpoint publico segun la informacion |

La comparativa se limita a los baselines reportados en la model card; no se dispone de datos de otros modelos de sentimiento en portugues (por ejemplo, clasificadores BERTimbau) en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados no verificados: los benchmarks del model-index estan marcados como `verified: false` y proceden del propio autor.
- Rendimiento por debajo del baseline Joint en ReLi-SA (43,61 % frente a 59,51 % de Macro F1): la fusion no iguala al entrenamiento multi-tarea conjunto en esa tarea.
- Macro F1 bajo en algunas tareas: 22,49 % en GoEmotions PT-BR y 27,86 % en Sentiments-FinBERT-PT-BR, lo que limita su uso en produccion para esas taxonomias sin validacion adicional.
- Idioma restringido: afinado y evaluado solo en portugues de Brasil; el rendimiento en portugues europeo u otros idiomas no esta documentado.
- Riesgo de alucinacion: al ser un modelo generativo usado con decodificacion guiada, fuera del esquema de etiquetas puede producir texto no fiable; requiere restriccion de salida en produccion.
- Sesgos: no se documentan analisis de sesgos en la informacion proporcionada; los datasets de origen (resenas, noticias financieras, redes sociales) pueden introducir sesgos de dominio y de anotacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de origen y de la base Qwen3.
- Politica de retencion: el autor indica alojamiento publico durante al menos un ano tras la finalizacion de la tesis (diciembre de 2026), lo que conviene tener en cuenta para dependencias a largo plazo.
- Longitud de contexto no documentada: no se especifica en la model card, por lo que no se debe asumir una ventana concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-DARE-Ties-0.5
- Articulo ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del articulo: https://doi.org/10.5753/eniac.2026.31064
- Coleccion de Hugging Face "United Experts": https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo padre FinBERT: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-FinBERT
- Modelo padre ReLiSA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-ReLiSA
- Modelo padre Brighter: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Brighter
- Modelo padre Phrasebank: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Phrasebank
- Modelo padre GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Dataset ReLi-SA (repositorio): https://github.com/ruanchaves/reli
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset Financial Phrasebank PT-BR (Kaggle): https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
