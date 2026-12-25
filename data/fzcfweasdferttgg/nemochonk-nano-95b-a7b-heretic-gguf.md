# fzcfweasdferttgg/NemoChonk-Nano-95B-A7B-Heretic-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-GGUF es la conversion a formato GGUF del checkpoint multimodal `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, un derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral. Se trata de un modelo de mezcla de expertos (MoE) de 98.492.739.727 parametros totales con aproximadamente 7B parametros activos por token, orientado a tareas de imagen-texto-a-texto y conversacion, con una ventana de contexto configurable de hasta 1.048.576 tokens.

La relevancia de esta publicacion radica en que ofrece dos variantes cuantizadas (BF16 y Q8_0) generadas directamente desde el checkpoint nativo en safetensors, preservando los 58 tensores de expertos enrutados en formato MXFP4 sin recuantizacion. El autor es `fzcfweasdferttgg` y el repositorio ocupa 118,5 GB, incluyendo el proyector de vision Pixtral de 277 tensores en BF16 (3,38 GB). El modelo incorpora una cabeza MTP (multi-token prediction) de una capa embebida y utiliza el tokenizador Tekken.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con patron de capas hibrido, residual streams anchos y cabeza MTP de una capa; proyector de vision Pixtral |
| Parametros totales | 98.492.739.727 (98,5B) |
| Parametros activos | 7B (segun nomenclatura A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M); configurado en el ejemplo, no probado con prompt completo de 1M |
| Tipos de cuantizacion | BF16, Q8_0; tensores de expertos enrutados preservados en MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con condiciones comerciales/MaaS) |
| Formato de pesos | GGUF (con tokenizador Tekken y cabeza MTP embebida); proyector de vision gguf separado (mmproj) |

Otras especificaciones: el repositorio contiene 1.075 tensores por archivo de modelo; variante BF16 con layout de 405 BF16, 58 MXFP4 y 612 F32 (59,90 GB / 55,78 GiB); variante Q8_0 con 405 Q8_0, 58 MXFP4 y 612 F32 (55,18 GB / 51,39 GiB).

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con patron de capas hibrido, segun los metadatos retenidos en la conversion (GDP/DSA metadata, hybrid layer pattern, wide residual streams, MoE routing). Incluye una cabeza MTP (multi-token prediction) de una capa embebida, lo que habilita decodificacion especulativa con profundidad configurable (el ejemplo usa `--mtp-depth 3`). El componente de vision es un proyector Pixtral de 277 tensores en BF16 que acompaña a los pesos de lenguaje, habilitando tareas de imagen-texto-a-texto.

Las conversiones se realizaron directamente desde el checkpoint Safetensors nativo mediante la ruta especifica de NemoChonk en `convert_hf_to_gguf.py` con la opcion `--mistral-format`. No se uso GGUF de bajo bit como intermediario. Los 58 tensores de expertos enrutados mantienen su cuantizacion original en MXFP4 sin recuantizacion en ambas variantes. El nombre de la variante indica el modo principal de conversion, no cada tensor por igual. No se dispone de datos publicados en la informacion proporcionada sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto multimodal (imagen-texto-a-texto) con entrada de imagen real, validada por el autor.
- Razonamiento y conversacion de multiples turnos con contexto extendido de hasta 1M de tokens.
- Decodificacion especulativa mediante la cabeza MTP embebida (configurable en profundidad).
- Soporte de routing MoE con 7B parametros activos por token para eficiencia en inferencia.
- Servicio compatible con OpenAI a traves del motor Strata (endpoints_compatible).
- Capacidad de procesamiento de imagenes mediante el proyector Pixtral.
- Tokenizador Tekken integrado.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible explicitamente en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal automatizada: el modelo acepta imagenes junto a texto (imagen-texto-a-texto) y mantiene conversaciones multi-turno con una ventana configurable de hasta 1M de tokens, adecuado para historiales largos de incidencias con capturas de pantalla adjuntas.
- Analisis de documentos tecnicos extensos: la ventana de 1M de tokens permite procesar manuales o expedientes completos en una sola pasada sin fragmentacion agresiva; la cabeza MTP reduce la latencia en generaciones largas.
- Asistentes de servidor con salida estructurada: el servidor Strata expone endpoint compatible con OpenAI (`--port 8080`), facilitando integracion en aplicaciones existentes que esperan la API de chat completions.
- Despliegue on-premise en el ecosistema Mistral 5: la licencia open-weight con condiciones comerciales de Mistral permite uso en servidores propios dentro de los terminos del LICENSE.md, relevante para organizaciones que requieren control de datos.
- Investigacion sobre mecanismos MTP: la cabeza MTP de una capa con profundidad configurable (`--mtp-depth 3`) sirve para experimentos de decodificacion especulativa y estudio de ahorro en latencia token a token.
- Evaluacion de cuantizacion de expertos MXFP4: al preservar los tensores enrutados en MXFP4 mientras el resto pasa a BF16 o Q8_0, el repositorio permite medir la degradacion de calidad asociada solo a la cuantizacion no-experta.
- Inferencia con entrada de imagen en pipelines de vision: la variante `mmproj` Pixtral de 3,38 GB añade capacidad multimodal sin depender de un modelo de vision externo.
- Servidores de chat de largo contexto: la configuracion con `--kv q8_0` reduce la memoria de la cache KV para ventanas grandes, util en despliegues con presupuesto de VRAM limitado.

## Benchmarks y rendimiento

El autor indica que se validaron generacion de texto, MTP3, servido compatible con OpenAI y entrada real de imagen, y que se configuro correctamente un contexto de 1M de tokens (aunque no se probo un prompt completo de 1M). No se publican cifras de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion proporcionada.

| Benchmark | Resultado |
|---|---|
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |
| Otros | No se han publicado resultados de benchmarks en la informacion disponible. |

## Requisitos de hardware

- VRAM estimada para inferencia: segun el tamano de los archivos GGUF, la variante BF16 ocupa 59,90 GB en disco (55,78 GiB) y la Q8_0 55,18 GB (51,39 GiB); a esto se suma el proyector de vision (3,38 GB / 3,14 GiB) y la cache KV (cuantizable en q8_0). Con 98,5B parametros totales no cabe en una GPU consumer unica.
- GPU recomendadas para la variante Q8_0/BF16: configuraciones de una o varias GPU con 80 GB o mas (A100 80GB, H100 80GB; al menos dos A100 para BF16 con overhead de cache KV y vision). El checkpoint nativo en safetensors ocupa mas (el repositorio completo es de 118,5 GB).
- Configuraciones de memoria: con Q8_0 (55,18 GB) es viable en una A100/H100 de 80 GB siempre que la ventana de contexto y la cache KV se dimensionen en consecuencia; volcarlo a 1M de contexto requiere segmentacion o cuantizacion KV (`--kv q8_0`) y posiblemente multiples dispositivos.
- GPU consumer: no cabe por tamano de pesos en GPU consumer actuales ni en combinaciones de dos o tres de 24 GB, salvo con cuantizaciones de bajo bit no incluidas en este repositorio.
- CPU / offload: no disponible documentado en la informacion proporcionada.
- Opciones de despliegue: el autor especifica que los archivos estan pensados para el motor nativo Strata con soporte directo de MXFP4 GGUF (`strata-nemochonk`); no es una afirmacion de compatibilidad con llama.cpp stock, Ollama ni el runtime ncx pack.
- Latencia y throughput: no disponible; el uso de MTP con profundidad 3 esta pensado para reducir la latencia en generacion especulativa, pero no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-GGUF | 98,5B | 7B | 1M (configurado) | Mistral 5 Ecosystem Open-Weight | GGUF (Strata), repo 118,5 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | No disponible | 7B (segun nomenclatura) | No disponible | Mistral 5 Ecosystem Open-Weight | Safetensors (origen de la familia) |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | No disponible | 7B | No disponible | No disponible | Safetensors base de esta conversion |

La comparativa con otros modelos fuera de la familia NemoChonk no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos no estan soportados en llama.cpp stock, Ollama ni ncx pack runtime; requieren el motor nativo Strata con soporte directo de MXFP4 GGUF.
- El contexto de 1M de tokens se configuro pero no se probo con un prompt completo de esa longitud; el rendimiento real en contextos muy largos no esta verificado.
- La variante Q8_0 cuantiza a Q8_0 todos los tensores no expertos, pero el nombre de la variante no describe cada tensor por igual; revisar el layout antes de decidir.
- Licencia con condiciones: la Mistral 5 Ecosystem Open-Weight License impone condiciones comerciales y de MaaS recogidas en LICENSE.md; es necesario revisarlas antes de ofrecer el modelo como servicio.
- No se ha publicado informacion sobre el dataset de entrenamiento, sesgos conocidos ni tasas de alucinacion; el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de uso.
- Idiomas soportados no documentados; el tokenizador Tekken indica cobertura amplia, pero no se especifica en la informacion disponible.
- Tamano del proyecto (118,5 GB totales, 55-60 GB por archivo de modelo) hace inviable su ejecucion en hardware consumer.
- El autor indica que se ha validado la generacion de texto, MTP3, servido OpenAI y entrada de imagen, pero no se han publicado medidas de calidad cuantitativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/fzcfweasdferttgg/NemoChonk-Nano-95B-A7B-Heretic-GGUF
- Modelo base (derivado): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo original Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md del repositorio (referenciado en la model card)
- Checksums: SHA256SUMS.txt del repositorio
