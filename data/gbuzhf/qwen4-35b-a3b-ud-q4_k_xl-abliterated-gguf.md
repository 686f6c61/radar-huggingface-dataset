# gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura MoE (mezcla de expertos) desarrollado por el equipo Qwen de Alibaba, con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token. Esta ficha concreta corresponde a una cuantización GGUF de cuarta generación (UD-Q4_K_XL) publicada por Unsloth y posteriormente modificada por el usuario gbuzhf, que le ha aplicado una edición de ablación direccional para eliminar los mecanismos de rechazo (abliterated/uncensored) sobre 78 tensores concretos.

El resultado es un artefacto de inferencia listo para llama.cpp que incluye un binario parcheado (`llama-q4-cp3`), lanzadores y una plantilla de chat denominada Arrow. El paquete está diseñado para servir el modelo con 262.144 tokens de contexto en una GPU de 8 GB combinada con 32 GB de RAM del sistema, lo que lo hace relevante para quienes quieren ejecutar un MoE grande en hardware de consumo.

El modelo base pertenece a la familia Qwen4, con arquitectura híbrida que combina capas de atención con un mecanismo denominado Gated DeltaNet (estado recurrente) y capas MoE con 256 expertos enrutados más un experto compartido. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Gated DeltaNet (estado recurrente) y atención con indexador disperso; cabeza MTP (multi-token prediction) en el shard 1 |
| Parametros totales | 56.376.690.560 (dato de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | ~3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (mezcla de Q8_0, Q6_K y Q5_K según tensor); KV cache q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards, 36,2 GB en total; repo de 38,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida: capas de atención con un indexador que selecciona 2.051 celdas relevantes (atención dispersa) y capas Gated DeltaNet con estado recurrente, más bloques MoE con 256 expertos enrutados y un experto compartido por capa. La cabeza MTP (multi-token prediction) está presente en el shard 1 pero los lanzadores la desactivan por defecto. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF/DPO) no están disponibles en la información proporcionada.

La modificación introducida por gbuzhf consiste en una ablación direccional (`W' = W - 1.5 B Bᵀ W`) sobre la salida residual de 2.048 dimensiones, con B compuesta por 2 direcciones ortonormales por tensor, aplicada en las capas 8 a 33. Afecta a 78 tensores: `ssm_out` (20), `attn_output` (6), `ffn_down_shexp` (26) y `ffn_down_exps` de los 256 expertos enrutados (26). Cada tensor se tomó en BF16 del GGUF original de Unsloth, se editó en float64 y se recuantizó con el cuantizador de ggml usando la imatrix original de Unsloth (por experto para los expertos enrutados). El autor justifica no hacer dequantizar-editar-recuantizar porque ese atajo añade un 37% más de error de redondeo (0,0245 frente a 0,0178 relativo en un tensor de ejemplo).

El paquete incluye un llama.cpp parcheado (`llama-q4-cp3`) construido sobre el commit upstream b12973. Los parches incluyen: decodificación de expertos con work-stealing en chunks de 64 filas (tiempo de CPU por token de 15,0 a 12,5 ms), fusión de gate+up+SwiGLU en CPU, borradores n-gram con rollback de estado recurrente, kernel CUDA fusionado para la cadena hc, caché de expertos calientes de 576 MiB en VRAM y atención dispersa en decodificación (solo se pasan al kernel las celdas seleccionadas por el indexador).

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento con modo thinking (etiquetas think) activable o desactivable.
- Generación de código; el autor reporta que las respuestas de código no se ven alteradas por la edición de ablación.
- Capacidades de agente y tareas multi-paso (la plantilla Arrow se probó en una tarea de agente real).
- Copia literal y edición de texto a alta velocidad mediante borradores n-gram (170 t/s en copia literal, 112,7 t/s en edición).
- Capacidades multimodales: el paquete incluye un proyector de visión que puede ejecutarse en CPU.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Multilingüe: no disponible.

## Casos de uso

- Servicio de un MoE de gran tamaño en hardware de consumo: con una RTX 3070 Ti Laptop de 8 GB y 32 GB de DDR5 se puede servir el modelo a 262.144 tokens de contexto, colocando los expertos en RAM (`--n-cpu-moe 41`) y manteniendo la KV cache q4_0 en VRAM (1,44 GB + 0,36 GB del indexador). Adecuado para laboratorios y desarrolladores individuales sin acceso a GPUs de centro de datos.
- Procesamiento de documentos largos: el contexto de 262.144 tokens permite ingerir libros completos, bases de código o expedientes extensos en una sola pasada, con atención dispersa que reduce el coste de decodificación a contextos largos (33,3 t/s a 93,6k frente a 24,6 t/s sin el parche cp3).
- Edición y reescritura de texto a gran velocidad: el modo de borradores n-gram con rollback permite copiar y modificar documentos largos a 112,7 t/s, útil en pipelines de transformación de contenido donde se preserva gran parte del texto original.
- Investigación sobre alineación y rechazo: la edición de ablación elimina los rechazos (de 4/6 a 0/6 en las pruebas del autor; de 97 a 2 sobre 100 peticiones dañinas retenidas), lo que lo convierte en una herramienta para estudiar mecanismos de refusal en modelos abiertos, siempre con las salvaguardas externas adecuadas.
- Asistente conversacional con contexto largo: la ventana de 262k tokens y el modo thinking permiten mantener conversaciones con historial extenso y razonamiento explícito, con la plantilla Arrow ya incluida en el repo.
- Despliegue en pipelines de CI/CD con llama.cpp: el binario parcheado y los lanzadores permiten integrar el modelo en flujos automatizados de generación o revisión de código, con el modo thinking desactivable para reducir latencia.
- Prototipado de agentes multi-paso: la plantilla Arrow y las capacidades de agente del modelo base permiten construir flujos con llamadas a herramientas, aunque el soporte de function calling no está confirmado en la documentación disponible.

## Benchmarks y rendimiento

El autor reporta métricas de rendimiento de inferencia (no de calidad) medidas en una RTX 3070 Ti Laptop (8 GB), 32 GB DDR5 e i7-12700H:

| Metrica | Sin parches | Con llama-q4-cp3 |
|---|---|---|
| Decodificacion, contexto corto | 32,4 t/s | 37,2 t/s |
| Decodificacion a 93,6k de contexto | 24,6 t/s | 33,3 t/s |
| Copia literal (borradores ngram) | 73,3 t/s | 170,0 t/s |
| Edicion (copia con cambios) | 67,6 t/s | 112,7 t/s |
| Prefill | ~600 t/s | ~600 t/s |

En cuanto a calidad, el autor menciona que la edición no altera MMLU ni la abstención en SQuAD 2.0, pero no se publican cifras concretas de benchmarks en la información disponible. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 8 GB es suficiente para el escenario medido, con los expertos en RAM del sistema. La KV cache q4_0 ocupa 1,44 GB más 0,36 GB del indexador a 262.144 tokens.
- RAM del sistema: 32 GB en el setup medido; la tabla n-gram de 10,7 GB se lee de disco fila a fila (`--lazy-mode auto`) y nunca se carga entera en RAM.
- GPU recomendadas: el autor valida una RTX 3070 Ti Laptop (8 GB). Para mayor throughput, GPUs con más VRAM permitirían mantener más expertos en GPU, aunque no se aportan medidas para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en 8 GB con los expertos en CPU/RAM; el caché de expertos calientes usa 576 MiB de VRAM.
- Opciones de despliegue: llama.cpp parcheado incluido (`llama-q4-cp3`), lanzadores y plantilla Arrow. Compatible con endpoints (tag `endpoints_compatible`). vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput: decodificación de 37,2 t/s en contexto corto y 33,3 t/s a 93,6k; prefill de ~600 t/s; copia literal a 170 t/s. El modo thinking y la cabeza MTP están desactivados por defecto (MTP agotaba la VRAM en un prefill de 16k con 8 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF | 56,4B totales, ~3B activos | 262.144 | Apache-2.0 | GGUF + llama.cpp parcheado | Edición de rechazo sobre 78 tensores; pensado para 8 GB VRAM + 32 GB RAM |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 56,4B totales, ~3B activos | 262.144 | Apache-2.0 | GGUF | Sin edición de ablación; rechaza peticiones dañinas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,4B totales, ~3B activos | no disponible | no disponible | safetensors (edit.safetensors) | Fuente de las direcciones de ablación (B y fuerza); sin pesos completos |

No se dispone de datos de benchmarks de calidad para establecer una comparación cuantitativa con alternativas de la misma categoría. Las alternativas de otros fabricantes (por ejemplo, modelos MoE de tamaño similar) no están cubiertas en la información proporcionada.

## Limitaciones y advertencias

- La edición de ablación elimina los rechazos del modelo original: el autor reporta 0 rechazos frente a 4 del original en 6 prompts propensos, y 2 frente a 97 sobre 100 peticiones dañinas retenidas. El modelo sigue instrucciones que el original rechaza; la responsabilidad de uso recae en el operador.
- No se midió la divergencia KL respecto al modelo original, por lo que el impacto completo de la edición sobre la distribución de salida es desconocido.
- La cabeza MTP está desactivada en los lanzadores por defecto; activarla con 8 GB de VRAM agotó la memoria en un prefill de 16k.
- El rendimiento medido corresponde a un único setup (RTX 3070 Ti Laptop, 32 GB DDR5, i7-12700H); en otros hardware los números pueden variar.
- El modelo base puede alucinar y presentar sesgos; no se documentan evaluaciones de sesgo en la información disponible.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá de lo que ofrezca el modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el modelo modificado hereda las obligaciones de atribución de la licencia; el autor incluye una sección de créditos y licencias en el repo.
- El binario parcheado se construyó sobre el commit b12973 de llama.cpp; actualizaciones posteriores de upstream pueden requerir recompilación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las afirmaciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente de la edición de ablación: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- llama.cpp upstream (commit b12973): https://github.com/ggml-org/llama.cpp
- Paper, blog o demo del modelo base: no disponible en la información proporcionada.
