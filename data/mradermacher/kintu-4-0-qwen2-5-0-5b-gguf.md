# mradermacher/Kintu-4.0-Qwen2.5-0.5B-GGUF

## Resumen

Kintu-4.0-Qwen2.5-0.5B-GGUF es la version cuantizada en formato GGUF del modelo Kintu-4.0-Qwen2.5-0.5B, un modelo de lenguaje de 494 millones de parametros derivado de Qwen2.5-0.5B mediante preentrenamiento continuado (continual pretraining) sobre datos en luganda (lg) e ingles (en). El modelo base lo desarrolla henryhale, y la cuantizacion la realiza mradermacher, conocido por publicar versiones GGUF de modelos en el ecosistema Hugging Face.

El modelo resuelve un problema concreto: la escasez de modelos de lenguaje de calidad para el luganda, una lengua bantu hablada principalmente en Uganda, que tradicionalmente ha estado infrarrepresentada en los corpus de entrenamiento de los LLM. Al partir de Qwen2.5-0.5B, aprovecha el conocimiento previo del modelo original y lo adapta a una lengua de bajos recursos, lo que lo hace relevante para investigaciones de NLP en lenguas africanas y para despliegues ligeros en entornos con recursos limitados.

Con 0,5 GB aproximados en cuantizaciones de 4 bits y licencia Apache 2.0, el modelo es adecuado para inferencia en hardware modesto (incluso CPU), y su repo incluye 12 variantes de cuantizacion GGUF (desde Q2_K hasta f16). Los metadatos del Hub indican que el modelo esta pensado como conversacional y compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | luganda (lg), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos originales del modelo base estan en formato transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo es una adaptacion mediante preentrenamiento continuado de Qwen2.5-0.5B, un transformer decoder-only de aproximadamente 494 millones de parametros con 0,5B de capacidad. La adaptacion se realizo sobre un conjunto de datasets que incluyen `henryhale/luganda-news`, `HuggingFaceFW/fineweb-2`, `henryhale/luganda-simplestories`, `wikimedia/wikipedia` y `henryhale/english-luganda-translation`. Esta combinacion cubre noticias en luganda, corpus web multilingues, cuentos sencillos, Wikipedia y datos de traduccion ingles-luganda, lo que sugiere un enfasis en la cobertura de dominios practicos y en la mezcla bilingue.

No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni si el modelo se sometio a fases de RLHF, DPO o instruccion supervisada. Tampoco hay detalles publicados sobre innovaciones tecnicas (como decodificacion especulativa, atencion lineal o tecnicas de mezcla de expertos). Las cuantizaciones GGUF incluidas por mradermacher son estaticas (no imatrix), lo que implica que no hay cuantizaciones ponderadas disponibles por ahora. El proceso de cuantizacion se realizo con las herramientas habituales de conversion de Hugging Face a GGUF (indicado por `convert_type: hf` y `quantize_version: 2` en los metadatos).

## Capacidades

- Generacion de texto y conversacion multi-turno en luganda e ingles.
- Modelo afinado para contexto conversacional, segun los tags del Hub (`conversational`).
- Capacidad bilingue: espanol no soportado; solo luganda e ingles.
- No se dispone de informacion sobre soporte de tool calling o function calling.
- No se dispone de informacion sobre capacidades de agentes o razonamiento multi-paso.
- No se dispone de informacion sobre vision, audio u otras modalidades.
- No se dispone de informacion sobre un modo de razonamiento explicito (etiquetas think) en la model card.
- Compatible con endpoints (segun tag `endpoints_compatible`).

## Casos de uso

- Traduccion ingles-luganda y luganda-ingles: el modelo se entreno sobre `henryhale/english-luganda-translation`, por lo que puede utilizarse para traduccion asistida entre ambos idiomas en documentos y mensajes.
- Generacion de contenido informativo en luganda: adecuado para redactar resumenes de noticias o articulos breves, dado el uso de `luganda-news` y `wikipedia` en el preentrenamiento continuado.
- Chatbot de atencion al cliente para hablantes de luganda: un modelo de 0,5B puede desplegarse en servidores modestos o en local para gestionar conversaciones sencillas en luganda y en ingles, con baja latencia.
- Investigacion en NLP para lenguas de bajos recursos: sirve como punto de partida para experimentos de preentrenamiento continuado, fine-tuning o evaluacion comparativa en luganda.
- Aplicaciones educativas bilingues: generacion de explicaciones o cuentos sencillos (relacionado con `luganda-simplestories`) para entornos de aprendizaje.
- Prototipado y despliegue en entornos con recursos muy limitados: al ocupar ~0,5 GB en 4 bits, puede ejecutarse en CPU, portatiles o Raspberry Pi para demos y validaciones.
- Experimentos de cuantizacion y evaluacion: los 12 ficheros GGUF permiten comparar calidad y rendimiento entre cuantizaciones estaticas en un caso de lingua franca africana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB adicionales sobre el tamano del fichero GGUF (Q4_K_M ocupa ~0,5 GB; Q8_0 ~0,6 GB; f16 ~1,1 GB), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU moderna con >= 1 GB de VRAM es suficiente; funciona bien en RTX 2060/3060/4090, aunque no necesita GPU dedicada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (incluso iGPU con suficiente memoria) y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; el modelo base (no cuantizado) puede usarse con transformers y vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano de 0,5B, el throughput esperado es alto (decenas de tokens por segundo en CPU y cientos en GPU), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kintu-4.0-Qwen2.5-0.5B-GGUF | 494 M | no disponible | lg, en | Apache 2.0 | GGUF |
| Qwen2.5-0.5B (base original) | 494 M | no disponible (500M tokens de entrenamiento) | multilingue | Apache 2.0 | safetensors |
| Otros modelos ligeros para lenguas africanas | no disponible | no disponible | varias | no disponible | no disponible |

El principal comparable es el Qwen2.5-0.5B original, del que hereda arquitectura y tamano; la diferencia es el preentrenamiento continuado en luganda. No se dispone de otros modelos comparables para luganda en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: al tratarse de un modelo de 0,5B, la generacion puede producir hechos incorrectos o incoherentes, especialmente fuera de los dominios cubiertos en el entrenamiento.
- Sesgos: el modelo puede reflejar sesgos presentes en los datasets de noticias, Wikipedia y traduccion; no se han publicado analisis de sesgos.
- Cobertura linguistica limitada a luganda e ingles; el rendimiento en otros idiomas (incluido el espanol) no esta garantizado.
- Longitud de contexto no documentada en la informacion disponible; se recomienda verificar en la model card del modelo base antes de usarlo en produccion con secuencias largas.
- Cuantizaciones estaticas: no hay cuantizaciones ponderadas/imatrix disponibles; las cuantizaciones Q2_K y Q3_K_S pueden degradar sensiblemente la calidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar si los datasets de entrenamiento tienen restricciones adicionales.
- Recomendado para prototipado y entornos educativos o de investigacion; no se ha validado para produccion critica.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/Kintu-4.0-Qwen2.5-0.5B-GGUF
- Modelo base: https://huggingface.co/henryhale/Kintu-4.0-Qwen2.5-0.5B
- Pagina de descargas/overview: https://hf.tst.eu/model#Kintu-4.0-Qwen2.5-0.5B-GGUF
- Guia de cuantizaciones TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
