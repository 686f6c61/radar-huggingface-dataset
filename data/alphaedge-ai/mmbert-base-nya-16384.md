# alphaedge-ai/mmBERT-base-nya-16384

## Resumen

mmBERT-base-nya-16384 es una version recortada (trimmed) del codificador multilingue jhu-clsp/mmBERT-base, publicada por alphaedge-ai y especializada en chichewa (codigo de idioma `ny`). El ajuste consiste en reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens mediante la tecnica de trimming, lo que elimina los tokens poco frecuentes en el idioma objetivo y reduce el numero de parametros del modelo de 306.939.648 a 122.914.560, un 59,96 % menos, con un tamano de repositorio de 0,5 GB.

El modelo conserva la arquitectura ModernBERT del original y se distribuye en formato safetensors para la libreria transformers, con pipeline de `fill-mask` y `feature-extraction`. Es relevante porque permite desplegar un codificador multilingue de calidad en entornos con memoria muy limitada cuando solo se necesita procesar chichewa, a costa de perder cobertura en el resto de idiomas.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se han publicado resultados de evaluacion especificos para esta version recortada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (codificador transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como `quantized` en los metadatos) |
| Idiomas soportados | chichewa (`ny`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un codificador multilingue de la familia ModernBERT descrito en el paper arXiv:2509.06888 (Marone et al., 2025). La modificacion aplicada es el trimming de vocabulario: se minaron 97.692 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en chichewa y se conservaron 16.384 entradas del vocabulario original de 256.000, lo que reduce tanto la matriz de embeddings como la cabeza de salida y, por tanto, el numero total de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni sobre si hubo fases de ajuste adicional (RLHF, DPO u otras) para esta version recortada. El autor indica que el modelo deberia rendir de forma similar al original en el idioma objetivo, pero que puede degradarse en otros idiomas porque se eliminaron tokens poco usados en chichewa.

## Capacidades

- Extraccion de caracteristicas (`feature-extraction`): genera representaciones contextuales por token o por secuencia para tareas downstream.
- Relleno de mascaras (`fill-mask`): prediccion de tokens enmascarados en textos en chichewa.
- Codificador bidireccional apto para clasificacion de texto, NER, similitud semantica y recuperacion, siempre que se anada una cabeza o se use como backbone.
- Procesamiento de chichewa como idioma principal; cobertura muy limitada en otros idiomas tras el recorte de vocabulario.
- No incluye generacion autoregresiva, tool calling, modo de razonamiento ni capacidades multimodales, al ser un codificador puro.

## Casos de uso

- Clasificacion de textos en chichewa: usar el modelo como backbone con una cabeza de clasificacion para moderacion de contenido, deteccion de spam o categorizacion de noticias en corpus en chichewa, aprovechando su huella reducida.
- Extraccion de entidades nombradas (NER): ajustar una cabeza token-classification sobre las representaciones del modelo para identificar personas, lugares y organizaciones en documentos en chichewa.
- Busqueda semantica y recuperacion: generar embeddings de frases o documentos en chichewa para indexar y recuperar informacion en sistemas de busqueda vectorial, con un coste de almacenamiento menor que el modelo original.
- Relleno de mascaras para asistencia de escritura: utilizar el pipeline `fill-mask` para sugerir palabras en textos incompletos en chichewa en herramientas de edicion.
- Analisis de sentimiento en redes sociales: clasificar publicaciones en chichewa con un modelo ligero desplegable en CPU o GPU de gama baja.
- Deduplicacion y agrupacion de documentos: calcular similitud entre textos en chichewa mediante embeddings para eliminar duplicados en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (122,9 M de parametros); en fp16 o bf16, alrededor de 0,25 GB, mas el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para cargas por lotes pequenas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente ONNX Runtime o Inferencia en CPU; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos generativos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-nya-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base (original) | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Modelos especificos para chichewa de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base: el recorte reduce el tamano un 59,96 % y el vocabulario un 93,60 %, a cambio de perder cobertura multilingue fuera de chichewa. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas; el rendimiento fuera de chichewa puede degradarse notablemente.
- No hay benchmarks publicados que confirmen el rendimiento en tareas downstream en chichewa.
- Al ser un codificador, no genera texto libre ni soporta razonamiento multi-paso ni tool calling.
- Riesgo de sesgos heredados del corpus de preentrenamiento del modelo base y del dataset de minado (fineweb-2-trimming), no evaluado en esta version.
- Licencia MIT: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base y del dataset de minado.
- La longitud de contexto no esta documentada en la informacion disponible; habria que consultar la del modelo base.
- El numero de descargas (30) y de likes (0) es muy bajo, por lo que no hay validacion comunitaria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-nya-16384
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
