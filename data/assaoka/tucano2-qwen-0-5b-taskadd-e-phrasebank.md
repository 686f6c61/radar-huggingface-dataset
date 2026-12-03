# Assaoka/Tucano2-qwen-0.5B-TaskAdd-E-Phrasebank

## Resumen

Tucano2-qwen-0.5B-TaskAdd-E-Phrasebank es un modelo de lenguaje pequeno (SLM) de 490,8 millones de parametros, derivado de la familia Qwen3 y especializado en analisis de sentimiento y clasificacion de emociones en portugues de Brasil. Lo desarrolla el autor independiente Assaoka como parte de su tesis y del articulo "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging", presentado en ENIAC 2026. El modelo resuelve el problema de cubrir varias tareas de clasificacion afectiva (sentimiento binario, emociones multi-etiqueta y dominios especializados como finanzas o resenas de libros) con un unico checkpoint de menos de 500 millones de parametros.

Tecnicamente es el cuarto paso de un pipeline iterativo de "adicion de tareas": se parte de un modelo ajustado en GoEmotions PT-BR, se le anaden sucesivamente los checkpoints de BRIGHTER y ReLi-SA, y en este paso final se fusionan los tres predecesores mediante TIES merging con pesos uniformes (un tercio cada uno) y despues se aplica un ajuste supervisado (SFT) sobre Financial Phrasebank PT-BR. El resultado es un modelo conversacional que responde a instrucciones y emite etiquetas estructuradas, pensado para ser desplegado con decodificacion guiada.

Su relevancia practica esta en que demuestra que la fusion de modelos permite consolidar varias tareas de NLP en portugues en un unico SLM desplegable en hardware modesto, con licencia Apache 2.0 y pesos en safetensors. No es un modelo de proposito general: es una herramienta de clasificacion afectiva especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajustado para clasificacion via generacion guiada |
| Parametros totales | 490.799.104 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de transformers, aunque no se documenta) |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,0 GB |
| Modelo base | Merge de Tucano2-qwen-0.5B-GoEmotions, Tucano2-qwen-0.5B-TaskAdd-Brighter y Tucano2-qwen-0.5B-TaskAdd-E-ReLiSA |
| Metodo de construccion | TIES merging uniforme (1/3 por checkpoint) + SFT sobre Financial Phrasebank PT-BR |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Tucano2-qwen-0.5B-Instruct, un SLM de la familia Qwen3 adaptado al portugues, y hereda su arquitectura transformer decoder-only densa de aproximadamente 0,5 mil millones de parametros. Sobre esa base se construyo un pipeline iterativo de adicion de tareas en cuatro etapas: primero un ajuste con GoEmotions PT-BR (28 emociones, usando el 50 % aleatorio del split de entrenamiento), despues BRIGHTER ptbr (6 emociones multi-etiqueta), luego ReLi-SA (resenas de libros) y finalmente este checkpoint, que fusiona los tres anteriores con TIES merging de pesos uniformes y aplica SFT sobre Financial Phrasebank PT-BR.

La innovacion tecnica principal es el uso de model merging (TIES) para consolidar conocimiento de tareas dispares sin reentrenar desde cero ni sufrir olvido catastrofico severo, combinado con decodificacion guiada mediante vLLM y Pydantic para forzar la salida a un esquema de etiquetas valido. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de los cuatro corpus citados, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de sentimiento en portugues de Brasil (polaridad positiva, negativa y neutra segun el esquema del dataset).
- Clasificacion de emociones multi-etiqueta: GoEmotions PT-BR (28 emociones) y BRIGHTER ptbr (6 emociones).
- Analisis de sentimiento en dominio financiero (Financial Phrasebank PT-BR y Sentiments-FinBERT-PT-BR).
- Analisis de sentimiento en resenas de libros (ReLi-SA).
- Generacion de texto conversacional con formato de instrucciones, heredada del modelo Instruct base.
- Salida estructurada fiable mediante decodificacion guiada (vLLM + Pydantic), lo que permite integrarlo en pipelines que esperan JSON o etiquetas fijas.
- Capacidad multilingue limitada: el modelo esta entrenado y evaluado exclusivamente en portugues; no se garantiza rendimiento en otros idiomas.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Moderacion de comentarios en plataformas en portugues: el modelo clasifica emociones y polaridad de comentarios de usuarios para priorizar revision humana, aprovechando su entrenamiento en GoEmotions PT-BR con 28 categorias emocionales.
- Analisis de sentimiento de opiniones de clientes: procesar resenas de productos o servicios en PT-BR y agregar la polaridad por producto, usando el esquema de clasificacion de sentimiento del modelo.
- Monitorizacion de reputacion de marca en redes sociales: clasificar menciones en portugues por emocion (enfado, alegria, tristeza, etc.) para detectar crisis de forma temprana, con la ventaja de un modelo de 0,5 B desplegable en una sola GPU.
- Analisis de sentimiento financiero: procesar noticias y comunicados economicos en portugues para extraer la polaridad, donde el modelo alcanza su mejor resultado (85,79 % de Macro F1 en Financial Phrasebank PT-BR).
- Analisis de resenas literarias: clasificar la opinion de lectores sobre libros en portugues (ReLi-SA) para sistemas de recomendacion o estudios de recepcion editorial.
- Extraccion de emociones en encuestas abiertas: procesar respuestas de texto libre en investigacion de mercado o estudios academicos, con salida estructurada multi-etiqueta que facilita el analisis estadistico posterior.
- Preprocesado en pipelines de NLP mas grandes: usar el modelo como clasificador ligero en la primera etapa de un sistema mayor (por ejemplo, enrutado de tickets de soporte segun emocion y polaridad) antes de pasar a un LLM mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), con decodificacion guiada via vLLM + Pydantic. Se comparan con la linea base zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y con el baseline de SFT multi-tarea conjunto (Joint).

| Dataset / tarea | Metrica | Este modelo | Baseline zero-shot | Joint |
|---|---|---|---|---|
| ReLi-SA (sentimiento) | Macro F1 | 46,87 % | 30,66 % | 59,51 % |
| BRIGHTER ptbr (emociones) | Macro F1 | 41,20 % | 33,47 % | 40,83 % |
| Sentiments-FinBERT-PT-BR | Macro F1 | 78,36 % | 54,77 % | 85,9 % (dato truncado en la informacion) |
| Financial Phrasebank PT-BR | Macro F1 | 85,79 % | No disponible | No disponible |
| GoEmotions PT-BR (emociones) | Macro F1 | 23,28 % | No disponible | No disponible |

Los resultados muestran que el merging supera claramente al baseline zero-shot en todas las tareas reportadas, pero queda por debajo del baseline Joint en ReLi-SA y en FinBERT-PT-BR, lo que sugiere que la fusion uniforme no iguala al entrenamiento multi-tarea conjunto en todas las tareas. El dato de FinBERT-PT-BR del baseline Joint aparece truncado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 490,8 millones de parametros, en FP16 requiere aproximadamente 1 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits cabe holgadamente por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en GPU de datacenter (A100, H100) aunque es sobredimensionada para este tamano.
- Cabe en GPU consumer y en CPU: si, es uno de los puntos fuertes del modelo; puede ejecutarse en CPU con llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta esa conversion.
- Opciones de despliegue: transformers (libreria nativa), vLLM (usado por el autor para la evaluacion con decodificacion guiada), text-generation-inference (el repo declara compatibilidad con endpoints), y potencialmente llama.cpp/Ollama tras conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo se espera throughput alto en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-TaskAdd-E-Phrasebank | 490,8 M | No disponible | Merge TIES + SFT, clasificacion afectiva PT-BR | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct (baseline) | ~0,5 B | No disponible | Instruct generalista PT-BR, zero-shot | No disponible | Hugging Face |
| Baseline Joint (SFT multi-tarea) | ~0,5 B | No disponible | SFT conjunto en las 5 tareas | No disponible | Citado en el paper, no como checkpoint publico independiente |

La comparativa relevante es interna al propio paper: el modelo de merging se situa entre el baseline zero-shot (al que supera en todas las tareas) y el baseline Joint (que gana en ReLi-SA y FinBERT-PT-BR). No se dispone de comparacion con otros SLM de clasificacion afectiva en portugues en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado, no de proposito general: su uso previsto es clasificacion de sentimiento y emociones en portugues; no debe emplearse como asistente conversacional general.
- Rendimiento modesto en GoEmotions PT-BR (23,28 % Macro F1) y en ReLi-SA (46,87 %), lo que limita su fiabilidad en esas tareas frente al baseline Joint.
- Entrenado exclusivamente en portugues de Brasil; el rendimiento en portugues europeo u otros idiomas no esta garantizado.
- Riesgo de alucinacion y de etiquetas inconsistentes si no se usa decodificacion guiada; el autor evalua con vLLM + Pydantic precisamente para forzar salidas validas.
- Sesgos potenciales heredados de los corpus de entrenamiento (GoEmotions, BRIGHTER, ReLi-SA, Financial Phrasebank), no documentados explicitamente por el autor.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como checkpoint experimental de tesis; el autor garantiza alojamiento publico durante al menos un ano tras la finalizacion de la tesis (diciembre de 2026), sin compromiso mas alla.
- No se documentan la longitud de contexto ni los tipos de cuantizacion soportados, lo que dificulta planificar despliegues con contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-E-Phrasebank
- Modelo padre GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Modelo padre BRIGHTER: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-Brighter
- Modelo padre ReLi-SA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-E-ReLiSA
- Articulo ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del articulo: https://doi.org/10.5753/eniac.2026.31064
- Coleccion de Hugging Face: https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
- Dataset BRIGHTER emotion categories: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Repositorio ReLi: https://github.com/ruanchaves/reli
- Dataset Financial Phrasebank PT-BR (Kaggle): https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
