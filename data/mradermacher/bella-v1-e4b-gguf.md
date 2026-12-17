# mradermacher/bella-v1-e4b-GGUF

## Resumen

bella-v1-e4b-GGUF es la version cuantizada en formato GGUF del modelo bella-v1-e4b, publicada por el usuario mradermacher a partir del modelo base juiceb0xc0de/bella-v1-e4b. Se trata de un modelo de generacion de texto conversacional de aproximadamente 7.518 millones de parametros, derivado de la arquitectura Gemma 4 (etiqueta `gemma4`) y afinado mediante SFT con las librerias Unsloth y TRL. El modelo esta pensado para inferencia local y despliegue ligero gracias a su empaquetado en GGUF.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas listas para usar en motores compatibles con GGUF (llama.cpp, Ollama, entre otros), cubriendo desde Q2_K (4,5 GB) hasta f16 (15,1 GB), ademas de suplementos multimodales mmproj en Q8_0 y f16. Esto permite ejecutar el modelo en hardware de consumo con requisitos de memoria reducidos, manteniendo la licencia permisiva Apache 2.0 del modelo base.

El modelo esta orientado a conversacion y generacion de texto en ingles, con soporte multimodal implicito por la presencia de ficheros mmproj. No se dispone de informacion detallada sobre la longitud de contexto, el dataset de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (etiqueta `gemma4`), afinado con SFT |
| Parametros totales | 7.518.069.290 (~7,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base juiceb0xc0de/bella-v1-e4b emplea una arquitectura de tipo Gemma 4, segun la etiqueta `gemma4` de la model card, y ha sido afinado mediante SFT (supervised fine-tuning) utilizando las librerias Unsloth y TRL. La nomenclatura "e4b" sugiere una variante de 4 mil millones de parametros efectivos, aunque el recuento de pesos completo en el Hub es de 7.518.069.290 parametros, lo que apunta a una posible arquitectura con parametros compartidos o embeddings de gran tamano.

La publicacion de mradermacher corresponde a cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) generadas a partir del modelo original. Se menciona tambien la existencia de cuantizaciones ponderadas/imatrix en un repositorio separado (bella-v1-e4b-i1-GGUF). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (`conversational`).
- Capacidad multimodal implicita: la presencia de ficheros `mmproj-Q8_0` y `mmproj-f16` indica soporte de entrada de imagenes/vision mediante proyector multimodal.
- Inferencia compatible con text-generation-inference (TGI) y endpoints compatibles segun las etiquetas del Hub.
- Ejecucion local mediante motores GGUF (llama.cpp y derivados).
- No se documentan capacidades especificas de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento en la informacion disponible.
- Soporte multilingue limitado al ingles segun los metadatos.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse en un portatil o estacion de trabajo con GPU de consumo usando cuantizaciones Q4_K_M (5,4 GB) o Q5_K_M (5,9 GB), ofreciendo respuestas conversacionales sin depender de la nube.
- Prototipado rapido de chatbots: al estar disponible en GGUF y ser compatible con endpoints tipo TGI, permite montar un servicio de chat en minutos con Ollama o llama.cpp para validar ideas de producto.
- Procesamiento de imagenes con descripcion textual: los ficheros mmproj permiten alimentar imagenes al modelo en motores compatibles (por ejemplo, llama.cpp con soporte multimodal) para tareas de descripcion o respuesta visual en ingles.
- Inferencia en entornos con recursos limitados: la cuantizacion Q2_K (4,5 GB) o Q3_K_S (4,8 GB) permite ejecutar el modelo en GPUs de 6-8 GB de VRAM o incluso en CPU con RAM suficiente, util para pruebas en equipos modestos.
- Generacion de texto por lotes en pipelines de investigacion: al ser un modelo de 7,5 B con licencia Apache 2.0, puede integrarse en experimentos academicos de generacion de texto sin restricciones comerciales.
- Fine-tuning posterior y experimentacion: el modelo base en safetensors y la licencia permisiva facilitan su uso como punto de partida para ajustes adicionales con Unsloth o TRL, reutilizando el mismo stack de entrenamiento declarado.
- Despliegue en servidores de inferencia compatibles con GGUF: integracion en servicios que consumen GGUF via llama.cpp server o TGI con backend adecuado para servir la API de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~4,5 GB; Q3_K_S ~4,8 GB; Q3_K_M ~5,0 GB; Q3_K_L ~5,1 GB; IQ4_XS ~5,2 GB; Q4_K_S ~5,3 GB; Q4_K_M ~5,4 GB; Q5_K_S ~5,8 GB; Q5_K_M ~5,9 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15,1 GB. Anadir ~0,7 GB (mmproj-Q8_0) o ~1,1 GB (mmproj-f16) si se usa la parte multimodal.
- GPU recomendadas: para Q4_K_M/Q5_K_M, GPUs de 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB); para Q8_0, GPUs de 12-16 GB (RTX 4080, RTX 4090); para f16, GPUs de 24 GB o superiores (RTX 3090, RTX 4090, A5000) o A100/H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q6_K en GPUs de 8-12 GB; Q8_0 en GPUs de 16 GB; f16 requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF; el modelo base tambien es compatible con transformers y text-generation-inference segun las etiquetas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| bella-v1-e4b-GGUF | ~7,5 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas de Gemma 4 afinado con SFT; multimodal via mmproj |
| Modelo base juiceb0xc0de/bella-v1-e4b | ~7,5 B | no disponible | Apache 2.0 | safetensors | Version sin cuantizar; mismo rendimiento de referencia |
| bella-v1-e4b-i1-GGUF | ~7,5 B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas/imatrix del mismo modelo base |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no disponible; no se puede asumir una ventana concreta sin consultar el modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo conversacional afinado con SFT, puede generar contenido incorrecto con apariencia plausible.
- Sesgos: no hay informacion sobre el dataset de entrenamiento ni sobre sesgos conocidos.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base juiceb0xc0de/bella-v1-e4b y de Gemma 4 si aplican terminos adicionales.
- Cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como rapidas y recomendadas.
- El f16 (15,1 GB) se describe como "overkill" para el tamano del modelo.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en produccion sin validacion previa.
- La fecha de creacion del repositorio (2026-12-14) y el bajo numero de likes (0) indican un modelo poco validado por la comunidad; conviene realizar pruebas propias antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/bella-v1-e4b-GGUF
- Modelo base: https://huggingface.co/juiceb0xc0de/bella-v1-e4b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/bella-v1-e4b-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#bella-v1-e4b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
