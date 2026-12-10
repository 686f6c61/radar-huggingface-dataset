# IsValorum/Qwen4-35B-A3B-APEX-I-NanoPlus-V3-GGUF

## Resumen

Qwen4-35B-A3B-APEX-I-NanoPlus-V3-GGUF es una cuantización GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario independiente IsValorum bajo su serie de cuantizaciones VAL-APEX. No se trata de un modelo entrenado desde cero, sino de una redistribución optimizada para llama.cpp del modelo multimodal de Qwen, pensada para reducir requisitos de VRAM manteniendo la mayor parte de la calidad del original.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518.065.792 parámetros totales según los safetensors del repositorio, de los cuales aproximadamente 35B corresponden a la nomenclatura comercial y 3B a parámetros activos por token. Está orientado a tareas image-text-to-text, es decir, comprensión conjunta de imagen y texto, además de generación conversacional.

La relevancia de esta ficha radica en que la publicación incluye innovaciones propias del cuantizador: cuantización con imatrix, sharding en dos archivos para aislar la tabla de embeddings por capa (20,48B parámetros, `per_layer_token_embd.weight`) y componentes auxiliares separados como el proyector visual `mmproj` en Q8_0 y un módulo de predicción multi-token (`mtp`). Todo ello con licencia Apache 2.0 y compatibilidad declarada con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (safetensors del repo); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con variantes MiniPlus, NanoPlus y MicroPlus (V3); componentes en Q8_0, Q4_0, Q6_K, F32, F16 y BF16 según archivo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sharding en dos archivos y archivos auxiliares `mmproj` y `mtp` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con atención estándar, diseñado para procesar entradas multimodales de imagen y texto. La cuantización APEX introduce dos elementos técnicos destacables: por un lado, el uso de imatrix para calibrar la cuantización, y por otro, la separación de la tabla `per_layer_token_embd.weight` (128 × 160.003.584, unos 20,48B parámetros) en un shard independiente que puede residir en disco o RAM sin ocupar VRAM adicional. Esta decisión de diseño permite intercambiar la tabla NGRAM de forma swappable, lo que sugiere un mecanismo de decodificación asistida por n-gramas o embeddings por capa que no se detalla en la información disponible.

El repositorio incluye además un proyector visual `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (arquitectura `clip`, 334 tensores, 585,74 MiB) y un módulo `mtp-Qwen4-35B-A3B-Q4_0.gguf` (arquitectura `qwen4exp`, 32 tensores, 1,12 GiB) que apunta a predicción multi-token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La model card no documenta dichos detalles.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text) mediante el proyector visual `mmproj` en Q8_0.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Predicción multi-token mediante el módulo `mtp`, orientada a acelerar la decodificación.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- Integración con llama.cpp en backends CUDA, Vulkan y CPU a través de V-Agent.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible explícitamente, aunque V-Agent ofrece flujos de agente con servidores MCP.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional local con entrada de imágenes: el proyector `mmproj` en Q8_0 permite enviar capturas, diagramas o fotografías junto a preguntas de texto y obtener respuestas razonadas, todo ejecutado en llama.cpp sin servicios externos.
- Despliegue en estaciones de trabajo con VRAM limitada: la variante NanoPlus V3 ocupa 11,58 GiB sin NGRAM o 22,30 GiB con los dos shards, lo que permite ejecutar un MoE de 55B parámetros totales en GPUs de consumo alto (por ejemplo, RTX 4090 de 24 GB) manteniendo el shard de embeddings en RAM.
- Procesamiento de documentos escaneados y formularios: combinando visión y texto, el modelo puede extraer información estructurada de imágenes de documentos en flujos por lotes gestionados con llama.cpp.
- Automatización de escritorio con V-Agent: el autor distribuye un agente de Windows que integra este GGUF con siete servidores MCP (archivos, comandos, búsqueda web, navegador autónomo, herramientas de escritorio, descargas HTTP y Hugging Face), lo que habilita tareas de agente local con aprobaciones por acción.
- Servicio de inferencia compatible con endpoints: al estar marcado como `endpoints_compatible`, puede exponerse como API conversacional para aplicaciones internas que requieran privacidad de datos.
- Experimentación e investigación en cuantización MoE: la separación del shard NGRAM y los archivos `mtp` permiten estudiar el impacto de la tabla de embeddings por capa y de la predicción multi-token en la calidad y la latencia.
- Prototipado de asistentes multimodales sin conexión: útil en entornos con requisitos de soberanía de datos donde no se permite enviar imágenes a APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante NanoPlus V3 requiere 11,58 GiB sin la tabla NGRAM y 22,30 GiB con los dos shards; MiniPlus V3 sube a 14,39 GiB / 25,12 GiB y MicroPlus V3 a 9,94 GiB / 20,67 GiB.
- El shard de embeddings por capa (20,48B parámetros) puede mantenerse en disco o RAM, reduciendo la VRAM necesaria a costa de latencia.
- GPU recomendadas: RTX 4090 (24 GB) para NanoPlus y MicroPlus; A100 o H100 para despliegues con mayor concurrencia o para la referencia BF16 (103,46 GiB).
- Cabe en GPU de consumo: sí, en RTX 4090 y GPUs con 24 GB o más usando las variantes NanoPlus o MicroPlus; en GPUs de 12-16 GB probablemente solo con la tabla NGRAM en RAM y cuantizaciones más agresivas.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent en Windows 10/11, y motores Strata/PolyStrata y Strata Rust del ecosistema del autor.
- Latencia y throughput: no disponibles. La presencia del módulo `mtp` sugiere decodificación especulativa o multi-token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-APEX-I-NanoPlus-V3 (este) | 55,5B (MoE, ~3B activos) | no disponible | Apache 2.0 | GGUF | Cuantización comunitaria con imatrix y sharding NGRAM |
| Qwen/Qwen4-35B-A3B (base) | 55,5B (MoE, ~3B activos) | no disponible | Apache 2.0 | safetensors/BF16 | Referencia oficial, 103,46 GiB en BF16 |
| Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3 | 55,5B (MoE) | no disponible | Apache 2.0 | GGUF | Variante de mayor tamaño (14,39 GiB) del mismo autor |
| Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3 | 55,5B (MoE) | no disponible | Apache 2.0 | GGUF | Variante más agresiva (9,94 GiB) del mismo autor |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base Qwen4-35B-A3B, que no se documentan en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos; la cuantización puede ampliar la degradación en tareas de razonamiento largo.
- La model card no detalla idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingües o con ventanas largas.
- El sharding de la tabla NGRAM introduce una dependencia operativa: si se mantiene en disco o RAM, la latencia puede aumentar de forma notable.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes auxiliares (`mmproj`, `mtp`).
- El proyecto V-Agent es una herramienta del mismo autor; su uso no es obligatorio, pero la documentación de despliegue está orientada a él.
- No hay información sobre calibración de la cuantización más allá de la mención a imatrix, ni sobre pérdida de calidad medida frente al BF16.
- La fecha de creación del repositorio (2026-12-04) y el volumen de descargas (14.269) indican un modelo reciente; la estabilidad de los enlaces y del ecosistema debe verificarse antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-APEX-I-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MiniPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MicroPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante NanoPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Referencia BF16 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (última release): https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
