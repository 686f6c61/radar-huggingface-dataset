# bamnlp/emotionhub-deberta-v3-base-dims-crowd-envent-writer

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-dims-crowd-envent-writer` es un clasificador de texto especializado en el analisis dimensional de emociones, desarrollado por el grupo BAMNLP y distribuido a traves de la plataforma emotionanalysis.de. Se construye mediante fine-tuning de `microsoft/deberta-v3-base` y su funcion es predecir, a partir de un texto en ingles, tanto un conjunto de categorias emocionales discretas (ira, asco, miedo, alegria, tristeza, sorpresa, verguenza/culpa, confianza y "ninguna") como un vector de 21 dimensiones de appraisal derivadas del esquema crowd-enVent-21.

El modelo resuelve un problema concreto dentro del procesamiento de lenguaje natural afectivo: pasar de la clasificacion emocional plana a una representacion dimensional inspirada en las teorias de appraisal, donde cada emocion se descompone en valoraciones cognitivas como la relevancia para las metas, la repentinidad del evento, la familiaridad, el control percibido o la conformidad con normas sociales. Esto permite aplicaciones mas matizadas que un simple etiquetado de emociones.

Es relevante ahora porque los pipelines de analisis de opinion, moderacion y salud mental necesitan representaciones afectivas ricas y ligeras. Con 184 millones de parametros, un repositorio de 0,7 GB y licencia CC BY 4.0, el modelo es facil de desplegar en infraestructura modesta. La model card advierte que se entreno sobre un unico corpus (crowd-enVent writer) y reporta una validacion de 0,486 combinando Pearson r y macro-F1, lo que conviene tener en cuenta al evaluar su generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, fine-tuning para clasificacion) |
| Parametros totales | 184.429.065 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y heads.pt (cabezas auxiliares en PyTorch) |

## Arquitectura y entrenamiento

La base es DeBERTa-v3-base, un transformer encoder con atencion disentangled y embeddings de posicion relativos. Sobre la representacion del primer token (ultimo estado oculto) se anaden pequenas cabezas de salida: una para las categorias emocionales, que aplica sigmoid sobre los logits y umbrales definidos en `card.json`, y una cabeza por cada tarea de appraisal del esquema crowd-enVent-21. Cada cabeza auxiliar es un perceptron de dos capas lineales con dropout y activacion tanh, almacenado en `heads.pt` y cargado de forma separada al modelo principal.

El entrenamiento se realizo con semilla 13 sobre un unico corpus: el conjunto crowd-enVent (writer) descrito en Troiano, Oberlander y Klinger (2023), "Dimensional Modeling of Emotions in Text with Appraisal Theories", publicado en Computational Linguistics 49(1). Las escalas originales de 1 a 5 de las dimensiones de appraisal se remapearon al rango 0..1. No se documentan en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion multi-etiqueta de emociones discretas: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Prediccion de 21 dimensiones de appraisal (crowd-envent-21): suddenness, familiarity, predict_event, pleasantness, unpleasantness, goal_relevance, chance_responsblt, self_responsblt, other_responsblt, predict_conseq, goal_support, urgency, self_control, other_control, chance_control, accept_conseq, standards, social_norms, attention, not_consider y effort.
- Salidas normalizadas en el rango 0..1, aptas para umbralizacion configurable mediante `card.json`.
- Procesamiento de texto en ingles, orientado a frases o parrafos cortos.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- No es un modelo generativo: no produce texto, solo puntuaciones afectivas.

## Casos de uso

- Analisis de opinion con matiz emocional: el modelo permite clasificar resenas o comentarios no solo por emocion basica, sino por dimensiones como goal_relevance o pleasantness, lo que ayuda a distinguir queja funcional de frustracion afectiva.
- Moderacion de contenido en foros y redes: las dimensiones de urgency, social_norms y standards permiten priorizar mensajes potencialmente conflictivos o que violan normas comunitarias sin depender solo de palabras clave.
- Investigacion en psicologia computacional: el vector de appraisal de 21 dimensiones sirve como variable dependiente en estudios que relacionan lenguaje y teoria de appraisal, alineado con el corpus original crowd-enVent.
- Analisis de salud mental y bienestar: la deteccion de shame_guilt, sadness o fear combinada con self_responsblt y self_control puede alimentar sistemas de triaje que deriven casos a revision humana.
- Monitorizacion de experiencia de cliente: procesar transcripciones de soporte para medir other_responsblt y accept_conseq, identificando percepciones de culpa ajena o aceptacion de consecuencias en reclamaciones.
- Etiquetado asistido de corpus afectivos: generar preanotaciones dimensionales sobre grandes volumenes de texto en ingles para acelerar la construccion de datasets de entrenamiento de modelos mayores.
- Analisis de narrativas y contenido creativo: el modelo se entreno sobre textos del corpus writer, por lo que es adecuado para analizar relatos, suenos o ficcion breve donde las dimensiones de appraisal capturan la estructura emocional de la historia.

## Benchmarks y rendimiento

| Metrica | Esquema | Resultado |
|---|---|---|
| Validacion combinada (Pearson r para dimensiones valoradas, macro-F1 para binarias) | crowd-envent-21 | 0,486 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks estandar (MMLU, GLUE, etc.) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8-1,0 GB solo para pesos, mas activaciones; en fp16 o bf16 baja a unos 0,4-0,5 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU recomendadas para produccion: T4, L4, A10G o A100 para alto throughput; cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (el modelo esta marcado como compatible con endpoints), y exportacion a ONNX si se necesita. No se documentan pesos GGUF ni integracion directa con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un encoder de 184 M de parametros se espera una latencia de milisegundos por frase en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-crowd-envent-writer | 184 M | no disponible | Emociones + appraisal (21 dims) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base (otros esquemas del mismo hub) | 184 M aprox. | no disponible | Emociones + appraisal segun esquema | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base, sin fine-tuning afectivo | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | 82 M | 512 tokens | Clasificacion emocional discreta (7 clases) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un unico corpus (crowd-enVent writer), lo que limita la generalizacion a otros dominios y generos textuales.
- La puntuacion de validacion de 0,486 es moderada; las predicciones dimensionales deben tratarse como senales aproximadas, no como medidas psicometricas.
- Solo soporta ingles; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de sobreinterpretacion: el modelo siempre devuelve puntuaciones, incluso para textos sin carga emocional clara.
- Los sesgos del corpus de entrenamiento (demografia de anotadores, dominio writer) pueden reflejarse en las predicciones.
- La licencia CC BY 4.0 permite uso comercial con atribucion; es necesario citar los papers del corpus de entrenamiento segun indica la model card.
- Requiere cargar de forma separada `heads.pt` y `card.json`; un uso incorrecto del modelo sin estas cabezas produce salidas incompletas.
- Los umbrales de las categorias emocionales estan fijados en `card.json` y no se han validado en dominios externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-crowd-envent-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Plataforma emotionanalysis.de: https://emotionanalysis.de
- Paper del corpus: Troiano, Oberlander, Klinger (2023). Dimensional Modeling of Emotions in Text with Appraisal Theories. Computational Linguistics 49(1).
