# dank02/DeepSeek-V4.1-Flash-1214-EXL3-2.4bpw-DankAI

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.4bpw-DankAI es una cuantizacion independiente en formato EXL3 (EAQ, codebook `mul1`) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario dank02 (Dank AI). El objetivo declarado es disponer de una version del modelo base que quepa y se sirva en dos DGX Spark (GB10, 121,7 GB de memoria unificada cada una) manteniendo la ventana de contexto nativa de 1.048.576 tokens.

El paquete ocupa 166,8 GiB distribuidos en 36 shards de safetensors, con una media de 2,43 bits por peso en el decodificador, 6 bits en cabeza y lm_head, 4 bits en las capas MTP (DSpark) y la torre de vision sin cuantizar en bf16. No incluye las tablas Engram (189 GB en FP8), que deben descargarse por separado del repositorio del modelo base.

Su relevancia es practica: demuestra que un MoE de gran tamano puede servirse en hardware de escritorio de gama alta con contexto de un millon de tokens, a cambio de una degradacion de precision que el autor no ha medido todavia con una metrica de calidad (KL frente al FP8 original). Es un artefacto de cuantizacion, no un modelo nuevo: la arquitectura, los pesos base y la licencia MIT provienen de DeepSeek-AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), con atencion MLA, capas MTP (DSpark) y torre de vision; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | EXL3 (EAQ, codebook `mul1`): 2,43 bpw de media en decodificador (2,50 bpw en la mayoria de capas, 2,00 en capas intermedias de baja sensibilidad, 6,0 en expertos compartidos y atencion/cabeza, 4,0 en expertos enrutados MTP); cabeza y lm_head a 6 bits; MTP a 4 bits; torre de vision en bf16 sin cuantizar |
| Idiomas soportados | no disponibles |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors EXL3 (36 shards, 166,8 GiB) con `model.safetensors.index.json`, `config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del DeepSeek-V4.1-Flash-1214 de DeepSeek-AI, un MoE con atencion MLA, capas de prediccion multi-token (MTP, denominadas DSpark en la model card) y torre de vision. La cuantizacion se genero con exllamav3 `convert.py` v1.7.2 sobre los pesos FP8 del modelo base, con los parametros `-b 2.4 -hb 6 -mb 4 -hq 2 -vb 16 -ss 8192`, calibracion EAQ de 250 filas por 2048 columnas y codebook `mul1`. La conversion tardo 2 dias, 6 horas y 50 minutos en una DGX Spark (GB10, sm_121, aarch64).

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) en la informacion proporcionada. Tampoco hay datos sobre innovaciones de inferencia mas alla de las capas MTP; la decodificacion especulativa con DSpark esta desactivada en las mediciones publicadas por un problema de compatibilidad de anchos de expertos (ver limitaciones).

## Capacidades

- Generacion de texto y razonamiento en el modelo base (no se documentan capacidades especificas en la model card de la cuantizacion).
- Procesamiento de imagenes mediante la torre de vision, mantenida en bf16 sin cuantizar.
- Contexto largo de hasta 1.048.576 tokens por flujo, con una piscina compartida de KV MLA en FP8 de 1,5 millones de tokens en la receta de dos DGX Spark.
- Soporte de modo thinking del modelo base, aunque las mediciones publicadas se hicieron con thinking desactivado.
- Capacidades multilingues: no disponibles.
- Tool calling y uso como agente: no documentados en la informacion proporcionada.
- Decodificacion especulativa mediante MTP (DSpark): presente en el paquete, pero no activable con esta configuracion de cuantizacion.

## Casos de uso

- Servicio de contexto de un millon de tokens en local: el paquete esta dimensionado para dos DGX Spark con la ventana nativa completa, lo que permite analizar repositorios completos, libros o expedientes largos sin trocear el contexto.
- Analisis de documentos con imagenes: la torre de vision en bf16 permite procesar paginas escaneadas, capturas o diagramas junto con texto largo en una misma peticion.
- Evaluacion y prototipado de cuantizaciones: util para investigadores que quieran medir el impacto de 2,4 bpw en un MoE grande frente al FP8 original, siempre que generen su propia metrica de KL.
- Inferencia multiusuario de baja concurrencia: con 4 flujos en paralelo el rendimiento agregado sube a 115,9 tok/s, adecuado para un equipo pequeno que comparte un par de Sparks.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del modelo base facilita su uso interno y comercial sin restricciones de tipo copyleft.
- Referencia para recetas de despliegue en GB10: los datos de prefill y decode publicados sirven como linea base para comparar configuraciones de TensorFold con TP=2 en hardware ARM.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento (no de calidad) con TensorFold TP=2 en dos DGX Spark, contexto de 1M por flujo, PARALLEL=4, thinking desactivado, temperatura 0 y sin decodificacion especulativa (DRAFTS=0):

| Metrica | Medido |
|---|---|
| Prefill 2K | 2.433 tok/s (TTFT 0,81 s) |
| Prefill 8K | 2.850 tok/s (TTFT 2,76 s) |
| Prefill 32K | 2.968 tok/s (TTFT 10,58 s) |
| Decode, 1 flujo | 42,7 tok/s (TTFT 0,18 s) |
| Decode, 2 flujos | 70,5 tok/s agregado (35,9 por flujo) |
| Decode, 4 flujos | 115,9 tok/s agregado (29,9 por flujo) |
| Errores en el bench | 0 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni KL frente al FP8) en la informacion disponible. El propio autor indica que no existe todavia una medida de KL con teacher forcing sobre el vocabulario completo frente al modelo FP8 de origen.

## Requisitos de hardware

- VRAM/memoria unificada: 166,8 GiB solo para los pesos EXL3; a ello se suman la piscina KV MLA en FP8 (1,5 millones de tokens en la receta de referencia) y el resto de estructuras de servicio. La receta apunta a dos DGX Spark con 121,7 GB unificados cada una, es decir, unos 243 GB en total.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10, sm_121, aarch64) con TensorFold TP=2, que es la configuracion medida. No hay datos de despliegue en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo individual; el tamano de pesos supera la memoria de una RTX 4090 (24 GB) por un factor cercano a siete.
- Opciones de despliegue: TensorFold (motor citado en la model card, con receta TP=2 para dos DGX Spark) y el ecosistema exllamav3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 0,81 s de TTFT a 2K y 10,58 s a 32K; decode de 42,7 tok/s con un flujo y 115,9 tok/s agregados con cuatro.
- Requisito adicional de almacenamiento: las tablas Engram (189 GB en FP8) no estan en el repositorio y deben descargarse aparte desde el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.4bpw-DankAI | no disponible (MoE) | 1.048.576 | EXL3 2,43 bpw media | MIT | Hugging Face, 0 descargas, 0 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base, FP8) | no disponible (MoE) | 1.048.576 | FP8 | MIT | Hugging Face, repositorio oficial |
| Otras recetas de cuantizacion para DGX Spark | no disponible | no disponible | no disponible | no disponible | mencionadas sin identificar en la model card |

No se dispone de datos de rendimiento del modelo base FP8 ni de otras cuantizaciones comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias

- Calidad sin medir: no existe una metrica de KL ni evaluaciones de benchmarks frente al FP8 original; a 2,43 bpw es esperable degradacion, pero su magnitud es desconocida.
- Decodificacion especulativa bloqueada: las tres capas MTP tienen los `shared_experts` a 8 bits mientras los expertos enrutados estan a 4 bits, y el motor TensorFold no tiene instancias de ancho `k2Range(8, 16)`, por lo que DSpark falla al arrancar con drafts activados. Debe mantenerse DRAFTS=0 hasta recuantizar esos 9 tensores a 4 bpw.
- Dependencia de ficheros externos: sin las tablas Engram del modelo base (189 GB en FP8) el paquete no es autosuficiente.
- Hardware muy especifico: las mediciones y la receta solo cubren dos DGX Spark con TensorFold TP=2; no hay datos para otras GPU ni para otros motores.
- Idiomas no documentados: la model card no declara la lista de idiomas soportados.
- Sesgos y alucinaciones: no hay informacion especifica en la model card; son los heredados del modelo base y de la cuantizacion agresiva.
- Licencia MIT: permisiva para uso comercial, pero el autor declara no tener afiliacion ni aval de DeepSeek, turboderp ni Mia's AI Lab.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/dank02/DeepSeek-V4.1-Flash-1214-EXL3-2.4bpw-DankAI
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- exllamav3 (herramienta de conversion): https://github.com/turboderp-org/exllamav3
