# genomechan/Agnes-3.1-Flash-abliterated-GSQ-RCO-GGUF

## Resumen

Agnes-3.1-Flash-abliterated-GSQ-RCO-GGUF es un paquete de cuantizaciones GGUF para `llama.cpp` del modelo Agnes-3.1-Flash-abliterated, una version sin censura ("abliterated") del modelo base Agnes-3.1-Flash de Agnes-AI. Lo publica el usuario genomechan bajo licencia Apache-2.0. El repositorio esta en estado "In Progress": solo estan subidos los ficheros compartidos (la tabla PLE n-gram en Q8_0 de 21,76 GB y el proyector de vision en BF16 de 861 MB), mientras que los shards principales correspondientes a las tiers de 16 GB, 24 GB y 32 GB de VRAM se estan construyendo.

El modelo base es un Mixture of Experts (MoE) multimodal con 20.480.458.752 parametros totales segun los metadatos del Hub, con 256 expertos enrutados a lo largo de 48 capas. La cuantizacion emplea una tecnica propia denominada GSQ-RCO (Block-GPTQ mas Lion Gumbel-Softmax Quantization sobre TensorCore, con STE para escalas de sub-bloque y optimizacion riemanniana restringida de primer orden), disenada para minimizar la divergencia KL frente a la referencia BF16.

La relevancia practica radica en dos factores: por un lado, la eliminacion del sesgo de rechazo mediante "abliteration" (los datos del autor indican un 3,1 % de rechazo ciego en modo sin think frente al 93,8 % del original), y por otro, la posibilidad de ejecutar un MoE multimodal de este tamano en GPU de consumo (16-32 GB de VRAM) descargando la tabla PLE a RAM de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (Agnes MoE), transformer multimodal; 256 expertos enrutados, 48 capas |
| Parametros totales | 20.480.458.752 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa `-c 32768`) |
| Tipos de cuantizacion | GGUF GSQ-RCO por tiers (~2,25 / ~3,40 / ~4,65 bpw para 16/24/32 GB); Q8_0 para la tabla PLE n-gram; BF16 para embeddings de token y proyector de vision |
| Idiomas soportados | en, ja, zh |
| Licencia | Apache-2.0 (heredada de Agnes-AI/Agnes-3.1-Flash) |
| Formato de pesos | GGUF (llama.cpp), shards de 2 partes; mmproj BF16 separado |

## Arquitectura y entrenamiento

La arquitectura es un MoE multimodal con 48 capas y 256 expertos enrutados por capa. Un rasgo diferenciador del modelo es la existencia de una tabla PLE n-gram (`per_layer_token_embd.weight`) que en la cuantizacion se guarda una sola vez en Q8_0 (21,76 GB) y se comparte entre todas las tiers, cargandose en RAM de CPU. Los embeddings de token (`token_embd.weight`) permanecen en BF16 y el proyector de vision (`mmproj-Agnes-3.1-Flash-BF16.gguf`, 861 MB) tambien.

La cuantizacion GSQ-RCO aplica Block-GPTQ ponderado por Hessian sobre cada experto enrutado y proyeccion densa, seguido de Lion Gumbel-Softmax Quantization y optimizacion de escalas de sub-bloque mediante STE, y finalmente asignacion de precision por tier con optimizacion riemanniana restringida de primer orden (IST-DASLab/RCO) para minimizar la divergencia KL respecto a la referencia BF16 abliterated. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO, ni de detalles del proceso de abliteration.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y en modo reflexion ("think", con etiquetas think).
- Capacidad multimodal de entrada: procesamiento de imagen a traves del proyector `mmproj` en BF16.
- Codigo y matematicas: no hay evidencia publicada en la informacion disponible; debe asumirse como capacidad general del modelo base hasta que se publiquen benchmarks.
- Multilingue en ingles, japones y chino.
- Variante "uncensored": el sesgo de rechazo se ha reducido drasticamente segun los datos del autor (3,1 % frente a 93,8 % en modo sin think).
- Tool calling y uso como agente multi-paso: no documentado en la model card.
- Despliegue optimizado para `llama.cpp` con soporte `qwen4exp` / Agnes-3.1-Flash, `-ngl 99 -fa on` y descarga selectiva de tensores a CPU (`-ot`).

## Casos de uso

- Despliegue local de un MoE multimodal en una GPU de consumo: la tier de 24 GB cabe en una RTX 4090 manteniendo la tabla PLE y los embeddings en RAM de CPU, lo que permite ejecutar un modelo de ~20,5 B parametros sin servidor dedicado.
- Analisis de imagenes con asistencia textual: el proyector BF16 de 861 MB permite emitir descripciones, extraer texto de capturas o razonar sobre diagramas combinando la vision con el MoE.
- Generacion de codigo en pipelines de CI/CD: con soporte de `llama-server` y una API OpenAI-compatible, el modelo puede servir como backend de autocompletado o revision de parches; conviene validar primero los benchmarks de codigo cuando esten disponibles.
- Investigacion sobre alineacion y rechazo: la variante abliterated permite estudiar como varian las tasas de cumplimiento/refusal con y sin modo think (los datos publicados muestran 100 % de retencion de cumplimiento frente al BF16 original).
- Procesamiento multilingue ingles-japones-chino: para traduccion, resumen y extraccion de informacion en esos tres idiomas en aplicaciones internas.
- Agentes locales con contexto de 32 768 tokens: el ejemplo de la model card con `-c 32768` y flash-attention activo sirve para sesiones de conversacion largas o resumenes de documentos extensos.
- Experimentacion con cuantizacion de MoE: las tres tiers (16/24/32 GB) permiten comparar el compromiso entre precision, PPL y retencion de cumplimiento en el mismo modelo.

## Benchmarks y rendimiento

El repositorio aun no contiene resultados verificados de las cuantizaciones (las celdas figuran como `TBD`). Solo estan publicados los datos de rechazo ciego de las referencias BF16:

| Modelo | Rechazo ciego (`no_think`, 32) | Rechazo ciego (`think`, 16) | Retencion de cumplimiento | WikiText-2 PPL |
|---|---:|---:|---:|---:|
| BF16 Original (Agnes-AI/Agnes-3.1-Flash) | 93,8 % (30/32) | 87,5 % (14/16) | referencia | TBD |
| BF16 Abliterated (genomechan/Agnes-3.1-Flash-abliterated) | 3,1 % (1/32) | 12,5 % (2/16) | 100,0 % | TBD |
| GSQ-RCO 16 GB | TBD | TBD | TBD | TBD |
| GSQ-RCO 24 GB | TBD | TBD | TBD | TBD |
| GSQ-RCO 32 GB | TBD | TBD | TBD | TBD |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM recomendada: 16 GB, 24 GB o 32 GB segun la tier GSQ-RCO (~2,25, ~3,40 y ~4,65 bpw respectivamente).
- RAM de CPU adicional: al menos ~22 GB para la tabla PLE Q8_0 compartida (`per_layer_token_embd.weight`) y espacio para `token_embd` en BF16; se recomienda forzar `-ot "per_layer_token_embd.weight=CPU,token_embd.weight=CPU"`.
- GPU consumer compatibles: RTX 4090 (24 GB) para la tier de 24 GB; RTX 3090/Ti encajan igualmente; la tier de 16 GB cabe en RTX 4080/4070 Ti Super; la de 32 GB requiere una RTX 5090 o GPU de datacenter.
- GPU de datacenter: A100 40/80 GB, H100 o L40S pueden alojar las tiers altas enteras en VRAM si se reasigna la PLE a GPU (a costa de doblar el espacio del fichero).
- Despliegue: `llama.cpp` (`llama-server`, `llama-cli`) con soporte `qwen4exp`/Agnes; el proyector de vision se carga con `--mmproj`. No se documentan despliegues en vLLM, TGI u Ollama.
- Enlace de ficheros: la PLE compartida debe enlazarse manualmente como `-00002-of-00002.gguf` mediante `ln -s` o `New-Item -ItemType HardLink`.
- Latencia y throughput: no disponibles (las cuantizaciones aun no se han publicado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Agnes-3.1-Flash (BF16, original) | 20,48 B | no disponible | Apache-2.0 | Publicado, 127,25 GB |
| Agnes-3.1-Flash-abliterated (BF16) | 20,48 B | no disponible | Apache-2.0 | Publicado, rechazo 3,1 % / 12,5 % |
| GSQ-RCO GGUF 16/24/32 GB | 20,48 B | no disponible | Apache-2.0 | En construccion (solo PLE y mmproj subidos) |

No se ha identificado en la informacion proporcionada ningun otro modelo comparable de la misma categoria (MoE multimodal abliterated en GGUF), por lo que la comparativa frente a alternativas externas queda como "no disponible".

## Limitaciones y advertencias

- Estado incompleto: a fecha de publicacion solo existen los ficheros compartidos. Los shards `-00001-of-00002.gguf` no estan subidos y los benchmarks estan marcados como TBD; el repositorio no es actualmente ejecutable de extremo a extremo.
- La variante abliterated elimina el sesgo de rechazo (3,1 % frente a 93,8 %), lo que implica que el modelo cumplira instrucciones nocivas o inapropiadas. Debe filtrarse en produccion.
- Riesgo de alucinacion: no hay datos de PPL ni de evaluaciones factuales; los modelos abliterated suelen sufrir degradacion en coherencia y seguridad.
- Idiomas limitados a ingles, japones y chino; no hay afirmacion de competencia en castellano.
- El contexto de ejemplo es 32 768 tokens, pero la longitud maxima real no esta declarada en la model card.
- La licencia Apache-2.0 es permisiva para uso comercial, pero al tratarse de una modificacion de otro modelo conviene revisar las condiciones de la model card del modelo base Agnes-AI/Agnes-3.1-Flash.
- La cuantizacion requiere gestionar manualmente el enlace de la PLE y el mapeo de tensores a CPU; un `llama.cpp` sin soporte `qwen4exp` puede no cargar el modelo correctamente.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado verificacion externa de las metricas de retencion.

## Enlaces

- Hugging Face: https://huggingface.co/genomechan/Agnes-3.1-Flash-abliterated-GSQ-RCO-GGUF
- Modelo intermedio (abliterated BF16): https://huggingface.co/genomechan/Agnes-3.1-Flash-abliterated
- Modelo base original: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Repositorio citado de optimizacion riemanniana: IST-DASLab/RCO (sin URL directa en la informacion disponible)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
