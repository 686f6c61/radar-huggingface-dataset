# mradermacher/Carangas-4B-GGUF

## Resumen

Carangas-4B-GGUF es la version cuantizada en formato GGUF del modelo base Carangueijo-Labs/Carangas-4B, publicada por el usuario mradermacher. Se trata de un modelo conversacional de aproximadamente 4.205 millones de parametros, orientado principalmente al portugues de Brasil (pt-br) con soporte adicional de ingles, y distribuido bajo licencia Apache 2.0. El repositorio recoge un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta f16) pensadas para ejecucion local en CPU y GPU mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que permite desplegar un modelo de 4B en hardware de consumo sin necesidad de GPUs de datacenter, manteniendo el idioma portugues como foco principal. El modelo base fue desarrollado por Carangueijo-Labs, y esta variante GGUF actua como capa de distribucion para inferencia local, con 1.748 descargas registradas en el Hub.

No se dispone de informacion publica sobre la arquitectura interna, el dataset de entrenamiento ni la longitud de contexto del modelo base en los metadatos proporcionados, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer conversacional, segun tags) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en formato original de transformers |
| Tamano del repositorio | 39,2 GB (todas las cuantizaciones) |
| Modelo base | Carangueijo-Labs/Carangas-4B |
| Libreria | transformers |
| Pipeline | no disponible |
| Etiquetas | transformers, gguf, portuguese, pt-br, brazil, carangas, carangueijo-labs, apache-2.0, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura concreta del modelo base (tipo de atencion, uso de GQA, activaciones, normalizacion, etc.). Los metadatos indican que es un modelo conversacional de 4,2B de parametros, con etiquetas que apuntan a un transformer estandar para generacion de texto. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT.

La innovacion tecnica destacable de esta publicacion es la capa de cuantizacion: mradermacher ha generado cuantizaciones estaticas (no imatrix) en el rango de 2,1 GB (Q2_K) a 8,5 GB (f16), lo que permite ajustar el equilibrio entre calidad y huella de memoria. Ademas, se ofrece una variante con cuantizaciones ponderadas/imatrix en el repositorio hermano `mradermacher/Carangas-4B-i1-GGUF`, que suele ofrecer mejor perplejidad a igual tamano.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la model card, pero esperable en un modelo de 4B de proposito general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a portugues e ingles segun los tags del modelo.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Vision y audio: no disponibles.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente en portugues de Brasil: el modelo puede gestionar conversaciones multi-turno en pt-br con un coste de inferencia bajo (2,7-3,2 GB en cuantizaciones Q4/Q5), adecuado para despliegues en servidores modestos o incluso en local.
- Asistentes personales en portatil: con la cuantizacion Q4_K_M (2,8 GB) el modelo cabe en GPUs de consumo de 4-6 GB de VRAM y puede ejecutarse con llama.cpp u Ollama para tareas de resumen, redaccion y Q&A.
- Generacion de contenido en portugues: redaccion de correos, articulos y respuestas en pt-br con un modelo afinado para ese idioma, evitando el sesgo hacia el ingles de modelos genericos.
- Traduccion pt-br a en y viceversa: al soportar ambos idiomas, puede usarse en pipelines de traduccion ligera con latencia baja.
- Prototipado de chatbots y demos: el tag `endpoints_compatible` facilita su integracion en endpoints tipo OpenAI-compatible para pruebas rapidas.
- Educacion y tutoria en portugues: explicaciones de conceptos y ejercicios en pt-br con un modelo pequeno que puede correr en el aula o en equipos sin GPU dedicada.
- Filtrado y clasificacion de texto en pt-br: tareas de etiquetado o moderacion con coste computacional reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,1 GB; Q3_K_M ~2,4 GB; Q4_K_M ~2,8 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB.
- Con overhead de KV cache y runtime, anadir aproximadamente 0,5-2 GB segun longitud de contexto (la longitud exacta no esta disponible).
- GPU recomendadas: cualquier GPU con >=6 GB de VRAM para Q4_K_M (RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB con margen amplio). En A100/H100 el modelo queda sobredimensionado para la GPU, pero es valido para servir muchas instancias en paralelo.
- Cabe en GPU de consumo: si, en RTX 3060/4060/4070 y superiores usando Q4_K_M o Q5_K_M. En GPUs de 4 GB solo caben Q2_K o Q3_K_S con contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (llama-cpp-python, vLLM con soporte GGUF en versiones recientes). El modelo base puede servirse con transformers y TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Carangas-4B-GGUF (este) | ~4,2 B | no disponible | pt, en | Apache 2.0 | GGUF |
| Modelos 4B comparables (p. ej. Qwen2.5-3B/7B, Llama-3.2-3B) | 3-7 B | 32K-128K (segun modelo) | multilingue | variables (Apache 2.0 / Llama) | GGUF, safetensors |

No se dispone de datos de rendimiento comparativo del modelo Carangas-4B frente a alternativas, por lo que la comparativa se limita a parametros, licencia y formato. El principal diferenciador es el enfoque en portugues de Brasil, que no suele ser el idioma dominante en modelos generalistas del mismo tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar orientado a pt-br, puede presentar sesgos culturales y lexicos especificos de Brasil.
- Riesgo de alucinacion: esperable en un modelo de 4B sin datos de evaluacion publicados; conviene validar en tareas criticas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a portugues e ingles segun los tags.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base debe verificarse en su repositorio original por si hubiera terminos adicionales.
- Caveats para produccion: las cuantizaciones Q2_K, Q3_K_S y Q3_K_M degradan notablemente la calidad (la propia model card marca Q3_K_M como "lower quality"); para produccion se recomienda Q4_K_M o superior. Las cuantizaciones IQ/imatrix estan en otro repositorio (`Carangas-4B-i1-GGUF`) y suelen ofrecer mejor calidad a igual tamano.
- El repositorio ocupa 39,2 GB en total; descargar solo el archivo de cuantizacion necesario.
- No hay informacion sobre tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse su soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Carangas-4B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-4B
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Carangas-4B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Carangas-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
