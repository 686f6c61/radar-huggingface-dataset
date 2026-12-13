# Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-v2-PTQ1_0-MoTE es una cuantizacion ternaria (PTQ1_0) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Aitherium bajo licencia Apache-2.0. Se distribuye en formato GGUF y combina pesos de expertos enrutados a 1,75 bits por peso (tipo GGUF 143, rotacion Walsh-Hadamard por bloques de 512) con embeddings por capa en Q5_0 alojados en RAM del host. El artefacto principal ocupa 8,81 GiB en GPU (21,93 GiB de GGUF total), lo que permite ejecutar un modelo de mezcla de expertos de gran tamano en estaciones de trabajo con una sola GPU consumer de gama alta.

El modelo se construye sobre Qwen4-35B-A3B mediante un proceso de destilacion por secuencias en dos etapas (SFT) seguido de un entrenamiento consciente de cuantizacion (QAT) con profesor congelado, divergencia KL simetrica y dropout estocastico de router (p = 0,08). Incluye vision nativa mediante proyectores mmproj (ViT de 27 capas con merger espacial 2x2) y una cabeza de prediccion multi-token (MTP) tipo Eagle de una capa que actua como borrador para decodificacion especulativa sin perdida.

Su relevancia actual reside en la combinacion de tres factores poco habituales en un mismo paquete: pesos ternarios de calidad verificada, vision integrada y decodificacion especulativa con paridad exacta en modo greedy hasta 16K de contexto. El autor reporta 250/345 tareas resueltas en su suite agentica AitherBench y velocidades de 168-179 tok/s en una RTX 5090, lo que lo posiciona como una opcion para despliegue local de agentes multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos ternarios (MoTE) derivada de transformer Qwen4-35B-A3B, con ViT de 27 capas para vision y cabeza MTP Eagle de 1 capa |
| Parametros totales | 55.518.065.792 (55,52 mil millones) |
| Parametros activos | 3B (denominacion A3B del modelo base; no se detalla el desglose exacto) |
| Longitud de contexto | 16K verificado con paridad greedy; no se especifica el maximo nominal |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bpw en expertos enrutados), Q5_0 para embeddings por capa, Q8_0 y F16 para proyectores de vision; variante LB2 sub-1-bit (0,787 bpp) en repo separado |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos principales, cabeza MTP y proyectores mmproj) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura de mezcla de expertos con aproximadamente 55,5 mil millones de parametros totales y 3 mil millones activos por token. Aitherium aplica una destilacion a nivel de secuencia en dos etapas mediante SFT y, posteriormente, un QAT con profesor congelado que minimiza la divergencia KL simetrica. Durante el QAT se introduce dropout estocastico de router con probabilidad 0,08 para estabilizar el enrutamiento bajo cuantizacion agresiva. La exportacion usa escala entrenada (TYPE_PTQ1_0, tipo GGUF 143) con rotacion Walsh-Hadamard por bloques de 512, lo que reparte la energia de activacion y reduce el error de cuantizacion en los expertos enrutados a 1,75 bits por peso.

La suite de artefactos incluye tres componentes diferenciados. El primero son los pesos principales en GGUF, con 8,81 GiB en GPU y 13,11 GiB adicionales de embeddings por capa en Q5_0 alojados en RAM del host. El segundo es una cabeza MTP de 252,58 MiB (264.850.848 bytes) que actua como borrador Eagle para decodificacion especulativa, con paridad greedy sin diferencias en 4.590 de 4.590 tokens hasta 16K de contexto. El tercero son los proyectores de vision mmproj en Q8_0 (580,7 MiB) y F16 (855,9 MiB), que implementan un ViT de 27 capas con merger espacial 2x2 y logran una codificacion visual en caliente de 118-127 ms.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo, orientada a tareas de codigo y edicion estructurada.
- Razonamiento agentico multi-paso: la suite AitherBench de 345 tareas deterministas evalua este comportamiento con un resultado de 250/345 (73,2 %).
- Vision nativa image-text-to-text: OCR de planos de ingenieria e indicadores de medidor con 4/4 aciertos reportados, y codificacion visual en 118-127 ms.
- Decodificacion especulativa integrada mediante cabeza MTP tipo Eagle, con paridad exacta en modo greedy.
- Soporte de tool calling y function calling: el pipeline declarado es image-text-to-text y el modelo esta etiquetado como endpoints_compatible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento: la model card no documenta etiquetas think ni un modo de pensamiento explicito.

## Casos de uso

- Agentes de codigo en local: con 168 tok/s en generacion de codigo nuevo y 179 tok/s en ediciones JSON/codigo sobre RTX 5090, el modelo es adecuado para bucles agente-editor con decenas de turnos, usando temperatura 0,2 y presence_penalty 1,0 para evitar bucles de repeticion.
- Asistente de escritorio multimodal: la vision nativa con codificacion en 118-127 ms permite procesar capturas de pantalla, diagramas o planos en flujos interactivos sin cambiar de modelo.
- OCR tecnico de planos y medidores: los 4/4 aciertos reportados en blueprint y gauge pixel OCR lo hacen util para digitalizacion de documentacion de ingenieria, aunque conviene validar con muestras propias antes de produccion.
- Despliegue en estacion de trabajo con una sola GPU: los 8,81 GiB de pesos en GPU mas 13,11 GiB de embeddings en RAM permiten ejecutar un MoE de 55B en hardware consumer de gama alta, con reutilizacion de prefijo KV para conversaciones largas.
- Edicion estructurada de codigo en pipelines: la paridad greedy sin perdida hasta 16K facilita la generacion determinista de parches y transformaciones JSON verificables en CI/CD.
- Inferencia en el navegador o en entornos sin GPU dedicada: la variante LB2 del mismo modelo (5,207 GiB, 0,787 bpp) corre integramente en WebGPU a 20,88 tok/s, util para demos o entornos con recursos muy limitados.
- Servicio de atencion al cliente en ingles: el contexto de 16K verificado y el soporte conversacional multi-turno permiten gestionar historiales largos, siempre que el despliegue sea en ingles.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| AitherBench (345 tareas agenticas) | 250/345 (73,2 %) | Suite determinista del autor |
| Throughput en codigo nuevo | 168,17 tok/s | RTX 5090 con cabeza MTP |
| Throughput en ediciones JSON/codigo | 179,33 tok/s | RTX 5090 con cabeza MTP |
| Paridad greedy MTP | 18/18 tareas, 4.590/4.590 tokens, 0 diferencias | Hasta 16K de contexto |
| Codificacion de vision (caliente) | 118,14-126,82 ms | Proyectores Q8_0 / F16 |
| Decodificacion con vision | 57,11-57,66 tok/s | Extremo a extremo 132,93 tok/s en RTX 5090 |
| OCR de planos y medidores | 4/4 (100 %) | Prueba del autor |
| Variante LB2 en WebGPU | 20,88 tok/s | Decodificacion con PLE cacheado, 44/44 paridad CUDA |

No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM para pesos principales: 8,81 GiB en GPU, mas 13,11 GiB de embeddings por capa en Q5_0 en RAM del host (21,93 GiB de GGUF total).
- VRAM adicional para vision: 580,7 MiB (mmproj Q8_0) o 855,9 MiB (mmproj F16).
- VRAM adicional para decodificacion especulativa: 252,58 MiB (cabeza MTP).
- GPU recomendadas: RTX 5090 segun las mediciones del autor; tambien se menciona DGX Spark (aarch64) en el nucleo Rust awzeal-d. No se publican mediciones para A100 o H100.
- GPU consumer: el modelo esta disenado explicitamente para caber en GPU consumer de gama alta; existe una variante podada a 128 expertos con 5,49 GiB en GPU y 55-73 tok/s para portatiles.
- Opciones de despliegue: llama.cpp y ecosistema GGUF; el autor distribuye un nucleo Rust propio (awzeal / awzeal-core) y una implementacion WebGPU para la variante LB2. No se confirma soporte de vLLM o TGI.
- Latencia y throughput: 168-179 tok/s en RTX 5090 con MTP; 57 tok/s en decodificacion con vision; 132,93 tok/s extremo a extremo con vision en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-v2-PTQ1_0-MoTE | 55,5B totales / 3B activos | 16K verificado | Ternaria PTQ1_0 (1,75 bpw) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | No disponible en la informacion | Original en safetensors | Apache-2.0 | Hugging Face |
| AitherZeal-35B-v2-LB2-v2 (misma familia) | 55,5B totales / 3B activos | No disponible | Sub-1-bit (0,787 bpp) | Apache-2.0 | GGUF, WebGPU |
| AitherZeal-35B-v2-128E (misma familia) | Version podada a 128 expertos | No disponible | Ternaria PTQ1_0 | Apache-2.0 | GGUF, 5,49 GiB en GPU |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada. La comparacion con alternativas externas a la familia Aitherium queda como no disponible.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea degradado.
- La cuantizacion ternaria a 1,75 bpw introduce perdida de calidad frente al modelo base; no se publican evaluaciones de degradacion respecto a Qwen4-35B-A3B.
- Todos los benchmarks proceden del autor (AitherBench, pruebas de OCR, throughput) y no han sido replicados de forma independiente.
- Riesgo de bucles de repeticion en generacion multi-turno: el propio autor recomienda temperatura 0,2 y presence_penalty 1,0 como mitigacion.
- El contexto verificado con paridad greedy es de 16K; no se especifica el maximo nominal ni el comportamiento mas alla de esa ventana.
- La paridad sin perdida de la cabeza MTP esta verificada en modo greedy; no se garantiza en muestreo estocastico.
- Requiere gestionar dos planos de memoria (GPU y RAM del host para los embeddings), lo que complica el despliegue en entornos contenerizados o con memoria unificada limitada.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base Qwen4-35B-A3B deben verificarse por separado.
- El ecosistema de despliegue esta centrado en llama.cpp y en el nucleo Rust propietario del autor; el soporte en vLLM o TGI no esta confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante LB2 sub-1-bit: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Variante ternaria 4B: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- AitherApex-552B sin podar: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- AitherApex-552B podado: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Pruned192
- Nucleo Rust: https://github.com/Aitherium/awzeal-core
- Repositorio awzeal: https://github.com/Aitherium/awzeal
- Mirrors de releases: https://github.com/Aitherium/aitherkvcache
- Release del modelo: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-ptq1-mote
- Release vision: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-mmproj
- Demo en navegador: https://aitherium.com/os
- Aplicacion: https://app.aitherium.com
- Agente en vivo: https://live.agentvs.ai
- Blog tecnico: https://blog.aitherium.com/blog/zero-python-3-plane-rust-core
- Notas de codigo multi-turno: https://qwen4-35b.a30.run/
- Portal de artefactos: https://artifacts.aitherium.com
- Manifiesto: https://artifact.aitherium.com/manifest.json
- Directorio de recibos: https://receipts.a30.run/directory
- Paper de referencia: https://arxiv.org/abs/2504.11651
