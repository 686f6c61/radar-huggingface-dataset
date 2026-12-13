# mradermacher/Llama-NenoCore-8B-i1-GGUF

## Resumen

Llama-NenoCore-8B-i1-GGUF es una coleccion de cuantizaciones GGUF, generadas con imatrix, del modelo base quantile-labs/Llama-NenoCore-8B, un ajuste fino de Llama 3.1 de 8B orientado al suajili (sw) y al ingles (en). El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema GGUF conocido por publicar versiones optimizadas de modelos populares para su uso con llama.cpp. El modelo base incorpora una expansion de vocabulario y un tokenizador adaptado al suajili, lo que lo hace especialmente relevante para tareas de traduccion y procesamiento de lenguas africanas de bajos recursos.

El modelo cuenta con 8.071.221.312 parametros totales (un transformer denso de la familia Llama 3.1, sin mezcla de expertos) y hereda la licencia Llama 3.1. Esta publicacion concreta no es un modelo nuevo, sino un conjunto de pesos cuantizados en formato GGUF que abarca desde IQ1_S (2,1 GB) hasta Q6_K (6,7 GB), pasando por las variantes i1-IQ2, i1-IQ3, i1-IQ4, i1-Q4_K_M y i1-Q5_K_M, entre otras. El repositorio ocupa 94,4 GB e incluye tambien el fichero imatrix empleado para generar las cuantizaciones.

Su relevancia practica reside en que permite ejecutar un modelo de 8B especializado en suajili en hardware de consumo, algo poco habitual en el ecosistema de modelos abiertos, donde la cobertura de lenguas africanas es limitada. La ficha se centra en la informacion disponible; los detalles de entrenamiento del modelo base no se detallan en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Llama 3.1 (hereda la arquitectura del modelo base) |
| Parametros totales | 8.071.221.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | suajili (sw) e ingles (en), segun la model card del modelo base |
| Licencia | Llama 3.1 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Llama 3.1 de 8B, por lo que conserva la arquitectura transformer densa de dicha familia, con su esquema de atencion y su tokenizador original modificado mediante una expansion de vocabulario orientada al suajili. La model card del modelo base (quantile-labs/Llama-NenoCore-8B) menciona el uso de los datasets google/smol, openai/gsm8k y databricks/databricks-dolly-15k, lo que sugiere una mezcla de datos conversacionales, de razonamiento matematico y de instrucciones generales. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica destacable es la expansion del vocabulario y la adaptacion del tokenizador al suajili, que reduce la fragmentacion de tokens en esa lengua y mejora la eficiencia y la calidad en tareas de traduccion y generacion. Las cuantizaciones de esta publicacion se han generado con imatrix (weighted/imatrix quants), una tecnica que calibra la cuantizacion con estadisticas de activacion para preservar mejor la calidad en tasas de bits bajas; el fichero imatrix se incluye en el repositorio para que el usuario pueda crear sus propias cuantizaciones. No se detallan en la informacion disponible innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en suajili e ingles, con especial enfasis en traduccion entre ambas lenguas.
- Procesamiento de lenguaje natural para suajili gracias a la expansion de vocabulario y al tokenizador adaptado.
- Razonamiento basico y resolucion de problemas matematicos, segun la presencia de gsm8k en el entrenamiento del modelo base.
- Seguimiento de instrucciones y respuestas conversacionales, segun el uso de databricks-dolly-15k.
- Capacidad de ejecucion local en CPU y GPU mediante llama.cpp y formatos GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible) para su despliegue como servicio.
- Soporte multilingue limitado a suajili e ingles; no se documentan otras lenguas.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion suajili-ingles en produccion: el modelo puede traducir textos entre ambas lenguas con un tokenizador adaptado al suajili, lo que reduce la fragmentacion y mejora la fidelidad en comparacion con Llama 3.1 sin ajuste. Se desplegaria con llama.cpp o vLLM sobre el GGUF i1-Q4_K_M.
- Atencion al cliente en suajili: un asistente conversacional multi-turno para usuarios de Africa Oriental, ejecutado en local con cuantizaciones de 4-5 bits para mantener costes bajos y privacidad de datos.
- Localizacion de contenidos: traduccion de documentacion, interfases y material educativo al suajili, aprovechando el vocabulario expandido para terminos tecnicos y cotidianos.
- Procesamiento de corpus en suajili: etiquetado, resumen y normalizacion de textos en suajili en pipelines de NLP para investigacion en lenguas de bajos recursos.
- Despliegue en hardware de consumo: uso del GGUF i1-IQ2 o i1-Q3 en equipos con 8-16 GB de RAM o VRAM para prototipado y demos sin GPU dedicada.
- Investigacion comparativa de cuantizaciones: el repositorio incluye el fichero imatrix y multiples variantes, lo que permite evaluar el impacto de cada tasa de bits en la calidad de la traduccion suajili.
- Generacion de respuestas educativas: asistencia en ingles y suajili para tareas de estudio, apoyandose en la mezcla de datos de instrucciones y matematicas del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (i1-IQ1_S) y 6,7 GB (i1-Q6_K) solo para los pesos; anadir 1-2 GB adicionales para el contexto KV cache segun la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs profesionales como A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 8 GB o mas puede ejecutar las cuantizaciones de 4-5 bits; las variantes IQ2 e IQ3 caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF) y TGI; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-NenoCore-8B-i1-GGUF | 8,07 B | no disponible | sw, en | Llama 3.1 | GGUF |
| Llama 3.1 8B Instruct | 8,03 B | 128k | multilingue (incluye sw) | Llama 3.1 | safetensors, GGUF |
| Qwen2.5 7B Instruct | 7,6 B | 128k | multilingue | Apache 2.0 | safetensors, GGUF |
| Gemma 2 9B Instruct | 9,2 B | 8k | multilingue | Gemma | safetensors, GGUF |

La comparativa se limita a parametros, contexto, idiomas, licencia y formato, ya que no hay datos de rendimiento publicados para este modelo. Frente a Llama 3.1 8B Instruct, la diferencia principal es la expansion de vocabulario para suajili y el ajuste fino especifico; frente a Qwen2.5 7B, la licencia es mas restrictiva (Llama 3.1 frente a Apache 2.0), pero la especializacion linguistica es mayor en suajili.

## Limitaciones y advertencias

- El modelo base no documenta en la informacion disponible los sesgos conocidos; al derivar de Llama 3.1, hereda los sesgos de dicho modelo, especialmente en temas culturales y de representacion de lenguas africanas.
- Riesgo de alucinacion inherente a los modelos de 8B, agravado en cuantizaciones de muy baja tasa de bits (IQ1, IQ2), donde la calidad se degrada de forma notable.
- La cobertura linguistica se limita a suajili e ingles; no se garantiza un rendimiento aceptable en otras lenguas.
- La licencia Llama 3.1 impone restricciones de uso comercial y requiere el cumplimiento de la politica de uso aceptable de Meta; es necesario revisar los terminos antes de un despliegue en produccion.
- Las cuantizaciones i1-IQ1 e i1-IQ2 estan marcadas por el autor como de calidad baja o "para desesperados"; no se recomiendan para produccion.
- No se dispone de informacion sobre la longitud de contexto efectiva del modelo base ni sobre su comportamiento en contextos largos.
- El repositorio incluye unicamente pesos GGUF; para reentrenamiento o ajuste fino seria necesario acudir al modelo base en safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-NenoCore-8B-i1-GGUF
- Modelo base: https://huggingface.co/quantile-labs/Llama-NenoCore-8B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Llama-NenoCore-8B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-NenoCore-8B-i1-GGUF
- README de referencia de TheBloke sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
