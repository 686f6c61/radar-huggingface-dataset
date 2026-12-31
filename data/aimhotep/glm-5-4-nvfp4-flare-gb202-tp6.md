# AImhotep/GLM-5.4-NVFP4-FLARE-gb202-tp6

## Resumen

GLM-5.4-NVFP4-FLARE-gb202-tp6 es un núcleo de ejecución (runtime core) firmado y empaquetado por el publicador `AImhotep` (perfil `profFarnsworth`) para el motor de inferencia Flare de NVIDIA (Hyperflare). No es un modelo entrenado desde cero: es un despliegue empaquetado y verificado de `Xylolabs/GLM-5.4-NVFP4` (revisión `63e5d799090451d37c5e38696e42bb589de0d75f`), que a su vez procede del checkpoint original `zai-org/GLM-5.4-BF16`. El paquete incluye 499 ficheros de núcleo, unos 413 GiB en disco dentro de un repositorio de 883,5 GB, y está orientado a un despliegue tensor-parallel de 6 rangos (TP=6, DCP=3) sobre 6 GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB (`sm_120` / `gb202`).

Su relevancia práctica es de ingeniería de sistemas: fija una configuración reproducible (tabla de muestreo inmutable, chunk de prefill de 16.384 tokens, concurrencia recomendada de 16, decodificación especulativa MTP-78 y una ventana de contexto de 1.048.512 tokens) con métricas de prefill y decode medidas sobre ese hardware concreto. Además, conserva la modalidad multimodal de entrada image-text-to-text con soporte de texto, imagen y vídeo, e incluye tool calling.

El modelo está pensado para quien ya dispone de un nodo de 6 RTX PRO 6000 Blackwell y quiere servicio de contexto muy largo (>1M de tokens) con KV cache íntegramente en VRAM, sin spill a memoria host, aceptando a cambio una licencia `glm-5.4` (categoría `other`) y una dependencia estricta del motor Flare v0.8.1 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (el paquete es un runtime core de Flare; herencia del modelo base GLM-5.4, arquitectura detallada no indicada) |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | 1.048.512 tokens máximos; pool KV de 1.064.448 tokens íntegramente en VRAM (109,2 GiB) con `--max-concurrency 16` |
| Tipos de cuantización | NVFP4 en pesos (etiqueta `nvfp4`, categoría `8-bit`); prefill W4A16/A4 con kernels `B12X_W4A16_*` |
| Idiomas soportados | Inglés (`en`) y chino (`zh`) |
| Licencia | `glm-5.4` (identificador de licencia `other`, enlace `LICENSE`) |
| Formato de pesos | `safetensors` con librería `flare`; núcleo empaquetado en 499 ficheros (~413 GiB) |
| Despliegue previsto | `gb202-tp6`, 6 rangos (TP=6 / DCP=3), 6x RTX PRO 6000 Blackwell 96 GB, `sm_120` |
| Vocabulario | 154.880 tokens |
| Chunk de prefill | 16.384 tokens |
| Concurrencia | 16 recomendada (32 como capacidad del núcleo) |
| Decodificación especulativa | MTP-78, hasta 7 tokens borrador, anchuras adaptativas 1..8 |
| Modalidades | Texto, imagen y vídeo (`["text", "image", "video"]`) con pipeline `image-text-to-text` |
| Muestreo fijo | `temperature`=1, `top_p`=0,95, `top_k`=-1, `min_p`=0, `repetition_penalty`=1, `presence_penalty`=0, `frequency_penalty`=0; `seed` controlado por petición |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna de GLM-5.4 (no hay datos sobre tipo de transformer, número de capas, cabezas, tamaño de parámetros ni si emplea mezcla de expertos). Lo que sí está documentado es la capa de despliegue: el checkpoint cuantizado en NVFP4 se ejecuta con el motor Flare (Hyperflare, repositorio `NVIDIA/hyperflare-inference`), con paralelismo de tensor en 6 rangos, paralelismo de contexto DCP=3 y kernels específicos para Blackwell `sm_120`. La inferencia incluida en el paquete usa decodificación especulativa con cabeza MTP-78 (hasta 7 tokens borrador y anchuras adaptativas entre 1 y 8), y una ruta de prefill W4A16 con activaciones de 4 bits para el tramo inicial.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o ajuste por instrucciones) no están disponibles en la información proporcionada. Tampoco hay certificación de longitud de contexto nativa más allá de la ventana operativa indicada (1.048.512 tokens) ni información sobre el proceso de cuantización NVFP4 aplicado por `Xylolabs/GLM-5.4-NVFP4`. Todos los datos de rendimiento del paquete son mediciones de sistema (prefill y decode) sobre el hardware objetivo, no resultados de evaluación de capacidades.

## Capacidades

- Generación de texto y razonamiento multimodal en entrada: acepta texto, imagen y vídeo según el pipeline `image-text-to-text`.
- Tool calling / function calling, según las capacidades declaradas en el paquete.
- Conversación multi-turno con ventana operativa superior a 1M de tokens, respaldada por 1.064.448 tokens de KV en VRAM y 3.107 slots de snapshot.
- Reutilización de caché de prefijos con estado de continuación y caché latente paginada (`--prefix-cache-memory 128G`).
- Prefill rápido de prompts largos en chunks de 16.384 tokens, con ~3.868 tok/s medidos a 32k y ~3.401 tok/s a 128k.
- Decodificación especulativa integrada mediante MTP-78 (anchuras de especulación 1 a 8).
- Idiomas: inglés y chino únicamente.
- Capacidades no documentadas (modo thinking, generación de código, matemáticas, audio, agentes multi-paso): no disponibles en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 1.048.512 tokens de contexto, el modelo puede cargar un repositorio entero o un conjunto de ficheros de código y responder preguntas transversales sin recuperación por trozos. Encaja porque el pool KV reside íntegramente en VRAM (109,2 GiB), evitando el coste de spill a host que degradaría consultas repetidas sobre el mismo contexto.
- Atención al cliente de ciclo largo con documentos: sesiones multi-turno donde el histórico y la documentación del cliente caben en la ventana; el prefijo cacheado de 128 GB permite reutilizar la parte estable del contexto entre peticiones.
- Procesamiento de vídeo e imagen con instrucciones: el pipeline `image-text-to-text` admite `["text", "image", "video"]`, lo que permite tareas de descripción, extracción estructurada o Q&A sobre material audiovisual en inglés y chino.
- Agentes con tool calling en bucle: el soporte de function calling, combinado con MTP-78 y concurrencia 16, permite servir varios agentes simultáneos con latencias de paso bajas (14,48 ms por paso en W=1, 21,82 ms en W=4).
- Extracción estructurada con formato estricto: la receta de muestreo es fija (`temperature`=1, `top_p`=0,95, `top_k`=-1, `min_p`=0), lo que da reproducibilidad por semilla; útil cuando el equipo quiere un comportamiento estable entre despliegues y evitar ajustes de parámetros por petición.
- Backend de prefill intensivo en datos: con chunks de 16.384 tokens y ~3.868 tok/s a 32k, sirve para indexar o resumir lotes largos antes de pasarlos a un modelo menor.
- Evaluación de documentos largos en chino e inglés: la combinación de ventana >1M y bilingüismo cubre contratos o informes extensos sin troceado agresivo.

## Benchmarks y rendimiento

Los datos publicados son mediciones de sistema del paquete, no resultados de evaluación de capacidades (no hay MMLU, HumanEval ni GSM8K en la información disponible).

Prefill en frío (mediana):

| Longitud de prompt | `prompt_ms` | Throughput (tok/s) |
|---:|---:|---:|
| 32 | 64,63 ms | 665,0 |
| 64 | 104,41 ms | 783,8 |
| 128 | 156,65 ms | 868,2 |
| 188 | 179,23 ms | 998,7 |
| 256 | 218,08 ms | 1.146,4 |
| 4k | 1.140,69 ms | 3.507,4 |
| 8k | 2.091,25 ms | 3.831,2 |
| 32k | 8.354,15 ms | 3.868,2 |
| 128k | 38.853,78 ms | 3.400,9 |

Decode con MTP especulativo activado (hasta 7 tokens borrador, anchuras W=1..8):

| Escenario | Throughput (pico) |
|---|---:|
| `C=1` `short` | 113,2 tok/s |
| `C=1` `code` | 123,3 tok/s |
| `C=1` `4k` | 125,7 tok/s |
| `C=1` `128k` | 112,6 tok/s |
| `C=4` `4k` en caliente | 214,0 tok/s suma / 158,4 tok/s pared |
| `C=8` `4k` en caliente | 256,5 tok/s suma / 227,6 tok/s pared |

Métricas de arranque y memoria: arranque de 74,7 s con 534 grafos cargados; pool KV en VRAM de 1.064.448 tokens (109,2 GiB, 3.107 slots de snapshot); spill a memoria host de 0,0 GiB con `--max-concurrency 16`. Latencia de paso en GPU: 14,48 ms con W=1, 21,82 ms con W=4 y 24,16 ms con W=5. La aceptación de MTP en los prompts sintéticos fue de ~49-60 % con C=1 y ~64-71 % con C=4/C=8; el propio autor estima 150-200+ tok/s con C=1 en cargas reales de código y tool calling con aceptación del 70-85 %.

## Requisitos de hardware

- VRAM: el paquete exige 6 GPU RTX PRO 6000 Blackwell de 96 GB (576 GB agregados); el KV pool consume 109,2 GiB con concurrencia 16 y el núcleo ocupa ~413 GiB en disco. No se debe estimar el tamaño de parámetros a partir de esos pesos según la propia ficha.
- GPU recomendadas: exclusivamente 6x NVIDIA RTX PRO 6000 Blackwell (`sm_120` / `gb202`) con P2P por PCIe operativo (verificable con `flare doctor`). No hay soporte documentado para A100, H100 o RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo individual; requiere el nodo de 6 tarjetas.
- Opciones de despliegue: motor Flare (Hyperflare) v0.8.1 o superior, mediante `flare run` con `--deployment gb202-tp6`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque de 74,7 s; prefill de 3.868 tok/s a 32k; decode de 113-126 tok/s con C=1 y hasta 256,5 tok/s suma con C=8 en 4k.
- Variables de entorno recomendadas por el autor: `CUDA_DEVICE_ORDER=PCI_BUS_ID`, `CUDA_DEVICE_MAX_CONNECTIONS=32`, `B12X_W4A16_A4_PREFILL=1`, `B12X_W4A16_A4_PREFILL_FUSED_SUM=1`, `B12X_W4A16_SMALL_M_SPLITK=1`, `B12X_W4A16_SMALL_M_OCCUPANCY=2`, `B12X_PCIE_ONESHOT_PUSH=1`, `B12X_PCIE_DMA_FP8=i8_a2a` y `B12X_SM120_CONSUMER_PDL=1`.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| AImhotep/GLM-5.4-NVFP4-FLARE-gb202-tp6 | Núcleo Flare, NVFP4, `safetensors` | 1.048.512 tokens | `glm-5.4` (`other`) | 6x RTX PRO 6000 Blackwell 96 GB | Hugging Face, 0 descargas, 1 like |
| Xylolabs/GLM-5.4-NVFP4 | Checkpoint NVFP4 (base del paquete) | No disponible | No disponible (hereda la del modelo base) | No disponible | Hugging Face |
| zai-org/GLM-5.4-BF16 | BF16 (original) | No disponible | No disponible | No disponible | Hugging Face |

No hay datos de benchmarks de capacidades ni información sobre modelos comparables de terceros en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia de hardware muy específica: el núcleo solo está validado para 6x RTX PRO 6000 Blackwell (`sm_120`) con P2P PCIe funcional; cualquier otra configuración invalida las métricas publicadas.
- Dependencia de software: requiere Flare v0.8.1 o superior; no se documenta ruta de despliegue alternativa (vLLM, llama.cpp, Ollama, TGI).
- Firma y cadena de custodia: el arranque desatendido usa `--dangerously-approve-key` y `--dangerously-accept-publisher` con la huella `b90e51001dd0fa84ac5284daab28cc671c558d42232ac4c44314645857bde19c`; conviene verificar esa huella manualmente antes de automatizar la aprobación, ya que acepta cualquier paquete del publicador sin intervención.
- Receta de muestreo bloqueada: `temperature`, `top_p`, `top_k`, `min_p` y penalizaciones son fijos; no se puede ajustar por petición más allá de la semilla, lo que limita el control fino de estilo o determinismo.
- Idiomas: solo inglés y chino; el rendimiento en castellano no está documentado y, con un vocabulario de 154.880 tokens, no hay evidencia de calidad en otros idiomas.
- Sin datos de benchmarks de calidad: no hay MMLU, HumanEval ni GSM8K; las cifras publicadas son medidas de sistema, no de capacidad, y no permiten predecir exactitud en tareas reales.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible, aunque la ventana de 1M de tokens no elimina el riesgo de respuestas incorrectas en contextos largos.
- Cuantización NVFP4 con prefill W4A16 en 4 bits: se espera degradación frente a BF16, pero no se documenta ninguna medición de calidad comparativa.
- Licencia `glm-5.4` en categoría `other`: es necesario revisar `LICENSE` antes de cualquier uso comercial; la información disponible no detalla restricciones.
- Concurrencia: se recomienda `--max-concurrency 16` (la capacidad del núcleo es 32); superarla en chunk 16.384 puede provocar reducciones de concurrencia por reintentos en frío, según el propio autor.
- Tamaño: 883,5 GB de repositorio y ~413 GiB de núcleo en disco, con arranque de 74,7 s; requiere planificación de almacenamiento y de tiempos de reinicio.
- Métricas de decode: las cifras de 150-200+ tok/s con C=1 son estimaciones del autor para cargas con aceptación MTP del 70-85 %, no mediciones directas; las mediciones reales en prompts sintéticos son más bajas (112-126 tok/s).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AImhotep/GLM-5.4-NVFP4-FLARE-gb202-tp6
- Perfil de verificación del publicador: https://huggingface.co/AImhotep/GLM-5.4-NVFP4-FLARE-gb202-tp6/resolve/main/publisher.json
- Licencia: https://huggingface.co/AImhotep/GLM-5.4-NVFP4-FLARE-gb202-tp6/blob/main/LICENSE
- Modelo base cuantizado: https://huggingface.co/Xylolabs/GLM-5.4-NVFP4
- Modelo original en BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Motor Flare / Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Releases del motor Flare: https://github.com/NVIDIA/hyperflare-inference/releases
