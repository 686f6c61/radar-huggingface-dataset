# fagankishiyev/bart-base-cnn-dailymail-summarizer

## Resumen

bart-base-cnn-dailymail-summarizer es un modelo de resumen abstractivo obtenido por ajuste fino (fine-tuning) de facebook/bart-base sobre un subconjunto aleatorio de 20.000 articulos del corpus CNN/DailyMail 3.0.0. Lo publica el usuario fagankishiyev en Hugging Face y su proposito es generar resumenes tipo "highlights" (viñetas informativas) a partir de noticias en ingles. El modelo es relevante como referencia ligera y reproducible: con solo 139 millones de parametros ofrece una mejora medible sobre la linea base Lead-3 en ROUGE, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Arquitectura BART (transformer encoder-decoder con desruido denoising autoencoder), 139.470.681 parametros totales y pesos en formato safetensors con un tamano de repositorio de 0,6 GB. El contexto de entrada efectivo esta limitado a 512 tokens porque el autor trunca los articulos a esa longitud durante el entrenamiento y la inferencia. Es un modelo unicamente en ingles, orientado al dominio de noticias estadounidenses y britanicas de 2007-2015.

Su interes practico es doble: por un lado, sirve como punto de partida barato para tareas de resumen de noticias en produccion con requisitos de latencia y coste bajos; por otro, su model card documenta resultados de evaluacion (ROUGE y BERTScore sobre 2.000 articulos de test) que permiten compararlo con alternativas mas grandes y decidir si la ganancia de calidad justifica el coste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder, seq2seq) |
| Parametros totales | 139.470.681 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens de entrada (truncado por el autor); salida de resumen, longitud no especificada |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; admite cuantizacion posterior via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | facebook/bart-base |
| Dataset de entrenamiento | abisee/cnn_dailymail (subconjunto aleatorio de 20.000 articulos) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de facebook/bart-base, un transformer encoder-decoder preentrenado con un objetivo de denoising (corrupcion de texto y reconstruccion). El ajuste fino se realizo sobre un subconjunto aleatorio de 20.000 articulos de CNN/DailyMail 3.0.0, con la entrada truncada a 512 tokens, 3 epocas de entrenamiento y una tasa de aprendizaje de 5e-05. No se documenta en la informacion disponible el tamano de batch, el optimizador, el esquema de decodificacion (beam search, greedy) ni si se aplico RLHF o DPO; el ajuste parece ser supervisado estandar sobre pares articulo-resumen.

La innovacion tecnica es limitada por diseno: se trata de un fine-tuning convencional de un modelo base conocido, sin decodificacion especulativa ni atencion lineal. La contribucion principal es la evaluacion comparativa contra la linea base Lead-3 (las tres primeras frases del articulo) sobre 2.000 articulos de test, que cuantifica la ganancia real del ajuste fino en un escenario de resumen de noticias.

## Capacidades

- Generacion de resumenes abstractivos de noticias en ingles, en estilo "highlights" (viñetas).
- Resumen de un solo documento con entrada de hasta 512 tokens.
- Generacion de texto condicionada a un articulo fuente (seq2seq).
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.
- No dispone de modo de razonamiento explicito (thinking mode), vision ni audio.
- No se documenta soporte de decodificacion especulativa ni de contexto largo mas alla de 512 tokens.

## Casos de uso

- Resumen de noticias en produccion con presupuesto ajustado: el modelo genera highlights de articulos de hasta 512 tokens con 139 millones de parametros, lo que permite desplegarlo en una sola GPU consumer y procesar lotes grandes con coste bajo.
- Preprocesado de boletines y agregadores RSS: dado un feed de noticias en ingles, el modelo produce resumenes de 60-80 palabras (media de 61,10 palabras en test) utiles para vistas de lista o newsletters.
- Generacion de meta-descripciones para SEO: a partir del cuerpo de una noticia, se obtiene un resumen corto y coherente que puede revisarse antes de publicar.
- Filtrado y triaje de articulos: resumir cientos de articulos al dia para que un editor humano decida cuales requieren lectura completa, reduciendo el tiempo de revision.
- Linea base interna para evaluacion de modelos de resumen: al estar entrenado sobre CNN/DailyMail y documentar ROUGE y BERTScore, sirve como referencia contra la que medir modelos mas grandes o propietarios en el mismo dominio.
- Prototipado rapido de pipelines de NLP: integrable en notebooks y scripts con transformers en pocas lineas, adecuado para validar una idea de producto de resumen antes de invertir en modelos mayores.
- Educacion y experimentacion: ejemplo reproducible de fine-tuning de BART para cursos de NLP, con hiperparametros y resultados de test documentados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 2.000 articulos de test aleatorios de CNN/DailyMail:

| Sistema | ROUGE-1 | ROUGE-2 | ROUGE-L | ROUGE-Lsum | BERTScore F1 | Palabras medias |
|---|---|---|---|---|---|---|
| Lead-3 baseline | 40,31 | 17,67 | 24,99 | 36,57 | 87,23 | 76,20 |
| bart-base-cnn-dailymail-summarizer | 41,64 | 18,93 | 28,38 | 38,62 | 88,68 | 61,10 |

La mejora sobre Lead-3 es de +1,33 en ROUGE-1, +1,26 en ROUGE-2, +3,39 en ROUGE-L y +2,05 en ROUGE-Lsum, con resumenes mas cortos (61,10 frente a 76,20 palabras). No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos mas memoria de activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- En fp16: alrededor de 0,3 GB de pesos, con margen para batch y activaciones en GPUs de 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) y GPUs de datacenter (A100, H100) para alto throughput; tambien funciona en CPU para volumenes moderados.
- Cabe en GPU consumer: si, en practicamente todas las GPUs con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), vLLM, TGI, llama.cpp (con conversion a GGUF), Ollama (con conversion) y ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 139 millones de parametros se espera latencia de decenas de milisegundos por articulo en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-1 (CNN/DM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bart-base-cnn-dailymail-summarizer | 139,5 M | 512 tokens | 41,64 | apache-2.0 | Hugging Face |
| facebook/bart-base (sin ajuste) | 139,4 M | 1024 tokens | no disponible | MIT | Hugging Face |
| facebook/bart-large-cnn | 406 M | 1024 tokens | no disponible en esta ficha | MIT | Hugging Face |
| Lead-3 baseline (extractivo) | no aplica | no aplica | 40,31 | no aplica | no aplica |

La comparacion con bart-large-cnn es la mas relevante por categoria (resumen de noticias CNN/DailyMail), pero no se dispone de sus cifras exactas en la informacion proporcionada; en la literatura habitual supera a bart-base en ROUGE a costa de triplicar parametros y VRAM. El modelo aqui descrito ofrece un equilibrio favorable en coste para despliegues con recursos limitados.

## Limitaciones y advertencias

- Entrenado solo con noticias estadounidenses y britanicas de 2007-2015: el vocabulario, los nombres propios y el estilo pueden no generalizar a otros dominios o epocas.
- Puede afirmar hechos que no aparecen en el articulo (alucinacion), tal como advierte el autor en la model card.
- Los articulos se truncan a 512 tokens, por lo que la segunda mitad de noticias largas no se tiene en cuenta al generar el resumen.
- Solo soporta ingles; no se documenta ningun otro idioma.
- Sesgos conocidos: no se documentan analisis de sesgo; al entrenarse con prensa anglosajona puede heredar sesgos editoriales de ese corpus.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.
- Para produccion, conviene validar los resumenes con revision humana o metricas automaticas, dado el riesgo de alucinacion y la ausencia de evaluacion fuera del dominio de noticias.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fagankishiyev/bart-base-cnn-dailymail-summarizer
- Modelo base: https://huggingface.co/facebook/bart-base
- Dataset: https://huggingface.co/datasets/abisee/cnn_dailymail
- Paper de BART: https://arxiv.org/abs/1910.13461
- Paper de CNN/DailyMail: https://arxiv.org/abs/1704.04368
