# giacomoferretti/Qwen4-35B-A3B-Uncensored-EXL3-3.65bpw-h6-ng8

## Resumen

Esta ficha describe una cuantizacion EXL3 del modelo Qwen4-35B-A3B-Uncensored, una variante "abliterated" (sin rechazos) del Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario giacomoferretti en Hugging Face y esta pensada para ejecutarse en una unica GPU de 24 GB (RTX 3090) mediante ExLlamaV3. El modelo base es un transformer MoE multimodal (image-text-to-text) con capacidades de vision y decodificacion especulativa por MTP (multi-token prediction).

La cuantizacion emplea una receta mixta: tronco y expertos MoE a 3,65 bpw, cabezal de salida y embeddings a 6 bpw, torre de vision a 6 bpw, drafter MTP a 3 bpw y tabla de n-gramas hasheada (PLE) a 8 bpw en un fichero externo. La nomenclatura del repo indica un modelo de 35B totales con 3B activos (MoE), aunque el recuento real de tensores en safetensors del repo es de 9.161.696.768 parametros, lo que refleja que la tabla de n-gramas de 20B queda fuera del repositorio.

Es relevante porque demuestra un flujo de despliegue local de un MoE multimodal de gran contexto (128K) en hardware de consumo, con decodificacion especulativa MTP y vision offloaded a RAM, algo que hasta hace poco requeria GPUs profesionales. La licencia es Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForConditionalGeneration), con capas GDN y indexer QSA, torre de vision y drafter MTP |
| Parametros totales | 35B nominales (MoE); 9.161.696.768 en safetensors del repo (excluye tabla n-gram PLE de ~20B en fichero externo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens (128K) configurado en TabbyAPI |
| Tipos de cuantizacion | EXL3 3,65 bpw promedio en tronco/MoE; 6 bpw en lm_head, embeddings y vision; 3 bpw en MTP; 8 bpw en tabla n-gram; cache KV K8V4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), requiere ExLlamaV3 >= 1.7.1 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, con atencion hibrida que incluye capas GDN (gated delta net, segun la configuracion K8V4 de TabbyAPI que deja 30 capas GDN y el indexer QSA en FP16) y un cabezal de vision para entrada image-text-to-text. Incorpora un drafter MTP (multi-token prediction) que actua como modelo de decodificacion especulativa con profundidad 3, y una tabla de embeddings n-gram hasheada (PLE) de aproximadamente 20B parametros que se consulta por streaming desde disco.

La variante Uncensored se obtiene por "abliteration": el autor original (OpenUncensored) modifica solo 78 tensores residual-writer en las capas 8 a 33, lo que elimina los rechazos sin alterar el resto de pesos. Por eso la tabla n-gram es byte-identica al Qwen4 original y no se incluye en este repo. La cuantizacion EXL3 se realizo con ExLlamaV3 v1.7.1 sobre los pesos BF16, con calibracion de 250 muestras de 2048 tokens (512k tokens) y Hessians de expertos ponderados por afinidad. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Razonamiento multi-paso y respuesta a instrucciones complejas (hereda del Qwen4 base).
- Generacion de codigo, incluyendo tareas de programacion tipo LRU y algoritmos.
- Vision: entrada image-text-to-text mediante torre de vision a 6 bpw (con offload a RAM).
- Decodificacion especulativa MTP con profundidad 3 para acelerar la generacion.
- Recuperacion de aguja en pajar (needle retrieval) sobre contextos largos (13K verificado).
- Modo sin rechazos (abliterated): 0/10 rechazos en una sonda de 10 prompts de seguridad/ficcion.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de codigo local en una RTX 3090: el modelo genera codigo Python con throughput medido de 229,7 tok/s en tareas de programacion, lo que permite iteracion interactiva en un IDE sin depender de la nube.
- Analisis de documentos largos: con 128K de contexto y recuperacion exacta verificada en 13K, es adecuado para resumir contratos, informes o bases de codigo extensas en una sola pasada.
- Procesamiento de imagenes y texto combinados: la torre de vision permite describir capturas, diagramas o documentos escaneados junto a preguntas en lenguaje natural, con offload a RAM para no consumir VRAM en reposo.
- Generacion creativa sin filtros: la variante abliterated evita rechazos en ficcion, guiones o narrativa adulta, util para escritores que necesitan un modelo que no bloquee contenido legítimo.
- Despliegue en servidor de inferencia con TabbyAPI: la configuracion recomendada con batch paralelo de 4 y cache K8V4 permite servir a varios usuarios simultaneos desde una sola GPU.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated con solo 78 tensores modificados, sirve para estudiar el efecto de la abliteration en el comportamiento del modelo comparandolo con el Qwen4 original.
- Prototipado de agentes con contexto largo: el soporte de 128K y la decodificacion MTP facilitan pipelines de razonamiento multi-paso con historial extenso, aunque el tool calling debe validarse empiricamente.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones del autor de la cuantizacion en una RTX 3090 con ExLlamaV3 v1.7.1, cache 128K K8V4, MTP-3, batch size 4 y vision offload:

| Metrica | Resultado |
|---|---|
| Throughput mediano en 6 prompts cortos | 178,1 tok/s |
| Throughput en codigo Python (LRU) | 229,7 tok/s con 71% de aceptacion MTP |
| Recuperacion needle 13K | 3/3 exactos |
| Sonda de rechazo (10 prompts seguridad/ficcion) | 0/10 rechazos |
| VRAM maxima del LLM | 19.664 MiB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~19,7 GiB de pico para el LLM, disenado para caber en una GPU de 24 GB con margen.
- GPU recomendada: RTX 3090 (24 GB) es el objetivo declarado; cualquier GPU de 24 GB o mas (RTX 4090, A100 40/80 GB, H100) deberia funcionar.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 (24 GB). No cabe en GPUs de 16 GB o menos sin reducir contexto o cache.
- Almacenamiento: ~17,2 GiB de shards mas 19,37 GiB de tabla NG8 externa (total ~36,6 GiB en disco).
- Opciones de despliegue: ExLlamaV3 >= 1.7.1 y TabbyAPI (configuracion recomendada incluida en la model card); no compatible con llama.cpp, Ollama ni vLLM segun la informacion disponible.
- Vision offload: la torre de vision se mantiene en RAM del sistema (0 MiB de VRAM en reposo).
- Latencia y throughput: 178,1 tok/s mediano en prompts cortos y 229,7 tok/s en codigo con MTP-3 y batch 4 en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (EXL3 3.65bpw) | 35B MoE / 3B activos | 128K | EXL3 3,65 bpw | Apache 2.0 | Vision, MTP-3, abliterated, 1 GPU 24 GB |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE / 3B activos | no disponible | BF16 | Apache 2.0 | Fuente sin cuantizar, requiere mucha mas VRAM |
| Qwen/Qwen4-35B-A3B | 35B MoE / 3B activos | no disponible | BF16 | Apache 2.0 | Modelo original alineado, con rechazos |
| turboderp/Qwen4-35B-A3B-exl3 (3.65bpw_h5_ng8) | 35B MoE / 3B activos | no disponible | EXL3 3,65 bpw | Apache 2.0 | Cuantizacion de referencia, tabla NG8 reutilizada aqui |

## Limitaciones y advertencias

- La variante abliterated elimina los rechazos de seguridad: puede generar contenido danino, ilegal o sesgado sin filtros, lo que exige moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de benchmarks que permitan acotarlo.
- La tabla n-gram NG8 no esta incluida en el repo y debe descargarse de un tercero (turboderp); sin ella el modelo no carga correctamente.
- Requiere ExLlamaV3 >= 1.7.1 y un build compatible de TabbyAPI; no funciona con otras herramientas de inferencia habituales.
- El recuento de parametros del repo (9,16B) no coincide con el nominal (35B) por la tabla PLE externa; hay que tenerlo en cuenta al planificar almacenamiento y VRAM.
- Idiomas soportados no disponibles; el comportamiento multilingue debe validarse empiricamente.
- Soporte de tool calling y de agentes no confirmado en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated puede conllevar riesgos legales y reputacionales segun la jurisdiccion y el caso de uso.
- Solo 1 descarga y 1 like en el momento de la ficha: es un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Uncensored-EXL3-3.65bpw-h6-ng8
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla NG8 de referencia: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/7617b0a133ab
- Motor de cuantizacion ExLlamaV3: https://github.com/turboderp-org/exllamav3
