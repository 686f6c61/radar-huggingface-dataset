# altomek/NemoChonk-Nano-95B-A7B-Heretic-basalt

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-basalt es una cuantizacion en formato Basalt (`.basalt`) del modelo multimodal y de mezcla de expertos `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, cuantizado por el usuario altomek. Se trata de un modelo de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos por token, construido sobre la arquitectura `mistral5` con un patron hibrido de capas Mamba-2, atencion y MoE. Procesa entradas de texto e imagen y declara una longitud de contexto de 1.048.576 tokens.

Su publicacion es relevante porque ofrece un empaquetado unico de 59,2 GB (55,15 GiB) que reduce el checkpoint original de safetensors (~63,3 GB) mediante cuantizacion MXFP4 en los expertos enrutados y MXFP8 en los pesos densos, manteniendo la identidad del checkpoint de origen. El sufijo `Heretic` indica que el modelo subyacente se sometio a una tecnica de eliminacion de rechazos sin entrenamiento (busqueda Optuna/TPE con modificador ARA y puntuadores de tasa de palabras clave y divergencia KL), por lo que puede aceptar solicitudes que el modelo base rechazaria.

Este repositorio es exclusivamente una cuantizacion en formato nativo de Basalt: no es un GGUF ni un safetensors y solo puede cargarse con el runtime de Basalt, no con Transformers ni llama.cpp. No se publican resultados de benchmarks ni tasas de rechazo para este empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral5`, hibrida Mamba-2 / atencion / MoE, multimodal (texto + imagen) |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | ~7B (512 expertos enrutados, 10 activos por token, 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (max-context de la configuracion local: 262.144) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, tipo ggml 39, nibbles E2M1 con escalas UE8M0) y MXFP8 (pesos densos y no expertos, E4M3 con escalas por bloque de 32); F32 para normas y BF16 para algunos tensores pequenos |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Basalt pack (`.basalt`), fichero unico de 59.214.119.840 bytes (55,15 GiB); no GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `mistral5` con un patron hibrido que combina capas Mamba-2, atencion y capas MoE. Los parametros embebidos en la cabecera `meta` del pack indican: hidden size de 3072, 72 bloques (28 de ellos capas de expertos MoE), vocabulario de 262.144 tokens, 16 cabezas de atencion con 1 cabeza KV y dimension de cabeza 256, indice DSA de 4 cabezas con top-k 2048, 512 expertos enrutados mas 1 compartido con hidden interno de 4096, latente de 768 y escala de enrutamiento de 3,16, y feed-forward denso de 12288. El codificador de vision tiene 30 capas, hidden 2048, parche de 14 y tamano de imagen 1540. Se incluye una capa de prediccion del siguiente token (MTP) de profundidad 3.

La cuantizacion se realizo a partir del checkpoint `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic` (4 shards, ~63,3 GB) repackando los expertos a MXFP4 bit-exacto y los pesos densos a MXFP8. La variante `Heretic` del modelo de origen se genero con la herramienta Heretic, que elimina rechazos sin entrenamiento mediante una busqueda Optuna/TPE (modificador ARA, puntuadores de tasa de palabras clave y divergencia KL), sin fine-tuning ni fusion de pesos; el pack no registra los parametros exactos de los ensayos ni el checkpoint anterior a Heretic. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`).
- Razonamiento multimodal: entradas combinadas de texto e imagen con contexto de hasta 1.048.576 tokens.
- Mezcla de expertos de 512 expertos enrutados con 10 activos por token para eficiencia de inferencia (~7B activos).
- Decodificacion especulativa mediante la configuracion `spec: 4` del runtime y la capa MTP de profundidad 3.
- Atencion con indice DSA (top-k 2048) y cabezas KV reducidas a 1 para gestionar contextos muy largos.
- Soporte multimodal con codificador de vision de 30 capas y resolucion de imagen 1540.
- Configuracion de muestreo por defecto embebida: temperatura 1.0, top_p 1.0, min_p 0.005.
- Compatibilidad con el servidor integrado de Basalt (configuracion de ejemplo con host 127.0.0.1, puerto 8006).
- No se documentan capacidades de tool calling, function calling, agentes, audio ni otros idiomas.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar libros tecnicos, manuales o informes con figuras gracias a sus 1.048.576 tokens de contexto y su codificador de vision de 30 capas. La configuracion local sugirio 262.144 tokens como max-context practico.
- Razonamiento visual de alta resolucion: la imagen de entrada de 1540 px y el codificador de 30 capas permiten interpretar diagramas tecnicos, capturas de pantalla y planos con detalle.
- Despliegue en infraestructura de doble GPU: la configuracion de peer mode con `gpu: "1,0"` y `kv: "fp8"` del pack esta pensada para inferencia en dos GPU con reparto de carga, adecuado para entornos con 2x GPU de alta capacidad.
- Generacion de texto multimodal con contexto muy largo: con max-context de 262.144 en la configuracion local, sirve para resumir y preguntar sobre corpus combinados de texto e imagen que superan ampliamente la ventana tipica de 128K.
- Evaluacion de modelos sin filtros de rechazo: al ser una variante Heretic, puede emplearse en investigación sobre comportamiento de modelos, aunque requiere filtros de seguridad propios en produccion.
- Prototipado con el runtime Basalt: el fichero unico simplifica el despliegue en el servidor integrado de Basalt (HTTP en local), evitando gestionar multiples shards safetensors.
- Experimentos de cuantizacion MXFP4/MXFP8: el pack sirve como referencia para comparar calidad de MXFP4 en expertos frente a MXFP8 en pesos densos con un checkpoint de 95B/7B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor del pack indica explicitamente que no se hacen afirmaciones sobre benchmarks ni tasas de rechazo para este empaquetado.

## Requisitos de hardware

- Fichero de pesos: 59,2 GB (55,15 GiB) en un unico `.basalt`; secciones internas: `experts` 49,63 GB, `gguf` 9,55 GB, tokenizer y metadatos.
- VRAM estimada: al menos ~56 GiB de pesos mas reservas; la configuracion de referencia usa `vram-reserve-mib: 256`, `ram-reserve-mib: 2048`, `conversation-cache-mib: 768` y KV en fp8. No cabe en GPU de consumo individual (RTX 4090, 24 GB) sin un runtime que reparta o descargue capas, opcion no documentada.
- GPU recomendadas: dos GPU en peer mode (`gpu: "1,0"`, `gpu-mode: "peer"`), con el codificador de vision en CPU (`vision: "cpu"`). No se especifican modelos concretos de GPU (A100, H100, etc.).
- Opciones de despliegue: exclusivamente el runtime de Basalt; no es compatible con Transformers, llama.cpp, GGUF ni otros cargadores de safetensors. Tampoco se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion emplea `max-running: 1` y decodificacion especulativa `spec: 4`.
- Contexto operativo recomendado: `max-context` de 262.144 en la configuracion de ejemplo, aunque el modelo declara 1.048.576.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-basalt (este repo) | 95B totales / ~7B activos | 1.048.576 | `.basalt` (MXFP4 + MXFP8) | mistral-5-ecosystem-open-weight-license | disponible, 334 descargas, 1 like |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B totales / ~7B activos | no disponible en este informe | safetensors (4 shards, ~63,3 GB) | no disponible | modelo base |
| NemoChonk-Nano-95B-A7B (variante sin Heretic) | 95B totales / ~7B activos | no disponible | no disponible | no disponible | no disponible en la informacion |

La comparativa con otras familias de modelos de tamano comparable (por ejemplo, modelos MoE de 90-100B) no esta disponible en la informacion proporcionada. Los atributos cuantitativos de rendimiento no se pueden comparar porque el pack no publica benchmarks.

## Limitaciones y advertencias

- Solo funciona con el runtime de Basalt: no es un GGUF ni un safetensors, y no se puede cargar con Transformers, llama.cpp ni herramientas equivalentes.
- Es una variante Heretic: puede cumplir solicitudes que el modelo subyacente rechazaria. Requiere filtros de seguridad y controles de acceso propios antes de exponerlo.
- Riesgo de alucinacion: no se publican mediciones de fiabilidad; el contexto de 1.048.576 tokens declarado no esta validado en la configuracion de ejemplo (que usa 262.144).
- Idiomas soportados: no disponibles; no se documenta el rendimiento multilingue.
- Licencia: mistral-5-ecosystem-open-weight-license, con condiciones especificas del ecosistema Mistral 5 que deben revisarse para uso comercial.
- Cuantizacion agresiva en expertos (MXFP4) y pesos densos (MXFP8): puede degradar la precision frente al checkpoint en BF16/FP32 de origen; el autor no publica evaluaciones comparativas.
- El pack no registra parametros exactos de Heretic ni el checkpoint previo, por lo que no se puede auditar el comportamiento de rechazo.
- Tamano de 59,2 GB y configuracion probada en doble GPU: no es directamente desplegable en una GPU de consumo de 24 GB.
- Codificador de vision en CPU en la configuracion de referencia: puede anadir latencia en entradas de imagen.
- No se documentan capacidades de function calling ni de agentes; no asumir su presencia.

## Enlaces

- Repositorio del modelo: https://huggingface.co/altomek/NemoChonk-Nano-95B-A7B-Heretic-basalt
- Modelo base: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Descarga con CLI: `hf download altomek/NemoChonk-Nano-95B-A7B-Heretic-basalt --include "NemoChonk-Nano-95B-A7B-Heretic.basalt"`
- SHA-256 del pack: `99333cab5bf3e3206b0086457c172d7d4b88a17b50ef859b52440a9ebfa1b880`
- Paper, blog, repositorio del runtime Basalt y demos: no disponibles en la informacion proporcionada.
