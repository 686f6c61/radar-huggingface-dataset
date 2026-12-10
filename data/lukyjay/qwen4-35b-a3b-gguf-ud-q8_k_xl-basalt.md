# lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, con 35 mil millones de parámetros totales y 3 mil millones activos por token. Esta ficha describe la variante cuantizada publicada por el usuario lukyjay bajo el identificador `lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT`, un empaquetado nativo en formato `.basalt` que parte del GGUF UD-Q8_K_XL de Unsloth e incorpora el proyector de visión oficial en BF16, un drafter DFlash 2 para decodificación especulativa y una ventana de contexto de 256K tokens.

El modelo resuelve el problema de desplegar un MoE multimodal de gran contexto en hardware de consumo con una fidelidad cercana a BF16. Frente a las variantes NVFP4 y MXFP8 publicadas por Basalt, este pack Q8 prioriza la calidad y el recall en contexto largo a costa de velocidad: según la model card, es aproximadamente el doble de lento que NVFP4 pero mejora el recall en la prueba NoLiMa 2-hop a 230K de contexto (59,4 % frente a 51,6 %) y reduce la perplejidad respecto a BF16 a solo +0,71 %.

La relevancia actual del pack radica en que demuestra que un modelo MoE de 35B con visión y contexto de 256K puede ejecutarse en una GPU de 16 GB (RTX 5060 Ti) gracias a la combinación de Gated DeltaNet en 30 de las 40 capas, offloading de expertos a RAM y decodificación especulativa. La licencia Apache 2.0 facilita su uso comercial, aunque el formato `.basalt` y el motor Basalt v0.7.1+ limitan la portabilidad fuera del ecosistema del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet en 30 de 40 capas |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B (MoE) |
| Longitud de contexto | 256K (262144 tokens); configurable hasta 512K con KV INT8 |
| Tipos de cuantización | UD-Q8_K_XL (Q8_0 en expertos densos y enrutados); comparativas con NVFP4 y MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack nativo); origen GGUF UD-Q8_K_XL de Unsloth |
| Proyector de visión | BF16 oficial (multimodal) |
| Decodificación especulativa | RadixArk DFlash 2 (BF16, single-GPU) |
| Motor requerido | Basalt v0.7.1+ |
| GPU soportada | NVIDIA Blackwell |
| Tamaño del repo | 61,9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos por token. La innovación estructural más destacable es el uso de Gated DeltaNet en 30 de las 40 capas, un mecanismo de atención lineal que reduce drásticamente el coste de memoria del KV cache: solo 10 capas requieren KV cache, lo que permite sostener 256K de contexto con aproximadamente 2,6 GiB en INT8 o 5,2 GiB en FP16. Esta decisión de diseño es la que hace viable el despliegue en GPUs de 16 GB.

El pack de lukyjay no reentrena el modelo: cuantiza el GGUF UD-Q8_K_XL de Unsloth a formato `.basalt` manteniendo el proyector de visión oficial en BF16 e incorporando el drafter DFlash 2 de RadixArk para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card del pack tampoco detalla estos extremos. El motor Basalt v0.7.1+ se usa sin parches personalizados, y el empaquetado incluye soporte para offloading de expertos enrutados a RAM (`ple-io: ram` o `direct`) y una tabla PLE de aproximadamente 20,3 GiB.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (`reasoning-effort`: high, xhigh) según la configuración de ejemplo.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el proyector de visión BF16 oficial.
- Generación de código, con configuración de referencia orientada a revisiones de código en producción.
- Decodificación especulativa con DFlash 2, que acelera la generación manteniendo la coherencia del modelo objetivo.
- Soporte de contexto largo de hasta 256K tokens (512K con KV INT8), con recall medido en pruebas NoLiMa 2-hop.
- Soporte de gramáticas restringidas (`grammar: true`) para salidas estructuradas.
- Caché de conversación persistente en disco y en memoria (`conversation-cache-*`), útil para sesiones multi-turno largas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Revisión de código en producción: la configuración de referencia del autor intercambia este pack con Qwen3.8 Flash Next para revisiones de código, usando `reasoning-effort: high` y gramáticas restringidas para generar informes estructurados. El contexto de 256K permite cargar repositorios completos o diffs extensos en una sola sesión.
- Análisis de documentos largos con recuperación de información: el recall medido en NoLiMa 2-hop a 230K (59,4 %) lo hace adecuado para extraer datos concretos de contratos, informes o expedientes de cientos de miles de tokens, donde las variantes NVFP4 pierden precisión.
- Procesamiento de imágenes con texto asociado: al incluir el proyector de visión BF16, puede describir capturas de pantalla, diagramas o documentos escaneados y responder preguntas sobre ellos en el mismo contexto que el texto.
- Asistente de investigación con memoria de sesión: la caché de conversación en disco (hasta 16 GiB configurados) y los slots de caché permiten mantener conversaciones multi-turno muy largas sin reprocesar el contexto completo en cada turno.
- Despliegue en estación de trabajo con GPU de consumo: el pack está probado en una RTX 5060 Ti de 16 GB con 128 GB de DDR5, lo que permite montar un asistente local multimodal sin GPUs de centro de datos.
- Generación aumentada por recuperación (RAG) sobre corpus extensos: la ventana de 256K y la fidelidad Q8 (95,72 % de acuerdo top-1 con BF16) permiten inyectar muchos fragmentos recuperados sin degradar la calidad de la respuesta.
- Sustitución de modelos en producción con requisitos de calidad: cuando la precisión importa más que el throughput, este pack ofrece +0,71 % de perplejidad frente a BF16 frente al +4,7 % de NVFP4, a costa de ser aproximadamente 2x más lento.

## Benchmarks y rendimiento

Long-context recall (NoLiMa 2-hop, 230K; 64 ejecuciones por modelo, 32 ítems a 50 % y 90 % de profundidad; RTX 5060 Ti 16 GB, 128 GB DDR5, Basalt v0.7.1, `ple-io: ram`, DFlash 2):

| Modelo | Cuantización | 50 % profundidad | 90 % profundidad | Combinado |
|---|---|---|---|---|
| Qwen4-35B-A3B (este pack) | UD-Q8_K_XL | 18/32 (56,3 %) | 20/32 (62,5 %) | 38/64 (59,4 %) |
| Qwen4-35B-A3B | NVFP4 | 16/32 (50,0 %) | 17/32 (53,1 %) | 33/64 (51,6 %) |
| Qwen3.8-Flash-Next | UD-Q6_K_XL | 17/32 (53,1 %) | 7/32 (21,9 %) | 24/64 (37,5 %) |
| Qwen3.8-Flash-Next | UD-Q5_K_XL | 15/32 (46,9 %) | 9/32 (28,1 %) | 24/64 (37,5 %) |
| Qwen3.8-Flash-Next | UD-Q4_K_XL | 14/32 (43,8 %) | 9/32 (28,1 %) | 23/64 (35,9 %) |

Tiempo medio por ejecución: 105,3 s (Q8) frente a 51,6 s (NVFP4). Longitud media de completado: 3.024 frente a 3.348 tokens.

Fidelidad de cuantización (Basalt Quality Suite v2, 410 conversaciones, 201.448 filas, `max_context=5120`, 7 omitidas):

| Métrica | Este pack (Q8) | Basalt MXFP8 | Basalt NVFP4 |
|---|---|---|---|
| Recall a 230K (NoLiMa 2-hop) | 59,4 % | próximamente | 51,6 % |
| Recall a 90 % de profundidad | 62,5 % | próximamente | 53,1 % |
| Acuerdo top-1 con BF16 | 95,72 % | 95,37 % | 93,67 % |
| Perplejidad frente a BF16 | +0,71 % | +1,2 % | +4,7 % |
| Velocidad a 230K | ~2x más lento | próximamente | referencia |

Nota del autor: durante las pruebas había modelos de transcripción ejecutándose en CPU, por lo que los tiempos son orientativos y no cifras de throughput aisladas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: NVIDIA Blackwell (probado en RTX 5060 Ti de 16 GB). El motor Basalt v0.7.1+ es requisito obligatorio.
- RAM del sistema: 128 GB recomendados con `"ple-io": "ram"`, que cubre ~47-52 GiB para expertos enrutados Q8_0, ~20,3 GiB para la tabla PLE y espacio para cachés y checkpoints. Con menos de 64-96 GB de RAM libre, usar `"ple-io": "direct"`.
- VRAM para KV cache a 256K: ~2,6 GiB en INT8 o ~5,2 GiB en FP16 (recomendado FP16 para dejar margen a expertos calientes). A 512K: ~5,2 GiB INT8 o ~10,3 GiB FP16 (INT8 recomendado, FP16 satura 16 GB).
- Solo 10 de las 40 capas usan KV cache; las otras 30 usan Gated DeltaNet, lo que reduce el coste de memoria del contexto.
- Despliegue: exclusivamente mediante el motor Basalt v0.7.1+ con el formato `.basalt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Throughput: ~105,3 s por ejecución en NoLiMa 2-hop a 230K con DFlash 2 activado; aproximadamente 2x más lento que la variante NVFP4. No hay cifras de tokens por segundo aisladas.
- Configuración de referencia del autor: `spec: 8`, `prefill: auto`, `prompt-cache: 24`, `ram-reserve-mib: 4096`, `vram-reserve-mib: 710`, caché de conversación de 6144 MiB en 5 slots.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recall NoLiMa 230K | Perplejidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (este pack, Q8) | 35B totales / 3B activos | 256K (512K con KV INT8) | 59,4 % | +0,71 % | Apache 2.0 | Basalt v0.7.1+, GPU Blackwell |
| Qwen4-35B-A3B (NVFP4, Basalt oficial) | 35B / 3B activos | 256K | 51,6 % | +4,7 % | Apache 2.0 | Basalt, GPU Blackwell |
| Qwen4-35B-A3B (MXFP8, Basalt oficial) | 35B / 3B activos | 256K | próximamente | +1,2 % | Apache 2.0 | Basalt, GPU Blackwell |
| Qwen3.8-Flash-Next (UD-Q6_K_XL) | no disponible | 256K (config. de referencia) | 37,5 % | no disponible | no disponible | Basalt |

El pack Q8 se sitúa como la opción de mayor fidelidad frente a BF16 dentro de la familia Qwen4-35B-A3B en formato Basalt, con un coste de velocidad de aproximadamente 2x frente a NVFP4. Frente a Qwen3.8-Flash-Next, la ventaja en recall a 90 % de profundidad es de más de 40 puntos porcentuales (62,5 % frente a 21,9 % en Q6). No se dispone de datos de benchmarks estándar ni de comparativas con modelos de otros ecosistemas (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor Basalt v0.7.1+ y del formato `.basalt`: no es compatible con llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad y la integración en infraestructuras existentes.
- Requiere GPU NVIDIA Blackwell; no se ha probado en arquitecturas anteriores (Ampere, Hopper) según la información disponible.
- El rendimiento es aproximadamente 2x más lento que NVFP4 a 230K de contexto; para cargas de alto throughput conviene usar la variante NVFP4.
- El recall en contexto largo, aunque superior al de NVFP4, es del 59,4 % en NoLiMa 2-hop a 230K: sigue habiendo un 40 % de fallos en recuperación de información a esa profundidad, por lo que no es fiable para tareas de recuperación exacta sin verificación.
- Los tiempos de benchmark son orientativos: durante las pruebas había modelos de transcripción en CPU, y el autor no reporta throughput aislado.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base Qwen4-35B-A3B en la documentación proporcionada.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del GGUF original de Unsloth.
- La configuración de referencia usa `temperature: 1.0`, `top-p: 0.95`, `top-k: 20` y penalizaciones específicas; desviarse de estos valores puede degradar la calidad en contexto largo.
- El pack tiene solo 2 likes y 13.301 descargas en el momento de la consulta: es un artefacto de la comunidad, no una publicación oficial de Qwen ni de Basalt.

## Enlaces

- Hugging Face del pack: https://huggingface.co/lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original de Unsloth: no disponible en la información proporcionada
- Motor Basalt: no disponible en la información proporcionada
- Drafter DFlash 2 (RadixArk): no disponible en la información proporcionada
- Paper o blog de Qwen4-35B-A3B: no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
