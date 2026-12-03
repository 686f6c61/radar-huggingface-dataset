# mradermacher/Koa-express-31B-qat-i1-GGUF

## Resumen

Koa-express-31B-qat-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo Koa-express-31B-qat, publicado originalmente por SF-Foundation. El autor de esta variante es mradermacher, un conocido creador de cuantizaciones que mantiene un catalogo amplio de modelos en formato GGUF para su uso con llama.cpp y derivados. El modelo base es un transformer denso de 32.106.631.740 parametros (aproximadamente 32,1 mil millones), segun los datos reales de safetensors, y esta orientado a tareas conversacionales en ingles.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~32B en hardware local gracias al formato GGUF y a la tecnica QAT (quantization-aware training) aplicada en el modelo base, que mejora la robustez frente a cuantizaciones agresivas. Las cuantizaciones i1 (imatrix) incluidas en este repositorio van desde ~7,7 GB (IQ1_S) hasta ~20,5 GB (Q4_1), lo que abre el abanico desde GPUs de consumo con poca VRAM hasta configuraciones de una sola GPU de 24 GB.

La informacion disponible no incluye detalles sobre la arquitectura interna, el dataset de entrenamiento, la longitud de contexto ni los resultados de benchmarks del modelo base; esta ficha se limita a lo que se puede verificar en la model card y en los metadatos de Hugging Face, indicando explicitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun la libreria transformers) |
| Parametros totales | 32.106.631.740 (~32,1B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-Q2_K_S, i1-IQ2_M, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1 (todas imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base SF-Foundation/Koa-express-31B-qat. Los metadatos indican que se carga con la libreria transformers y que es un modelo denso de aproximadamente 32,1 mil millones de parametros. El sufijo "qat" del nombre del modelo base sugiere que se aplico quantization-aware training, una tecnica que entrena el modelo simulando la cuantizacion durante el proceso de entrenamiento para reducir la perdida de calidad al convertir los pesos a precisiones bajas. Esta caracteristica es especialmente relevante para las cuantizaciones agresivas de 1 a 3 bits incluidas en este repositorio.

Las cuantizaciones de este repositorio son de tipo i1 (imatrix), generadas por mradermacher a partir de un fichero imatrix propio (incluido en el repo, de 0,1 GB) que se usa para ponderar la importancia de cada tensor durante la cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card tambien menciona que el modelo base es un modelo de vision ("This is a vision model"), pero los ficheros mmproj, si existen, estarian en el repositorio estatico de cuantizaciones (mradermacher/Koa-express-31B-qat-GGUF), no en este.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Posible soporte de vision: la model card indica que el modelo base es un modelo de vision, aunque los ficheros mmproj no se incluyen en este repositorio i1 y habria que buscarlos en el repositorio estatico.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede desplegarse en la infraestructura de Inference Endpoints de Hugging Face.
- Ejecucion local mediante llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, koboldcpp, entre otras).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Despliegue local en estaciones de trabajo con una sola GPU de 24 GB: la cuantizacion i1-Q4_K_M (~19,6 GB) cabe en una RTX 4090 o RTX 3090, permitiendo ejecutar un modelo de ~32B en hardware de consumo con calidad cercana a la original.
- Prototipado de asistentes conversacionales en ingles: el modelo esta etiquetado como conversacional y puede usarse para construir chatbots de uso interno sin depender de APIs externas, con los datos permaneciendo en la infraestructura propia.
- Evaluacion de cuantizaciones QAT: al incluir 20 variantes de cuantizacion desde IQ1_S hasta Q4_1, el repositorio sirve para comparar la degradacion de calidad de un modelo entrenado con QAT frente a cuantizaciones post-entrenamiento convencionales.
- Inferencia en CPU o configuraciones hibridas CPU/GPU: las variantes de menor tamano (IQ1_S de 7,7 GB, IQ2_XXS de 9,2 GB) permiten ejecutar el modelo en equipos sin GPU dedicada o con VRAM limitada, a costa de una perdida notable de calidad.
- Integracion en pipelines de generacion aumentada por recuperacion (RAG): el modelo puede actuar como generador en sistemas RAG en ingles, siempre que se valide su comportamiento con contextos largos, dado que la longitud de contexto no esta documentada.
- Experimentacion con modelos de vision en local: si se obtienen los ficheros mmproj del repositorio estatico, el modelo podria emplearse para tareas de descripcion de imagenes o VQA en ingles, aunque esta capacidad no esta confirmada en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion elegida (los tamanos de fichero son los indicados en la model card):
  - i1-IQ1_S: ~7,7 GB
  - i1-IQ2_XXS: ~9,2 GB
  - i1-IQ3_S: ~14,5 GB
  - i1-Q4_K_S: ~18,7 GB
  - i1-Q4_K_M: ~19,6 GB (recomendada por el autor como "fast, recommended")
  - i1-Q4_1: ~20,5 GB
- GPU recomendadas: para las cuantizaciones de 4 bits, una RTX 4090 o RTX 3090 (24 GB) es suficiente; para las variantes de 1 a 3 bits, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080 pueden alojar el modelo completo. En entornos profesionales, A100 o H100 permiten ejecutar las cuantizaciones de mayor calidad con margen para contexto adicional.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones de 4 bits, y en GPUs de 12-16 GB con cuantizaciones de 2-3 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; tambien es compatible con endpoints de Hugging Face segun los metadatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, se puede comparar con otros modelos densos de ~30B en formato GGUF, pero sin datos de benchmarks no se ofrece tabla comparativa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Koa-express-31B-qat (este repo, cuantizado) | ~32,1B | no disponible | no disponible | GGUF |
| Alternativas de ~30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia del modelo base no esta indicada en la informacion disponible; antes de un uso comercial es imprescindible consultar la model card del modelo original SF-Foundation/Koa-express-31B-qat.
- El modelo solo declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar casos de uso con documentos largos sin una validacion previa.
- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S) degradan notablemente la calidad; el propio autor las describe como "for the desperate" o "very low quality".
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se dispone de datos especificos sobre la tasa de alucinacion de este modelo.
- La model card menciona que el modelo base es de vision, pero los ficheros mmproj no estan en este repositorio; un despliegue multimodal requeriria descargarlos del repositorio estatico y verificar su compatibilidad.
- El repositorio tiene un tamano total de 278,7 GB debido a la gran cantidad de cuantizaciones; conviene descargar solo el fichero necesario.
- No se han publicado benchmarks, por lo que no se puede verificar el rendimiento real frente a modelos de tamano similar.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Koa-express-31B-qat-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye posibles mmproj): https://huggingface.co/mradermacher/Koa-express-31B-qat-GGUF
- Modelo base: https://huggingface.co/SF-Foundation/Koa-express-31B-qat
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#Koa-express-31B-qat-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH (patrocinador del autor): https://www.nethype.de/
