# alphaedge-ai/mmBERT-small-amh-16384

## Resumen

mmBERT-small-amh-16384 es una version recortada del encoder multilingue jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada especificamente para el idioma amharico (codigo `am`). El modelo aplica la tecnica de *trimming* de vocabulario para reducir el tokenizador original de 256.000 tokens a solo 16.384, lo que se traduce en una reduccion del 93,60% en el tamano del vocabulario y del 65,49% en el numero total de parametros (de 140,5 millones a 48,5 millones).

El resultado es un encoder de arquitectura ModernBERT de tipo feature-extraction y fill-mask, muy ligero (0,2 GB en el repositorio) y con licencia MIT, pensado para tareas de representacion de texto y clasificacion en amharico con una huella de memoria muy reducida. Su relevancia actual radica en que permite desplegar un encoder multilingue moderno en entornos con recursos limitados, sacrificando cobertura de otros idiomas a cambio de eficiencia en un unico idioma objetivo.

La reduccion de vocabulario implica que el modelo puede degradarse en idiomas distintos del amharico, ya que los tokens poco frecuentes en ese idioma fueron eliminados durante el proceso de trimming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 corresponde al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | amharico (`am`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano de 0,2 GB, 32 descargas, 0 likes, creado el 2026-02-12 y actualizado el 2026-12-15. Modelo base: jhu-clsp/mmBERT-small (relacion `quantized`). Dataset de minado: lbourdois/fineweb-2-trimming.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-small, un encoder transformer moderno disenado para tareas de comprension y representacion de texto. Sobre esa base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face: se minan 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en amharico y se recorta el vocabulario de 256.000 a 16.384 entradas, eliminando los tokens poco usados en ese idioma.

La reduccion de vocabulario conlleva un recorte proporcional de la matriz de embeddings, que es la causa principal de la caida de parametros de 140,5 M a 48,5 M. No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, el uso de RLHF/DPO ni innovaciones tecnicas especificas mas alla del propio proceso de trimming. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers.

## Capacidades

- Extraccion de caracteristicas (feature-extraction) y generacion de representaciones de texto en amharico.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Clasificacion de texto y tareas derivadas de embeddings (sentimiento, topicos, etc.) mediante cabezales posteriores.
- Procesamiento de texto en un unico idioma: amharico.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento explicito, al ser un encoder y no un modelo generativo.
- No se documentan capacidades multilingues mas alla del amharico; de hecho, el autor advierte que el rendimiento en otros idiomas puede ser deficiente.

## Casos de uso

- Clasificacion de texto en amharico: usar los embeddings del modelo como entrada a un clasificador ligero (regresion logistica o MLP) para tareas como deteccion de spam, moderacion o categorizacion de noticias, aprovechando su reducido tamano de 48,5 M de parametros.
- Busqueda semantica y recuperacion de documentos en amharico: generar embeddings de pasajes y consultas para un motor de busqueda vectorial; el modelo cabe en CPU y reduce costes de indexacion frente al base de 140,5 M.
- Rellenado de huecos (fill-mask) para correccion o autocompletado: predecir tokens enmascarados en textos amharicos para herramientas de edicion o asistencia de escritura.
- Analisis de sentimiento en redes sociales en amharico: extraer representaciones de publicaciones y entrenar un cabezal de sentimiento con datos etiquetados, con inferencia de baja latencia en hardware modesto.
- Deduplicacion y agrupamiento de textos: calcular similitud coseno entre embeddings para agrupar documentos o detectar duplicados en corpus en amharico.
- Despliegue en entornos edge o servidores sin GPU: al ocupar 0,2 GB en disco y ~48,5 M de parametros, es viable ejecutarlo en CPU para pipelines de procesamiento por lotes de documentos en amharico.
- Filtrado previo en pipelines de datos: usar el modelo para puntuar o clasificar grandes volumenes de texto en amharico antes de pasarlos a un modelo generativo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de reduccion (vocabulario de 256.000 a 16.384 tokens, 93,60%; parametros de 140.493.696 a 48.481.152, 65,49%) y la afirmacion cualitativa de que el modelo recortado deberia comportarse de forma similar al original en el idioma objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp32 (48,5 M de parametros equivalen a ~194 MB de pesos); en fp16 ~97 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En caso de usar GPU, cualquier modelo consumer (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en iGPU.
- Opciones de despliegue: transformers (libreria indicada en el repositorio), con posibilidad de exportar a ONNX o usar en pipelines de sentence-transformers para embeddings. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (son orientados a modelos generativos, no a encoders de este tipo).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-amh-16384 | 48,5 M | 16.384 | no disponible | am | MIT |
| jhu-clsp/mmBERT-small (base) | 140,5 M | 256.000 | no disponible | multilingue | no disponible en la informacion |
| mBERT (bert-base-multilingual) | ~178 M | ~119.000 | 512 | multilingue | Apache 2.0 (segun conocimiento general, no en la informacion) |

El modelo recortado ofrece una huella de memoria aproximadamente tres veces menor que su base y un vocabulario mucho mas compacto, a cambio de perder cobertura multilingue. Frente a alternativas multilingues clasicas como mBERT, el recorte de parametros es sustancialmente mayor, aunque la comparacion de rendimiento no puede establecerse sin benchmarks publicados.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del amharico puede ser deficiente; no debe usarse como encoder multilingue general.
- No se han publicado benchmarks que confirmen que el rendimiento en amharico iguala al del modelo base; la afirmacion del autor es cualitativa.
- Al ser un encoder, no genera texto libre ni soporta tool calling, agentes o razonamiento multi-paso.
- Riesgo de sesgo y alucinacion no evaluado en la informacion disponible; al tratarse de un encoder, el riesgo de alucinacion se limita a las tareas derivadas (por ejemplo, fill-mask).
- Licencia MIT: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no se detalla en la informacion proporcionada.
- La longitud de contexto no esta documentada en la ficha; el sufijo "16384" del nombre alude al tamano de vocabulario, no al contexto, lo que puede inducir a confusion.
- El modelo tiene un uso muy limitado (32 descargas, 0 likes) y no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-amh-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mmBERT: https://arxiv.org/abs/2509.06888
