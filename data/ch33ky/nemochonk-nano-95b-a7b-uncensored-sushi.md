# ch33ky/NemoChonk-Nano-95B-A7B-Uncensored-Sushi

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Sushi es un empaquetado nativo para el motor de inferencia sushi del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, a su vez una variante con rechazo ablacionado del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un modelo de lenguaje multimodal (image-text-to-text) con arquitectura MoE de 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos (A7B), orientado a ejecución local en Apple Silicon mediante el formato de pesos propietario de sushi.

El pack conserva de forma sin pérdida los 14.848 expertos nativos en MXFP4, el cabezal especulativo MTP de profundidad 3 y el codificador visual Pixtral de 30 capas, todo en 49,01 GiB (52,59 GB) en disco y apto para Mac de 64 GB. La ventana de contexto alcanza hasta 1.048.576 tokens con KV cache DSA en FP8. Su relevancia radica en que permite ejecutar un MoE multimodal de gran escala en hardware de consumo Apple con decodificación especulativa activa, aunque con la advertencia de que el comportamiento de rechazo ha sido eliminado deliberadamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer disperso) con MTP especulativo y torre de vision Pixtral 30L |
| Parametros totales | 95B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | A7B (aproximadamente 7B activos) |
| Longitud de contexto | Hasta 1.048.576 tokens (KV DSA en FP8 + indexer FP8) |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados; FAST6-G1 (6,125 bpw) en tronco denso y MTP; FAST8 (8,125 bpw) en lm_head, embeddings y vision |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | Pack nativo de sushi (31 shards, 180.200 tensores); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 14.848 expertos enrutados repartidos entre capas MoE y MTP (512 expertos por capa, top-10 enrutamiento). El tronco denso contiene 394 matrices (32 GDP, 8 DSA, proyecciones compartidas y latentes), de las cuales 72 tensores residual-writer en los bloques 8 a 35 fueron modificados por la ablación de rechazo del checkpoint OpenUncensored. Se incluye un cabezal MTP (multi-token prediction) nativo de profundidad 3 que actúa como drafter especulativo, y una torre de visión Pixtral de 30 capas con 215 matrices FAST8 más normas y patch_conv en BF16.

El empaquetado se realizó con `bento pack-mistral5` desde el checkpoint consolidado de OpenUncensored, excluyendo `abliteration_edit.safetensors`. Los expertos MXFP4 se reempaquetaron sin pérdida (41,81 GiB), mientras que el tronco denso usa FAST6-G1 (~2,50 GiB), y `lm_head`, embeddings y visión usan FAST8 (~1,52 GiB y 1,58 GiB respectivamente). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto multimodal (image-text-to-text) con torre de visión Pixtral de 30 capas.
- Razonamiento y generación de código y matemáticas (capacidades inferidas del modelo base, sin datos específicos publicados).
- Decodificación especulativa nativa mediante cabezal MTP de profundidad 3, con tasas de aceptación del 68-72 % en modo batched.
- Soporte de contexto largo de hasta 1.048.576 tokens con prefix caching en RAM y disco.
- Capacidad de agentes multi-turno con restauración de caché de prefijo (99,1 % en 2 ms en turnos posteriores).
- Servidor compatible con OpenAI con hasta 4 slots concurrentes (`--max-concurrent 4`).
- Comportamiento sin filtros de rechazo (abliterated): responde a solicitudes que el modelo original declina.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local en Mac de 96/128 GB: el modelo cabe íntegro en RAM con visión y MTP activos, permitiendo un asistente multimodal sin conexión con contexto de hasta 1M tokens.
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo gracias a su ventana de 1.048.576 tokens y al prefix caching en RAM que restaura el 99,1 % de la caché en 2 ms.
- Agentes con tool calling en pipelines de automatización: la combinación de MTP especulativo y contexto largo permite turnos de herramienta con prompts de 8,3k-12,6k tokens a 130,1 tok/s de decodificación.
- Análisis de documentos e imágenes: la torre Pixtral de 30 capas procesa 1.196 tokens de imagen a 84,7 tok/s de decodificación y 501,4 tok/s de prefill, con 0 GiB de RAM adicional.
- Generación de código en producción: el modelo puede integrarse en servidores OpenAI-compatibles con 4 slots concurrentes para completar código con contexto de repositorio largo.
- Investigación sobre alineación y seguridad: al ser una versión abliterated (rechazos reducidos de 98/100 a 2/100), sirve para estudiar el comportamiento de modelos sin filtros en entornos controlados.
- Despliegue en estaciones de trabajo Apple Silicon: mediante `sushi --serve` se expone una API local compatible con OpenAI en 127.0.0.1:12345 para integrar en herramientas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos medidos son de rendimiento de inferencia en Mac Studio / MacBook Pro M5 Max de 128 GB con sushi 1.11.0, visión y MTP activos, `--max-concurrent 4 --prefix-cache-mem 16GB`:

| Carga de trabajo | Prefill | Decode | Notas |
|---|---:|---:|---|
| Single-stream greedy (temp=0.0, 650 tok) | 405,7 tok/s | 150,1 tok/s | MTP activo |
| 2-stream concurrente (temp=0.2, 2x700 tok) | 440-458 tok/s | 194,4 tok/s agregado (106,1 + 99,5) | MTP batched, 68-72 % de aceptación, 1,74-1,98 tok/ronda |
| Turno de agente con contexto largo (prompt 8,3k-12,6k) | 2.560-3.072 tok/s | 130,1 tok/s | Restauración de caché de prefijo en RAM del 99,1 % en 2 ms |
| Visión Pixtral 30L nativa (1.196 tokens de imagen) | 501,4 tok/s | 84,7 tok/s | 5,06 s en frío (incluye compilación de shaders), 0 GiB de RAM extra |

## Requisitos de hardware

- VRAM/RAM estática residente: 48,97 GiB con visión y MTP activos (7,16 GiB de tronco/MTP/visión + 41,81 GiB de expertos enrutados); factura total de preflight de 50,5 GiB.
- Mac de 64 GB: apto con `sudo sysctl iogpu.wired_limit_mb=57344`, o mediante streaming de expertos Cooler / `--no-vision --no-mtp`.
- Mac de 96 GB / 128 GB: 100 % residente con margen para `--max-concurrent 4` (75,44 GiB de factura total planificada a contexto completo de 1M, más de 46 GiB de margen en 128 GB) y prefix caching en RAM (`--prefix-cache-mem 16GB`).
- GPU NVIDIA/AMD: no disponible; el pack está orientado a Apple Silicon (macOS 26.2+).
- Opciones de despliegue: motor sushi 1.11.0+ (CLI `sushi run` y servidor OpenAI-compatible `sushi --serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 150,1 tok/s en single-stream y 194,4 tok/s agregado en 2 streams; prefill de hasta 3.072 tok/s en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-Sushi | 95B totales / A7B activos | 1.048.576 tokens | 150,1 tok/s decode (M5 Max, 128 GB) | mistral-5-ecosystem-open-weight-license | Pack sushi en HF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / A7B | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Checkpoint original en HF |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (base) | 95B / A7B | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Checkpoint abliterated en HF |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una versión abliterated: el comportamiento de rechazo se ha eliminado (rechazos reducidos de 98/100 a 2/100 en la evaluación upstream). Responderá a solicitudes que el modelo original declina.
- No debe desplegarse sin filtros a usuarios finales no confiables; el usuario es responsable de cumplir las leyes aplicables y la Mistral 5 Ecosystem Open-Weight License.
- Riesgo de alucinación: no disponible (sin datos publicados).
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Restricciones de licencia: licencia MIT modificada (Mistral 5 Ecosystem Open-Weight License); requiere atribución a Mistral (`2026 - Mistral`).
- Dependencia exclusiva del motor sushi 1.11.0+ en macOS 26.2+ Apple Silicon; no hay soporte documentado para vLLM, llama.cpp u otros runners.
- En Mac de 64 GB requiere ajuste de `iogpu.wired_limit_mb` o desactivar visión/MTP para caber en memoria.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ch33ky/NemoChonk-Nano-95B-A7B-Uncensored-Sushi
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor de inferencia sushi: https://github.com/beamivalice/sushi
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo
