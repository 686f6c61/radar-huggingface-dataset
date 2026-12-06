# immanuelpeter/Gemma4-31B-Vision

## Resumen

Gemma4-31B-Vision es un paquete de pesos extraidos del modelo multimodal Gemma 4 31B de Google DeepMind, publicado por el usuario immanuelpeter en Hugging Face. No se trata de un modelo generativo completo, sino de una extraccion quirurgica de dos componentes del modelo original: el codificador visual (Tower) y el proyector que conecta dicho codificador con el espacio de embeddings del modelo de lenguaje. El resultado es un extractor de caracteristicas de imagen puro, etiquetado con el pipeline `image-feature-extraction`.

La relevancia de este repositorio es practica: permite reutilizar el encoder visual de Gemma 4 sin cargar los 31.000 millones de parametros del modelo completo. El paquete ocupa 1,2 GB y contiene 569.550.384 parametros reales segun los tensores en safetensors, de los cuales 355 tensores corresponden al Tower y uno solo al proyector (una capa lineal de 1152 a 5376). Esto lo hace util para tareas de vision por computador que necesiten embeddings de imagen de alta calidad sin el coste de inferencia de un LLM multimodal completo.

El modelo base, Gemma 4 31B, es la cuarta generacion de la familia Gemma de Google, distribuida bajo licencia Apache 2.0. La extraccion conserva esa licencia y mantiene los pesos en BF16 originales, sin recuantizar. La model card incluye un test de paridad que verifica con `torch.equal` que los 355 tensores del Tower y el peso del proyector coinciden exactamente con los del modelo padre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (Tower) con 27 capas, 1152 dimensiones ocultas, 16 cabezas, 4304 dimensiones intermedias, patch size 16, pooling 3x3; proyector RMSNorm sin escala aprendida + Linear(1152, 5376) sin bias |
| Parametros totales | 569.550.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de extraccion de caracteristicas, no generativo) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en BF16) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El componente Tower es un transformer visual de 27 capas con 1152 dimensiones ocultas y 16 cabezas de atencion, con una dimension intermedia de 4304. Procesa imagenes con patch size de 16 y aplica un pooling de kernel 3x3, lo que reduce la resolucion espacial de los tokens visuales antes de la proyeccion. El proyector consta de una RMSNorm sin escala aprendida (scale-free) seguida de una capa lineal de 1152 a 5376 sin bias, que alinea la salida del Tower con la dimension de embedding del modelo de lenguaje de Gemma 4 31B.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO, ya que este repositorio solo redistribuye pesos extraidos. La model card remite al informe tecnico de Gemma 4 (arXiv:2607.02770) para detalles sobre el diseno del encoder visual. La innovacion tecnica de este paquete es la extraccion limpia: el script de reproduccion lee `model.vision_tower.*` y `model.embed_vision.*` del shard `model-00001-of-00002.safetensors` del modelo padre, elimina los prefijos y escribe los tensores BF16 originales sin modificaciones.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings visuales a partir de imagenes de entrada mediante el pipeline `image-feature-extraction`.
- Vision por computador de proposito general: al provenir de un encoder entrenado dentro de un LLM multimodal, los embeddings capturan informacion semantica de alto nivel.
- Proyeccion a espacio de 5376 dimensiones: la salida del proyector es compatible con la dimension de embedding del LLM de Gemma 4 31B.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es exclusivamente un extractor visual.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica, no procesa texto.
- No dispone de modo thinking, audio ni otras modalidades.

## Casos de uso

- Busqueda de imagenes por similitud: los embeddings de 5376 dimensiones permiten indexar un corpus de imagenes y recuperar las mas similares a una consulta mediante distancia coseno o producto escalar. El modelo es adecuado porque genera representaciones densas y semanticas sin necesidad de cargar el LLM completo.
- Clasificacion de imagenes con cabezas ligeras: congelando el Tower y entrenando un clasificador lineal o MLP sobre los embeddings, se puede construir un sistema de clasificacion con coste de entrenamiento bajo. La calidad del encoder de Gemma 4 reduce la necesidad de grandes datasets etiquetados.
- Deteccion de contenido visual inapropiado: los embeddings pueden alimentar un clasificador binario o multiclase para moderacion de imagenes en plataformas, aprovechando que el encoder fue entrenado a gran escala.
- Preprocesamiento para pipelines multimodales propios: si se construye un sistema que combina vision con un LLM distinto, este paquete proporciona el encoder visual y el proyector listos para usar, ahorrando el coste de entrenar un encoder desde cero.
- Extraccion de caracteristicas para clustering y analisis de datasets: agrupar imagenes por similitud visual en un pipeline de curacion de datos, deteccion de duplicados o analisis de distribucion de un corpus.
- Investigacion en interpretabilidad visual: al ser un Tower aislado con paridad exacta respecto al modelo padre, permite estudiar las representaciones internas del encoder de Gemma 4 sin la complejidad del LLM, por ejemplo con tecnicas de probing sobre las activaciones de las 27 capas.
- Sistemas de recomendacion visual: generar embeddings de productos o contenido visual para alimentar un motor de recomendacion basado en similitud, con latencia y memoria muy inferiores a las de un modelo multimodal completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion mencionada es un test de paridad (`torch.equal`) que confirma que los 355 tensores del Tower y el peso del proyector coinciden exactamente con los del modelo `google/gemma-4-31B-it`, pero no se aportan metricas de calidad de los embeddings (como recall en recuperacion o accuracy en clasificacion).

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 569,5 millones de parametros ocupan aproximadamente 1,14 GB, mas el overhead de activaciones y del framework (estimacion orientativa de 2 a 3 GB en total para lotes pequenos).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060 de 12 GB o superior es mas que suficiente. Para lotes grandes o alta concurrencia, A100 o H100 aportan mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, 4060, 4090, etc.) e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria nativa del repositorio), con soporte de `endpoints_compatible` segun los tags. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-31B-Vision (este) | 569,5 M | no aplica | Extraccion de caracteristicas de imagen | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | 31 B (aproximado, no confirmado) | no disponible | Multimodal generativo | Apache 2.0 | Hugging Face |
| CLIP ViT-L/14 | ~428 M (aproximado, no confirmado) | no aplica | Vision-lenguaje (embedding conjunto) | MIT (aproximado, no confirmado) | Hugging Face |
| SigLIP | no disponible | no aplica | Vision-lenguaje (embedding conjunto) | no disponible | Hugging Face |

La comparacion con CLIP y SigLIP es orientativa: ambos producen embeddings alineados entre imagen y texto, mientras que este paquete solo produce embeddings de imagen y requiere un LLM separado para cualquier tarea que implique texto. No se dispone de datos de rendimiento comparativo para establecer que modelo es superior en tareas concretas.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto, codigo ni respuestas. Intentar usarlo como LLM fallara.
- Solo procesa imagenes: no acepta entradas de texto, audio ni video.
- Sin datos de sesgo: no se ha publicado informacion sobre sesgos del encoder visual ni sobre la composicion demografica de sus datos de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden no capturar informacion relevante para tareas muy especificas (texto en imagenes, detalles de baja resolucion) y producir representaciones poco discriminativas.
- Limitaciones de contexto: al ser un extractor, la resolucion de entrada y el numero de parches estan fijados por el preprocesado de Gemma 4; imagenes muy grandes o de aspect ratio extremo pueden requerir redimensionado.
- Licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia especifica de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`), que conviene revisar por si impone terminos adicionales de uso aceptable.
- Repositorio de terceros: el autor no es Google; la trazabilidad depende del script de exportacion publicado, aunque el test de paridad con `torch.equal` mitiga el riesgo de pesos alterados.
- Sin garantias de mantenimiento: 94 descargas y 0 likes indican un proyecto de nicho; no hay compromiso de soporte ni actualizaciones.
- No hay informacion sobre cuantizaciones: al distribuirse solo en BF16, no se ofrecen versiones GGUF ni int8/int4, lo que limita el despliegue en entornos sin soporte de BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/immanuelpeter/Gemma4-31B-Vision
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Script de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/gemma4.py
- Script de exportacion: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/gemma4.py
- Ejemplo de inferencia: https://huggingface.co/immanuelpeter/Gemma4-31B-Vision/blob/main/examples/inference.py
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
