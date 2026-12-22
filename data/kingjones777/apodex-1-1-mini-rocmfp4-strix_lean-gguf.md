# kingjones777/Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF es una cuantizacion comunitaria en formato GGUF del modelo apodex/Apodex-1.1-mini, publicada por el usuario kingjones777. El modelo base es un MoE hibrido derivado de Qwen3.5, con 40 capas que combinan atencion lineal y atencion completa cada cuatro capas, 256 expertos enrutados con 8 activos por token y una ventana de contexto de 262.144 tokens. El repositorio pesa 18,7 GB y declara 34.660.610.688 parametros en los metadatos del Hub.

La aportacion principal de esta variante es la cuantizacion de 4 bits optimizada para GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) mediante el formato ROCmFP4 y el motor de inferencia Super Roc. El autor reporta 1.786,7 tok/s de procesamiento de prompt y 73,7 tok/s de generacion en una maquina con 128 GB de memoria unificada, cifras relevantes para despliegues locales en hardware AMD de consumo profesional.

Es relevante ahora porque cubre un nicho poco atendido: inferencia de modelos MoE grandes en GPUs integradas AMD con memoria unificada, un escenario donde las cuantizaciones estandar de llama.cpp no aprovechan los formatos de bajo bit especificos de ROCm. La ficha debe leerse teniendo en cuenta que es un artefacto de cuantizacion, no un modelo nuevo: la arquitectura, el entrenamiento y las capacidades son las del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE hibrido: atencion lineal + atencion completa cada 4 capas) |
| Parametros totales | 34.660.610.688 (metadatos del Hub); 69.376.638.528 bytes en BF16 antes de cuantizar |
| Parametros activos | No disponible (256 expertos enrutados, 8 activos por token + experto compartido) |
| Longitud de contexto | 262.144 tokens (131.072 cargados en la medicion del autor) |
| Tipos de cuantizacion | Q4_0_ROCMFP4_FAST, Q4_0_ROCMFP4, Q5_K, Q6_K, F32 (ftype 106: Q4_0_ROCMFP4_STRIX_LEAN) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (733 tensores, 18.744.343.808 bytes, 17,46 GiB, 4,32 bpw) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida de 40 capas: la mayoria de capas usan atencion lineal y cada cuarta capa usa atencion completa, lo que reduce el coste computacional del contexto largo manteniendo capacidad de recuperacion. El bloque MoE tiene 256 expertos enrutados con 8 activos por token mas un experto compartido. El checkpoint tiene `tie_word_embeddings: false`, de modo que `output.weight` es un tensor independiente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base es multimodal en su repositorio original, pero esta cuantizacion incluye solo el tronco de lenguaje: no hay torre de vision ni archivo mmproj. Tampoco se incluye la cabeza MTP (multi-token prediction), porque el conversor fallo al fusionar los tensores `mtp.layers.0.mlp.experts.*` del checkpoint y se convirtio con `--no-mtp`; por tanto, no hay decodificacion especulativa MTP disponible desde este archivo.

El proceso de cuantizacion, documentado por el autor, partio de 15 shards safetensors (71.903.869.048 bytes), se convirtio a BF16 con `convert_hf_to_gguf.py` y se cuantizo con `llama-quantize` usando `--output-tensor-type q6_K`. La tabla de embeddings se rebajo a Q5_K (la parte "LEAN") mientras que la cabeza LM se mantuvo en Q6_K para no degradar los logits. El histograma final es: Q4_0_ROCMFP4_FAST x380, F32 x301, Q4_0_ROCMFP4 x50, Q6_K x1, Q5_K x1.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno, con plantilla de chat compatible.
- Modo de razonamiento opcional mediante etiquetas think, activable por peticion con `chat_template_kwargs.enable_thinking` (desactivado por defecto en el comando de ejemplo).
- Soporte de tool calling / function calling: el autor reporta 7/8 en modo requerido y 7/8 en modo automatico.
- Contexto largo de hasta 262.144 tokens, con cache de prompt funcional (6.962 de 6.986 tokens reutilizados en el segundo turno).
- Generacion de codigo: medido a 74,0 tok/s de media en dos prompts de codigo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin vision ni audio: el archivo es solo texto y solo tronco de lenguaje.
- Sin decodificacion especulativa MTP: el drafter esta desactivado y no hay cabeza MTP en el archivo.

## Casos de uso

- Asistente de codigo local en estacion de trabajo AMD: con 74 tok/s de generacion y 1.786 tok/s de prompt, el modelo es util para autocompletado y refactorizacion interactiva en un Ryzen AI Max+ 395 sin GPU dedicada, aprovechando el contexto de 131.072 tokens para incluir varios archivos del repositorio en el prompt.
- Atencion al cliente automatizada: la ventana de 262.144 tokens y la cache de prompt permiten mantener historiales largos y documentos de producto en contexto, reduciendo el coste de reprocesar el prompt en cada turno.
- Agentes con tool calling: el soporte de function calling (7/8 en las pruebas del autor) permite integrar el modelo en bucles de agente que consultan APIs, bases de datos o herramientas internas, con razonamiento multi-paso activable mediante etiquetas think.
- Analisis de documentos extensos: resumen y extraccion de informacion sobre contratos, informes o expedientes de decenas de miles de tokens, ejecutado en local para evitar enviar datos sensibles a la nube.
- Entorno de desarrollo con Lemonade: el autor documenta integracion directa con Lemonade (`lemonade pull` y `lemonade chat`), lo que facilita prototipado rapido y pruebas de chat en escritorio.
- Servidor de inferencia local compatible con OpenAI: el comando `superroc serve` expone un endpoint HTTP con `--served-model-name`, adecuado para conectar clientes existentes compatibles con la API de OpenAI en una red local.
- Evaluacion de cuantizaciones de bajo bit en AMD: util para investigadores que comparan ROCmFP4 frente a Q4_0 o Q4_K_M en el mismo modelo base, con metricas de velocidad y calidad de tool calling ya publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo publica metricas de velocidad y de tool calling en hardware concreto:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 10 s |
| Prompt tok/s (p1k) | 1.786,7 |
| Prompt tok/s (p8k) | 1.860,6 |
| Generacion tok/s (p1k) | 73,7 |
| Generacion tok/s (p8k) | 67,37 |
| Generacion de codigo tok/s | 74,0 (media de 2 prompts) |
| Tool calls (requerido / automatico) | 7/8 / 7/8 |
| Cache de prompt, turno 2 (cacheado / total) | 6.962 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |

Medido en Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0 (release candidate), una peticion simultanea, el 23 de noviembre de 2026.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 17,46 GiB para el archivo de pesos; con cache KV para 131.072 tokens y overhead del runtime, el autor lo ejecuta en 128 GB de memoria unificada. No se publica el consumo exacto de memoria en ejecucion.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151, Strix Halo) es el objetivo principal y el unico con velocidades publicadas.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas pueden quedar en memoria del sistema a menor velocidad.
- GPU NVIDIA: no se menciona soporte; el artefacto esta orientado a ROCm y al runtime Super Roc.
- Cabe en GPU de consumo: si, en equipos con memoria unificada de 64 GB o superior (no confirmado por el autor); en GPUs dedicadas de 24 GB no cabe completo y requeriria offload parcial.
- Opciones de despliegue: Super Roc (`superroc serve`), Lemonade como cliente, y llama.cpp como base tecnica (el autor indica que Super Roc se construye sobre llama.cpp/ggml). No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: ver tabla de benchmarks; 73,7 tok/s de generacion y 1.786,7 tok/s de prompt en Strix Halo con una peticion simultanea.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para este artefacto frente a otras cuantizaciones del mismo modelo base ni frente a modelos de la misma categoria. La comparativa se limita a caracteristicas verificables del archivo:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apodex-1.1-mini-ROCmFP4-STRIX_LEAN (este) | 34.660.610.688 (MoE, 8 activos) | 262.144 | Q4_0_ROCMFP4 con embeddings Q5_K y cabeza Q6_K, 4,32 bpw | Apache 2.0 | GGUF en HF, runtime Super Roc |
| apodex/Apodex-1.1-mini (base) | No disponible en la informacion | 262.144 | BF16 (15 shards safetensors, 71,9 GB) | Apache 2.0 | HF |
| Cuantizacion COHERENT del mismo autor | No disponible | 262.144 | ROCmFP4 con embeddings Q6_K (mencionada en la model card) | Apache 2.0 | Mencionada, sin enlace en la informacion |
| Otras cuantizaciones GGUF de la comunidad del mismo base | No disponible | No disponible | No disponible | Apache 2.0 (heredada) | No disponible |

## Limitaciones y advertencias

- Artefacto de cuantizacion, no modelo nuevo: la calidad final depende del modelo base y de la perdida introducida por los 4,32 bits por peso; el autor no publica evaluaciones de perplejidad ni de calidad frente a BF16.
- Solo texto y solo tronco: no hay torre de vision ni mmproj, por lo que no puede procesar imagenes aunque el modelo base sea multimodal.
- Sin cabeza MTP: no hay decodificacion especulativa disponible desde este archivo; el rendimiento de generacion es el del decodificado estandar.
- Rendimiento medido en un unico hardware: las cifras de tok/s corresponden a Strix Halo con Super Roc 0.20.0 y una sola peticion; no hay datos para otras GPU AMD ni para concurrencia.
- Tool calling imperfecto: 7/8 en las pruebas del autor, lo que implica que aproximadamente una de cada ocho llamadas puede fallar; en produccion conviene validar y reintentar.
- Compatibilidad limitada de runtime: el modelo esta empaquetado para Super Roc y Lemonade; no se documenta funcionamiento con vLLM, TGI u Ollama, y otros motores GGUF pueden no reconocer el tipo ftype 106.
- Idiomas no documentados: la model card no declara la lista de idiomas soportados, por lo que no se puede garantizar calidad en castellano u otros idiomas sin evaluacion previa.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad publicadas; en tareas de extraccion o resumen conviene verificar las salidas.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado conviene revisar tambien las condiciones del modelo base y de los componentes de llama.cpp/ROCmFPX citados en los creditos.
- Repositorio con 0 likes y 476 descargas en el momento de la consulta: poco rodaje comunitario, sin validacion independiente de las metricas declaradas.
- El autor advierte explicitamente de que no publica lo que no ha verificado; las velocidades de otras GPU AMD son de vista previa y sin mediciones.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/apodex/Apodex-1.1-mini
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
- llama.cpp / ggml (base tecnica): no se incluye enlace en la informacion proporcionada
