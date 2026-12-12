# mradermacher/han-llm-7b-v2-GGUF

## Resumen

han-llm-7b-v2-GGUF es la distribucion en formato GGUF del modelo han-llm-7b-v2, un modelo de lenguaje de 7.268 millones de parametros especializado en tailandes y desarrollado originalmente por wannaphong. Esta version concreta ha sido cuantizada y publicada por mradermacher, un conocido mantenedor de cuantizaciones GGUF en Hugging Face, para facilitar su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve la necesidad de disponer de un LLM afinado para tailandes con licencia permisiva (Apache 2.0), algo poco comun en el ecosistema open source, donde la mayoria de modelos multilingues tratan el tailandes como idioma secundario. Al estar disponible en GGUF con cuantizaciones desde Q2_K hasta f16, permite desplegar el modelo en GPUs de gama media e incluso en CPU.

La relevancia actual radica en su combinacion de licencia Apache 2.0, tamano contenido (7B) y especializacion linguistica, lo que lo hace util para aplicaciones de procesamiento de lenguaje natural en tailandes sin depender de APIs propietarias. La model card del repositorio no incluye detalles sobre arquitectura interna, contexto o datos de entrenamiento mas alla del dataset de instrucciones utilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido del uso de transformers y del formato GGUF) |
| Parametros totales | 7.268.102.144 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el uso de la libreria transformers y el formato GGUF se infiere una arquitectura transformer decoder-only, pero no se confirma el numero de capas, dimensiones ocultas ni mecanismos de atencion concretos. Tampoco se especifica la longitud de contexto nativa.

Respecto al entrenamiento, la model card unicamente indica que el modelo base fue afinado sobre el dataset pythainlp/han-instruct-dataset-v2.0, un conjunto de datos de instrucciones en tailandes mantenido por PyThaiNLP. No se detalla el numero de tokens de preentrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Esta version GGUF es una cuantizacion estatica del modelo original, sin cambios en los pesos mas alla de la reduccion de precision; no se han publicado cuantizaciones con imatrix o ponderadas por el autor de esta distribucion.

## Capacidades

- Generacion de texto en tailandes, orientada a tareas conversacionales e instrucciones.
- Formato conversacional (tag conversational en el repositorio), adecuado para dialogos multi-turno.
- Afinado especificamente sobre un dataset de instrucciones en tailandes, lo que sugiere capacidad de seguir instrucciones en ese idioma.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite servirlo mediante infraestructura de inferencia estandar.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al tailandes segun el campo language del repositorio; no se confirma rendimiento en otros idiomas.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en dicho idioma gracias a su afinado sobre instrucciones, desplegado en local para evitar enviar datos de clientes a APIs externas.
- Procesamiento de documentos en tailandes: resumen y extraccion de informacion de textos administrativos o periodisticos tailandeses, aprovechando la especializacion linguistica del modelo.
- Asistentes conversacionales embebidos: al caber en cuantizaciones de 4-5 GB, puede integrarse en aplicaciones de escritorio o moviles con llama.cpp para asistentes en tailandes.
- Generacion de contenido editorial: redaccion asistida de borradores en tailandes para medios o marketing, con revision humana posterior.
- Traduccion asistida tailandes-castellano: aunque el modelo solo declara soporte de tailandes, puede usarse como componente de un pipeline de traduccion junto a un modelo especializado en castellano, con validacion de calidad.
- Investigacion en PLN tailandes: servir como linea base reproducible (licencia Apache 2.0) para experimentos academicos de evaluacion de modelos en tailandes.
- Prototipado rapido sin GPU dedicada: las cuantizaciones Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten ejecutar el modelo en CPU o GPUs de gama de entrada para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q3_K_M ~3,6 GB; Q3_K_L ~3,9 GB; IQ4_XS ~4,1 GB; Q4_K_S ~4,3 GB; Q4_K_M ~4,5 GB; Q5_K_S ~5,1 GB; Q5_K_M ~5,3 GB; Q6_K ~6,1 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB (mas overhead de contexto KV cache).
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4-Q8; RTX 4090 para f16 o Q8_0 con contexto amplio; A100/H100 no necesarias dado el tamano, pero validas para servir en produccion con vLLM (previa conversion a safetensors del modelo base).
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q3-Q4; las cuantizaciones Q2_K y Q3_K_S pueden ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF; el modelo base (safetensors) puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| han-llm-7b-v2-GGUF | 7,27B | no disponible | th | Apache 2.0 | GGUF |
| Typhoon (SCB 10X) | ~7B (variantes) | no disponible | th, en | no disponible en esta ficha | safetensors, GGUF |
| OpenThaiGPT | ~7B (variantes) | no disponible | th | no disponible en esta ficha | safetensors |
| Qwen2.5-7B | 7,6B | 128K | multilingue (incluye th) | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a la categoria de modelos de ~7B con soporte de tailandes. No se dispone de datos de rendimiento comparativo en benchmarks para han-llm-7b-v2, por lo que la eleccion entre estas alternativas deberia basarse en evaluacion propia sobre el dominio objetivo.

## Limitaciones y advertencias

- Especializacion monoidioma: el modelo declara unicamente tailandes; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion: como todo LLM de 7B sin datos de evaluacion publicados, puede generar informacion falsa con aparente seguridad; requiere validacion en produccion.
- Sesgos: no se documentan analisis de sesgo; el dataset pythainlp/han-instruct-dataset-v2.0 puede introducir sesgos culturales o linguisticos no evaluados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que dificulta justificar su eleccion en entornos exigentes.
- Contexto desconocido: al no documentarse la longitud de contexto, debe probarse empiricamente antes de disenar aplicaciones con ventanas largas.
- Cuantizaciones de baja precision: Q2_K y Q3_K_M pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality".
- Licencia Apache 2.0 permisiva para uso comercial, pero el usuario debe verificar las condiciones del dataset de entrenamiento subyacente si redistribuye derivados.
- Modelo de diciembre de 2024: puede estar superado por modelos multilingues mas recientes con mejor soporte de tailandes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/han-llm-7b-v2-GGUF
- Modelo base: https://huggingface.co/wannaphong/han-llm-7b-v2
- Dataset de instrucciones: https://huggingface.co/datasets/pythainlp/han-instruct-dataset-v2.0
- Pagina de descargas del autor: https://hf.tst.eu/model#han-llm-7b-v2-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
