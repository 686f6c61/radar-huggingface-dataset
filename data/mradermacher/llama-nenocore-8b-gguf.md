# mradermacher/Llama-NenoCore-8B-GGUF

## Resumen

Llama-NenoCore-8B-GGUF es la distribucion en formato GGUF del modelo Llama-NenoCore-8B, desarrollado originalmente por quantile-labs y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 8.071 millones de parametros (8B) construido sobre la arquitectura Llama 3.1, con una expansion de vocabulario especificamente disenada para mejorar el rendimiento en swahili (kiswahili) y otras lenguas africanas. El modelo resuelve el problema de la baja eficiencia de tokenizacion y la escasa representacion de lenguas africanas en los LLM mainstream, y resulta relevante para desarrolladores que necesitan desplegar capacidades de traduccion y conversacion bilingue swahili-ingles en entornos con recursos limitados.

La ficha corresponde a la version cuantizada del modelo, que incluye 12 variantes de cuantizacion (desde Q2_K hasta f16) para facilitar su ejecucion en hardware de consumo mediante llama.cpp. El modelo base esta orientado a tareas de traduccion y conversacion, con licencia Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1) con vocabulario expandido |
| Parametros totales | 8.071.221.312 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | swahili (sw), ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Llama 3.1, con 8.071 millones de parametros. La innovacion principal es una expansion del vocabulario y del tokenizer orientada a lenguas africanas, en particular el swahili, lo que reduce el numero de tokens necesarios para representar texto en dicho idioma y mejora la eficiencia y calidad de la traduccion. Los datasets declarados en la model card incluyen google/smol, openai/gsm8k y databricks/databricks-dolly-15k, lo que sugiere una mezcla de datos de razonamiento matematico, instrucciones conversacionales y datos multilingues.

No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de esta version (cuantizada) no aporta esos detalles, y la informacion proporcionada no los incluye.

## Capacidades

- Generacion de texto conversacional en swahili e ingles.
- Traduccion entre swahili e ingles (pipeline declarado: translation).
- Razonamiento matematico basico, con gsm8k como parte del dataset de entrenamiento.
- Seguimiento de instrucciones conversacionales (datos tipo dolly-15k).
- Tokenizacion optimizada para swahili gracias a la expansion de vocabulario.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion automatica swahili-ingles: el modelo puede emplearse como motor de traduccion en pipelines de localizacion de contenidos para mercados de Africa Oriental, aprovechando la expansion de vocabulario para reducir costes de tokenizacion.
- Atencion al cliente bilingue: despliegue de un chatbot que gestione conversaciones multi-turno en swahili e ingles para empresas que operan en Kenia, Tanzania o Uganda, ejecutable en hardware modesto gracias a las cuantizaciones Q4.
- Procesamiento de documentos en swahili: resumen y extraccion de informacion de textos administrativos o legales en kiswahili, tarea para la que los LLM genericos rinden peor por la tokenizacion ineficiente.
- Asistentes educativos: generacion de material didactico y respuestas a preguntas de estudiantes en swahili, con capacidad de razonamiento matematico basico para ejercicios escolares.
- Investigacion en NLP de lenguas africanas: uso como modelo base para fine-tuning o evaluacion comparativa de tecnicas de expansion de vocabulario en lenguas de bajos recursos.
- Despliegue en entornos con recursos limitados: la version Q4_K_M (5,0 GB) permite ejecutar el modelo en GPUs de consumo o incluso en CPU, habilitando prototipos y demos sin infraestructura dedicada.
- Moderacion y clasificacion de contenido en swahili: adaptacion mediante prompting para filtrar o clasificar textos en kiswahili en plataformas comunitarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la version cuantizada no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~3,3 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,9 GB; Q6_K ~6,7 GB; Q8_0 ~8,7 GB; f16 ~16,3 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4-Q6; RTX 4090 o A100 para f16 y cargas concurrentes.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4/Q5; las variantes Q2-Q3 caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama (a partir del GGUF), y servidores compatibles con endpoints; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-NenoCore-8B-GGUF | 8B | no disponible | sw, en | llama3.1 | GGUF |
| Llama 3.1 8B Instruct | 8B | 128K (segun Llama 3.1) | multilingue | llama3.1 | safetensors, GGUF |
| Modelos especializados en swahili (p. ej. adaptaciones de Mistral/Llama) | variable | no disponible | sw, en | variable | variable |

La comparativa con alternativas especializadas en swahili no puede completarse con datos verificados en la informacion disponible; se indica "no disponible" para las metricas de rendimiento comparado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse con mezclas de datos mayoritariamente en ingles, pueden persistir sesgos culturales y linguisticos.
- Riesgo de alucinacion: inherente a los modelos de 8B; no se han publicado evaluaciones de fidelidad para este modelo.
- Limitaciones de contexto o idioma: solo se declaran swahili e ingles; el rendimiento en otras lenguas africanas no esta garantizado pese al tag african-languages. La longitud de contexto no esta documentada.
- Restricciones de licencia: licencia Llama 3.1, que impone condiciones de uso (incluida la politica de uso aceptable de Meta) y requiere atribucion; revisar los terminos antes de uso comercial.
- Caveats para produccion: las cuantizaciones Q2 y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior. La model card no documenta el proceso de alineacion, por lo que el comportamiento en tareas sensibles debe validarse empiricamente.
- Esta ficha describe una cuantizacion de terceros (mradermacher); para detalles de entrenamiento y evaluacion hay que consultar el modelo base de quantile-labs.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-NenoCore-8B-GGUF
- Modelo base: https://huggingface.co/quantile-labs/Llama-NenoCore-8B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama-NenoCore-8B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Llama-NenoCore-8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
