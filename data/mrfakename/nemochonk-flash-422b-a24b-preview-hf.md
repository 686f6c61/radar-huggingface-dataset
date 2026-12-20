# mrfakename/NemoChonk-Flash-422B-A24B-Preview-HF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-HF es la conversion oficial a `transformers` del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, una variante de la familia Mistral 5 Flash en formato Mixture-of-Experts con aproximadamente 422.000 millones de parametros totales y unos 24.000 millones activos por token. El autor de la conversion es mrfakename, que publica el checkpoint con codigo de modelado propio (`trust_remote_code=True`) y pesos en BF16 para el tronco y la vision, mientras que los expertos enrutados se empaquetan en MXFP4 (OCP E2M1 con escala UE8M0 de bloque 32).

El modelo esta disenado para generacion de texto multimodal (entrada de texto e imagen) con una ventana de contexto de 1 millon de tokens, y combina atencion lineal Gated DeltaProduct con atencion dispersa NoPE Sparse MQA y un router MoE de 512 expertos enrutados (top-10 mas un experto compartido). Su relevancia actual radica en que ofrece capacidades de razonamiento de largo alcance y vision dentro de un unico checkpoint abierto bajo la Mistral 5 Ecosystem Open-Weight License, aunque su tamano de 251,74 GB en 80 shards safetensors lo restringe a infraestructura de servidor.

La conversion conserva la paridad del tokenizador Tekken v15 (262.144 tokens) y la plantilla de chat Jinja de Mistral v15, incluyendo el parametro `reasoning_effort` con valores `low`, `high` y `max`. Se omiten los pesos de la cabeza de decodificacion especulativa (`mtp_*`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: atencion lineal Gated DeltaProduct (GDP) + NoPE Sparse MQA con DSA Lightning Indexer + Latent Shortcut MoE; vision Pixtral |
| Parametros totales | ~422B (metadatos del Hub: 233.678.258.731 parametros de pesos) |
| Parametros activos | ~24B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | BF16 (tronco y vision), MXFP4 empaquetado (expertos enrutados, OCP E2M1 + UE8M0 bloque 32), GGUF disponible en repo separado |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh (10 idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (80 shards, 1.776 tensores, 251,74 GB) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de mecanismos: conexiones residuales de tres flujos (3-stream Wide Residual) con logits aprendidos de lectura, escritura y retencion; atencion lineal Gated DeltaProduct con `num_householder=3`, `decay_lower_bound=-20.0`, convolucion causal 1D y RMSNorm por cabeza con compuerta estilo Mamba2, con inferencia recurrente en cache; atencion NoPE Sparse MQA con DSA Lightning Indexer de `topk=2048`; y un bloque MoE Latent Shortcut con 512 expertos enrutados, seleccion top-10 mas un experto compartido, sesgo de router con balanceo de carga en espacio de logits, activacion Clamped ReLU² y descompresion MXFP4 de expertos activos al vuelo. El codificador de vision es Pixtral con `PatchMerger` en orden de canales y un `VisionLanguageAdapter`.

La implementacion de modelado es Python/PyTorch pura, sin dependencias de kernels CUDA personalizados. Los pesos de tronco y vision se conservan en BF16 sin perdida, y los expertos enrutados se apilan en buffers `uint8` 3D contiguos en MXFP4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El tokenizador es un BPE rapido de Hugging Face convertido desde Mistral Tekken v15 con paridad verificada del 100 % en IDs de token y en la plantilla Jinja de chat, que expone `reasoning_effort` con los niveles `low`, `high` y `max`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento de varios pasos con niveles de esfuerzo configurables (`low`, `high`, `max`) mediante etiquetas think en la plantilla de chat.
- Entrada multimodal texto e imagen a traves del codificador Pixtral y el adaptador vision-lenguaje.
- Capacidades multilingues en diez idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Atencion dispersa y lineal que reduce coste computacional en secuencias largas, con inferencia recurrente en cache para la rama GDP.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni de agentes multi-paso.
- No se documenta soporte de audio.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir contratos, informes tecnicos o expedientes completos y responder preguntas cruzando secciones sin fragmentacion previa.
- Revision de codigo en repositorios grandes: la ventana de 1M tokens permite cargar varios ficheros y el historial de cambios para detectar regresiones o inconsistencias entre modulos.
- Procesamiento de documentacion con imagenes: el codificador Pixtral permite extraer informacion de diagramas, capturas de pantalla y figuras tecnicas junto con el texto que las acompana.
- Atencion al cliente multilingue: los diez idiomas soportados y la conversacion multi-turno permiten gestionar interacciones en espanol, frances, aleman, portugues, italiano, japones, coreano, ruso y chino con un unico checkpoint.
- Generacion asistida con razonamiento controlado: el parametro `reasoning_effort` permite ajustar la profundidad de razonamiento segun la tarea, usando `low` para respuestas rapidas y `max` para problemas complejos.
- Investigacion y analisis de literatura cientifica: la combinacion de contexto largo y vision permite procesar articulos completos con tablas y figuras, resumiendo metodologia y resultados.
- Extraccion estructurada de informacion: a partir de formularios escaneados o PDFs con imagenes, el modelo puede generar salidas estructuradas combinando lectura visual y comprension textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en BF16 con expertos MXFP4 ocupa 251,74 GB, por lo que la carga completa requiere del orden de 256 GB de VRAM o memoria unificada; con cuantizaciones GGUF adicionales el requisito disminuye, aunque no se proporcionan cifras concretas.
- GPU recomendadas: nodos multi-GPU con A100 80 GB, H100 80 GB o H200; no es viable en una unica GPU consumer.
- No cabe en GPU consumer (RTX 4090, 3090, etc.) por el tamano del checkpoint y de los parametros activos (~24B).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `device_map="auto"`; GGUF mediante el fork de `llama.cpp` en la rama `nemochonk` (fakerybakery/llama.cpp); no se documenta soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-HF | ~422B totales / ~24B activos | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face (transformers, GGUF) |
| NemoChonk-Nano-95B-A7B-Preview-HF | ~95B totales / ~7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (transformers) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | ~422B totales / ~24B activos | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face (checkpoint original) |

La comparativa se limita a los modelos de la misma familia referenciados en la model card; no se dispone de datos de rendimiento comparado con otras familias.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; conviene revisar `configuration_nemochonk.py` y `modeling_nemochonk.py` antes de desplegar.
- El checkpoint pesa 251,74 GB en 80 shards, lo que exige infraestructura de servidor y complica el despliegue en entornos con memoria limitada.
- Los pesos de la cabeza de decodificacion especulativa (`mtp_*`) se han omitido, por lo que no se dispone de aceleracion especulativa nativa en esta conversion.
- La licencia Mistral 5 Ecosystem Open-Weight impone condiciones de uso comercial que deben revisarse en `LICENSE.md` antes de integrar el modelo en productos.
- No se documentan datos de entrenamiento, sesgos conocidos ni evaluaciones de alucinacion en la informacion disponible.
- El soporte de tool calling, function calling y agentes no esta documentado; no debe asumirse en produccion sin validacion previa.
- El modelo se publica como Preview y con 94 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy limitada.
- La cuantizacion MXFP4 de los expertos enrutados requiere descompresion al vuelo, lo que puede afectar al rendimiento segun el backend.

## Enlaces

- Hugging Face: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-HF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- GGUF: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Fork de llama.cpp (rama `nemochonk`): https://github.com/fakerybakery/llama.cpp/tree/nemochonk
- Hermano Nano 95B: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Licencia: LICENSE.md en el repositorio de Hugging Face
