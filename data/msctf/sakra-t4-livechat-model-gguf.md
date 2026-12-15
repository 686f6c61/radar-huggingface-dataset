# msctf/sakra-t4-livechat-model-GGUF

## Resumen

`sakra-t4-livechat-model-GGUF` es el conjunto de cuantizaciones en formato GGUF del modelo `msctf/sakra-t4-livechat-model`, un modelo de 4.022 millones de parametros (~4,02B) desarrollado por Sakra Silicon y afinado a partir de `Qwen/Qwen3-4B-Instruct-2507`. Esta especializado en atencion al cliente en indonesio e ingles, con enfasis en conversaciones multi-turno de live chat, generacion de RAG estrictamente anclada al contexto y llamadas a funciones JSON nativas mediante las etiquetas `tools`, `tool_call` y `tool_response` heredadas de Qwen3.

La relevancia de esta publicacion reside en la curacion de las cuantizaciones: el autor excluye deliberadamente los niveles por debajo de 4 bits (`Q2_K`, `Q3_K_*`) para preservar la validez del esquema JSON en las llamadas a herramientas y evitar derivas en los procedimientos SOP a escala de 4B. La calibracion `imatrix` se realizo con `llama.cpp b13304` sobre 12.288 tokens estratificados en 24 bloques de 512 tokens, cubriendo soporte al cliente en indonesio, anclaje RAG, 78 esquemas de function calling y razonamiento estructurado.

El repositorio ocupa 13,0 GB e incluye cuatro variantes (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) con plantilla de chat Sakra embebida en el binario, lo que permite su uso directo en `llama-server --jinja`, Ollama y LM Studio sin configuracion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507), no disponible el detalle interno |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con calibracion `imatrix`: Q8_0, Q6_K, Q5_K_M, Q4_K_M (excluidos Q2_K y Q3_K_*) |
| Idiomas soportados | Indonesio (`id`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `tokenizer.chat_template` embebida en el binario) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer de 4,02B parametros de la familia Qwen3, y ha sido afinado por Sakra Silicon en `msctf/sakra-t4-livechat-model` para tareas de atencion al cliente en indonesio e ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable esta en el proceso de cuantizacion: se uso `llama.cpp b13304` con calibracion `imatrix` sobre 12.288 tokens estratificados en 24 bloques de 512 tokens, cubriendo soporte al cliente indonesio, anclaje RAG sobre SOP, 78 esquemas de function calling JSON dinamico, identidad Sakra Silicon y razonamiento estructurado. El objetivo declarado es proteger los pesos criticos para sintaxis JSON e indonesio durante la compresion a 4 y 5 bits. Cada `.gguf` embebe la cabecera `tokenizer.chat_template` verificada, lo que habilita el parseo nativo de `tools=[...]` en formato OpenAI en `llama-server --jinja`, Ollama y LM Studio.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a live chat de atencion al cliente.
- Llamadas a funciones JSON nativas mediante las etiquetas `tools`, `tool_call` y `tool_response` de Qwen3, con 78 esquemas dinamicos calibrados.
- Integracion con pipelines RAG con anclaje estricto al contexto (SOP grounding).
- Razonamiento estructurado y multi-paso dentro del flujo conversacional.
- Soporte bilingue indonesio e ingles.
- Identidad por defecto Sakra Silicon inyectada mediante la plantilla de chat embebida.
- Compatibilidad con endpoints OpenAI en `llama-server --jinja`, Ollama y LM Studio.

## Casos de uso

- Atencion al cliente automatizada en indonesio: el modelo gestiona conversaciones multi-turno de live chat con identidad de marca Sakra Silicon preconfigurada y respuestas ancladas a los SOP cargados en contexto.
- RAG sobre bases de conocimiento de soporte: al estar afinado para anclaje estricto al contexto, es adecuado para responder consultas recuperando fragmentos de una base vectorial y evitando derivas fuera del SOP.
- Orquestacion de function calling en produccion: los 78 esquemas JSON calibrados permiten invocar APIs de ticketing, consulta de pedidos o escalado a agentes humanos con salida JSON valida en Q4_K_M y superiores.
- Despliegue en servidores CPU sin GPU: con Q5_K_M (2,89 GB) se obtienen 10,53 tok/s de generacion y 41,9 tok/s de procesamiento de prompt en x86_64 con AVX2 y 8 hilos, suficiente para volumenes moderados de chat.
- Asistentes en dispositivos edge o VPS compactos: Q4_K_M (2,50 GB) cabe en contenedores con 4-8 GB de RAM y alcanza 14,00 tok/s en CPU, apto para laptops o nodos ligeros.
- Evaluacion de calidad near-lossless: Q8_0 (4,28 GB) y Q6_K (3,31 GB) sirven como referencia de fidelidad para validar el comportamiento de las variantes mas comprimidas antes de desplegarlas.
- Integracion en LM Studio u Ollama para prototipado rapido: la plantilla de chat embebida permite cargar el GGUF y disponer de tool calling nativo sin configuracion manual.

## Benchmarks y rendimiento

Metricas medidas por el autor sobre los binarios `.gguf` publicados. La perplejidad se evaluo con `llama-perplexity` sobre 10 bloques de 512 tokens no vistos (referencia BF16 sin perdida: 4,9893 ± 0,2562). El throughput se midio con `llama-bench` en x86_64 con AVX2, 8 hilos de CPU y sin GPU (`pp128` para procesamiento de prompt, `tg64` para generacion).

| Quant | Tamano | Reduccion | BPW | Calibracion | PPL (Δ vs BF16) | CPU tg64 / pp128 | RAM estimada | Verificacion live |
|---|---|---|---|---|---|---|---|---|
| Q8_0 | 4,28 GB (3,99 GiB) | -46,8% | 8,51 | Uniforme 8-bit | 4,9861 (-0,06%) | 6,75 / 31,9 tok/s | ~4,9 GB | 4/4 PASS |
| Q6_K | 3,31 GB (3,08 GiB) | -58,9% | 6,58 | imatrix | 4,9667 (-0,45%) | 9,20 / 39,3 tok/s | ~3,9 GB | 4/4 PASS |
| Q5_K_M | 2,89 GB (2,69 GiB) | -64,1% | 5,75 | imatrix | 4,9967 (+0,15%) | 10,53 / 41,9 tok/s | ~3,4 GB | 4/4 PASS |
| Q4_K_M | 2,50 GB (2,33 GiB) | -69,0% | 4,97 | imatrix | 5,0762 (+1,74%) | 14,00 / 39,6 tok/s | ~3,0 GB | 4/4 PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~4,9 GB con Q8_0, ~3,9 GB con Q6_K, ~3,4 GB con Q5_K_M y ~3,0 GB con Q4_K_M.
- GPU recomendadas: no se especifican en la informacion proporcionada; el autor optimiza para CPU x86_64 con AVX2 y 8 hilos.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4-5 GB de VRAM para Q4_K_M o Q5_K_M; no se detallan modelos concretos.
- Opciones de despliegue: `llama-server --jinja` (llama.cpp b13304), Ollama y LM Studio; compatible con endpoints OpenAI.
- Latencia y throughput en CPU (8 hilos, AVX2, sin GPU): Q8_0 6,75 tok/s generacion y 31,9 tok/s prompt; Q6_K 9,20 / 39,3; Q5_K_M 10,53 / 41,9; Q4_K_M 14,00 / 39,6.
- No se proporcionan estimaciones de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| sakra-t4-livechat-model-GGUF | ~4,02B | No disponible | id, en | Apache 2.0 | GGUF imatrix | Especializado en live chat indonesio y function calling |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4,02B | No disponible | Multilingue (no detallado) | Apache 2.0 | Safetensors (no detallado) | Base generalista sin el afinado de Sakra Silicon |
| msctf/sakra-t4-livechat-model | ~4,02B | No disponible | id, en | Apache 2.0 | No disponible | Version original sin cuantizar del modelo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar afinado sobre datos de soporte al cliente en indonesio e ingles, el comportamiento fuera de ese dominio no esta garantizado.
- Riesgo de alucinacion: el autor enfatiza el anclaje estricto al contexto, pero no se aportan tasas de alucinacion medidas; conviene validar en produccion con RAG.
- Limitaciones de idioma: solo indonesio e ingles declarados; el rendimiento en castellano u otros idiomas no esta soportado ni evaluado.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-4B-Instruct-2507.
- Caveat de cuantizacion: Q4_K_M presenta un incremento de perplejidad del +1,74% frente a BF16; para produccion con function calling critico el autor recomienda Q5_K_M (+0,15%).
- Excluidas las cuantizaciones por debajo de 4 bits: no hay variantes Q2_K ni Q3_K_*, por lo que no es posible reducir mas el tamano sin sacrificar validez del esquema JSON.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/msctf/sakra-t4-livechat-model-GGUF
- Modelo original sin cuantizar: https://huggingface.co/msctf/sakra-t4-livechat-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
