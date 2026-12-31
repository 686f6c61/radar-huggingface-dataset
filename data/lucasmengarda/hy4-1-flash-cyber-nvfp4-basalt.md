# lucasmengarda/Hy4.1-Flash-Cyber-NVFP4-Basalt

## Resumen

Hy4.1-Flash-Cyber-NVFP4-Basalt es un paquete de inferencia en formato Basalt derivado del checkpoint NVFP4 lyber-ai/Hy4.1-Flash-Cyber-NVFP4, publicado por Lucas Mengarda. Esta conversión no introduce un modelo nuevo: empaqueta los pesos NVFP4 originales en un único archivo de 158,8 GB (147,9 GiB) ejecutable con Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El modelo subyacente es un MoE usable para generación de texto, razonamiento, código, visión y tareas multi-step.

Su relevancia actual es operativa más que de modelado: preserva los pesos de los expertos en NVFP4, conserva los tensores densos en Q8_0/BF16, las tablas Engram en E4M3 y el proyector de visión, e incluye el borrador especulativo DFly2.1 en el mismo paquete. El repo no redistribuye los safetensors originales ni ofrece inferencia alojada, por lo que está indicado para equipos que ya disponen de hardware Blackwell y quieren desplegar el modelo con un único archivo y despliegue local.

La licencia es Lyber Community Model License 1.0, compatible con la upstream Tencent Hy License 1.0, y permite distribuir versiones modificadas con créditos y registro de cambios, pero no concede derechos de inferencia alojada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con router, shared experts, indexer, tablas Engram, proyector de vision y borrador especulativo DFly2.1; pesos empaquetados en formato Basalt |
| Parametros totales | No disponible |
| Parametros activos | No disponible (el modelo es MoE, pero no consta el recuento de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, Q8_0/BF16 en tensores densos, E4M3 en tablas Engram |
| Idiomas soportados | No disponible |
| Licencia | Lyber Community Model License 1.0 (con Tencent Hy License 1.0 upstream) |
| Formato de pesos | Basalt format 2 (archivo `.basalt` de 158,8 GB / 147,9 GiB) |
| Libreria | basalt |
| Modelo base | lyber-ai/Hy4.1-Flash-Cyber-NVFP4 (relacion: quantized) |
| Repositorio | 158,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un MoE con planner enrutado de expertos, tensores densos, normas, shared experts, indexer, router y head. El paquete Basalt reorganiza el checkpoint NVFP4: los tensores NVFP4 comprimidos de los expertos enrutados (`weight_packed`, `weight_scale`, `weight_global_scale`) se mantienen tal cual y se reordenan en bloques NVFP4 de Basalt, con las escalas por matriz en la cola FP32; los tensores densos, normas, shared experts, indexer, router y head se guardan en secciones Q8_0/BF16. Los cuatro shards BF16 de las tablas Engram son idénticos byte a byte al modelo `tencent/Hy4.1-flash` (SHA-256), y la sección E4M3 Engram coincide con el paquete oficial `jesdga/Hy4.1-flash-Basalt`.

El paquete incluye el shard del borrador DFly2.1 (`model-00132-of-00132.safetensors`), el proyector de visión, los ficheros de tokenizer y los metadatos. La conversión no modifica los pesos, la arquitectura, el tokenizer ni el comportamiento de chat; solo cambia el layout. No consta información sobre el volumen de tokens, la composición del dataset, ni si el entrenamiento incluyó RLHF/DPO. Tampoco se documentan innovaciones de entrenamiento; la única innovación técnica destacable del paquete es la integración del borrador especulativo DFly2.1 y las tablas Engram E4M3 en un único archivo.

## Capacidades

- Generación de texto y razonamiento general, incluidas tareas de código y matemáticas.
- Capacidad de visión mediante el proyector de visión incluido y el flag `--vision dynamic` del servidor.
- Soporte de APIs compatibles con OpenAI y Anthropic cuando se sirve con Basalt.
- Inferencia local con GPU Blackwell (sm_120), incluyendo configuración multi-GPU con `--gpu 0,1 --gpu-mode peer`.
- Decodificación especulativa mediante el borrador DFly2.1 incluido en el paquete.
- Ejecución offline y controlada por datos: no hay inferencia alojada y la inferencia automática está desactivada en el repositorio.

## Casos de uso

- Despliegue local en estaciones con GPU Blackwell: descarga del archivo `.basalt` y arranque con `basalt serve`, ofreciendo endpoints compatibles con OpenAI y Anthropic para equipos internos sin depender de la nube.
- Evaluación comparativa frente al checkpoint NVFP4 original: permite validar que el cambio de layout Basalt conserva el comportamiento del modelo en tareas de generación y razonamiento.
- Procesamiento de documentos con entrada de imagen: el proyector de visión incluido permite tareas que combinan texto e imagen si se activa `--vision dynamic`.
- Inferencia de alta velocidad mediante decodificación especulativa: el borrador DFly2.1 puede aplicarse en flujos de generación con latencia sensible.
- Almacenamiento y distribución interna controlada: al ser un único archivo de 158,8 GB, simplifica la gestión de versiones en infraestructura privada.
- Investigación sobre layouts de cuantización mixta: permite estudiar la combinación de NVFP4, Q8_0/BF16 y E4M3 en una misma pila de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete ocupa 158,8 GB (147,9 GiB) en disco y deben añadirse los datos de contexto y activaciones.
- GPU recomendadas: NVIDIA Blackwell (sm_120), según el motor Basalt; el repo contempla el uso de dos tarjetas con `--gpu 0,1 --gpu-mode peer`.
- Compatibilidad con GPU consumer: no confirmada; Basalt se dirije a sm_120 y no se documenta soporte para RTX 4090 ni otras arquitecturas.
- Despliegue: `basalt serve models/Hy4.1-Flash-Cyber-NVFP4.basalt --vision dynamic`, con API compatible OpenAI/Anthropic; requiere una build de Basalt de `main` de 25 de diciembre de 2026 o posterior (de 0.11.0 no soporta Hy4.1-flash).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Formato | Contexto | Licencia | Comentarios |
|---|---|---|---|---|---|
| lucasmengarda/Hy4.1-Flash-Cyber-NVFP4-Basalt | Conversion Basalt del mismo checkpoint | Basalt format 2 | No disponible | Lyber Community Model License 1.0 + Tencent Hy License 1.0 | Paquete unico de 158,8 GB con DFly2.1 y proyector de vision; solo Blackwell y Basalt reciente |
| lyber-ai/Hy4.1-Flash-Cyber-NVFP4 | Modelo base | NVFP4 compressed-tensors | No disponible | No disponible | Checkpoint fuente; no redistribuido en este repo |
| jesdga/Hy4.1-flash-Basalt | Paquete oficial relacionado | Basalt | No disponible | No disponible | Coincide en la seccion E4M3 Engram del paquete |
| tencent/Hy4.1-flash | Modelo original upstream | No disponible | No disponible | Tencent Hy License 1.0 | Los shards BF16 de tablas Engram son identicos byte a byte |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; conviene evaluarlo antes de uso en producción.
- Idiomas y contexto: no disponibles; no hay datos explícitos sobre longitud de contexto ni idiomas soportados.
- Licencia: la Lyber Community Model License 1.0 permite versiones modificadas con créditos, licencias y registro de cambios, pero no otorga derechos de inferencia alojada; la inferencia automática está desactivada en el repo.
- Hardware: requiere GPU NVIDIA Blackwell (sm_120) y una build de Basalt de `main` posterior al 25 de diciembre de 2026.
- Endosos: la conversión no está respaldada por Lyber AI, DealignAI, Tencent ni el proyecto Basalt.
- Producción: no hay benchmarks publicados, ni datos de contexto, ni métricas de latencia; todas las decisiones de despliegue deben basarse en pruebas propias.
- Parametros activos y totales no disponibles, lo que dificulta estimar costes y rendimiento por token.

## Enlaces

- Hugging Face: https://huggingface.co/lucasmengarda/Hy4.1-Flash-Cyber-NVFP4-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/lyber-ai/Hy4.1-Flash-Cyber-NVFP4
- Upstream Tencent Hy4.1-flash: https://huggingface.co/tencent/Hy4.1-flash
- Paquete oficial relacionado: https://huggingface.co/jesdga/Hy4.1-flash-Basalt
