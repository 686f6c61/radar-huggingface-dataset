# gzmo/GZ-Qwen4-35B-GGUF

## Resumen

GZ-Qwen4-35B-GGUF (Spellbreaker Edition) es una cuantización GGUF en formato IQ4_XS del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario gzmo (GZMO Lab). El paquete no incluye solo los pesos principales: añade un proyector visual mmproj en BF16, dos adaptadores LoRA de 3,5 MiB intercambiables en caliente y una configuración de servicio orientada a ejecutar un contexto de 256K con KV cache cuantizada (q8_0) sobre dos GPU de 16 GiB.

El modelo base es un MoE de 35B parámetros totales con 3,8B activos, más una cabeza MTP (multi-token prediction) embebida de 2B y una tabla PLE de 20,5B que puede residir en CPU/NVMe. La variante "Spellbreaker" es una versión sin censura del modelo, dirigida a desarrolladores que quieren un asistente de código y razonamiento desplegable en hardware local de doble GPU.

Su relevancia actual radica en que demuestra un stack de despliegue completo y reproducible para llama.cpp: decodificación especulativa mediante la cabeza MTP embebida (sin modelo draft externo), offload selectivo de la tabla de embeddings por capa a CPU, y soporte multimodal mediante el mmproj incluido, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) con cabeza MTP embebida y tabla PLE por capa |
| Parametros totales | 35B (35B-A3B según el autor; dato no verificado) |
| Parametros activos | 3,8B (según el autor); más 2B de cabeza MTP y 20,5B de PLE en CPU/NVMe |
| Longitud de contexto | 256K (262.144 tokens) con KV cache q8_0 |
| Tipos de cuantizacion | IQ4_XS (cuantización principal); BF16 para el mmproj; KV cache q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), más LoRA GGUF de 3,5 MiB y mmproj BF16 |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3,8B activos por token. Sobre esa base, la versión Spellbreaker incorpora una cabeza de predicción multi-token (MTP) de 2B embebida, que permite decodificación especulativa sin necesidad de un modelo draft externo, y una tabla PLE (per-layer embedding) de 20,5B que el autor recomienda mantener en CPU/NVMe mediante offload por capa (`-ot per_layer_token_embd=CPU`) para liberar VRAM.

Los datos de entrenamiento del modelo base no están disponibles en la información proporcionada. El autor indica que la variante ha sido ajustada para eliminar censura ("uncensored") y ofrece dos adaptadores LoRA estilo T2A, uno de ellos refinado con DPO (`qwen4-t2a-dpo-best.gguf`), que pueden aplicarse o retirarse en caliente en llama-server. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineamiento más allá de la referencia al DPO.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de modo razonamiento (el ejemplo de lanzamiento usa `--reasoning off`, lo que sugiere que el modelo emite etiquetas think cuando está activado).
- Generación de código y razonamiento técnico, orientado explícitamente a un caso de uso de "coder & reasoning".
- Capacidades multimodales mediante el proyector visual `mmproj-BF16.gguf` incluido.
- Decodificación especulativa nativa mediante la cabeza MTP embebida (`--spec-type draft-mtp`).
- Servicio con múltiples slots concurrentes (el autor documenta 4 slots con contexto unificado de 256K).
- Adaptación de estilo o comportamiento en caliente mediante LoRA (`qwen4-t2a-dpo-best.gguf` y `qwen4-t2a-best.gguf`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y plantilla de chat Jinja (`--jinja`).
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de código local en estación de trabajo con doble GPU de 16 GiB: el modelo cabe con IQ4_XS (31 GiB) repartido entre dos GPU mediante `-ts 54,46` y offload de la tabla PLE a CPU, permitiendo autocompletado y revisión de código sin depender de la nube.
- Razonamiento sobre repositorios grandes: la ventana de 256K con KV cache q8_0 permite cargar varios ficheros de código en una sola sesión y hacer preguntas cruzadas sobre ellos.
- Servicio multi-usuario ligero: con `-np 4` y KV unificado, un solo servidor llama.cpp puede atender hasta cuatro conversaciones concurrentes con contexto largo en hardware de consumo alto.
- Análisis de capturas o diagramas técnicos: el mmproj BF16 incluido habilita entrada de imagen para describir diagramas de arquitectura, errores en pantalla o documentación escaneada.
- Despliegue en entornos con requisitos de soberanía de datos: al ser Apache 2.0 y ejecutarse íntegramente en local, encaja en casos donde no se permite enviar código o documentos a APIs externas.
- Evaluación de variantes de comportamiento: los dos LoRA de 3,5 MiB permiten comparar en caliente una versión refinada con DPO frente a la versión base sin recargar los 31 GiB de pesos.
- Generación aumentada con recuperación (RAG) sobre documentación interna: el contexto de 256K permite insertar muchos fragmentos recuperados sin truncar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos IQ4_XS ocupan 31 GiB; el mmproj BF16 añade 861 MiB; el KV cache q8_0 para 256K consume VRAM adicional no cuantificada en la información disponible.
- Configuración de referencia del autor: 2× RTX 5070 Ti (16 GiB cada una) con reparto `-ts 54,46` y tabla PLE en CPU/NVMe (`--load-mode mmap --lazy-mode on`).
- No cabe en una única GPU de consumo de 16 GiB sin offload agresivo; el autor asume explícitamente un escenario de doble GPU.
- No se documenta compatibilidad con A100, H100 u otras GPU de centro de datos en la información disponible.
- Opciones de despliegue: llama.cpp / llama-server (documentado), con soporte de `--flash-attn`, `--jinja`, LoRA en caliente y MTP especulativo. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que la cabeza MTP reduce la necesidad de modelo draft externo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GZ-Qwen4-35B-GGUF (Spellbreaker) | 35B totales / 3,8B activos | 256K | Apache 2.0 | GGUF en Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3,8B activos | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 35B totales / 3,8B activos | depende de la config | Apache 2.0 | no disponible en la información proporcionada |

La comparativa se limita al modelo base y a variantes del mismo; no se dispone de datos de rendimiento ni de alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés (`en`); el rendimiento en castellano no está documentado.
- La variante "uncensored" elimina filtros de seguridad del modelo base: puede producir contenido sensible o inapropiado sin las salvaguardas habituales, lo que exige controles propios en producción.
- El recuento de parámetros del repositorio Hugging Face está marcado como no verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación ni de estabilidad.
- No hay benchmarks publicados que respalden las afirmaciones de rendimiento del autor.
- La configuración de 256K requiere offload de la tabla PLE a CPU/NVMe, lo que introduce dependencia de disco y latencia variable según el almacenamiento.
- La licencia Apache 2.0 permite uso comercial, pero las responsabilidades derivadas del ajuste "uncensored" recaen sobre el desplegador.
- Los LoRA incluidos son de 3,5 MiB y su efecto real sobre el comportamiento no está cuantificado en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/gzmo/GZ-Qwen4-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GZMO Lab: https://www.gzmo.at
- Miniatura del repositorio: https://huggingface.co/gzmo/GZ-Qwen4-35B-GGUF/resolve/main/og-qwen4.png
