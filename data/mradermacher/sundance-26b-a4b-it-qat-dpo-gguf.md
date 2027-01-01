# mradermacher/Sundance-26B-A4B-it-qat-DPO-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO-GGUF es la version cuantizada en formato GGUF del modelo Sundance-26B-A4B-it-qat-DPO, publicada por mradermacher. El modelo original lo desarrolla alphawolfdev y esta orientado a escritura creativa, roleplay y narrativa de tematica fronteriza del siglo XIX, con especial enfasis en la reduccion de "slop" generico en la prosa. El identificador A4B sugiere una arquitectura de mezcla de expertos con aproximadamente 26 mil millones de parametros totales y unos 4 mil millones activos por token, aunque la model card no lo confirma explicitamente.

El peso completo declarado en los metadatos del Hub es de 25.233.142.046 parametros. El modelo fue afinado con DPO sobre el modelo base alphawolfdev/Sundance-26B-A4B-it-qat-DPO, y los tags mencionan gemma4 como familia arquitectonica, ademas de soporte multimodal por la presencia de ficheros mmproj. Esta cuantizacion aporta 7 variantes GGUF (Q2_K a Q4_K_M) mas dos ficheros de proyeccion multimodal, lo que permite ejecutar el modelo en hardware de consumo que no admitiria los pesos en precision completa.

Su relevancia actual radica en que combina un modelo de 26B con cuantizacion a 4 bits de 16,9 GB (Q4_K_M), haciendo viable un modelo narrativo especializado en una GPU consumer de gama alta, y en que incorpora entrenamiento QAT y DPO para mejorar la calidad de la prosa tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos tipo gemma4 (segun tags); no detallada en la model card |
| Parametros totales | 25.233.142.046 |
| Parametros activos | No disponible (el nombre A4B sugiere aproximadamente 4B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF estaticos: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles y espanol (en, es) |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se ha publicado la arquitectura interna en la model card. Los tags indican gemma4 como familia y el identificador A4B apunta a un transformer de mezcla de expertos con unos 4 mil millones de parametros activos sobre 25,2 mil millones totales, pero el numero de expertos, la dimension del modelo y el mecanismo de enrutamiento no estan disponibles. El nombre del modelo base incluye la sigla qat, lo que indica entrenamiento con cuantizacion consciente (quantization-aware training) antes de la cuantizacion final a GGUF; esto suele preservar calidad al pasar a 4 bits.

El entrenamiento se realizo con DPO (Direct Preference Optimization) sobre el checkpoint instructivo qat, segun la nomenclatura del modelo base. Los datasets citados en la model card son alphawolfdev/Sundance-26B-DPO-SFW, alphawolfdev/Timberline-Bilingual-Western-Frontier-Narrative-Dataset y alphawolfdev/The-Irish-Penny-Journal. No se detallan el numero de tokens, la composicion del corpus preentrenamiento ni si se uso RLHF adicional. Los tags mencionan "anti-slop" (orientado a reducir formulaismos en la prosa) y "nsfw", lo que confirma entrenamiento de alineacion para escritura creativa y contenido para adultos.

## Capacidades

- Generacion de texto narrativo y creativo en ingles y espanol, orientado a ficcion historica, western y narrativa fronteriza del siglo XIX.
- Roleplay conversacional multi-turno con personajes y consistencia narrativa.
- Escritura bilingue (en/es), segun los datasets de entrenamiento bilingue mencionados.
- Capacidad multimodal probable: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagen con el modelo base o con el proyector correspondiente.
- Estilo de prosa "anti-slop": el autor incluye este tag como objetivo de entrenamiento DPO para evitar cliches y frases genericas.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling ni razonamiento multi-paso.
- No hay evidencia de modo "thinking" ni etiquetas think.

## Casos de uso

- Escritura de ficcion historica: el modelo se ha afinado especificamente con narrativa fronteriza del siglo XIX, por lo que puede generar capitulos, dialogos y descripciones con vocabulario y ambientacion coherentes.
- Creacion de personajes de rol para juegos de mesa o videojuegos: el DPO con datasets de roleplay permite mantener voces de personaje consistentes en conversaciones largas y con cambio de turno.
- Redaccion bilingue para editoriales o localizadores: al soportar ingles y espanol, sirve para producir borradores paralelos y adaptar narrativa de un idioma a otro.
- Proyectos de escritura asistida en local: la cuantizacion Q4_K_M de 16,9 GB cabe en una RTX 4090/5090 con offload parcial, permitiendo redactar sin enviar textos a un servicio en la nube.
- Generacion de guiones para rol en directo y partidas de larp: la capacidad de mantener estilo narrativo de epoca con un modelo de 26B queda al alcance de un solo equipo.
- Prototipado de novelas interactivas o visual novels: el proyector mmproj sugiere que se puede combinar texto e imagen, util para generar ilustraciones de escena con el resto del pipeline.
- Experimentacion de investigacion sobre DPO y cuantizacion: el modelo es un caso claro de QAT + DPO con datos propios y etiquetas "anti-slop", util para replicar metodologias de preferencia textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GGUF, sin contar KV cache ni proyector multimodal: Q2_K ~10,7 GB; Q3_K_S ~12,3 GB; Q3_K_M ~13,4 GB; Q3_K_L ~13,9 GB; IQ4_XS ~14,2 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB. A ello hay que sumar el proyector mmproj (0,9 o 1,3 GB) si se usa vision y el espacio para el contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX A6000 o por encima para precision completa; RTX 4090 24 GB o RTX 5090 para Q4_K_M con contexto moderado; GPUs de 16 GB (RTX 4080/5070 Ti) para Q3 o IQ4_XS.
- Cabe en GPU de consumo en cuantizaciones Q2 a Q4 si se gestiona el contexto; en GPUs de 8-12 GB solo con Q2_K o fuera de GPU (CPU + RAM).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (si se reempaqueta el modelo base en safetensors o AWQ), text-generation-webui y cualquier runtime compatible con GGUF. El repositorio no incluye ficheros safetensors ni configuracion de vLLM.
- Latencia y throughput: no disponible. Por el tamano y la naturaleza MoE (si A4B implica ~4B activos), en una RTX 4090 a Q4_K_M cabria esperar decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO-GGUF | 25,2B totales | No disponible | Sin benchmarks publicados | No disponible | GGUF bajo demanda (4.148 descargas) |
| Modelo base alphawolfdev/Sundance-26B-A4B-it-qat-DPO | 25,2B totales | No disponible | Sin benchmarks publicados | No disponible | Disponible en Hugging Face |
| Alternativas narrativas tipo 7-13B (p. ej. Mistral-Nemo 12B o Llama 3.1 8B instruct) | 8-12B | 8K-128K segun modelo | Benchmarks publicados por los respectivos autores | Apache 2.0 / Llama License | Ampliamente disponible en GGUF |
| Alternativas MoE tipo Qwen3 MoE o Mixtral 8x7B | 30-47B totales | 32K-128K | Benchmarks publicados | Apache 2.0 | Disponibles en GGUF |

No se dispone de comparaciones directas del autor con alternativas concretas; la model card no cita ninguna.

## Limitaciones y advertencias

- La licencia no esta disponible en la model card ni en los metadatos del Hub; no se puede confirmar si el uso comercial esta permitido. Antes de usarlo en produccion hay que consultar con el autor.
- El modelo esta entrenado para escritura creativa y roleplay, con el tag "nsfw" y el dataset "Sundance-26B-DPO-SFW" como parte de los datos; el filtrado de contenido inapropiado corresponde al integrador.
- Al ser un modelo afinado con DPO sobre datos narrativos, puede alucinar hechos historicos al construir ambientaciones del siglo XIX; conviene validacion externa en usos documentales.
- El soporte de contexto no se ha declarado, por lo que no es seguro asumir ventanas largas; hay que probar con el runtime elegido.
- Solo se declaran ingles y espanol; el rendimiento en otros idiomas no esta garantizado y los datos de entrenamiento son principalmente anglosajones (western, diario irlandes), con posible sesgo en la representacion.
- Al tratarse de una cuantizacion de terceros (mradermacher), la calidad final en Q2_K y Q3 puede degradarse respecto al checkpoint qat original; se recomienda Q4_K_S o Q4_K_M.
- El repositorio pesa 98,2 GB por incluir todas las variantes; hay que descargar solo el fichero de la cuantizacion elegida.
- No hay evidencia de soporte para tool calling, razonamiento multi-paso ni agentes, por lo que no es adecuado para pipelines de function calling.
- El proyecto tiene 0 likes y poca difusion (4.148 descargas), sin benchmark publico que respalde las afirmaciones de mejora por DPO.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Sundance-26B-A4B-it-qat-DPO-GGUF
- Dataset DPO SFW: https://huggingface.co/datasets/alphawolfdev/Sundance-26B-DPO-SFW
- Dataset narrativo bilingue: https://huggingface.co/datasets/alphawolfdev/Timberline-Bilingual-Western-Frontier-Narrative-Dataset
- Dataset The Irish Penny Journal: https://huggingface.co/datasets/alphawolfdev/The-Irish-Penny-Journal
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
