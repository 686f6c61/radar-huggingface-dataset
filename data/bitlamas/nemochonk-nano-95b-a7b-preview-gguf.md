# bitlamas/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la colección de cuantizaciones en formato GGUF creada por el usuario bitlamas a partir del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla dispersa de expertos (MoE) publicado por Mistral. El modelo lee texto e imágenes y dispone de una ventana de contexto nativa de 1.048.576 tokens. Con 95.192.439.439 parámetros totales y aproximadamente 7.000 millones activos por token, está pensado para cargas agénticas con llamadas a herramientas y contexto muy profundo.

La relevancia de esta ficha reside en que las cuantizaciones están construidas con llama.cpp y verificadas en un equipo AMD Strix Halo con 128 GB de LPDDR5X (Ryzen AI MAX+ 395, Radeon 8060S) bajo Windows 11, un escenario hasta ahora poco cubierto por los formatos GGUF de alta capacidad. El autor publica dos variantes: MXFP4-Q8_0-XL (49,85 GiB) y MXFP4-IQ2_S (40,99 GiB), con métricas de divergencia KL frente a una conversión de referencia y mediciones de memoria pico, prefill y caché de prompt.

El repositorio tiene 99,4 GB en total, 1.405 descargas y 0 likes en el momento de la consulta. Es una publicación de cuantización, no un modelo entrenado desde cero: hereda las capacidades, la licencia y las limitaciones del modelo base de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos dispersa (MoE) con 40 bloques: 32 con capa recurrente GDP y 8 con atención dispersa (DSA) que lee como máximo 2.048 tokens anteriores por cada token nuevo; entrada multimodal texto-imagen mediante un proyector independiente |
| Parametros totales | 95.192.439.439 (95,19 B) |
| Parametros activos | Aproximadamente 7 B por token; 10 de 512 expertos enrutados más un experto compartido en cada uno de los 28 bloques MoE |
| Longitud de contexto | 1.048.576 tokens nativos; solo los 8 bloques de atención mantienen caché KV, 10 KiB por token en f16 (10 GiB a 1M) |
| Tipos de cuantizacion | MXFP4-Q8_0-XL (expertos MXFP4 como en la publicación original, tensores pequeños en BF16 o F32) y MXFP4-IQ2_S (expertos superiores MXFP4, inferiores IQ2_S con signos de cero reparados); proyector multimodal en Q8_0 (`mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf`) |
| Idiomas soportados | No disponibles de forma oficial; la model card incluye pruebas en francés (QFrBLiMP de Quebec y EU-MMLU en francés) y la etiqueta `french` |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia de pesos abiertos del ecosistema de Mistral) |
| Formato de pesos | GGUF (llama.cpp), con soporte de `-hf` para descarga conjunta del proyector |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos dispersa de 95 B de parámetros totales con unos 7 B activos. Su diseño reparte 40 bloques en dos tipos: 32 usan GDP, una capa recurrente, y 8 usan atención dispersa (DSA) con un límite de 2.048 tokens previos consultados por token generado. Esta combinación reduce de forma drástica el coste de la caché KV: solo los 8 bloques de atención la mantienen, lo que se traduce en 10 KiB por token en f16 y 10 GiB a la longitud máxima de 1M. La entrada multimodal se gestiona con un proyector aparte en cuantización Q8_0.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base; estos datos deben consultarse en la publicación original de Mistral. Lo que sí documenta esta ficha es el proceso de cuantización: las cuantizaciones se generaron con llama.cpp (build b13526) y se midieron con un arnés propio en C# llamado gatto. El autor utiliza imatrix para las cuantizaciones de menor precisión y mantiene los tensores pequeños en BF16 o F32, lo que produce expertos idénticos bit a bit a los de ggml-org, Unsloth y LM Studio, pero con menor divergencia en los tensores pequeños. La divergencia KL medida es de 0,0014 en wikitext-2 y 0,0018 en texto agéntico para MXFP4-Q8_0-XL, y de 0,0240 y 0,0159 para MXFP4-IQ2_S.

El modelo soporta además un parámetro `reasoning_effort` en `chat_template_kwargs` con tres valores: `low`, `high` (por defecto) y `max`. Cualquier otro valor provoca un error en la plantilla de chat. Los archivos incluyen los valores de muestreo precargados: temperature 1.0, top-p 1.0, min-p 0.005 y top-k 0 (desactivado).

## Capacidades

- Generación de texto y razonamiento con control del esfuerzo de razonamiento mediante `reasoning_effort` (`low`, `high`, `max`).
- Comprensión de imágenes a través del proyector multimodal `mmproj-...-Q8_0.gguf`, con codificación de una imagen en unos 2 s en GPU y 33 s en CPU.
- Llamadas a herramientas y funciones (tool calling) sobre contexto largo; validado con BFCL v3.
- Trabajo agéntico multi-paso con herramientas y archivos; el autor lo probó con hasta 324.000 tokens de contexto.
- Contexto largo nativo de 1.048.576 tokens con caché KV reducida por el diseño híbrido de atención y capas recurrentes.
- Capacidades multilingües parcialmente documentadas: pruebas en francés de Quebec (gramática y preguntas de examen) además del inglés.
- Búsqueda y consulta dentro de documentos extensos, con capacidad observada de responder sobre código presente en la petición sin volver a buscar.

## Casos de uso

- Atención al cliente con historial extenso: la ventana de 1M tokens permitiría mantener conversaciones multi-turno con cientos de miles de tokens de historial, aunque el prefill se degrada a partir de unos 263.000 tokens en el hardware probado.
- Agente de código en repositorios grandes: el modelo puede recibir hasta 324.000 tokens de contexto con archivos y llamadas a herramientas, lo que permite razonar sobre un repositorio completo antes de editar.
- Automatización de documentación con imágenes: el proyecto multimodal permite procesar capturas de pantalla, diagramas o documentos escaneados junto con texto; conviene revisar detalles pequeños porque el autor detectó omisiones en capturas con el proyector.
- Asistentes sobre base de conocimiento extensa: con el prompt cache (`--cache-ram`) un contexto de 65.536 tokens se recupera de memoria principal en 0,1 s en lugar de unos 3 minutos, lo que hace viable alternar entre varios documentos largos.
- Evaluación de idiomas minoritarios o regionales: los resultados en QFrBLiMP (87,9 % con la cuantización grande) y EU-MMLU en francés (79,0 %) lo hacen adecuado para prototipos en francés de Quebec, aunque el autor no documenta otras lenguas.
- Flujos agénticos con llamadas a herramientas en producción: BFCL v3 con 3.000 llamadas dio 83,3 % en la cuantización grande y 83,8 % en la pequeña, con una tasa de llamadas no solicitadas del 16,4 % y del 15,8 %, dato a tener en cuenta para filtrar acciones.
- Despliegue local en hardware AMD con Windows: las cuantizaciones están medidas específicamente en un Strix Halo de 128 GB, lo que permite ejecutar un modelo de 95 B con contexto de 512k a 62 GiB de memoria GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica en su lugar métricas de divergencia KL y pruebas de comportamiento propias sobre el modelo de referencia y las dos cuantizaciones:

| Prueba | Referencia | MXFP4-Q8_0-XL | MXFP4-IQ2_S |
|---|---:|---:|---:|
| Gramática francesa de Quebec, 1.743 pares (QFrBLiMP) | 87,7 % | 87,9 % | 88,3 % |
| Preguntas de examen en francés, 1.031 (EU-MMLU) | 79,5 % | 79,0 % | 79,5 % |
| Llamadas a herramientas, 3.000 (BFCL v3) | 82,6 % | 83,3 % | 83,8 % |
| Llamadas a herramientas no solicitadas, 720 (BFCL v3) | 15,4 % | 16,4 % | 15,8 % |
| Tareas agénticas propias superadas de 8 | 7 | 8 | 6 |
| Pregunta sobre código ya presente: ejecuciones que volvieron a buscar | 15 de 86 | 15 de 83 | 15 de 59 |

| Cuantización | Descarga (GiB) | KLD wikitext-2 | KLD agéntico | Memoria a 1M |
|---|---:|---:|---:|---:|
| MXFP4-Q8_0-XL | 49,85 | 0,0014 | 0,0018 | 64,2 GiB |
| MXFP4-IQ2_S | 40,99 | 0,0240 | 0,0159 | 55,3 GiB |

El autor señala que MXFP4-IQ2_S está entre 9 y 17 veces más lejos de la referencia en KLD y que no lo ha probado en equipos de 64 GB ni en GPUs de 48 GB. Frente a la Q2_K de ggml-org, 0,2 GiB más grande, IQ2_S obtiene 0,0240 y 0,0159 frente a 0,0327 y 0,0201.

## Requisitos de hardware

- VRAM estimada: MXFP4-Q8_0-XL consume 64,2 GiB de pico a 1M de contexto y 62,0 GiB a 512k con el proyector; MXFP4-IQ2_S consume 55,3 GiB a 1M y 45,4 GiB a 64k con el proyector.
- GPU recomendadas: el escenario medido es un AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S) con 128 GB de LPDDR5X bajo Windows 11 con Vulkan. El autor indica que la variante IQ2_S es para sistemas de 64 GB o GPUs de 48 GB, aunque no la ha probado en ellos. No hay mediciones publicadas para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no consta ninguna prueba con GPUs de consumo; por el tamaño mínimo de la variante pequeña (40,99 GiB de archivo) se requiere un equipo con al menos 48 GB de memoria gráfica o memoria unificada, lo que descarta las GPU de consumo convencionales.
- Opciones de despliegue: llama.cpp mediante `llama-server` (build b13526), con descarga directa vía `-hf bitlamas/NemoChonk-Nano-95B-A7B-Preview-GGUF`. Ejemplos documentados: `-c 524288 -ub 1024 -np 1` para la variante XL y `-c 65536 -ub 1024 -np 1` para IQ2_S. Por encima de 512k de contexto se recomienda `-ub 512`, de modo que 1M se ejecuta con `-c 1048576 -ub 512`.
- Latencia y throughput: con `-ub 2048` a 512k, el prefill cae a entre 31 y 35 tok/s más allá de 263.000 tokens. La codificación de una imagen tarda unos 2 s en GPU y 33 s en CPU; el autor recomienda dejar el proyector en la GPU. Con prompt cache, una conversación de 65.536 tokens se recupera en 0,1 s en lugar de unos 3 minutos.

## Comparativa con modelos similares

| Aspecto | NemoChonk-Nano-95B-A7B-Preview-GGUF (MXFP4-Q8_0-XL) | MXFP4-IQ2_S | Q2_K de ggml-org (referencia del autor) |
|---|---|---|---|
| Parámetros totales | 95,19 B | 95,19 B | 95,19 B |
| Parámetros activos | ~7 B | ~7 B | ~7 B |
| Contexto | 1.048.576 tokens | 1.048.576 tokens | 1.048.576 tokens |
| Tamaño de archivo | 49,85 GiB | 40,99 GiB | 41,19 GiB (0,2 GiB más que IQ2_S) |
| KLD wikitext-2 | 0,0014 | 0,0240 | 0,0327 |
| KLD agéntico | 0,0018 | 0,0159 | 0,0201 |
| Licencia | mistral-5-ecosystem-open-weight-license | mistral-5-ecosystem-open-weight-license | licencia del modelo base |
| Disponibilidad | Repositorio de bitlamas en Hugging Face | Mismo repositorio | Repositorio de ggml-org |

El autor indica que las publicaciones de ggml-org, Unsloth y LM Studio de unos 50 GiB tienen expertos idénticos bit a bit a los suyos y difieren solo en los tensores pequeños, que en esta ficha se conservan en BF16 o F32; esa diferencia explica KLD de 0,0014 y 0,0018 frente a 0,0016 y de 0,0019 a 0,0020. No hay modelos comparables publicados por el autor en otra categoría de tamaño, y no se dispone de comparativa con otros modelos de la misma clase fuera del ecosistema Mistral.

## Limitaciones y advertencias

- El proyector multimodal omitió detalles pequeños en una captura de pantalla en las pruebas del autor; no es fiable para lectura fina de imágenes densas.
- El prefill se degrada a partir de unos 263.000 tokens en el equipo probado (31 a 35 tok/s con `-ub 2048`), lo que penaliza ataques de contexto muy largo.
- Existe un problema conocido de llama.cpp (#34760): prompts de hasta 1.089 tokens recuperados de caché tras un prompt más largo presentan puntuaciones ligeramente desplazadas.
- Tasa de llamadas a herramientas no solicitadas del 16,4 % (XL) y 15,8 % (IQ2_S) en BFCL v3; en producción conviene filtrar o restringir acciones.
- El modelo base puede alucinar y comportarse de forma inconsistente; no hay evaluación publicada de alucinación en esta información.
- La cobertura lingüística documentada se limita a inglés y francés; el resto de idiomas no está verificado.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones específicas de uso; deben revisarse antes de un despliegue comercial.
- Las mediciones corresponden a Windows 11 con Vulkan y llama.cpp b13526; Linux y macOS no se han probado y los resultados podrían variar.
- La variante MXFP4-IQ2_S no se ha probado en sistemas de 64 GB ni en GPUs de 48 GB y está entre 9 y 17 veces más lejos de la referencia en KLD.
- El parámetro `reasoning_effort` solo acepta `low`, `high` o `max`; cualquier otro valor rompe la plantilla de chat.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bitlamas/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Arnés de medición gatto: https://github.com/bitlamas/gatto
- Incidencia de llama.cpp sobre caché de prompt: https://github.com/ggml-org/llama.cpp/issues/34760
- Proyector multimodal: archivo `mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf` dentro del repositorio
