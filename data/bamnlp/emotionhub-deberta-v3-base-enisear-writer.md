# bamnlp/emotionhub-deberta-v3-base-enisear-writer

## Resumen

emotionhub-deberta-v3-base-enisear-writer es un clasificador de emociones en ingles desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se trata de un ajuste fino de microsoft/deberta-v3-base, un transformer encoder de 184 millones de parametros, especializado en la tarea de clasificacion multi-etiqueta de emociones sobre texto.

El modelo resuelve un problema concreto: dado un texto en ingles, asigna una probabilidad independiente a cada una de seis emociones (anger, disgust, fear, joy, sadness, shame_guilt) mediante una activacion sigmoide sobre los logits, permitiendo que un mismo texto active varias emociones simultaneamente. Incorpora umbrales de decision ajustados por emocion (por ejemplo 0.20 para sadness y 0.90 para disgust), lo que refleja el desbalanceo del corpus de entrenamiento.

Es relevante para tareas de analisis de emociones en texto, moderacion de contenido, investigacion en psicologia computacional y sistemas de monitorizacion de bienestar, aunque su alcance es limitado: solo ingles, solo seis etiquetas y un unico corpus de entrenamiento (enISEAR writer). El repositorio ocupa 0.4 GB y los pesos estan en float16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3), clasificacion multi-etiqueta con cabeza sigmoide |
| Parametros totales | 184.426.758 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un transformer encoder con atencion desenredada (disentangled attention) y embeddings de posicion relativos, adaptado aqui como clasificador de secuencias con una cabeza de seis salidas y funcion de perdida multi-etiqueta (sigmoide por etiqueta, no softmax). Los pesos se publican en float16.

El ajuste fino se realizo sobre el corpus enISEAR en su variante "writer" (Troiano, Pado y Klinger, 2019, ACL), un corpus de eventos emocionales en ingles anotado por multitud. El autor indica un entrenamiento con semilla 13 y reporta un macro-F1 de validacion de 0.849. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un encoder de clasificacion). Los umbrales por emocion estan calibrados y almacenados en card.json: anger 0.50, disgust 0.90, fear 0.50, joy 0.80, sadness 0.20, shame_guilt 0.90.

## Capacidades

- Clasificacion multi-etiqueta de emociones en texto en ingles con seis categorias: anger, disgust, fear, joy, sadness y shame_guilt.
- Salida de una probabilidad independiente por emocion mediante sigmoide sobre los logits.
- Aplicacion de umbrales ajustados por emocion, con regla de respaldo que devuelve la emocion mas probable si ninguna supera su umbral.
- Procesamiento por lotes de textos con padding y truncamiento (el ejemplo de la model card usa max_length=256).
- Integracion con la libreria transformers (AutoModelForSequenceClassification, AutoTokenizer) y con text-embeddings-inference segun los tags del repositorio.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Moderacion de contenido y deteccion de toxicidad emocional: el modelo permite etiquetar comentarios con emociones negativas (anger, disgust) para priorizar revision humana, usando los umbrales calibrados para reducir falsos positivos en disgust.
- Monitorizacion de bienestar en plataformas de soporte: analizar mensajes de usuarios y detectar senales de sadness o shame_guilt con umbral bajo (0.20 para sadness) para derivar a recursos de ayuda.
- Analisis de opiniones de clientes: clasificar resenas o tickets en las seis emociones para segmentar la retroalimentacion y detectar quejas con carga de anger o disgust.
- Investigacion en psicologia computacional: etiquetar corpus de eventos emocionales en ingles de forma automatica y reproducible, aprovechando que el modelo fue entrenado sobre enISEAR y reporta macro-F1 de validacion.
- Analisis de redes sociales y estudios de opinion: procesar grandes volumenes de texto en ingles con un encoder de 184 millones de parametros, viable en GPU de consumo, para medir la distribucion emocional de conversaciones.
- Enriquecimiento de pipelines de datos: anadir caracteristicas emocionales multi-etiqueta a datasets de NLP antes de tareas posteriores como clasificacion de sentimiento o resumen.
- Filtrado previo en sistemas de atencion al cliente: detectar frustracion (anger, disgust) en correos entrantes y enrutar los casos a agentes especializados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 (validacion) | 0.849 | enISEAR (writer), semilla 13 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones directas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4 GB en float16 para los pesos; en la practica, entre 1 y 2 GB con overhead de activaciones y tokenizador para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo se justifican para throughput masivo por lotes.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien es viable en CPU para volumenes moderados.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference segun los tags del repositorio, y servidores de inferencia estandar compatibles con endpoints. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por lote en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-enisear-writer | 184 M | no disponible (uso a 256 tokens) | Clasificacion multi-etiqueta de 6 emociones, en | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base, sin cabeza de clasificacion | MIT | Hugging Face |
| Modelos GoEmotions (p. ej. ajustes de RoBERTa) | ~125-355 M | 512 tokens | Clasificacion multi-etiqueta de 27 emociones, en | variable | Hugging Face |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible en la informacion proporcionada. Frente a microsoft/deberta-v3-base, este modelo anade una cabeza de clasificacion entrenada y umbrales calibrados; frente a los ajustes sobre GoEmotions, cubre un conjunto de etiquetas mas reducido y orientado a eventos emocionales.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre enISEAR (writer), un unico corpus de eventos emocionales; la generalizacion a otros dominios o registros no esta validada.
- Solo admite ingles; no hay soporte multilingue.
- Solo seis etiquetas, lo que limita la granularidad frente a taxonomias mas amplias como GoEmotions.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas en textos ambiguos, ironicos o con emociones mixtas.
- Los umbrales por emocion estan calibrados para este corpus; trasladarlos a otro dominio puede desequilibrar precision y recall, por lo que conviene reajustarlos.
- Sesgos potenciales derivados de la anotacion por multitud de enISEAR y de la distribucion del corpus; no se documentan analisis de sesgo en la informacion disponible.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar los papers de los corpus de entrenamiento segun indica el autor.
- El modelo se publico en noviembre de 2026 y cuenta con 2 descargas y 0 likes, por lo que no hay validacion externa ni reportes de la comunidad.
- Para produccion se recomienda fijar la version del repositorio y validar el rendimiento en el dominio objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-enisear-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus enISEAR: Troiano, Pado, Klinger (2019), "Crowdsourcing and Validating Event-focused Emotion Corpora for German and English", ACL.
