# AtomicChat/NemoChonk-Nano-95B-A7B-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-GGUF es la coleccion de siete cuantizaciones GGUF del modelo Mistral 5 Nano Preview (NemoChonk 95B A7B), publicada por AtomicChat sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un modelo Mixture-of-Experts multimodal (procesa texto e imagenes mediante un proyector de vision separado) orientado a ejecucion local y con licencia Mistral 5 Ecosystem Open Weight.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de entorno a 95.200 millones de parametros totales con solo una fraccion activa por token (variante A7B), comprimido en archivos de entre 23,91 GB y 59,05 GB segun la cuantizacion. Con 509.374 descargas y actualizacion el 25 de diciembre de 2026, cuenta con versiones en BitTorrent, checksums SHA-256 e imatrix, lo que facilita la distribucion y verificacion en entornos de desarrollo.

El repo ocupa 281,6 GB e incluye, ademas de los pesos cuantizados, un proyector de vision en BF16 de 3,38 GB necesario para la entrada de imagenes. La ficha describe la informacion disponible en el repositorio; los datos de entrenamiento, ventana de contexto y benchmarks no figuran en ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal tipo transformer (etiqueta mistral, moe) |
| Parametros totales | 95.192.439.439 (aprox. 95,2 B) |
| Parametros activos | 7 B nominales (sufijo A7B); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, Q3_K_M, MXFP4_MOE, Q4_K_M (generadas con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (el repo declara tambien safetensors) y proyector de vision GGUF BF16 |
| Tamanos de archivo | 23,91 GB (IQ1_S) a 59,05 GB (Q4_K_M) |
| Proyector de vision | mmproj BF16, 3,38 GB, carga con --mmproj |

## Arquitectura y entrenamiento
El modelo base es un Mixture-of-Experts con aproximadamente 95.200 millones de parametros totales de los que se activan del orden de 7.000 millones por token, segun la nomenclatura A7B. La modalidad declarada es image-text-to-text: el procesamiento de imagenes se realiza mediante un proyector de vision separado en GGUF BF16, que se carga con el parametro --mmproj en llama.cpp o se usa integrado en Atomic Chat.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otros) ni innovaciones tecnicas concretas del modelo base. Las cuantizaciones de AtomicChat emplean calibracion imatrix y se distribuyen como archivos unicos salvo MXFP4_MOE y Q4_K_M, que se reparten en dos shards; cada variante incluye torrent, magnet y checksum SHA-256. Para entrada de imagenes el autor indica que ha probado IQ2_XXS (28,95 GB) e IQ2_M (34,71 GB) junto al proyector BF16.

## Capacidades
- Generacion de texto conversacional en formato multimodal image-text-to-text.
- Comprension de imagenes: descripcion, analisis y respuesta a preguntas sobre contenido visual, usando el proyector de vision BF16.
- Razonamiento configurable: la guia de Atomic Chat menciona configurar el razonamiento del modelo (segun se indica en la model card).
- Ejecucion local sobre GGUF: soporte en llama.cpp y en la aplicacion Atomic Chat, con endpoints compatibles segun los tags (endpoints_compatible).
- Capacidades de codigo, matematicas, tool calling o agentes: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso
- Asistente local multimodal sobre escritorio: con un GGUF IQ2_S o IQ2_M (28-35 GB) mas el proyector BF16 se puede ejecutar en una workstation con GPU de 32-48 GB para analizar capturas de pantalla o documentos escaneados sin enviar datos a la nube.
- Procesamiento de imagenes con privacidad: el modelo y el proyector se ejecutan integramente en llama.cpp o Atomic Chat, apto para clasificar imagenes medicas, documentos internal o inventario fotografico bajo requisitos de soberania de datos.
- Evaluacion de modelos MoE a gran escala en investigacion: los siete niveles de cuantizacion permiten estudiar la perdida de calidad desde IQ1_S (23,91 GB) hasta Q4_K_M (59,05 GB) en un mismo modelo de 95,2 B de parametros.
- Distribucion en redes restringidas: los torrents, magnet y checksums SHA-256 incluidos por variante facilitan la instalacion en entornos con conectividad limitada o auditoria de integridad de pesos.
- Experimentacion con cuantizaciones MXFP4: la variante MXFP4_MOE (53,38 GB) permite explorar formatos de punto flotante de 4 bits en rutas MoE sobre hardware Blackwell o H100.
- Integracion en pipelines conversacionales autohospedados: el tag endpoints_compatible sugiere exposicion mediante API compatible con servidores GGUF (llama-server o vLLM con backend GGUF, segun soporte), util para prototipos de chat interno.
- Prototipado rapido sin GPU de gran VRAM: IQ1_S (23,91 GB) permite arrancar el modelo en GPU consumer de 24-32 GB o via offload en GPU+CPU para pruebas de calidad antes de desplegar Q4_K_M.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos GGUF, sin KV cache ni proyector): 23,91 GB (IQ1_S), 28,79 GB (IQ2_S), 28,95 GB (IQ2_XXS), 34,71 GB (IQ2_M), 47,57 GB (Q3_K_M), 53,38 GB (MXFP4_MOE), 59,05 GB (Q4_K_M).
- Con imagen: anadir 3,38 GB del proyector BF16 (mmproj) a los pesos del modelo.
- GPU profesionales recomendadas por variante: A100 40/80 GB o H100 80 GB para Q3_K_M, MXFP4_MOE y Q4_K_M; L40S 48 GB para Q3_K_M y MXFP4_MOE; A100 40 GB o L40S cubren IQ2_M e inferiores.
- GPU consumer: RTX 4090 o RTX 3090 (24 GB) no alojan completas ninguna variante en VRAM; IQ1_S (23,91 GB) obliga a offload parcial de capas a CPU. Con 32 GB (RTX 5090 o similar) caben IQ2_S e IQ2_XXS; IQ2_M requiere 48 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (la model card incluye seccion "Run locally" con --mmproj para vision), Atomic Chat como aplicacion de escritorio, y cualquiera de los siete builds unicos o shardeos en llama-server. vLLM y Ollama no se citan expresamente en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-GGUF (AtomicChat) | 95,2 B | ~7 B (A7B) | No disponible | Mistral 5 Ecosystem Open Weight | GGUF con 7 cuantizaciones, 509.374 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2 B | ~7 B (A7B) | No disponible | Mistral 5 Ecosystem Open Weight | Pesos completos del modelo base |
| Alternativas MoE de 90-100 B con ~7 B activos | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias
- Los datos de contexto, composicion del entrenamiento, idiomas y benchmarks no estan publicados en el repositorio; evaluar el modelo exige pruebas propias.
- Las cuantizaciones IQ1_S e IQ2_XXS comprimen 95,2 B a 23-29 GB y degradan la calidad frente a Q4_K_M; el autor solo documenta pruebas de vision en IQ2_XXS e IQ2_M, no en el resto.
- La licencia es "other" (mistral-5-ecosystem-open-weight-license) y puede imponer condiciones sobre uso comercial, redistribucion y atribucion; consultar LICENSE.md antes de produccion.
- La entrada de imagenes requiere descargar y cargar por separado el proyector BF16 (3,38 GB); sin el, el modelo solo procesa texto.
- Riesgo de alucinacion no cuantificado: la model card no reporta evaluaciones de fiabilidad ni tasas de error.
- El nombre "Nano" y el sufijo "Preview" indican que se trata de un modelo preliminar del ecosistema Mistral 5; pueden aparecer versiones posteriores que no coincidan en comportamiento.
- Mayor consumo en RAM al ejecutar variantes Q4_K_M o MXFP4_MOE con offload parcial en GPU consumer: prever al menos 64-80 GB de memoria del sistema.
- El repo ocupa 281,6 GB si se descargan todas las variantes; descargar solo el GGUF y el proyector requeridos.
- Riesgo de sesgo linguistico y cultural: la lista de idiomas no esta disponible, por lo que no se garantiza calidad en castellano.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Proyector de vision BF16 (3,38 GB): https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF/resolve/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf
- Licencia: LICENSE.md del repositorio
- Guia de ejecucion local de Atomic Chat: https://atomic.chat/blog/guides/how-to-run-mistral-5-nano-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X/Twitter: https://x.com/atomic_chat_hq
