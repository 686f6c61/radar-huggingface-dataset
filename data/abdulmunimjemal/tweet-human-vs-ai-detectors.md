# abdulmunimjemal/tweet-human-vs-ai-detectors

## Resumen

Tweet Human-vs-AI Detectors es un conjunto de tres clasificadores de texto afinados y un ensemble que los combina, disenado para distinguir tuits escritos por personas reales de tuits generados por modelos de lenguaje. Lo desarrolla abdulmunimjemal como replicacion de la seccion 2 del trabajo poseljacob/Inkling-2-Mini-tweet-v5, y se entrena sobre el dataset poseljacob/tweet-human-vs-ai-v5, compuesto por 2.526 tuits emparejados por tema. Los tres miembros del ensemble se construyen sobre RoBERTa-base, ModernBERT-base y DeBERTa-v3-large, y la prediccion final es la media de las probabilidades de "humano" de los tres.

El modelo resuelve un problema acotado pero de interes creciente: la deteccion de texto generado por IA en un dominio especifico y ruidoso como son los posts cortos de X (Twitter). Frente a detectores genericos, aqui el entrenamiento controla el tema: cada par humano/IA parte del mismo topico breve, lo que reduce el sesgo de que el detector aprenda a distinguir temas en lugar de estilo. El ensemble alcanza un AUC de 0,928 sobre 327 tuits de 10 autores no vistos durante el entrenamiento.

Es relevante ahora porque la deteccion de contenido sintetico se ha convertido en un requisito de moderacion y de integridad informativa, y porque el modelo es pequeno (base a 2,2 GB de repo), de licencia MIT y desplegable en una sola GPU consumer. No es un detector universal: esta especializado en tuits en ingles de generadores de la era 2026 presentes en el conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres transformers encoder-only para clasificacion de secuencias: RoBERTa-base, ModernBERT-base y DeBERTa-v3-large (este ultimo con solo las 8 capas superiores entrenadas) |
| Parametros totales | No disponible de forma agregada; los tres miembros son modelos base (RoBERTa-base ~125M, ModernBERT-base ~149M, DeBERTa-v3-large ~435M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens de entrada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, organizados en subcarpetas por miembro (`roberta_base`, `modernbert_base`, `deberta_v3_large`) |

## Arquitectura y entrenamiento

Cada miembro es un encoder transformer clasico con cabeza de clasificacion binaria (humano frente a IA). El ensemble combina las tres probabilidades de "humano" mediante media aritmetica. El checkpoint de cada miembro se selecciono sobre un 10 % de autores del conjunto de entrenamiento reservados para validacion, nunca sobre los autores de test, lo que evita fuga de informacion entre validacion y evaluacion.

Los datos provienen de poseljacob/tweet-human-vs-ai-v5: 2.526 tuits emparejados, con 619 tuits humanos candidos de 64 cuentas enfrentados a cuatro fuentes sinteticas (Claude Opus, Claude Opus con instruccion de sonar casual, y dos modelos escritores afinados, v3 y v4), cada una escribiendo sobre el mismo tema breve. El entrenamiento usa entropia cruzada ponderada (los humanos son aproximadamente 1 de cada 4 ejemplos), autocast bf16, AdamW de 8 bits, warmup y decaimiento lineal, y maximo de 128 tokens. Hiperparametros: RoBERTa-base con lr 2e-5 y ModernBERT-base con lr 3e-5, 4 epocas y batch 16; DeBERTa-v3-large con solo sus 8 capas superiores entrenadas, lr 3e-5 y 6 epocas. Se entreno en GPUs NVIDIA A10.

## Capacidades

- Clasificacion binaria de texto: devuelve la probabilidad de que un tuit sea humano (indice 1 tras softmax) frente a generado por IA.
- Deteccion de estilo a nivel de autor: el AUC por autor no visto supera 0,9, lo que indica que captura senales estilisticas y no solo lexicales.
- Discriminacion frente a generadores concretos: reporta AUC especifico frente a Opus (0,943 en ensemble), Opus casual (0,980), Writer v3 (0,913) y Writer v4 (0,886).
- Ensemble con probabilidad media: reduce varianza respecto a cada miembro individual (AUC 0,928 frente a 0,908 del mejor miembro).
- Entrada corta optimizada: funciona con posts de hasta 128 tokens, el formato nativo de X.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento: es un clasificador, no un modelo generativo.
- Multilingue: no; solo ingles.

## Casos de uso

- Moderacion de comunidades en X: puntuar automaticamente posts sospechosos de ser generados por IA antes de la revision humana, usando la probabilidad del ensemble como senal de priorizacion y no como veredicto.
- Investigacion sobre contaminacion de datasets: filtrar corpus de tuits recogidos para entrenamiento y estimar que fraccion es sintetica, controlando el tema de cada par para reducir falsos positivos.
- Auditoria de campanas de astroturfing: detectar cuentas que publican texto con patrones estilisticos de generadores conocidos, combinando el score con metadatos de la cuenta.
- Analisis de autenticidad en estudios de opinion: etiquetar muestras de discurso publico en redes antes de analisis cualitativo, documentando el AUC y los limites del detector en el informe metodologico.
- Benchmarking de generadores: medir cuanto se "humaniza" un modelo de escritura tras un ajuste fino, comparando su AUC frente a Writer v3 y v4 como referencia.
- Filtrado previo en pipelines de anotacion: descartar o marcar tuits sinteticos antes de que lleguen a anotadores humanos, reduciendo coste y sesgo en tareas de etiquetado.
- Educacion y divulgacion: demostrar de forma reproducible como se construye y evalua un detector de texto IA con separacion estricta de autores entre train y test.

## Benchmarks y rendimiento

Resultados sobre 327 tuits de 10 autores no vistos (AUC; columna "Published" es la referencia del trabajo original replicado):

| Modelo | AUC | Published | vs Opus | vs Opus casual | vs Writer v3 | vs Writer v4 |
|---|---|---|---|---|---|---|
| roberta_base | 0,908 | 0,844 | 0,923 | 0,971 | 0,882 | 0,867 |
| modernbert_base | 0,901 | 0,892 | 0,925 | 0,967 | 0,880 | 0,845 |
| deberta_v3_large (8 capas superiores) | 0,892 | 0,909 | 0,892 | 0,976 | 0,884 | 0,826 |
| Ensemble (media de probabilidad) | 0,928 | 0,926 | 0,943 | 0,980 | 0,913 | 0,886 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: cada miembro base cabe holgadamente en 2-4 GB en fp16; el ensemble completo requiere cargar los tres, en torno a 1,5-2 GB en fp16 sumando pesos (repo de 2,2 GB), mas overhead de activaciones y runtime.
- GPU recomendadas: cualquier GPU con 8 GB o mas sirve; el entrenamiento se realizo en NVIDIA A10. Para produccion de alto throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, en RTX 3060, 4060, 4070, 4090 y equivalentes; tambien en CPU para lotes pequenos.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification` y subcarpeta por miembro; el repo incluye `predict.py` con la funcion `human_probability`. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama (son encoders, no modelos generativos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tweet Human-vs-AI Detectors (ensemble) | ~700M sumando los tres miembros | 128 tokens | 0,928 | MIT | Hugging Face |
| roberta_base (miembro) | ~125M | 128 tokens | 0,908 | MIT | Hugging Face |
| modernbert_base (miembro) | ~149M | 128 tokens | 0,901 | MIT | Hugging Face |
| deberta_v3_large (miembro, 8 capas) | ~435M | 128 tokens | 0,892 | MIT | Hugging Face |

No se dispone de datos de detectores genericos comparables (por ejemplo, clasificadores de texto IA de proposito general) en la informacion proporcionada, por lo que la comparativa se limita a los miembros del propio ensemble.

## Limitaciones y advertencias

- Dominio estrecho: solo tuits cortos en ingles; el rendimiento en texto largo, otros idiomas u otros generadores no esta validado.
- Deriva de generadores: el entrenamiento cubre generadores de la era 2026 presentes en el dataset (Claude Opus y dos escritores afinados); modelos nuevos o reentrenados desplazaran los scores.
- Un score es evidencia, no prueba: la propia model card advierte de no usarlo en solitario para acusar a nadie de usar IA.
- Riesgo de falsos positivos contra escritores humanos con estilo muy formulaico o no nativo, y de falsos negativos frente a texto IA editado manualmente.
- Sesgo de composicion: los humanos del dataset son 619 tuits de 64 cuentas, lo que limita la diversidad de estilos y puede no representar a la poblacion general de X.
- Licencia MIT permite uso comercial, pero no se ofrece garantia alguna sobre el rendimiento en produccion ni sobre el cumplimiento normativo en decisiones que afecten a personas.
- Sin soporte multilingue ni de contexto largo; entradas de mas de 128 tokens se truncan.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdulmunimjemal/tweet-human-vs-ai-detectors
- Dataset de entrenamiento: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Trabajo replicado (seccion 2, METHODOLOGY.md): https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Modelo base RoBERTa: https://huggingface.co/FacebookAI/roberta-base
- Modelo base ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo base DeBERTa-v3-large: https://huggingface.co/microsoft/deberta-v3-large
