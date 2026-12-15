# alphaedge-ai/mmBERT-base-ydd-16384

## Resumen

mmBERT-base-ydd-16384 es una version recortada (trimmed) del modelo jhu-clsp/mmBERT-base, un encoder multilingue de tipo ModernBERT desarrollado por JHU CLSP. La variante ha sido optimizada especificamente para yiddish (codigo de idioma `ydd`) mediante reduccion del vocabulario, pasando de 256.000 a 16.384 tokens, lo que reduce el numero de parametros un 59,96% (de 306.939.648 a 122.914.560) y el peso en disco a aproximadamente 0,5 GB.

El modelo esta pensado para tareas de extraccion de caracteristicas y fill-mask en yiddish, con una huella de memoria mucho menor que el original. Es relevante porque permite desplegar un encoder multilingue moderno en entornos con recursos limitados o en aplicaciones especificas de un solo idioma, a costa de perder cobertura en otras lenguas.

La ficha se basa en los metadatos del Hub y en la model card del autor; no se dispone de informacion adicional sobre datos de entrenamiento, benchmarks o configuracion de inferencia mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica relacion `quantized` respecto al modelo base por reduccion de vocabulario) |
| Idiomas soportados | yiddish (`ydd`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 0,5 GB |
| Vocabulario | 16.384 tokens (frente a 256.000 del original) |
| Pipeline | fill-mask / feature-extraction |
| Modelo base | jhu-clsp/mmBERT-base |
| Dataset de minado | lbourdois/fineweb-2-trimming (125.061 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de mmBERT-base: un encoder transformer con mejoras propias de ModernBERT (atencion con rotacion posicional, capas eficientes y soporte para secuencias largas, segun la literatura del modelo base). No se ha reentrenado desde cero: se ha aplicado la tecnica de trimming descrita en el blog de Hugging Face, que consiste en reducir el vocabulario del tokenizer y recortar las filas correspondientes de la matriz de embeddings, conservando el resto de pesos del modelo original.

El proceso de seleccion de tokens se realizo sobre 125.061 textos del dataset `lbourdois/fineweb-2-trimming`, orientado a yiddish. El vocabulario resultante tiene 16.384 tokens, una reduccion del 93,60% respecto al original. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo fases de RLHF o DPO (en encoders de este tipo no es habitual).

## Capacidades

- Extraccion de caracteristicas (embeddings) para texto en yiddish, adecuada para clasificacion, clustering y recuperacion semantica.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Representaciones contextuales de secuencias, aprovechables como backbone para tareas downstream (NER, analisis de sentimiento, etc.) en yiddish.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Capacidad multilingue limitada: el propio autor advierte que el modelo puede no funcionar bien en otros idiomas distintos del yiddish, ya que se eliminaron tokens poco frecuentes en la seleccion.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Clasificacion de textos en yiddish: usar los embeddings del modelo como entrada para un clasificador ligero (regresion logistica o una cabeza lineal) en tareas como deteccion de spam, moderacion o categorizacion de noticias, aprovechando el bajo tamano del modelo (0,5 GB) para despliegues en CPU.
- Busqueda semantica en corpus yiddish: generar embeddings de documentos y consultas para un indice vectorial, con un coste de almacenamiento muy inferior al del mmBERT-base completo.
- Relleno de mascaras para asistencia de escritura: completar palabras o tokens enmascarados en textos yiddish, util en correctores o herramientas editoriales.
- Etiquetado de secuencias (NER, POS): afinar el encoder con una cabeza de clasificacion token a token sobre corpus anotados en yiddish, partiendo de un backbone ya adaptado al idioma.
- Analisis de redes sociales en yiddish: procesar grandes volumenes de mensajes con un modelo pequeno que cabe en memoria de una GPU consumer o incluso en CPU, para tareas de monitorizacion y analisis de tendencias.
- Backbone para investigacion linguistica: estudiar representaciones de un encoder moderno en una lengua de bajos recursos como el yiddish, con la ventaja de disponer de un modelo reducido y de licencia MIT para experimentacion reproducible.
- Despliegue en entornos con recursos limitados: servir la tarea de feature-extraction en contenedores pequenos o en dispositivos edge, donde el mmBERT-base original (306M parametros) resultaria excesivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos mas overhead de activaciones; en fp16/bf16 alrededor de 0,25 GB.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) y tambien en CPU para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; para alto throughput, A100 o H100 no son necesarias dado el tamano del modelo.
- Opciones de despliegue: `transformers` (segun el ejemplo de la model card), y en general cualquier runtime compatible con safetensors y arquitectura ModernBERT; no se documentan recetas especificas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-ydd-16384 | 122.914.560 | 16.384 | no disponible | MIT | Version trimmed para yiddish |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Modelo base multilingue original |
| Otros encoders multilingues (p. ej. XLM-R base) | no disponible en la informacion | no disponible | no disponible | no disponible | No se aportan datos comparativos |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en yiddish; el autor advierte explicitamente que puede rendir mal en otros idiomas porque se eliminaron tokens no frecuentes en la seleccion.
- Al derivar de un modelo recortado, el rendimiento puede degradarse respecto al mmBERT-base original en tareas que requieran vocabulario amplio o multilingue.
- No hay benchmarks publicados en la informacion disponible, por lo que el rendimiento real en tareas downstream no esta cuantificado.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser un encoder de extraccion de caracteristicas, el riesgo de generacion libre es limitado, pero los sesgos del corpus de minado (fineweb-2) pueden propagarse a los embeddings.
- Longitud de contexto no documentada; conviene verificar la configuracion del modelo base antes de usar secuencias largas.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de minado.
- El modelo tiene muy pocas descargas y likes en el Hub (2 descargas, 0 likes en el momento de la consulta), lo que sugiere poca validacion comunitaria.
- No se documentan recetas de cuantizacion ni formatos GGUF; para despliegues fuera de `transformers` habria que convertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-ydd-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
