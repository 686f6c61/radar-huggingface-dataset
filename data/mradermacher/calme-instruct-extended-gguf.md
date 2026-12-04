# mradermacher/Calme-Instruct-Extended-GGUF

## Resumen

Calme-Instruct-Extended es un modelo de lenguaje de aproximadamente 9.000 millones de parametros (8.986.628.096 segun los pesos en safetensors) obtenido mediante tecnicas de fusion (merge) con mergekit. El modelo original fue publicado por arcee-ai, y esta ficha concreta corresponde a la cuantizacion GGUF realizada por mradermacher, un conocido creador de cuantizaciones estaticas para la comunidad de llama.cpp.

El modelo parte de MaziyarPanahi/Calme-7B-Instruct-v0.1.1 como referencia de linaje y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Esta pensado para tareas conversacionales (pipeline conversational) y su idioma declarado es unicamente el ingles.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta f16), lo que permite desplegarlo en hardware de consumo con requisitos de VRAM muy dispares, desde unos 3,5 GB hasta 18,1 GB. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible; derivado de un merge con mergekit) |
| Parametros totales | 8.986.628.096 (aprox. 9B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer derivado de un proceso de fusion de modelos mediante mergekit. El modelo base es arcee-ai/Calme-Instruct-Extended, y en sus etiquetas aparece como referencia MaziyarPanahi/Calme-7B-Instruct-v0.1.1, lo que sugiere que el merge combina componentes de modelos de la familia Calme. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

Esta publicacion concreta es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) realizada por mradermacher sobre el modelo original. Existe ademas una version con cuantizaciones ponderadas/imatrix en un repositorio separado (Calme-Instruct-Extended-i1-GGUF), que suele ofrecer mejor calidad por tamano que las cuantizaciones estaticas equivalentes. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado (conversational).
- Orientado a instrucciones (Instruct), lo que implica seguimiento de prompts y formato de chat.
- Capacidades de razonamiento y codigo: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional en ingles para entornos de desarrollo: el modelo puede gestionar dialogos multi-turno en ingles y desplegarse localmente con llama.cpp u Ollama, lo que resulta util para prototipos sin dependencia de APIs externas.
- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_S y Q4_K_M (5,2 y 5,5 GB), cabe en GPUs de gama media con 8 GB de VRAM, permitiendo experimentacion local a bajo coste.
- Generacion de texto en pipelines offline: al ser un GGUF con licencia Apache 2.0, puede integrarse en herramientas de procesamiento por lotes de documentos en ingles sin restricciones comerciales.
- Chatbots de soporte en ingles para productos internos: su naturaleza Instruct y su tamano moderado permiten servirlo en una sola GPU para cargas de baja concurrencia.
- Evaluacion comparativa de tecnicas de merge: al ser un modelo fusionado, sirve como caso de estudio para investigadores que analizan el comportamiento de merges con mergekit frente a modelos entrenados de forma tradicional.
- Prototipado rapido en estaciones de trabajo: la version Q8_0 (9,7 GB) o f16 (18,1 GB) permite pruebas de calidad maxima en GPUs de 16-24 GB antes de decidir una cuantizacion menor para produccion.
- Fine-tuning ligero o evaluacion academica: la licencia permisiva y el formato safetensors del modelo base facilitan su uso como punto de partida en experimentos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,5 GB; Q3_K_S ~4,0 GB; Q3_K_M ~4,5 GB; Q3_K_L ~4,8 GB; IQ4_XS ~5,0 GB; Q4_K_S ~5,2 GB; Q4_K_M ~5,5 GB; Q5_K_S ~6,3 GB; Q5_K_M ~6,5 GB; Q6_K ~7,5 GB; Q8_0 ~9,7 GB; f16 ~18,1 GB.
- GPU recomendadas: para Q4_K_M basta una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB; para Q8_0 se recomienda una RTX 4090 (24 GB) o una A100/H100; para f16 se necesita al menos 24 GB de VRAM o reparto entre GPU y CPU.
- Cabe en GPU de consumo: si, desde modelos con 6-8 GB de VRAM usando cuantizaciones Q2-Q4, y con holgura en tarjetas de 12-16 GB con Q4-Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI, aunque no se confirma soporte especifico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Calme-Instruct-Extended (esta ficha) | ~9B | no disponible | Apache 2.0 | GGUF, safetensors | Merge con mergekit; solo ingles |
| MaziyarPanahi/Calme-7B-Instruct-v0.1.1 | ~7B | no disponible | no disponible | safetensors | Referencia de linaje del merge |
| arcee-ai/Calme-Instruct-Extended | ~9B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, por lo que debe validarse en produccion.
- Sesgos: no hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Contexto: se desconoce la longitud maxima de contexto, lo que limita la planificacion de cargas con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos componentes del merge (no detalladas).
- Calidad de cuantizaciones bajas: Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real, o bien acudir a las cuantizaciones imatrix del repositorio i1.
- Procedencia del merge: al ser un modelo fusionado sin documentacion de entrenamiento, su comportamiento puede ser menos predecible que el de un modelo entrenado de forma explicita.
- Fecha de actualizacion del repositorio (2026-12-04) posterior a la de creacion; conviene revisar si los archivos han cambiado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Calme-Instruct-Extended-GGUF
- Modelo base: https://huggingface.co/arcee-ai/Calme-Instruct-Extended
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Calme-Instruct-Extended-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Calme-Instruct-Extended-GGUF
- Referencia de linaje: https://huggingface.co/MaziyarPanahi/Calme-7B-Instruct-v0.1.1
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
