# IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF es una cuantizacion GGUF de la serie APEX publicada por IsValorum, derivada del modelo base `meta-models/Muse-Glimmer-1.5-30B`. Se trata de una variante "abliterated" (eliminacion de direcciones de rechazo en los pesos) con un ajuste adicional mediante LoRA conversacional (`atomic-chat-lora`), orientada a inferencia local con llama.cpp y a flujos de agente en escritorio.

El repositorio contiene pesos en formato GGUF con un total de 27.854.794.240 parametros y un tamano aproximado de 13,66 GiB en el tier MiniPlus. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base es multimodal (entrada de imagen y texto). La cuantizacion emplea una asignacion quirurgica de precision por tensor (Q6_K y Q8_0 en tensores globales y de atencion) y tecnicas de imatrix.

Su relevancia ahora radica en que permite ejecutar un modelo de ~28B con capacidades multimodales en hardware de consumo mediante cuantizacion agresiva, sin necesidad de GPUs de centro de datos, aunque con las advertencias propias de un modelo "abliterated" y de una cuantizacion de terceros sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla por tensor: Q6_K y Q8_0 en tensores globales y de atencion; tiers MiniPlus (13,66 GiB), NanoPlus (11,39 GiB), MicroPlus (9,91 GiB), PicoPlus (9,17 GiB); uso de imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, un modelo de ~28B parametros con pipeline multimodal (`image-text-to-text`). La model card no describe la arquitectura interna (numero de capas, atencion, dimensiones), aunque el mapa de tensores auditado indica 52 bloques (`blk.{0..51}`) con proyecciones `attn_gate`, `attn_k` y `attn_output`, lo que sugiere una arquitectura transformer con compuertas de atencion (attention gating) por bloque.

Esta version concreta es una cuantizacion realizada por IsValorum con la serie APEX, que aplica una asignacion de precision por tensor: `output.weight` y `token_embd.weight` en Q6_K, y proyecciones de atencion en Q8_0, manteniendo mayor precision en tensores sensibles. Sobre el modelo base se aplica un proceso de "abliteration" (eliminacion de la direccion de rechazo para reducir los filtros de contenido) y un LoRA de chat conversacional (`atomic-chat-lora`). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational`, LoRA `atomic-chat-lora`).
- Entrada multimodal imagen-texto segun el pipeline declarado (`image-text-to-text`).
- Razonamiento y codigo: no hay datos especificos en la informacion disponible.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes: orientado a flujos de agente via la aplicacion V-Agent del autor (7 servidores MCP, herramientas de escritorio, navegador y busqueda web), aunque esto es una capacidad del cliente, no del modelo.
- Multilingue: no disponible.
- Modo "abliterated": reduce los rechazos del modelo base, lo que amplia el rango de respuestas generadas pero elimina salvaguardas.

## Casos de uso

- Inferencia local en escritorio con llama.cpp: el tier MiniPlus (13,66 GiB) permite ejecutar el modelo en equipos con GPU de consumo de 16 GB o con CPU y RAM suficiente, usando los backends CUDA, Vulkan o CPU de llama.cpp.
- Agente de escritorio con herramientas: integrado en V-Agent, el modelo puede actuar como cerebro de un agente que ejecuta comandos, lee documentos, navega y busca en la web mediante los servidores MCP del cliente.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, puede recibir capturas o imagenes y generar descripciones o respuestas sobre ellas en local.
- Chat conversacional sin filtros: la variante abliterated es adecuada para entornos de investigacion o creativos donde se requiere menor censura, siempre que el operador asuma la responsabilidad del contenido generado.
- Prototipado rapido de aplicaciones multimodales: permite validar pipelines de vision-lenguaje sin coste de API, usando el endpoint compatible con llama.cpp.
- Evaluacion de cuantizaciones: el repositorio incluye un mapa de tensores auditado, util para estudiar el impacto de la cuantizacion selectiva por tensor en la calidad de salida.
- Despliegue en entornos sin conexion: al ser GGUF y Apache 2.0, puede distribuirse en entornos aislados con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,66 GiB para MiniPlus (tier de este repo); ~11,39 GiB para NanoPlus; ~9,91 GiB para MicroPlus; ~9,17 GiB para PicoPlus, segun los tamanos declarados en la model card.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en GPUs de 16 GB o mas (RTX 4080/4090, RTX 5080/5090) para el tier MiniPlus; los tiers menores pueden caber en GPUs de 12 GB.
- Cabe en consumer GPU: si, en GPUs de 12-16 GB segun el tier elegido, con margen adicional para el contexto KV cache.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU) como motor principal; V-Agent (aplicacion de escritorio del autor) con cuatro motores locales (llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya opcional). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-Abliterated (este) | 27,9B | no disponible | Apache 2.0 | GGUF | Cuantizacion abliterated, multimodal |
| Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3 (base) | 27,9B | no disponible | Apache 2.0 | GGUF | Version sin abliterar del mismo tier |
| Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-Abliterated | 27,9B | no disponible | Apache 2.0 | GGUF | Mismo modelo, cuantizacion mas agresiva (11,39 GiB) |
| Muse-Glimmer-1.5-30B (base original) | 27,9B | no disponible | no disponible | safetensors (presumible) | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "abliterated" elimina o reduce los mecanismos de rechazo del modelo base, por lo que puede generar contenido sensible, ofensivo o inseguro; no es recomendable en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como cualquier LLM, puede inventar datos.
- La cuantizacion a 9-13 GiB introduce perdida de precision frente al modelo base en safetensors; el impacto exacto no esta medido.
- No hay datos sobre idiomas soportados, contexto maximo ni rendimiento en benchmarks.
- La licencia Apache 2.0 aplica al repositorio, pero el modelo base `meta-models/Muse-Glimmer-1.5-30B` tiene su propia licencia no indicada aqui; conviene verificar antes de uso comercial.
- El modelo esta orientado a llama.cpp y a la aplicacion V-Agent; no se documenta compatibilidad con otros servidores de inferencia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- La fecha de creacion (2026-12-19) y el autor son los unicos metadatos de trazabilidad; no hay paper ni evaluacion independiente asociada.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante base MiniPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Variante PicoPlus abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- Aplicacion V-Agent: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
- Mapa de tensores: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF/blob/main/tensor-map.tsv
