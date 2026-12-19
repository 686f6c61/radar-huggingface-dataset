# lindend/NemoChonk-Nano-95B-A7B-Uncensored-Sushi

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Sushi es un empaquetado optimizado del modelo MoE de 95.000 millones de parametros (7.000 millones activos) NemoChonk-Nano-95B-A7B, en su variante sin censura y con los mecanismos de rechazo ablacionados. Lo publica el usuario lindend como cuantizacion nativa en formato Sushi del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview.

El empaquetado reduce el peso en disco de 63,28 GB a 52,59 GB (49,0 GiB) distribuidos en 31 shards safetensors, manteniendo intactos los 14.848 expertos enrutados en MXFP4 y la torre de vision Pixtral de 30 capas. La relevancia de esta ficha radica en que demuestra una via de despliegue local en Apple Silicon con ventana de contexto de hasta 1.048.576 tokens y cabecera especulativa MTP, algo poco habitual en modelos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Mistral 5) con torre de vision Pixtral 30L, cabecera especulativa MTP y capas DSA |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B, top-10 expertos por token) |
| Longitud de contexto | Hasta 1.048.576 tokens (FP8 DSA KV cache + FP8 indexer) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), FAST6-G1 (6,125 bpw en trunk denso), FAST8 (8,125 bpw en lm_head, embeddings y vision), BF16/F32 (routers, indexers, normas) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (31 shards + index + params.json + tekken.json) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo transformer con 28 capas MoE y 512 expertos enrutados por capa, mas expertos adicionales en la cabecera MTP, sumando 14.848 expertos en total. El trunk denso combina 32 proyecciones GDP y 8 proyecciones DSA, con proyecciones compartidas y latentes. Incorpora una torre de vision Pixtral de 30 capas y una cabecera especulativa MTP para decodificacion especulativa. La ablacion de rechazo aplicada en la variante OpenUncensored afecta unicamente a las 72 proyecciones residuales densas del trunk (bloques 8-35); el resto de pesos, incluidos los expertos MXFP4, la vision y los routers, se conservan sin recuantizar.

El empaquetado Sushi aplica poda de filas muertas por experto (ragged dead-row pruning) con conversion one-shot de MXFP4 a INT8 NAX, lo que reduce el tamano sin perdida apreciable respecto al empaquetado de referencia beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imagenes mediante la torre de vision Pixtral de 30 capas.
- Soporte de contexto largo de hasta 1.048.576 tokens con cache KV en FP8.
- Decodificacion especulativa mediante cabecera MTP para reducir latencia.
- Modo sin censura con rechazos ablacionados (no aplica filtros de seguridad estandar).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 1.048.576 tokens de contexto combinando texto e imagenes, adecuado para revision de informes tecnicos, contratos o expedientes con figuras y tablas escaneadas.
- Investigacion sobre alineacion y seguridad: al tratarse de una variante abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con la version base de Mistral.
- Despliegue local en Apple Silicon: el empaquetado Sushi permite ejecutar un modelo de 95B en Macs de 64 GB o 96 GB mediante `sushi run`, con opciones de streaming SSD cuando la RAM es insuficiente.
- Servidor OpenAI-compatible en estacion de trabajo: `sushi --serve` expone una API compatible con OpenAI en el puerto 8081, util para integrar el modelo en herramientas internas sin depender de la nube.
- Generacion aumentada por recuperacion (RAG) con contexto masivo: la ventana de 1M tokens permite incluir corpus completos sin troceado agresivo, reduciendo perdida de contexto en consultas sobre documentacion tecnica.
- Prototipado de asistentes multimodales sin filtros: para entornos de investigacion donde se requiere explorar respuestas sin censura sobre temas sensibles, con la advertencia de los riesgos asociados.
- Evaluacion de tecnicas de cuantizacion: el empaquetado sirve como referencia para comparar FAST6/FAST8/MXFP4 frente a otras cuantizaciones en terminos de calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: 49,0 GiB en disco; 100% residente en Mac de 96 GB o superior con `--memory-budget-gb 56`. En Mac de 64 GB requiere elevar `iogpu.wired_limit_mb=57344` y usar `--memory-budget-gb 54`, o bien streaming SSD con `--memory-budget-gb 32` y `--no-vision`.
- GPU recomendadas: Apple Silicon (macOS 26.2+) con Sushi v1.11.0+. No se documenta soporte para GPU NVIDIA en la informacion proporcionada.
- Cabe en GPU consumer: si, en Apple Silicon de 64 GB o 96 GB; no se indica compatibilidad con RTX 4090 u otras GPU consumer NVIDIA.
- Opciones de despliegue: Sushi v1.11.0+ (`sushi run` y `sushi --serve` con API compatible OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cabecera MTP y la decodificacion especulativa estan orientadas a reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-Sushi | 95B totales / 7B activos | 1.048.576 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, formato Sushi |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | no disponible | Hugging Face |
| beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi | 95B totales / 7B activos | 1.048.576 tokens | no disponible | Hugging Face, formato Sushi |

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo carece de mecanismos de rechazo; puede generar contenido sensible, ofensivo o peligroso sin filtros, lo que limita su uso en produccion orientada al publico.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni benchmarks.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse en `LICENSE.md` antes de cualquier uso comercial.
- El despliegue documentado depende exclusivamente de Sushi v1.11.0+ en Apple Silicon con macOS 26.2+; no hay soporte documentado para CUDA ni para otros motores de inferencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- La cuantizacion FAST6/FAST8 y la poda de filas muertas pueden introducir degradaciones de calidad no medidas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/lindend/NemoChonk-Nano-95B-A7B-Uncensored-Sushi
- Modelo base sin censura: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor de inferencia y empaquetador Sushi: https://github.com/beamivalice/sushi
- Releases de Sushi: https://github.com/beamivalice/sushi/releases
- Empaquetado de referencia: https://huggingface.co/beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi
