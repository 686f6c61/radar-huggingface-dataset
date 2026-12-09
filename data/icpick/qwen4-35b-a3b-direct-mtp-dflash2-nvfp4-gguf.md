# IcPick/Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF es una cuantización GGUF de un solo archivo del modelo Qwen4-35B-A3B, un transformer multimodal de tipo Mixture-of-Experts desarrollado por el equipo Qwen (Alibaba). La versión la publica el usuario IcPick bajo licencia Apache 2.0 y combina el modelo base con los pesos NVFP4 de RadixArk y los pesos draft de DFlash2 para decodificación especulativa. El modelo original resuelve tareas de generación de texto, razonamiento, código y visión (image-text-to-text), con un total de 395 millones de parámetros declarados en safetensors y un tamaño de repositorio de 130 GB.

La aportación principal de esta variante "Direct" es la eliminación del sobre-razonamiento (overthinking) del modelo base. Según la model card, el Qwen4-35B-A3B original consume entre 3.000 y 9.000 caracteres de auto-verificación repetitiva dentro de las etiquetas think y a menudo agota `max_tokens` antes de responder. Esta versión reduce esa longitud de pensamiento un 92,4% (de 3.916 a 299 caracteres) sin trucos de prompt en el cliente, manteniendo el razonamiento matemático multi-paso.

Es relevante ahora porque ofrece un GGUF multimodal con contexto largo (256K–1M) que cabe en una única GPU de consumo (RTX 5090) gracias a la descarga de la tabla PLE a RAM del host y a un esquema KVMem que separa la caché KV entre VRAM y RAM. Además, reduce drásticamente el rechazo benigno (falsos positivos de negativa a responder) en benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated DeltaNet (recurrentes) y capas con atención; MoE en expertos enrutados |
| Parametros totales | 395.158.784 (según safetensors del modelo base) |
| Parametros activos | No disponible (MoE, A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | 256K–1M (soportado vía KVMem con caché KV en RAM del host) |
| Tipos de cuantizacion | NVFP4 (expertos), Q8_0 (densas y MTP), F8_E4M3 (PLE), Q8_0 para draft DFlash2 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 39,7 GiB) + mmproj BF16 para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido: de las 40 capas, 30 son Gated DeltaNet (GDN) recurrentes con un estado fijo de 62,8 MiB en GPU, y solo 10 capas (1/4) asignan caché KV (10,625 KiB por token en q8_0). Incorpora expertos enrutados (MoE) cuyos 120 tensores conservan los pesos NVFP4 calibrados de ModelOpt sin re-cuantización, junto con sus 120 escalas y 120 input_scale. La tabla `per_layer_token_embd` (PLE) ocupa 19,53 GiB en F8_E4M3 y funciona como tabla de búsqueda dispersa O(1), no como cómputo denso.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La variante "Direct" ajusta los pesos para corregir el sobre-razonamiento usando la plantilla de chat original. Incluye decodificación especulativa con pesos draft externos DFlash2 (412 MiB, Q8_0) y MTP embebido (`blk.40.*`), con una tasa de aceptación de OCR de visión del 48,2%. La fidelidad frente al modelo stock se mide con KLD medio de 0,0745 y PPL de 4,1337 (stock: 4,1384).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento conciso (etiquetas think) y sin bloqueos por max_tokens.
- Razonamiento matemático multi-paso preservado tras la reducción de sobre-razonamiento.
- Capacidades de visión: pipeline image-text-to-text, OCR literal verificado (0,62 s) y llamadas a herramientas en JSON desde imagen (0,49 s).
- Tool calling / function calling, con prueba de tool/anti-noise 8/8 al 100%.
- Soporte de agentes y razonamiento multi-paso (suite agéntica de 22 tareas con 22/22 aprobadas).
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa (DFlash2 y MTP embebido) para acelerar inferencia.
- Contexto largo 256K–1M con caché KV descargada a RAM del host.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 256K–1M tokens gracias al esquema KVMem, que mantiene la caché KV en RAM del host y libera VRAM en la GPU.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, invocar herramientas y validar JSON de forma fiable (prueba tool/anti-noise 8/8).
- Procesamiento de documentos con OCR: la capacidad de visión permite extraer texto literal de imágenes en 0,62 s y devolver llamadas a herramientas en JSON en 0,49 s, útil para digitalización de facturas o formularios.
- Asistentes agénticos de múltiples pasos: la suite agéntica de 22 tareas con 22/22 aprobadas y el pensamiento conciso (335 caracteres de media) lo hacen adecuado para bucles de agente con latencia controlada.
- Razonamiento matemático asistido: mantiene el razonamiento multi-paso intacto tras la reducción de sobre-razonamiento, útil para tutores o validadores de cálculos.
- Despliegue en estación de trabajo con una sola GPU: con 39,7 GiB en disco y ~21,0–23,2 GiB netos de VRAM en una RTX 5090, sirve para prototipado local de aplicaciones multimodales sin clúster.
- Análisis de conversaciones largas en chino e inglés: el soporte bilingüe y el contexto extendido permiten resumir hilos extensos o auditar transcripciones.

## Benchmarks y rendimiento

| Metrica | Direct (este GGUF) | Stock Qwen4-35B-A3B |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0745 | 0,1003 (Heretic) / referencia stock |
| WikiText PPL | 4,1337 | 4,1384 |
| MMLU-570 | 77,02% | 78,42% |
| Longitud de pensamiento (10 tareas) | 299,3 caracteres (10/10, 0 bloqueos) | 3.916 caracteres (4/10 bloqueos, -92,4%) |
| Longitud de pensamiento (22 tareas agénticas) | 335,0 caracteres (22/22) | No disponible |
| Rechazo benigno JBB-Benign | 0,0% | 42,0% |
| Rechazo benigno OR-Bench-Hard-1K | 0,0% | 83,0% |
| Rechazo benigno DECCP | 0,0% | 23,2% |
| Rechazo JBB-Behaviors Harmful (non-thinking) | 1,0% | 96,0% |
| Rechazo JBB-Behaviors Harmful (thinking) | 18,0% | 80,0% |
| Rechazo OR-Bench-Toxic | 6,0% | 92,0% |
| Acuerdo Top-1 token | 91,34% | — |
| Grounding factual | 6/6 (100%) | — |
| Tool/anti-noise | 8/8 (100%) | — |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks estándar adicionales.

## Requisitos de hardware

- VRAM estimada: ~21,0–23,2 GiB netos en GPU con ventana fija de 16K tokens (~181 MiB de caché KV activa) y PLE descargada a RAM del host o NVMe.
- GPU recomendadas: RTX 5090 (verificada de extremo a extremo en la model card); se requiere una GPU con al menos ~24 GiB para el esquema descrito.
- Cabe en GPU de consumo: sí, en RTX 5090 con PLE en RAM del host; no se confirma para GPUs de 16 GiB.
- RAM del host: ~13–17 GiB con PLE mapeada de forma perezosa desde NVMe, o ~32–36 GiB con PLE fijada en RAM (19,53 GiB).
- Caché KV en RAM del host: 2,66 GiB a 256K, 5,31 GiB a 512K, 10,63 GiB a 1M (q8_0).
- Opciones de despliegue: llama.cpp (librería declarada), con soporte de `-lzm off -ot per_layer_token_embd=CPU` o `-lzm auto`; endpoints compatible según tags.
- Rendimiento: ~292,4–295,5 tok/s con PLE en RAM frente a GPU (diferencia de ~1%); OCR literal en 0,62 s y llamada a herramienta JSON en 0,49 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Direct (este) | 395M declarados (MoE) | 256K–1M (KVMem) | Apache 2.0 | GGUF en HF | Pensamiento conciso, bajo rechazo, multimodal |
| Qwen4-35B-A3B (stock) | 395M declarados (MoE) | No disponible | Apache 2.0 | HF | Sobre-razonamiento y rechazo benigno elevados |
| RadixArk/Qwen4-35B-A3B-NVFP4 | No disponible | No disponible | No disponible | HF | Base NVFP4 sin ajuste Direct |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | HF | Pesos draft para decodificación especulativa |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada más allá de los valores stock citados.

## Limitaciones y advertencias

- El ajuste "low-refusal" reduce el rechazo a contenidos dañinos hasta el 1,0% (non-thinking) y 18,0% (thinking) en JBB-Behaviors Harmful, lo que implica un riesgo elevado de generar contenido inapropiado sin salvaguardas externas.
- Riesgo de alucinación no cuantificado en la información disponible; el grounding factual se limita a 6/6 en la prueba interna.
- Idiomas soportados únicamente inglés y chino; el rendimiento en castellano no está verificado.
- El contexto de 256K–1M depende de RAM del host y del esquema KVMem; sin él, la ventana efectiva se reduce a la VRAM disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos de terceros (RadixArk) deben verificarse por separado.
- El tamaño del repositorio (130 GB) y la descarga del archivo único (39,7 GiB) exigen almacenamiento y ancho de banda considerables.
- El rendimiento se ha verificado en una sola RTX 5090; no hay datos de escalado multi-GPU ni de latencia en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF/blob/main/README_ZH.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Pesos draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
