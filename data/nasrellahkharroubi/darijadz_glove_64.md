# nasrellahkharroubi/DarijaDZ_glove_64

## Resumen

DarijaDZ_glove_64 es un conjunto de vectores de palabras (word embeddings) de 64 dimensiones entrenado con el algoritmo GloVe sobre el corpus DarijaDZ, un conjunto de documentos en darija argelina. Lo desarrolla el usuario nasrellahkharroubi y se distribuye a traves de Hugging Face con el formato safetensors.

El modelo resuelve un problema acotado pero relevante: la falta de representaciones vectoriales especificas para la darija argelina, una variante arabe poco cubierta por los modelos multilingues existentes y que aparece mezclada con escritura arabe, arabizi y frances. El vocabulario cubre 20.000 palabras y el tensor de embeddings tiene 20.000 x 64 (1.280.000 parametros), entrenado sobre aproximadamente 308 millones de tokens a nivel de palabra extraidos de un subconjunto de 10 millones de documentos del corpus.

Es relevante ahora porque facilita tareas basicas de procesamiento de lenguaje natural en darija (similitud lexica, clasificacion, agrupamiento, busqueda semantica de palabras) con un artefacto ligero y de distribucion sencilla, en un momento en que el interes por las variedades dialectales del arabe crece en investigacion y desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GloVe (modelo de embeddings estaticos, sin red neuronal ni mecanismo de atencion) |
| Parametros totales | 1.280.000 (tensor `embeddings` de 20.000 x 64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vectores estaticos por palabra; sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (los embeddings se almacenan en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | arq (darija argelina), con presencia de arabizi y frances en el corpus |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`), acompanado de `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo sigue el metodo GloVe, que aprende vectores estaticos de palabras a partir de matrices de co-ocurrencia global. En concreto, se empleo una ventana de 10 palabras, `x_max` de 100, alpha de 0.75, tasa de aprendizaje de 0.05 con AdaGrad, 50 epocas y un tamano de lote de 32.768. El resultado es un tensor de embeddings de 20.000 filas por 64 columnas acompanado de una lista de vocabulario (`vocab.json`) con una entrada por fila; la busqueda se realiza en minusculas.

Los datos de entrenamiento provienen de un subconjunto de 10 millones de documentos del corpus DarijaDZ (documentos con mas de 9 tokens, aproximadamente 308 millones de tokens a nivel de palabra), compuesto por comentarios de YouTube y TikTok en argelino en escritura arabe, arabizi y escrituras mixtas. No se documenta el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, lo cual es esperable en un modelo de embeddings. Tampoco se documentan innovaciones tecnicas adicionales como representaciones contextuales o subword tokenizacion; el modelo opera a nivel de palabra.

## Capacidades

- Representacion vectorial de palabras en darija argelina con vectores de 64 dimensiones.
- Calculo de similitud semantica entre palabras (por ejemplo, similitud coseno y recuperacion de vecinos mas cercanos).
- Soporte de vocabulario mixto: escritura arabe, arabizi y frances presentes en el corpus.
- Utilidad como capa de caracteristicas para tareas de clasificacion, agrupamiento y recuperacion.
- No dispone de generacion de texto, razonamiento ni capacidad de chat.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No incorpora capacidades multimodales (ni vision ni audio).
- No incorpora modo de pensamiento ni etiquetas think.

## Casos de uso

- Clasificacion de comentarios en redes sociales: usar los vectores como caracteristicas de entrada para modelos de clasificacion de sentimiento o toxicidad en comentarios de YouTube y TikTok en darija, agregando embeddings por oracion (por ejemplo, mediante media). El modelo se ajusta bien a un vocabulario de 20.000 palabras frecuentes.
- Busqueda semantica de palabras: calcular similitudes coseno entre la consulta y el vocabulario para construir diccionarios o glosarios de sinonimos y variantes dialectales.
- Normalizacion y exploracion lexical: agrupar palabras relacionadas (arabizi, arabe y frances) mediante vecinos mas cercanos para ayudar en tareas de normalizacion ortografica.
- Analisis exploratorio de corpus: visualizar relaciones entre palabras frecuentes con tecnicas como t-SNE (el propio autor publica una grafica de este tipo) para estudiar variacion dialectal y mezcla de lenguas.
- Caracteristicas para sistemas de recomendacion o filtrado de contenido: representar etiquetas y textos cortos en el espacio de embeddings para calcular afinidades.
- Docencia e investigacion en variedades dialectales: disponer de un artefacto ligero para experimentos comparativos con embeddings multilingues previos en tareas de darija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: completamente viable; el tensor ocupa aproximadamente 1,28 millones de valores (unos 5 MB en float32 y unos 2,5 MB en float16), por lo que cabe en cualquier maquina.
- GPU recomendadas: no se requieren; cualquier GPU consumer (incluso integradas) puede alojar el tensor sin problemas. GPU de datacenter como A100 o H100 no aportan ventaja significativa para este modelo.
- Cabe en cualquier GPU consumer: si, dado el tamano reducido del artefacto.
- Opciones de despliegue: carga directa con `safetensors` (y `huggingface_hub`), tal como muestra la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de embeddings estaticos.
- Latencia y throughput: no disponibles. La operacion de busqueda de vecinos mas cercanos sobre 20.000 x 64 es muy rapida, pero no se publican cifras medidas.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables especificos para darija argelina con los que realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- Cobertura limitada: palabras fuera del vocabulario de 20.000 entradas carecen de vector, lo que afecta a terminos raros, errores ortograficos y neologismos.
- Representaciones estaticas: cada palabra tiene un unico vector, por lo que no se capta la polisemia ni el contexto de uso, a diferencia de los modelos contextuales.
- Sesgos del corpus: entrenado con comentarios de YouTube y TikTok; puede reflejar sesgos de esas plataformas y de la demografia de sus usuarios, ademas de sobrerrepresentar lenguaje coloquial.
- Riesgo de alucinacion: no aplica directamente, ya que el modelo no genera texto; no obstante, las similitudes pueden inducir asociaciones enganosas cuando se usan como evidencia.
- Licencia no disponible: no se especifica la licencia en la ficha, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- Documentacion escasa: no hay datos de evaluacion, metadatos de pipeline ni cifras de rendimiento publicadas.
- Preprocesamiento requerido: el uso implica normalizar a minusculas y gestionar tokenizacion por palabra; no hay soporte de subunidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nasrellahkharroubi/DarijaDZ_glove_64
- Dataset DarijaDz: https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz
