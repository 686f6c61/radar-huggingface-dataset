# mavis-ai/Qwen4-Small-MoE-Q4T

## Resumen

`mavis-ai/Qwen4-Small-MoE-Q4T` es una cuantizacion derivada del checkpoint oficial `Qwen/Qwen4-35B-A3B` del equipo Qwen (Alibaba Group), publicada por mavis-ai para su sistema R.E.V.I.S. en Apple silicon. No es un fine-tune: se trata de una cuantizacion data-free, sin datos de calibracion, que comprime los expertos enrutados del modelo MoE a 4 bits mediante codificacion trellis (formato Q4T) y mantiene el resto de matrices lineales en 8 bits afines con grupo de tamano 64. El modelo base es multimodal (texto, imagen y video) con 35.000 millones de parametros totales y 3.000 millones activos por token, mas una tabla de embeddings n-gram de 20.000 millones de parametros y un modulo MTP de 2.000 millones.

La relevancia de esta ficha radica en que el paquete no es autonomo: requiere descargar por separado una de las dos tablas n-gram (`mavis-ai/Qwen4-Small-NGram-Q8`, 23,04 GB, o `mavis-ai/Qwen4-Small-NGram`, 40,96 GB en BF16) y solo se ejecuta en R.E.V.I.S. v1.3.5 o superior sobre macOS 27 o posterior, mediante el motor Q.E.L.V.A.R.I., que aporta los kernels de decodificacion trellis. No funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.

El contexto nativo declarado es de 1.048.576 tokens y la licencia es Apache 2.0. El repositorio ocupa 22,3 GB y los pesos cuantizados suman 20,20 GB (18,8 GiB), a los que hay que anadir el borrador MTP incluido (1,14 GB) y la tabla n-gram externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de mezcla de expertos; hidden size 2048; 256 expertos enrutados con 8 activos por token mas 1 experto compartido; expert intermediate size 512; vocabulario 248320 |
| Parametros totales | 35B en el modelo base (35B-A3B), mas 20B de tabla n-gram y 2B de modulo MTP |
| Parametros activos | 3B (modelo base 35B-A3B) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | Q4T: expertos enrutados en trellis K4 (4 bits por peso) + lineas no-expertas en 8 bits afines (grupo 64); router, gates, proyecciones Gated DeltaNet `in_proj_a`/`in_proj_b`, indexer, normas y tensores de estado en BF16; torre de vision en BF16; KV cache en 8 bits en tiempo de ejecucion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 archivo core de 3,94 GB + 8 archivos de expertos de 2,03 GB cada uno); tokenizer tiktoken; requiere tabla n-gram externa en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer hibrido de mezcla de expertos con 40 capas: 30 capas Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas Qwen Sparse Attention, cada una seguida de un bloque MoE con 256 expertos enrutados (8 activos por token) y 1 experto compartido, con tamano intermedio de 512 y hidden size de 2048. Ademas del backbone, el modelo lee una tabla de embeddings n-gram de bigramas y trigramas de 20.000 millones de parametros en la capa 2, almacenada como 160.003.584 filas de 128 valores, e incorpora un modulo MTP (multi-token prediction) de 2.000 millones de parametros que actua como borrador para decodificacion especulativa.

Esta publicacion concreta no implica entrenamiento alguno: es una cuantizacion data-free del checkpoint BF16 oficial (revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb`). Los expertos enrutados se almacenan como tensores codificados en trellis a 4 bits, que exigen los kernels de decodificacion trellis de Q.E.L.V.A.R.I.; el resto de matrices lineales del modelo de texto (416 matrices, incluidos embeddings de token y LM head) se cuantizan a 8 bits afines con grupo 64, con escala y sesgo reajustados por minimos cuadrados. Los componentes sensibles (router, gate del experto compartido, gates de escritura residual, proyecciones `in_proj_a`/`in_proj_b` de Gated DeltaNet, proyeccion del indexer, normas y tensores de estado) permanecen en BF16, igual que la torre de vision. El paquete incluye un borrador MTP `Qwen4-35B-A3B-Draft-Q8` con `ProposalHead` (1,14 GB en total) para decodificacion especulativa.

## Capacidades

- Generacion de texto multimodal: acepta texto, imagenes y video como entrada (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas de forma independiente en esta cuantizacion.
- Contexto largo: ventana nativa de 1.048.576 tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa: el borrador MTP incluido permite acelerar la generacion mediante propuestas de tokens verificadas por el modelo principal.
- Procesamiento de video: el paquete incluye `video_preprocessor_config.json`, lo que indica soporte de entrada de video en el pipeline.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada; el modelo esta disenado para el sistema multi-agente R.E.V.I.S., pero no se detallan capacidades concretas de function calling.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado en la model card).

## Casos de uso

- Asistente local multimodal en Mac: el modelo esta disenado para R.E.V.I.S., un sistema operativo cognitivo 100 % local para IA multi-agente en Apple silicon; se usaria como motor de razonamiento y comprension de imagen/video sin salida a la nube, aprovechando la cuantizacion Q4T para reducir el peso a 18,8 GiB.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos en una sola pasada sin troceado.
- Comprension de video y transcripcion visual: el pipeline image-text-to-text con preprocesador de video permite describir escenas, extraer informacion de fotogramas o resumir grabaciones dentro de R.E.V.I.S.
- Agentes multi-paso en local: el sistema R.E.V.I.S. esta orientado a IA multi-agente; el modelo actuaria como cerebro de agentes que planifican y ejecutan tareas sobre el Mac, con la decodificacion especulativa del borrador MTP reduciendo la latencia por token.
- Generacion de codigo asistida en entornos aislados: para desarrolladores que trabajan con datos sensibles y no pueden usar APIs en la nube, el modelo ofrece generacion de codigo local en Apple silicon, siempre que se acepte la dependencia de R.E.V.I.S. y de la tabla n-gram externa.
- Prototipado de investigacion sobre cuantizacion trellis: el paquete sirve como referencia reproducible de cuantizacion Q4T data-free de un MoE de 35B con expertos a 4 bits, util para estudiar el impacto de la codificacion trellis en calidad y velocidad frente a cuantizaciones afines convencionales.
- Evaluacion de decodificacion especulativa con MTP: el borrador incluido permite medir ganancias de throughput de un esquema MTP sobre un MoE cuantizado en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las cifras de KLD y velocidad se midieron con la tabla `Qwen4-Small-NGram-Q8`, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM/ memoria unificada estimada para inferencia: los pesos cuantizados ocupan 20,20 GB (18,8 GiB) en 9 archivos safetensors; el borrador MTP anade 1,14 GB; la tabla n-gram externa ocupa 23,04 GB (21,5 GiB) en su version Q8 o 40,96 GB (38,1 GiB) en BF16. En total, el minimo practico ronda los 45 GB de memoria con la tabla Q8, mas la KV cache en 8 bits.
- GPU recomendadas: no disponible. El modelo esta dirigido a Apple silicon (tag `apple-silicon`) y no se documentan GPU NVIDIA.
- Cabe en GPU consumer: no disponible; el requisito de memoria unificada de aproximadamente 45 GB o mas excede las configuraciones consumer habituales de 24 GB, por lo que en la practica apunta a Mac con memoria unificada alta.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.5 o superior con el motor Q.E.L.V.A.R.I. sobre macOS 27 o posterior. No es compatible con `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Latencia y throughput estimados: no disponible. La model card indica que existen cifras de velocidad medidas con la tabla Q8, pero no se proporcionan valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Qwen4-Small-MoE-Q4T | 35B totales, 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Q4T (trellis 4 bits en expertos + 8 bits afines) | Apache 2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. en macOS 27+ |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | BF16 | Apache 2.0 | Ecosistema estandar (transformers, vLLM, etc.) |
| mavis-ai/Qwen4-Small-NGram-Q8 | Tabla n-gram de 20B | no aplica | 8 bits afines, grupo 32, 23,04 GB | Apache 2.0 (derivada) | Requerida junto al paquete Q4T |
| mavis-ai/Qwen4-Small-NGram | Tabla n-gram de 20B | no aplica | BF16, 40,96 GB | Apache 2.0 (derivada) | Opcional, alternativa de maxima precision |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia obligatoria de una tabla n-gram externa: sin `Qwen4-Small-NGram-Q8` o `Qwen4-Small-NGram` colocada en una carpeta hermana del paquete, la carga se rechaza con el codigo `unsupportedProfile`. Una tabla colocada dentro del directorio del paquete tampoco se lee.
- Compatibilidad muy restringida: no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; requiere R.E.V.I.S. v1.3.5 o superior, el motor Q.E.L.V.A.R.I. y macOS 27 o posterior. Esto limita gravemente su uso en produccion fuera del ecosistema mavis-ai.
- Requisito de memoria elevado: aproximadamente 45 GB con la tabla Q8 y mas de 60 GB con la tabla BF16, lo que excluye la mayoria de equipos consumer.
- Cuantizacion data-free: no se uso datos de calibracion, por lo que no hay garantia de que la perdida de calidad frente al BF16 sea minima; no se publican metricas de KLD en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad para esta cuantizacion.
- Idiomas soportados: no informados en la model card; no se puede asumir cobertura multilingue concreta.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero mavis-ai declara no tener la propiedad del modelo y los derechos subyacentes permanecen con el equipo Qwen; conviene revisar el archivo `LICENSE` incluido.
- Alucinacion y calidad tras cuantizacion: al ser una derivacion no entrenada, cualquier regresion de calidad respecto al checkpoint oficial no esta cuantificada en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q4T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram Q8 (estandar): https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla n-gram BF16: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Cuenta de X de mavis-ai: https://x.com/mavis_ai_jp
