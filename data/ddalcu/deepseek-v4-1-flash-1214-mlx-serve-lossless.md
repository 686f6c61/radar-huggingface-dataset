# ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless es un empaquetado en formato MLX del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario ddalcu para su uso con las herramientas mlx-serve y oMLX en Apple Silicon. Se trata de un reempaquetado bit a bit exacto de los pesos originales de deepseek-ai/DeepSeek-V4.1-Flash-1214: no se recuantiza nada, los expertos enrutados conservan su formato MXFP4 original, el tronco mantiene su MXFP8 y las tablas Engram se copian tal cual. El modelo base es un transformer MoE de 92.195.449.554 parámetros con 40 capas, 384 expertos enrutados (6 activos) más un experto compartido y una ventana de contexto nativa de 1.048.576 tokens.

La relevancia de este empaquetado radica en que actúa como referencia de calidad: es el paquete contra el que se evalúan las versiones cuantizadas del mismo modelo. Incluye innovaciones arquitectónicas poco comunes como hyper-connections de 4 flujos, atención dispersa comprimida con indexador, embeddings Engram de n-gramas hasheados y etapas de borrador DSpark para decodificación especulativa. El repositorio ocupa 512,2 GB y requiere un Mac con 512 GB de memoria unificada para cargarse completamente en RAM (unos 288 GB residentes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hyper-connections, atención dispersa comprimida, Engram y DSpark |
| Parametros totales | 92.195.449.554 |
| Parametros activos | no disponible (6 de 384 expertos enrutados activos por token, más experto compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (atención y experto compartido), bf16/f32 (routers, normas, embeddings, vision tower); sin recuantizar |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados (6 activos por token) y un experto compartido. Sobre ese tronco se añaden cuatro mecanismos destacables. Las hyper-connections mantienen un residuo de 4 flujos de 5120 dimensiones, mezclados por bloque mediante un split normalizado con Sinkhorn; la atención colapsa los flujos con la mezcla FFN de la capa anterior y la cabeza con la última mezcla FFN. La atención dispersa comprimida lee una ventana de 128 tokens más los 512 mejores bloques comprimidos seleccionados por un indexador pequeño, con claves K/V e indexador compartidas entre capas. Las tablas Engram de n-gramas hasheados (hasta 4-gramas) se consultan en las capas 1 y 14 sobre tablas de unos 384 millones de filas cada una (8 cabezas x 256 dimensiones); es una búsqueda, no una multiplicación de matrices. Por último, DSpark aporta tres etapas de borrador en paralelo por bloques de 5 tokens incluidas en el checkpoint.

El empaquetado MLX no modifica la cuantización: los expertos enrutados mantienen MXFP4, la atención wq_a, wq_b, wkv, wo_b y el experto compartido usan MXFP8 (escalas de FP8 E4M3 reagrupadas de forma exacta), wo_a se ensancha a bf16, y routers, indexador, compresor, normas y parámetros de hyper-connection se mantienen en bf16/f32. Las tablas Engram se almacenan byte a byte como E4M3 con una escala E8M0 por cada 32 elementos en el directorio `engram/` (189 GB), y se leen desde SSD con `pread`, dequantizándose en GPU sin residir en RAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso con modo de pensamiento activado por defecto (se desactiva con `"enable_thinking": false`).
- Soporte de tool calling mediante el formato DSML de V4.1, con parseo y coerción de esquema en mlx-serve.
- Capacidades de agente y razonamiento multi-paso, con resultados de herramientas enviados como bloques de contenido.
- Decodificación especulativa mediante DSpark (activada por defecto; se desactiva con `--no-mtp` o `"enable_mtp": false`).
- Vision tower y aligner incluidos en el checkpoint (capacidades visuales presentes en los pesos).
- Ventana de contexto nativa de 1.048.576 tokens para conversaciones y documentos extensos.
- Búsqueda en tablas Engram de n-gramas hasheados hasta 4-gramas para memoria léxica.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar, con tool calling para consultar sistemas internos.
- Generación de código en producción: el soporte de tool calling con formato DSML y la decodificación especulativa DSpark (que rinde especialmente en código y texto de agentes) lo hacen adecuado para integrarse en pipelines de CI/CD y asistentes de programación.
- Agentes autónomos multi-paso: el modo de pensamiento activado por defecto y el manejo de bloques de contenido para resultados de herramientas permiten construir agentes que planifican, ejecutan herramientas y razonan sobre resultados.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar libros, expedientes o bases de código completas en una sola pasada, con las tablas Engram aportando memoria léxica sobre el texto.
- Asistentes multilingües inglés-chino: el modelo está entrenado para ambos idiomas, útil en entornos bilingües o de traducción técnica.
- Investigación y evaluación de cuantizaciones: al ser el paquete de referencia sin recuantizar, sirve para medir la degradación de los paquetes cuantizados (como los iQ-MLX-3.0bpw o Pruned192-2.25bpw) contra la línea base exacta.
- Procesamiento de imágenes con el vision tower incluido, en escenarios que requieran entrada visual combinada con texto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 288 GB residentes más KV cache; el paquete completo ocupa 477 GB de descarga y 512,2 GB de repositorio.
- Requiere un Mac con 512 GB de memoria unificada para cargarse completamente en RAM; el autor lo ha ejecutado en un Mac de 256 GB con parte de los expertos transmitidos desde SSD, pero no completamente residente en un Mac de 512 GB.
- Necesita unos 295 GB libres para la carga; se recomienda cerrar aplicaciones grandes antes.
- Las tablas Engram (189 GB) se leen desde SSD por token y no residen en RAM; deben estar en el SSD interno del Mac, ya que en un disco externo el autor midió una pérdida de aproximadamente el 27% en prefill.
- Opciones de despliegue: mlx-serve (`mlx-serve --model ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless --serve`) y oMLX (activando Engram SSD offload para no cargar las tablas en RAM).
- Alternativas para Macs más pequeños: los paquetes de 1017 iQ-MLX-3.0bpw (256 GB) e iQ-MLX-Pruned192-2.25bpw (128 GB).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless (este) | 92.195.449.554 | 1.048.576 | MIT | Hugging Face, mlx-serve, oMLX |
| DeepSeek-V4.1-Flash-1017-MLX-Serve-iQ-MLX-3.0bpw | no disponible | no disponible | no disponible | Hugging Face, para Mac de 256 GB |
| DeepSeek-V4.1-Flash-1017-MLX-Serve-iQ-MLX-Pruned192-2.25bpw | no disponible | no disponible | no disponible | Hugging Face, para Mac de 128 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 92.195.449.554 | 1.048.576 | MIT | Hugging Face |

Los tres paquetes derivados son del mismo autor y modelo base; el paquete Lossless es la referencia exacta frente a las variantes cuantizadas. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay indicación de otros idiomas.
- El modo de pensamiento está activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explícitamente.
- Requiere hardware muy específico (Mac con 512 GB de memoria unificada); no está pensado para GPUs convencionales ni para servidores x86.
- El rendimiento depende críticamente de la velocidad del SSD interno: las tablas Engram se leen por token y un disco externo degrada el prefill en torno al 27%.
- Si se usa oMLX sin activar Engram SSD offload, se cargan los 189 GB de tablas Engram en RAM, lo que puede impedir la carga.
- El paquete no ha sido ejecutado completamente residente en un Mac de 512 GB por el autor, solo en un Mac de 256 GB con parte de los expertos transmitidos desde SSD.
- Riesgo de alucinación y sesgos: no se dispone de información específica en la documentación proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214.
- El chat template cambió respecto a 1017: los resultados de herramientas enviados como bloques de contenido permanecen como bloques, los mensajes del asistente pueden llevar `content_blocks`, y un bloque de texto con el marcador de imagen ahora es un error. mlx-serve renderiza los prompts V4.1 con su propia plantilla fijada, lo que puede diferir de la plantilla del release.

## Enlaces

- Hugging Face: https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete iQ-MLX-3.0bpw: https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1017-MLX-Serve-iQ-MLX-3.0bpw
- Paquete iQ-MLX-Pruned192-2.25bpw: https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1017-MLX-Serve-iQ-MLX-Pruned192-2.25bpw
- MLXServe: https://mlxserve.com
