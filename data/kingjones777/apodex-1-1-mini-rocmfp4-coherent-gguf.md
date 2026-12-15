# kingjones777/Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF

## Resumen

Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF es una cuantizacion de 4 bits en formato GGUF del modelo base apodex/Apodex-1.1-mini, publicada por el usuario kingjones777. El modelo base es un MoE hibrido derivado de Qwen3.5, con 40 capas que alternan atencion lineal y atencion completa cada cuatro capas, 256 expertos enrutados con 8 activos por token y una ventana de contexto de 262.144 tokens. El repo pesa 19,8 GB y los metadatos del Hub indican 34.660.610.688 parametros totales.

La cuantizacion emplea el formato propietario ROCmFP4 (ftype 102, Q4_0_ROCMFP4_COHERENT) disenado para GPUs AMD con arquitectura gfx1151, en concreto el Ryzen AI Max+ 395 (Strix Halo), y se ejecuta con el motor Super Roc, un fork de llama.cpp orientado a ese hardware. El autor protege la tabla de embeddings y la cabeza LM manteniendolas en Q6_K para preservar la coherencia de los logits, dado que el modelo tiene los embeddings desacoplados (`tie_word_embeddings` en false).

Es relevante porque demuestra inferencia de un MoE de ~35.000 millones de parametros en memoria unificada de un APU AMD de consumo, con velocidades reportadas de 70,55 tok/s en generacion y 1.881 tok/s en procesamiento de prompt, aunque estas cifras provienen del autor y no de una evaluacion independiente. El archivo es solo texto y solo tronco: no incluye torre de vision ni cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (hibrida: atencion lineal + atencion completa cada 4 capas, MoE) |
| Parametros totales | 34.660.610.688 (segun metadatos del Hub) |
| Parametros activos | 8 expertos enrutados activos por token de 256, mas un experto compartido (numero de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens (131.072 cargados en la medicion del autor) |
| Tipos de cuantizacion | Q4_0_ROCMFP4 (ftype 102), Q6_K en embeddings y cabeza LM, F32 en tensores auxiliares |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (733 tensores, 19.846.167.808 bytes, 4,58 bpw) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE hibrido derivado de Qwen3.5. El tronco tiene 40 capas en las que la atencion lineal se usa en tres de cada cuatro capas y la atencion completa aparece cada cuarta capa, una combinacion pensada para reducir el coste de atencion en contextos muy largos. La capa MoE dispone de 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido. Los embeddings de tokens y la cabeza de salida estan desacoplados (`tie_word_embeddings` en false), de modo que `output.weight` es un tensor independiente. El checkpoint original se distribuye en 15 shards safetensors con tensores de expertos fusionados (`mlp.experts.gate_up_proj` y `mlp.experts.down_proj`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se genero con `convert_hf_to_gguf.py` y `llama-quantize` del arbol `rocmfpx-dspark-halo`, con `--outtype bf16 --no-mtp` y `--output-tensor-type q6_K`. El cuerpo se cuantiza a ROCmFP4 con escala UE4M3, mientras que `token_embd.weight` y `output.weight` se mantienen en Q6_K; el histograma final es Q4_0_ROCMFP4 x430, F32 x301 y Q6_K x2. La ruta de fusion de MTP del conversor falla con los tensores de expertos desfusionados de este checkpoint, por lo que la cabeza MTP no se incluye y no hay decodificacion especulativa disponible desde este archivo.

## Capacidades

- Generacion de texto conversacional en un unico turno o en varios, con plantilla de chat compatible con llama.cpp (`--jinja`).
- Razonamiento con modo de pensamiento opcional: el autor indica que se activa por peticion mediante `chat_template_kwargs.enable_thinking`; en la orden de ejemplo aparece desactivado.
- Llamada a herramientas: el autor reporta 7/8 en tool calls en modo required y 7/8 en modo auto.
- Uso en agentes y razonamiento multi-paso, limitado por la ausencia de cabeza MTP para drafting especulativo.
- Contexto largo de hasta 262.144 tokens en el modelo base; en la medicion del autor se cargaron 131.072 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin vision: el GGUF no incluye torre de vision ni archivo mmproj, aunque el repo original sea multimodal.
- Cache de prompt: el autor reporta 6.962 tokens cacheados de 6.986 en el segundo turno.

## Casos de uso

- Asistente local en un Ryzen AI Max+ 395: el modelo cabe en memoria unificada de 128 GB y se sirve con Super Roc o Lemonade, lo que permite un asistente conversacional privado sin GPU dedicada, con contexto de 131.072 tokens cargado.
- Generacion de codigo asistida en el editor: el autor mide 70,5 tok/s en generacion de codigo, suficiente para autocompletado y explicacion de fragmentos en un flujo interactivo local.
- Agentes con llamada a herramientas: el soporte de tool calling (7/8 en las pruebas del autor) permite integrar el modelo en bucles de agente que consultan APIs o ejecutan comandos, siempre que se acepte la tasa de fallo observada.
- Analisis de documentos largos: con 262.144 tokens de contexto en el modelo base, es adecuado para resumir o consultar repositorios, contratos o registros extensos en una sola pasada, aunque la ventana practica depende de la memoria disponible.
- Procesamiento por lotes de prompts largos: el rendimiento de prompt processing reportado (1.881 tok/s con 1k y 1.950 tok/s con 8k) favorece tareas de clasificacion o extraccion sobre entradas extensas.
- Evaluacion e investigacion de cuantizacion en hardware AMD: el archivo sirve como referencia reproducible para estudiar el impacto de ROCmFP4 con cabeza y embeddings en Q6_K frente a cuantizaciones uniformes de 4 bits.
- Despliegue en Lemonade: el autor documenta `lemonade pull` y `lemonade chat` para integrar el modelo en un entorno de escritorio con backend ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas mediciones son de rendimiento de inferencia, reportadas por el autor en un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0, una peticion cada vez, medidas el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 22 s |
| Prompt tok/s (p1k) | 1.881,0 |
| Prompt tok/s (p8k) | 1.950,4 |
| Generacion tok/s (p1k) | 70,55 |
| Generacion tok/s (p8k) | 64,5 |
| Generacion de codigo tok/s | 70,5 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |

El autor tambien publica una comprobacion funcional con offload parcial (17 de 40 capas en ROCm0, resto en CPU-mmap, `-ngl 17 -c 2048`) porque la maquina tenia unos 16 GiB libres de memoria unificada: 1,183 tok/s de generacion sobre 64 tokens y 19 tokens de prompt en 14,75 s. Esas cifras reflejan la falta de memoria, no el rendimiento del modelo.

## Requisitos de hardware

- VRAM o memoria unificada: el archivo ocupa 18,48 GiB; con cache KV para 131.072 tokens y overhead del runtime, el autor lo ejecuta en un equipo con 128 GB de memoria unificada. Para contexto corto (2.048 tokens) el autor indica que no cabe en 16 GiB libres con carga completa.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con ROCm 7.13.0 y 125 GiB de memoria unificada es el objetivo declarado. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: el formato ROCmFP4 esta pensado para gfx1151; no se documenta compatibilidad con GPUs NVIDIA ni con otras arquitecturas AMD.
- Opciones de despliegue: Super Roc (fork de llama.cpp), Lemonade con backend ROCm configurado mediante `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`, y llama.cpp en general si el runtime soporta el ftype 102.
- Latencia y throughput: 70,55 tok/s de generacion y 1.881 tok/s de prompt con carga completa en el equipo del autor; 1,183 tok/s con offload parcial de 17 capas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de cuantizaciones alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF | 34.660.610.688 totales, 8/256 expertos activos | 262.144 | Apache 2.0 | GGUF 4,58 bpw | Solo texto y tronco, sin MTP, optimizado para gfx1151 |
| apodex/Apodex-1.1-mini (base) | no disponible | 262.144 | no disponible | safetensors (15 shards, 71,9 GB) | Multimodal, incluye torre de vision y cabeza MTP |
| Otras cuantizaciones GGUF de 4 bits del mismo base | no disponible | 262.144 | Apache 2.0 | GGUF | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- Solo texto: no incluye torre de vision ni mmproj, aunque el modelo base sea multimodal.
- Sin cabeza MTP: no hay decodificacion especulativa desde este archivo; el autor la excluyo porque el conversor fallaba con los tensores de expertos desfusionados.
- Formato especifico de hardware: ROCmFP4 (ftype 102) requiere un runtime que lo soporte; fuera de gfx1151 no hay garantia de funcionamiento.
- Cifras de rendimiento no verificadas de forma independiente: todas las mediciones provienen del autor y de su equipo.
- Fiabilidad de tool calling: 7 de 8 llamadas correctas en las pruebas del autor, lo que implica una tasa de fallo no despreciable en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de benchmarks de conocimiento; debe validarse antes de uso en dominios sensibles.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingue concreto.
- Sesgos: no hay informacion sobre sesgos conocidos del modelo base ni de la cuantizacion.
- Contexto: aunque el modelo base admite 262.144 tokens, el autor solo valido 131.072 y el uso practico depende de la memoria disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base apodex/Apodex-1.1-mini, cuya licencia no consta en la informacion proporcionada.
- El repo tiene muy poca traccion (90 descargas, 2 likes) y no se ha publicado informacion sobre pruebas de coherencia mas alla de la afirmacion del autor.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/apodex/Apodex-1.1-mini
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Perfil de Carlo Pasquale: https://github.com/charlie12345
- Perfil de Donato Capitella: https://github.com/kyuz0
