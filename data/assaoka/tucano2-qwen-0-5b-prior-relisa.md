# Assaoka/Tucano2-qwen-0.5B-Prior-ReLiSA

## Resumen

Tucano2-qwen-0.5B-Prior-ReLiSA es un modelo de lenguaje pequeno (SLM) de aproximadamente 490 millones de parametros, desarrollado por Assaoka, especializado en analisis de sentimiento y clasificacion de emociones en portugues de Brasil (PT-BR). Se construye mediante TIES-Merging de cuatro especialistas fuera de dominio (FinBERT, Brighter, Phrasebank y GoEmotions), todos derivados de Tucano2-qwen-0.5B, seguido de un ajuste fino supervisado (SFT) sobre el corpus ReLi-SA de resenas de libros.

El modelo forma parte del trabajo de investigacion "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging", presentado en ENIAC 2026, y evalua el model merging como inicializacion previa fuera de dominio. Su relevancia radica en demostrar que un SLM de menos de 500 millones de parametros puede alcanzar un Macro F1 de 69,75% en ReLi-SA, superando ampliamente tanto al baseline zero-shot (30,66%) como al baseline de SFT conjunto multi-tarea (59,51%).

La arquitectura subyacente es Qwen3, adaptada al portugues mediante la familia Tucano2, y se distribuye bajo licencia Apache 2.0 con pesos en safetensors, lo que facilita su despliegue en infraestructura modesta y su integracion en pipelines de clasificacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado para clasificacion via guided decoding |
| Parametros totales | 490.799.104 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la familia Tucano2-qwen-0.5B, una adaptacion al portugues de Qwen3 con 490,8 millones de parametros en arquitectura transformer decoder-only densa. El proceso de construccion combina cuatro especialistas entrenados de forma independiente en tareas fuera de dominio: FinBERT (noticias financieras), Brighter (6 emociones multi-etiqueta), Phrasebank (frases financieras) y GoEmotions (28 emociones). Estos cuatro modelos se fusionan mediante TIES-Merging con hiperparametros `weight = 0.25` y `density = 0.50`, generando un prior de inicializacion fuera de dominio.

Posteriormente, el modelo fusionado se somete a un ajuste fino supervisado (SFT) sobre el corpus ReLi-SA de resenas de libros, lo que constituye la etapa in-domain. La evaluacion se realiza con decodificacion guiada (guided decoding) mediante vLLM y Pydantic, lo que restringe la salida del modelo a las etiquetas validas de cada tarea de clasificacion. Esta combinacion de merging y SFT busca aprovechar el conocimiento multi-tarea de los especialistas sin sacrificar el rendimiento en la tarea objetivo.

## Capacidades

- Clasificacion de sentimiento en portugues (positivo, negativo, neutro) sobre resenas de libros y textos financieros.
- Clasificacion de emociones multi-etiqueta (6 categorias en Brighter, 28 en GoEmotions PT-BR).
- Generacion de texto en portugues de Brasil, heredada de la base Qwen3/Tucano2.
- Salida estructurada mediante guided decoding con vLLM y Pydantic, restringida a etiquetas validas.
- Razonamiento de un solo paso orientado a clasificacion; no esta disenado para razonamiento multi-paso ni agentes.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de vision, audio ni modo thinking.
- Capacidad multilingue limitada al portugues; no se declaran otros idiomas.

## Casos de uso

- Analisis de resenas de libros y productos: el modelo clasifica el sentimiento de resenas en PT-BR con un Macro F1 de 69,75% en ReLi-SA, adecuado para sistemas de reputacion o moderacion de opiniones.
- Monitorizacion de sentimiento financiero: entrenado con datos de FinBERT y Phrasebank, puede clasificar noticias y comunicados financieros en portugues, aunque con rendimiento limitado (Macro F1 de 22,45% y 30,73% en los benchmarks correspondientes).
- Deteccion de emociones en redes sociales: con las 28 categorias de GoEmotions PT-BR, permite etiquetar comentarios y publicaciones para estudios de opinion o moderacion de comunidades.
- Analisis de emociones multi-etiqueta en encuestas: las 6 categorias de Brighter permiten clasificar respuestas abiertas donde un texto puede expresar varias emociones simultaneamente.
- Clasificacion por lotes en infraestructura modesta: con menos de 500 millones de parametros, cabe en una GPU consumer y permite procesar grandes volumenes de texto con vLLM en una sola tarjeta.
- Prototipado de pipelines de NLP en portugues: sirve como base para experimentos de model merging y evaluacion de estrategias de inicializacion fuera de dominio en entornos academicos.
- Etiquetado asistido para anotacion: sus salidas restringidas por guided decoding facilitan la generacion de etiquetas preliminares que luego revisa un anotador humano.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre cinco benchmarks en portugues, evaluados con guided decoding via vLLM y Pydantic. Se comparan con el baseline zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y el baseline de SFT conjunto multi-tarea (Joint).

| Dataset / tarea | Metrica | Modelo | Baseline | Joint |
|---|---|---|---|---|
| ReLi-SA (sentimiento) | Macro F1 | 69,75% | 30,66% | 59,51% |
| ReLi-SA (sentimiento) | Micro F1 | 80,41% | 37,07% | 74,51% |
| ReLi-SA (sentimiento) | Accuracy | 80,41% | 37,07% | 74,51% |
| ReLi-SA (sentimiento) | Hamming Loss | 0,1959 | 0,6293 | 0,2549 |
| BRIGHTER (emociones) | Macro F1 | 37,72% | no disponible | no disponible |
| BRIGHTER (emociones) | Micro F1 | 52,88% | no disponible | no disponible |
| Sentiments-FinBERT-PT-BR | Macro F1 | 22,45% | no disponible | no disponible |
| Financial Phrasebank PT-BR | Macro F1 | 30,73% | no disponible | no disponible |
| GoEmotions PT-BR | Macro F1 | 19,73% | no disponible | no disponible |

El modelo supera al baseline zero-shot y al baseline Joint en ReLi-SA, la tarea in-domain. En las tareas fuera de dominio los valores de Macro F1 son notablemente mas bajos (19,73%-37,72%), lo que refleja el coste de especializarse en ReLi-SA tras el merging.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos (490,8 millones de parametros), mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: alrededor de 0,5 GB; en 4 bits: alrededor de 0,3 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas con suficiente memoria compartida.
- GPU recomendadas para produccion: T4, L4, A10G o RTX 4090 para alto throughput; A100/H100 no son necesarias por el tamano del modelo.
- Opciones de despliegue: transformers, vLLM (usado en la evaluacion oficial con guided decoding), TGI (tag text-generation-inference), llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en vLLM con batching, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 ReLi-SA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-Prior-ReLiSA | 490,8 M | no disponible | 69,75% | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct (baseline zero-shot) | ~490 M | no disponible | 30,66% | no disponible | Hugging Face |
| Baseline Joint (SFT multi-tarea) | ~490 M | no disponible | 59,51% | no disponible | no disponible |

La comparativa se limita a los baselines reportados por el autor en el paper de ENIAC 2026. No se dispone de datos de otros modelos de sentimiento en portugues (por ejemplo, BERTimbau o FinBERT-PT-BR) en la informacion proporcionada, por lo que no se incluyen.

## Limitaciones y advertencias

- Rendimiento fuera de dominio bajo: Macro F1 de 19,73% en GoEmotions PT-BR y 22,45% en Sentiments-FinBERT-PT-BR, lo que desaconseja su uso generalista en emociones o finanzas sin reentrenamiento.
- Sesgos no documentados: no se aporta informacion sobre sesgos de genero, raza o dominio en los datos de entrenamiento.
- Riesgo de alucinacion: aunque el guided decoding restringe las etiquetas, la generacion libre de texto en portugues puede producir contenido incorrecto.
- Limitacion idiomatica: solo soporta portugues de Brasil; no se declaran capacidades en otros idiomas.
- Longitud de contexto no documentada: no se especifica la ventana maxima, lo que limita la planificacion para documentos largos.
- Uso comercial: la licencia Apache 2.0 lo permite, pero los benchmarks son declarados por el autor y no verificados; conviene validar en el dominio concreto antes de produccion.
- Retencion: el autor garantiza el alojamiento publico durante al menos un ano tras la finalizacion de la tesis (diciembre de 2026), sin compromiso mas alla.
- No apto para agentes ni tool calling: carece de soporte documentado para funciones, razonamiento multi-paso o salidas estructuradas mas alla de la clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Prior-ReLiSA
- Paper ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face: https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo base FinBERT: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-FinBERT
- Modelo base Brighter: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Brighter
- Modelo base Phrasebank: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Phrasebank
- Modelo base GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Dataset ReLi-SA: https://github.com/ruanchaves/reli
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset Financial Phrasebank PT-BR: https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
