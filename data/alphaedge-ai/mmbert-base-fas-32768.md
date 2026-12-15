# alphaedge-ai/mmBERT-base-fas-32768

## Resumen

`alphaedge-ai/mmBERT-base-fas-32768` es una version reducida mediante *trimming* de vocabulario del modelo `jhu-clsp/mmBERT-base`, un encoder multilingue de arquitectura ModernBERT desarrollado por el grupo JHU CLSP. El proceso de trimming recorta el vocabulario original de 256.000 tokens a 32.768 tokens, seleccionados a partir de 200.000 textos en persa del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 55,86 % mas pequeno en parametros (135,5 M frente a 306,9 M) y un 87,20 % menos de vocabulario.

El modelo esta especializado en persa (`fa`) y se publica con pipeline `fill-mask` y `feature-extraction`, por lo que su uso principal es la generacion de representaciones contextuales y tareas de enmascaramiento de tokens, no la generacion libre de texto. Al ser un derivado cuantizado/recortado del modelo base, conserva la arquitectura y los pesos del encoder original pero con una matriz de embeddings mucho mas compacta, lo que reduce el consumo de memoria en inferencia y despliegue.

Es relevante ahora porque el trimming de vocabulario se ha consolidado como una tecnica practica para adaptar encoders multilingues de gran vocabulario a un idioma concreto sin reentrenar desde cero, manteniendo un rendimiento cercano al original en el idioma objetivo y reduciendo drasticamente el coste de almacenamiento y memoria. El modelo se distribuye bajo licencia MIT con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre indica 32.768, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag `base_model:quantized` se refiere al recorte de vocabulario, no a cuantizacion numerica) |
| Idiomas soportados | persa (`fa`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del `jhu-clsp/mmBERT-base`: un encoder transformer con atencion de contexto largo y mejoras de eficiencia propias de la familia ModernBERT, entrenado originalmente como encoder multilingue con aprendizaje de idiomas por annealing (paper arXiv:2509.06888). No se ha reentrenado desde cero: el proceso aplicado es trimming de vocabulario, es decir, se conservan los embeddings de los tokens mas frecuentes en persa y se eliminan el resto, reduciendo la matriz de embeddings de 256.000 a 32.768 entradas.

El dataset de minado para seleccionar el vocabulario fueron 200.000 textos persas de `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, si hubo fine-tuning posterior al recorte, ni sobre tecnicas de RLHF/DPO, ya que el modelo es un encoder y no un modelo generativo instruido. La model card advierte que el rendimiento puede degradarse en idiomas distintos del persa, porque los tokens no frecuentes en ese idioma fueron eliminados del vocabulario.

## Capacidades

- Generacion de representaciones contextuales (embeddings) para texto en persa mediante `AutoModel`.
- Relleno de mascaras (`fill-mask`) para prediccion de tokens enmascarados.
- Extraccion de caracteristicas para tareas downstream: clasificacion, NER, similitud semantica y recuperacion.
- Contexto largo (el identificador del modelo sugiere 32.768 tokens, aunque no se confirma en la model card).
- No soporta generacion de texto autoregresiva, tool calling, function calling ni razonamiento multi-paso, al ser un encoder.
- Capacidad multilingue limitada: el recorte de vocabulario esta optimizado para persa y puede degradar otros idiomas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de texto en persa: usar los embeddings del modelo como entrada para un clasificador ligero (regresion logistica o MLP) en tareas como deteccion de spam, analisis de sentimiento o moderacion de contenido, aprovechando el menor tamano del vocabulario para reducir memoria.
- Reconocimiento de entidades nombradas (NER) en persa: afinar el encoder con una cabeza de token classification para extraer personas, organizaciones y lugares en noticias o documentos.
- Busqueda semantica y recuperacion: generar embeddings de documentos y consultas en persa para un motor de busqueda vectorial, con un coste de almacenamiento menor que el modelo original de 256.000 tokens de vocabulario.
- Relleno de mascaras en herramientas de edicion: usar `fill-mask` para sugerir tokens faltantes en correccion ortografica o autocompletado de frases en persa.
- Analisis de similitud y deduplicacion: calcular similitud coseno entre pares de textos persas para agrupar documentos o detectar duplicados en corpus.
- Preprocesamiento en pipelines de NLP persa: sustituir el encoder multilingue completo por esta version recortada en entornos con memoria limitada, manteniendo un rendimiento cercano en persa segun la model card.
- Extraccion de caracteristicas para modelos downstream en produccion: integrar el encoder en un servicio de inferencia con transformers para tareas de embeddings en tiempo real, con un footprint de 0,5 GB en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de reduccion (vocabulario 87,20 %, parametros 55,86 %) y afirma que el modelo recortado "deberia rendir de forma similar al original" en persa, sin cifras concretas de MMLU, GLUE, F1 de NER ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 135,5 M de parametros; en fp32 ocupa aproximadamente 0,54 GB, en fp16 unos 0,27 GB y en int8 unos 0,14 GB, mas el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 1 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria indicada en la model card), y en principio ONNX Runtime o TorchScript para exportacion; no se mencionan vLLM, llama.cpp ni Ollama, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-fas-32768 | 135,5 M | 32.768 | no disponible (32.768 segun nombre) | MIT | Recorte de mmBERT-base para persa |
| jhu-clsp/mmBERT-base | 306,9 M | 256.000 | no disponible | MIT (segun modelo base) | Modelo original multilingue |
| Encoders persa tipo ParsBERT | no disponible | no disponible | no disponible | no disponible | Alternativa especifica para persa, sin datos en la informacion disponible |

La comparativa directa mas relevante es con el modelo original `jhu-clsp/mmBERT-base`: este derivado reduce parametros un 55,86 % y vocabulario un 87,20 %, a cambio de perder cobertura multilingue fuera del persa. No se dispone de datos de benchmarks para comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un encoder multilingue entrenado con datos web, puede heredar sesgos del corpus original.
- Riesgo de alucinacion: no aplica de forma directa al ser un encoder, pero `fill-mask` puede producir predicciones incorrectas en contextos ambiguos.
- Limitaciones de contexto o idioma: el recorte de vocabulario esta optimizado para persa; el rendimiento en otros idiomas puede degradarse notablemente, segun advierte la model card.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; no obstante, conviene revisar la licencia del modelo base `jhu-clsp/mmBERT-base` por si impone condiciones adicionales.
- Caveats para produccion: el modelo no es generativo y no soporta tool calling ni agentes; el pipeline `fill-mask` y `feature-extraction` requiere cabezas downstream para tareas concretas. El tag `base_model:quantized` refleja el recorte de vocabulario, no una cuantizacion numerica de pesos.
- El numero de descargas (22) y likes (0) es bajo, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-fas-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
