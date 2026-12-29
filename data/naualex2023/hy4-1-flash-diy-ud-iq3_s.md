# naualex2023/Hy4.1-Flash-DIY-UD-IQ3_S

## Resumen

Hy4.1-Flash-DIY-UD-IQ3_S es una cuantizacion GGUF de tipo IQ3_S con mezcla de tipos ponderada por importancia (UD, *Unsloth-style dynamic*) del modelo multimodal `tencent/Hy4.1-flash`, realizada por el usuario naualex2023. El modelo base es un modelo de imagen-texto-a-texto desarrollado por Tencent que, según los metadatos del Hub, ronda los 219.000 millones de parametros totales. Esta version cuantizada reduce el peso a unos 96,2 GiB (aproximadamente 3,75 bits por peso) para poder ejecutarse en hardware de memoria unificada, en concreto una placa AMD Strix Halo (Ryzen AI Max+ 395 con iGPU Radeon 8060S y 128 GB de memoria unificada).

El interes practico de esta ficha radica en que permite ejecutar localmente un modelo de casi 219.000 millones de parametros en un equipo de escritorio con memoria unificada, manteniendo entrada de texto e imagen mediante un proyector multimodal aparte (`mmproj-Hy4.1-Flash-F16.gguf`, 927 MiB). La cuantizacion se ha construido a partir de una matriz de importancia propia (imatrix) de 2000 fragmentos de 512 tokens y una mezcla de dominios (wiki 30 %, codigo 25 %, chat 25 %, razonamiento 10 %, ruso 10 %), con una desviacion KL reportada de 0,602 ± 0,018 frente a un proxy Q8_0 en las cabezas de wiki y 0,882 ± 0,025 en las de dominio.

Su relevancia ahora es la de ofrecer una alternativa autocontenida y verificable (132/132 shards verificados por SHA-256 durante la conversion) para entornos sin GPU de datacenter. No obstante, la ausencia de datos claros sobre licencia, idiomas soportados y arquitectura detallada del modelo base limita su uso en produccion comercial sin una revision adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de tipo multimodal (imagen-texto-a-texto) con arquitectura MoE segun las referencias del autor a expertos y enrutador; detalles de capas no disponibles |
| Parametros totales | 218.938.353.741 (dato del Hub para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (contexto de ejemplo con `-c 16384`; el proyector de vision usa una tabla de posiciones de 16.384 filas) |
| Tipos de cuantizacion | IQ3_S con mezcla dinamica por importancia (UD): ladder de expertos, atencion q5_k, denso+shexp q4_k, router/hc/indexer q6_k; tabla PLE (`per_layer_token_embd`, 660.006.416 x 96) en IQ4_NL; ~3,75 BPW; proyector de vision en F16 |
| Idiomas soportados | no disponible (el imatrix incluye un 10 % de ruso; la model card indica que el razonamiento y las respuestas en ruso son correctas con la plantilla de chat nativa) |
| Licencia | no disponible |
| Formato de pesos | GGUF (texto: `Hy4.1-Flash-IQ3_S-UD.gguf`, 96,2 GiB / 103.304.971.104 B; vision: `mmproj-Hy4.1-Flash-F16.gguf`, 927 MiB) |

## Arquitectura y entrenamiento

El modelo base es `tencent/Hy4.1-flash`, un modelo multimodal de tipo imagen-texto-a-texto que, por las referencias de la model card (expertos, enrutador, capas densas y tabla de embeddings por capa PLE), corresponde a una arquitectura de mezcla de expertos (MoE). Los metadatos del Hub fijan 218.938.353.741 parametros totales, aunque no se publica el numero de parametros activos por token ni el numero de capas o expertos. La torre de vision del proyector (`mmproj`) contiene 441 tensores ViT y un proyector de dos convoluciones, con tipo de proyector `hy_v4_flash` en llama.cpp.

La cuantizacion se ha generado a partir de los pesos BF16 oficiales, con verificacion SHA-256 por shard (132/132). La imatrix se calculo sobre un proxy Q2_K del mismo origen con 2000 fragmentos de 512 tokens y 814 entradas, frente a las 123 entradas y 73 fragmentos de cuantizaciones de referencia estilo AngelSlim. La model card reporta una prueba A/B: recolectar la imatrix sobre un proxy Q8_0 en lugar de uno de 2 bits produce una diferencia de top-1 de 0,23 pp (con error de ±0,52), por lo que la calibracion con proxy barato de 2 bits resulta suficiente. No hay informacion sobre el dataset de preentrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational` en el Hub).
- Entrada de imagen y texto combinados (`image-text-to-text`) mediante el proyector `mmproj-Hy4.1-Flash-F16.gguf`.
- Razonamiento y ejecucion de tareas de codigo, segun la composicion del imatrix (25 % codigo, 10 % razonamiento).
- Soporte de plantilla de chat Jinja (`--jinja` en llama-server), lo que habilita el formateo de conversaciones nativo.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en las etiquetas).
- Capacidad multilingue parcial: la model card menciona que el ruso obtiene respuestas correctas con la plantilla nativa, aunque no se listan idiomas oficialmente.
- No se documenta soporte explicito de tool calling, agentes o modo de pensamiento en la informacion disponible.

## Casos de uso

- Asistente local multimodal en estacion de trabajo: ejecutar un modelo de 219.000 millones de parametros en un equipo con 128 GB de memoria unificada (Strix Halo), procesando preguntas sobre capturas de pantalla o imagenes con `llama-server --mmproj`, sin depender de API externas.
- Analisis de documentos escaneados en entornos con requisitos de privacidad: la entrada de imagen permite extraer informacion de formularios o capturas sin enviar datos a la nube, usando el contexto de 16.384 tokens para manejar documentos de varias paginas.
- Prototipado de pipelines de vision-lenguaje: investigadores que necesitan validar tecnicas de prompting o evaluacion multimodal en local antes de escalar a modelos mayores en GPU de datacenter.
- Experimentacion con cuantizacion extrema: la model card documenta el proceso de construccion (imatrix con 814 entradas, comparativa A/B Q2_K frente a Q8_0) y sirve como referencia reproducible para otros estudios de compresion.
- Generacion y revision de codigo en local: el imatrix incluye un 25 % de codigo, por lo que el modelo es adecuado para tareas de programacion en entornos sin acceso a internet, siempre que el rendimiento sea suficiente para ejecucion interactiva.
- Razonamiento en contextos de habla rusa o de habla hispana con plantilla nativa: el soporte de plantilla Jinja y la documentada correccion en ruso permiten usarlo como asistente conversacional multilingue en un servidor local expuesto con la API compatible con OpenAI.
- Evaluacion de latencia y calidad en hardware heterogeneo: con los expertos ejecutandose en CPU (`-ncmoe 42`) y las capas de atencion en la iGPU (`-ngl 20`), sirve para medir el compromiso entre bits por peso y calidad en arquitecturas de memoria compartida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Los unicos datos de calidad reportados por el autor son metricas de la cuantizacion frente a un proxy Q8_0:

| Metrica | Resultado |
|---|---|
| KLD (wiki heads) | 0,602 ± 0,018 — top-1 77,2 % |
| KLD (domain heads) | 0,882 ± 0,025 — top-1 76,4 % |
| Sondas de finalizacion directa | 8/9 superadas (el fallo en ruso es un artefacto de finalizacion directa; con plantilla nativa es correcto) |
| PPL(Q)/PPL(base) en wiki1100 | 0,958 (la cuantizacion IQ3_S UD supera ligeramente a su propio proxy Q8_0) |
| Delta top-1 entre imatrix de proxy Q2_K y proxy Q8_0 | 0,23 pp (error ±0,52; indistinguible estadisticamente) |

## Requisitos de hardware

- Memoria: el archivo GGUF de texto ocupa 103.304.971.104 bytes (96,2 GiB) mas 927 MiB del proyector de vision; se necesita al menos 128 GB de RAM o memoria unificada para ejecutarlo comodamente, segun la configuracion objetivo (Strix Halo).
- GPU: disennado y probado en AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S iGPU con 128 GB de memoria unificada). El autor indica que funciona en cualquier x86 con RAM suficiente.
- Expertos en CPU: la configuracion de referencia envia los expertos a CPU con `-ncmoe 42` y mantiene 20 capas en la iGPU (`-ngl 20`), con `-fit off` obligatorio en Strix Halo para evitar que el autoajustador de buffers empaquete compuestos de mas de 1 GiB en la reserva de VRAM de 1 GiB y falle.
- No cabe en GPU de consumo con 24 GB (por ejemplo, RTX 4090) sin un reparto agresivo entre RAM y GPU, que no se documenta. No se recomienda para A100 u H100 por el exceso de tamanio; el modelo base requeriria multiples GPUs o cuantizaciones mas agresivas.
- Despliegue: llama.cpp master en modo servidor (`llama-server`) con soporte para Vulkan en Strix Halo, plantilla Jinja activada (`--jinja`) y cuantizacion de KV en q8_0 (`-ctk q8_0 -ctv q8_0`). La model card indica que tanto texto como imagen funcionan en llama.cpp master sin parches. No hay informacion sobre soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo ni tiempos de primera respuesta.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoria (cuantizaciones GGUF de rango 200B con soporte multimodal) dentro de la informacion proporcionada. Como referencia, la model card menciona cuantizaciones de terceros estilo AngelSlim con 123 entradas de imatrix y 73 fragmentos de calibracion, pero no se dan nombres ni resultados numericos comparables.

## Limitaciones y advertencias

- Licencia no declarada: la ausencia de informacion sobre la licencia del modelo base y de la cuantizacion impide confirmar permisos de uso comercial; es necesario consultar la ficha de `tencent/Hy4.1-flash` antes de cualquier despliegue en produccion.
- Idiomas no documentados: no hay una lista oficial de idiomas soportados; solo se menciona que el ruso funciona correctamente con la plantilla de chat nativa. No hay confirmacion explicita de calidad en castellano.
- Riesgo de alucinacion: al ser una cuantizacion a ~3,75 BPW, la calidad puede degradarse respecto al modelo BF16, especialmente en tareas de razonamiento estricto; los KLD de 0,602-0,882 son indicativos pero no garantizan correccion factual.
- Contexto limitado: la configuracion de ejemplo usa 16.384 tokens, muy por debajo de los contextos de 128K habituales en modelos de este tamano, por lo que tareas que requieran ventanas largas no estan validadas.
- Despliegue delicado en Strix Halo: `-fit off` es obligatorio; sin el, el autoajustador de buffers falla al empaquetar compuestos de mas de 1 GiB en la reserva de 1 GiB de VRAM. Los expertos van a CPU por diseno, lo que limita el throughput.
- Soporte de herramientas y agentes no documentado: no se confirma tool calling, ejecucion multi-paso ni modo de pensamiento; las etiquetas de razonamiento no aparecen en la model card.
- Rendimiento en hardware diferente no medido: la card no reporta pruebas fuera de Strix Halo ni modelos de GPU concretos; la afirmacion de que "funciona en cualquier x86 con RAM suficiente" no esta respaldada con cifras.
- Estado reciente del repositorio: creado el 26 de diciembre de 2026 y actualizado el 28 de diciembre de 2026; con 1744 descargas y 0 likes, la validacion comunitaria es limitada.

## Enlaces

- https://huggingface.co/naualex2023/Hy4.1-Flash-DIY-UD-IQ3_S
- https://huggingface.co/tencent/Hy4.1-flash
