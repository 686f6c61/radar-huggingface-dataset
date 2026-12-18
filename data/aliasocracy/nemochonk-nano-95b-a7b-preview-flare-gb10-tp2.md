# aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2 es un paquete de inferencia publicado por el usuario aliasocracy que adapta el checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview` al runtime Hyperflare (`flare`) de NVIDIA para hardware DGX Spark con GPU GB10 (`sm_121`). No es un modelo entrenado desde cero, sino un core de despliegue preempaquetado con tensor parallel TP=2 (dos rangos) y un payload de 63,38 GiB, orientado a ejecutar el modelo base en un nodo DGX Spark.

El modelo base es un Mixture of Experts de 95B de parámetros totales con 7B activos (según la nomenclatura A7B del identificador), lo que permite una ventana de contexto de 1.048.576 tokens con un coste computacional por token muy inferior al de un denso de 95B. El paquete añade configuración específica para GB10: tamaño de chunk de prefill de 4.096 tokens, concurrencia máxima de 16 peticiones y decodificación especulativa con anchuras 1, 2 y 4.

Su relevancia radica en que simplifica el despliegue de un MoE de contexto de un millón de tokens sobre hardware Blackwell de NVIDIA con una sola orden (`flare run`), aunque la información pública del repositorio es mínima: cero descargas, cero likes y sin resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun nomenclatura A7B del modelo base |
| Parametros totales | 95B (indicado en el identificador del modelo) |
| Parametros activos | 7B (indicado como A7B en el identificador) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | Payload Hyperflare (`flare`) de 63,38 GiB; safetensors no confirmado |

Especificaciones adicionales del core Hyperflare:

| Parametro | Valor |
|---|---|
| Hardware objetivo | NVIDIA GB10 (`sm_121`), rama `gb10` |
| Tensor parallel | TP=2 (2 rangos) |
| Tamano de chunk de prefill | 4.096 tokens |
| Concurrencia maxima | 16 peticiones |
| Decodificacion especulativa | Anchuras 1, 2 y 4 |
| Tamano del payload | 63,38 GiB |
| Tamano del repo en Hugging Face | 68,1 GB |
| Huella de clave del publicador | `dc259b77079e483dca2e23214648330e383bfa25c159d0c57763b3189f4b52b2` |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` emplea una arquitectura Mixture of Experts con 95B de parámetros totales y 7B activos por token, según la nomenclatura del identificador. Esto implica que, en cada paso de generación, solo se activa una fracción de los expertos, lo que reduce el coste de cómputo y de ancho de banda de memoria frente a un modelo denso del mismo tamaño. El contexto declarado alcanza 1.048.576 tokens, compatible con técnicas de atención de contexto largo, aunque la model card no detalla el mecanismo concreto (atención lineal, sliding window o RoPE escalado).

El paquete publicado por aliasocracy no aporta información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF, DPO o similares). Tampoco se documenta si el modelo base incorpora decodificación especulativa nativa; el core Hyperflare sí expone decodificación especulativa con anchuras 1, 2 y 4 como característica del runtime, no necesariamente del modelo. La innovación destacable del paquete es la integración con el runtime Hyperflare de NVIDIA para GB10, con tensor parallel TP=2 y un chunk de prefill de 4.096 tokens optimizado para esa GPU.

## Capacidades

- Generación de texto autoregresiva sobre el checkpoint base NemoChonk-Nano-95B-A7B-Preview.
- Razonamiento y generación de código: capacidades heredadas del modelo base, no documentadas explícitamente en la model card del paquete.
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa con anchuras 1, 2 y 4 a nivel de runtime, que acelera la generación.
- Concurrencia de hasta 16 peticiones simultáneas con tensor parallel TP=2.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Análisis de documentos extensos: el contexto de 1.048.576 tokens permite cargar libros completos, expedientes o bases de código en una sola petición sin fragmentación, útil para resúmenes y preguntas sobre corpus largos.
- Despliegue en DGX Spark: el paquete está preconfigurado para GB10 (`sm_121`) con TP=2, de modo que un equipo con dos rangos puede levantar el servicio con `flare run` sin ajustar manualmente la topología.
- Servicio de inferencia con concurrencia moderada: con 16 peticiones simultáneas y chunk de prefill de 4.096 tokens, encaja en entornos de desarrollo, laboratorios o equipos internos con carga media.
- Generación de código asistida en IDE o pipelines: el modelo base de 95B con 7B activos ofrece capacidad de generación de código a un coste de cómputo reducido, adecuado para autocompletado y revisión en entornos con GPU Blackwell.
- Prototipado de agentes con contexto largo: la ventana de un millón de tokens permite mantener historiales de herramientas y observaciones extensos en bucles multi-paso, siempre que el modelo base soporte tool calling (no confirmado).
- Evaluación comparativa de runtimes: el paquete sirve para medir el rendimiento de Hyperflare frente a vLLM o llama.cpp sobre GB10, con decodificación especulativa activada a distintas anchuras.
- Investigación sobre MoE de contexto largo: útil para estudiar el comportamiento de un MoE 95B/A7B con contexto de 1M tokens en tareas de recuperación y razonamiento sobre documentos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el payload Hyperflare ocupa 63,38 GiB, por lo que se requiere al menos esa cantidad de memoria agregada entre los dos rangos TP=2 (aproximadamente 32 GiB por rango) más overhead de activaciones y KV cache para contexto largo.
- GPU recomendadas: NVIDIA GB10 (`sm_121`) en DGX Spark, que es el objetivo declarado del paquete. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el paquete está orientado a GB10 y no se indica soporte para GPUs consumer.
- Opciones de despliegue: runtime Hyperflare (`flare run aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2 --hosts <PEER_HOST>`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conoce el chunk de prefill (4.096 tokens), la concurrencia máxima (16) y las anchuras de especulación (1, 2, 4), pero no cifras medidas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2 | 95B totales / 7B activos | 1.048.576 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime Hyperflare para GB10 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible en la informacion | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros MoE de ~100B con ~7B activos | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el checkpoint base del que deriva este paquete.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el paquete no documenta evaluación de sesgos ni del modelo base.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 95B con 7B activos y sin benchmarks publicados, no hay evidencia de su fiabilidad factual.
- Limitaciones de contexto o idioma: el contexto declarado es de 1.048.576 tokens, pero no se documenta el rendimiento real en el extremo de la ventana ni los idiomas soportados.
- Restricciones de licencia: la licencia es `mistral-5-ecosystem-open-weight-license`, etiquetada como "other"; es necesario revisar el enlace de licencia del modelo base antes de cualquier uso comercial.
- Caveats para producción: el repositorio tiene cero descargas y cero likes, con fechas de creación y actualización del 18 de diciembre de 2026, lo que indica un artefacto recién publicado y sin validación comunitaria. La huella de clave del publicador se incluye en la model card, pero no hay verificación independiente.
- Dependencia de hardware: el paquete está atado a GB10 (`sm_121`) y al runtime Hyperflare; no se garantiza su funcionamiento en otras GPU ni con otros motores de inferencia.
- Formato propietario: el payload Hyperflare no es un formato estándar (safetensors, GGUF); la portabilidad a otros runtimes no está documentada.
- Ausencia de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede evaluar su calidad frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/9cd610c3f4de49ebdaed5ca745acee74757713d6/LICENSE.md
- Runtime Hyperflare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
