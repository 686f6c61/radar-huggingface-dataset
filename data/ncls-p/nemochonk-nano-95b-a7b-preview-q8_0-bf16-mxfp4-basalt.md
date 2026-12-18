# ncls-p/NemoChonk-Nano-95B-A7B-Preview-Q8_0-BF16-MXFP4-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token. Combina una arquitectura Mistral 5 con componentes hibridos GDP, atencion DSA Sparse MQA, Wide Residual, Shortcut Latent MoE, un modulo de prediccion multi-token (MTP) de profundidad 3 y un codificador de vision Pixtral. El modelo acepta entradas de texto e imagen y genera texto, lo que lo posiciona en la categoria image-text-to-text.

La ficha que nos ocupa no es el modelo original, sino una cuantizacion comunitaria publicada por el usuario ncls-p bajo el formato `.basalt`, una libreria de empaquetado de pesos. El pack combina expertos enrutados en MXFP4 nativo (sin recuantizacion), embeddings y routers en BF16 sin perdida, proyecciones lineales en Q8_0 y normas en F32, con el objetivo declarado de mantener la calidad del BF16 original reduciendo el uso de VRAM. El pack principal ocupa 52,05 GiB y el codificador de vision va en un sidecar separado de 3,11 GiB.

Su relevancia actual reside en que permite ejecutar un MoE de 95B con vision sobre una unica GPU de consumo (el autor reporta benchmarks en una RTX 5090 de 32 GiB) manteniendo una divergencia KL de 0,002176 frente al BF16 sin cuantizar, con una tasa de acierto top-1 del 97,0 % en la evaluacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 hibrido: GDP + DSA Sparse MQA + Wide Residual + Shortcut Latent MoE + MTP depth-3 + vision Pixtral |
| Parametros totales | 95B (segun nombre del modelo) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens segun el autor (pool KV elastico VMM con KV en FP8); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | MXFP4 nativo (expertos), BF16 sin perdida (embeddings, routers, GDP, DSA indexer, vision), Q8_0 (proyecciones lineales y LM head), F32 (normas, convs, biases) |
| Idiomas soportados | No disponible (la evaluacion del autor cubre ingles, frances, Python, matematicas y JSON) |
| Licencia | other |
| Formato de pesos | `.basalt` (pack principal de 52,05 GiB) + `.basalt.vision` (sidecar de 3,11 GiB) + perfil `.prof` |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de Mistral 5 con 28 capas MoE y 512 expertos por capa. Incorpora mecanismos propietarios de Mistral: GDP (probablemente decodificacion especulativa o mecanismo de drafting), atencion DSA Sparse MQA (Multi-Query Attention dispersa), Wide Residual, Shortcut Latent MoE y un modulo MTP (Multi-Token Prediction) de profundidad 3 que actua como drafter para decodificacion especulativa. La torre de vision es Pixtral, con 30 capas, patch merger 2x2 y adaptador vision-lenguaje.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Lo que si documenta el autor de la cuantizacion es el esquema de empaquetado: los expertos enrutados y los expertos MTP se conservan en MXFP4 nativo (tipo 39) sin recuantizar, con escalas UE8M0 originales de Mistral; los embeddings de token, routers, decay/beta de GDP y pesos del indexer DSA se guardan en BF16 sin perdida; las proyecciones lineales y el LM head pasan a Q8_0 (mantisa de 7 bits con escala FP16 por bloque de 32); y normas, convoluciones, logits de Wide Residual y biases de router se mantienen en F32. La innovacion tecnica destacable es precisamente ese reparto selectivo de precision, que segun el autor reduce la divergencia KL 3,5 veces frente a un esquema MXFP8 y el drift maximo de logprob 4,8 veces, usando menos VRAM (4.385 MiB frente a 4.389 MiB en la comparativa del autor).

## Capacidades

- Generacion de texto en ingles, frances y otros idiomas (no se detalla la lista completa).
- Razonamiento y matematicas: el autor evalua con tokens de matematicas y JSON en su benchmark de calidad.
- Generacion de codigo: se evalua con tokens de Python.
- Vision: pipeline image-text-to-text con torre Pixtral de 30 capas, patch merger 2x2 y adaptador VL; el autor reporta `cos_sim = 0.99989` frente al encoder FP32 original de Hugging Face en una imagen de 1540x1000.
- Decodificacion especulativa mediante MTP depth-3 (drafter incluido en el pack principal).
- Contexto largo: el autor reporta soporte de hasta 1.048.576 tokens con pool KV elastico en FP8.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes: el modelo acepta texto e imagen y soporta contexto de hasta 1M tokens segun el autor, lo que permite procesar informes extensos con figuras, tablas escaneadas o capturas de pantalla en una sola pasada.
- Generacion de codigo asistida por capturas: al combinar vision Pixtral con generacion de codigo, puede convertir mockups o diagramas en codigo Python o JSON, un caso coherente con los dominios evaluados por el autor (Python, JSON).
- Atencion al cliente multimodal: conversaciones multi-turno con adjuntos de imagen (capturas de error, recibos) aprovechando el contexto largo y el batching continuo (el autor reporta hasta 172 tok/s agregados con 4 slots concurrentes).
- Procesamiento de documentos en frances e ingles: el autor evalua calidad en ambos idiomas, por lo que es adecuado para pipelines de extraccion y resumen en entornos francoparlantes.
- Despliegue en estacion de trabajo con GPU de consumo: con 4.385 MiB de VRAM para pesos densos y 6.930-7.080 de 14.336 expertos residentes en VRAM en una RTX 5090, es viable para prototipado local de un MoE de 95B sin infraestructura de datacenter.
- Razonamiento con decodificacion especulativa en produccion: el MTP depth-3 incluido permite 123-140 tok/s en un solo slot, adecuado para servicios interactivos de baja latencia.
- Evaluacion e investigacion de cuantizacion: el pack y su perfil `.prof` de colocacion de expertos calientes sirven como referencia reproducible para estudiar el impacto de MXFP4/Q8_0/BF16 en MoE.

## Benchmarks y rendimiento

El autor publica una evaluacion de calidad con teacher-forced logprob scoring sobre 439 tokens mixtos de ingles, frances, Python, matematicas y JSON, comparando el pack frente a una referencia BF16 sin cuantizar:

| Pack | VRAM densa (MiB) | PPL | ΔNLL vs BF16 | Top-1 agreement | KL(BF16 ‖ Pack) | Max \|Δlogp\| |
|---|---:|---:|---:|---:|---:|---:|
| BF16 referencia | ~8.800 | 7,9602 | +0,000000 | 100,0 % | 0,000000 | 0,0000 |
| Este pack (Q8_0-BF16-MXFP4) | 4.385 | 7,9560 | -0,000529 | 97,0 % | 0,002176 | 0,6825 |
| All-Q8_0 + F32 smalls | 4.491 | 7,9830 | -0,001504 | 96,8 % | 0,002569 | 1,2987 |
| Hybrid MXFP8 + Q8_0 | 4.420 | 8,0471 | +0,006489 | 95,2 % | 0,005283 | 2,1664 |
| All-MXFP8 | 4.389 | 8,1471 | +0,018839 | 94,1 % | 0,007614 | 3,2775 |

Rendimiento en hardware del autor (1x RTX 5090 32 GiB + Core Ultra 9 285K + 64 GiB RAM):

| Metrica | Valor |
|---|---|
| Expertos enrutados en VRAM | 6.930-7.080 de 14.336 (~83-89 % hit rate en decodificacion) |
| Decodificacion single-slot (spec=4 MTP) | 123-140 tok/s |
| Batching continuo 4 slots | Hasta 172 tok/s agregados |
| Prefill contexto largo (80K tokens, W4A8 + FP8 DSA) | 6.489 tok/s (12,6 s para 81.918 tokens) |
| Vision Pixtral (1540x1000, FlashAttention-2 BF16) | cos_sim = 0,99989 vs HF FP32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos densos: 4.385 MiB segun la medicion del autor (pack Q8_0-BF16-MXFP4).
- VRAM total con expertos residentes: el autor coloca 6.930-7.080 de 14.336 expertos en una RTX 5090 de 32 GiB, con los 512 expertos MTP tambien en VRAM; el resto de expertos se sirve desde RAM del host (64 GiB en el equipo de referencia).
- GPU recomendadas: RTX 5090 32 GiB es la unica configuracion con benchmarks publicados por el autor; no hay datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, en RTX 5090 32 GiB segun el autor; no hay datos para GPU con menos VRAM.
- Opciones de despliegue: libreria `basalt` (formato propietario del pack); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 123-140 tok/s single-slot con decodificacion especulativa MTP depth-3; hasta 172 tok/s con 4 slots en batching continuo; prefill de 6.489 tok/s a 80K tokens.
- Contexto maximo: hasta 1.048.576 tokens con pool KV elastico VMM en FP8 segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, ~7B activos | No disponible | Pesos HF originales (BF16 + MXFP4 nativo) | other | Hugging Face (mistralai) |
| Este pack (Q8_0-BF16-MXFP4 Basalt) | 95B totales, ~7B activos | Hasta 1.048.576 (autor) | `.basalt` + `.basalt.vision` | other | Hugging Face (ncls-p) |
| All-Q8_0 + F32 smalls (variante del autor) | 95B totales, ~7B activos | No disponible | `.basalt` | other | No disponible como repo separado |
| Hybrid MXFP8 + Q8_0 (variante del autor) | 95B totales, ~7B activos | No disponible | `.basalt` | other | No disponible como repo separado |

No se dispone de datos de modelos comparables de otros autores (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es `other`: no se detallan los terminos, por lo que el uso comercial requiere revisar la licencia del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` antes de desplegar.
- El formato `.basalt` y la libreria `basalt` son especificos de este pack; no hay evidencia de soporte en ecosistemas estandar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- El pack depende de un perfil de colocacion de expertos calientes (`.prof`) calibrado para el hardware del autor; el rendimiento puede degradarse en configuraciones distintas.
- El benchmark de calidad del autor cubre solo 439 tokens mixtos en ingles, frances, Python, matematicas y JSON; no sustituye a evaluaciones estandar (MMLU, HumanEval, GSM8K) ni a pruebas en produccion.
- El contexto de 1.048.576 tokens es una cifra reportada por el autor con pool KV en FP8; no se documenta la degradacion de calidad a contextos muy largos.
- La tasa de acierto top-1 del 97,0 % frente al BF16 implica que aproximadamente un 3 % de tokens difieren de la referencia sin cuantizar; en tareas sensibles puede ser relevante.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados oficialmente ni restricciones de uso del modelo base en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.
- El codificador de vision va en un sidecar separado (`.basalt.vision`); su ausencia desactiva las capacidades multimodales.

## Enlaces

- Repositorio del pack: https://huggingface.co/ncls-p/NemoChonk-Nano-95B-A7B-Preview-Q8_0-BF16-MXFP4-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
