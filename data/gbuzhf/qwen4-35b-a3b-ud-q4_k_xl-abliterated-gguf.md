# gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario gbuzhf. Se trata de una versión "abliterada" (sin mecanismos de rechazo) del modelo base, obtenida aplicando una edición de ablación direccional sobre 78 tensores del modelo original. El resultado es un modelo conversacional que responde a peticiones que el original rechazaría, manteniendo el resto de pesos byte a byte idénticos a la cuantización UD-Q4_K_XL de Unsloth.

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE (Mixture of Experts) híbrida que combina Gated DeltaNet con atención tradicional, con 56.376 millones de parámetros totales según los safetensors del modelo original. La cuantización aquí presentada ocupa 36,2 GB en dos shards GGUF y está pensada para servirse en GPUs de 8 GB de VRAM con 32 GB de RAM de sistema, alcanzando 262.144 tokens de contexto mediante un llama.cpp parcheado incluido en el repositorio.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta una técnica de abliteración aplicada con rigor metodológico (edición en float64 desde BF16, re-cuantización con imatrix propio de Unsloth, verificación byte a byte de los tensores no editados); por otro, incluye un fork de llama.cpp con parches de rendimiento medidos (decodificación, prefill, caché KV en q8_0 a contexto completo). La licencia es Apache-2.0, igual que los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet y atención (Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (configurado en los launchers del repo) |
| Tipos de cuantizacion | UD-Q4_K_XL (Q8_0, Q6_K y Q5_K por tensor según imatrix de Unsloth); variante high-precision con K/V en F16 y gates DeltaNet en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: `...-00001-of-00002.gguf` y `...-00002-of-00002.gguf`), 36,2 GB en total |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 56.376 millones de parámetros totales y aproximadamente 3.000 millones activos por token, combinando capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de atención tradicional. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada.

La edición de abliteración aplicada por gbuzhf sigue el método de ablación direccional de OpenUncensored: `W' = W - 1.5 · B · Bᵀ · W` sobre el lado de salida residual (ancho 2.048), con B compuesta por 2 direcciones ortonormales por tensor, aplicada en las capas 8 a 33. Los 78 tensores afectados son: 20 de `ssm_out` (salida de Gated DeltaNet), 6 de `attn_output` (salida de atención), 26 de `ffn_down_shexp` (experto compartido) y 26 de `ffn_down_exps` (los 256 expertos enrutados). Cada tensor se tomó en BF16 desde el GGUF BF16 de Unsloth, se editó en float64 y se re-cuantizó con el cuantizador de ggml al tipo original (Q8_0, Q6_K o Q5_K) usando la imatrix de Unsloth. La verificación confirma que los 19,0 GB fuera de los 78 tensores son idénticos al shard 1 de Unsloth, y que el shard 2 (tabla n-gram) es idéntico al de Unsloth. La edición se lee de vuelta desde el fichero con un error del 2,4% a lo largo de B.

El repositorio incluye además un binario parcheado de llama.cpp (`llama-q4-cp4`), construido desde upstream b12973 con parches locales que permiten caché KV en q8_0 a 262k de contexto en 8 GB de VRAM, prefill que lee solo las celdas seleccionadas por el indexer de Qwen4 directamente de la caché cuantizada, y plantilla de chat Arrow. El cabezal MTP (`blk.40`) está presente en el shard 1 pero desactivado en los launchers por falta de VRAM en prefill de 16k en 8 GB.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (262.144 tokens configurados).
- Razonamiento con modo thinking (etiquetas think), desactivable por prompt.
- Generación de código y respuestas técnicas, con calidad preservada tras la abliteración según el autor ("code answers were unchanged").
- Copia verbatim y edición de texto (copy with changes) con aceleración por borradores n-gram del parche de llama.cpp.
- Respuesta a peticiones que el modelo original rechaza: en 6 prompts propensos a rechazo, el original rechazó 4 y este fichero 0; el publicador reporta 97→2 rechazos (thinking off) y 99→1 (thinking on) sobre 100 peticiones dañinas reservadas.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: el repo incluye una plantilla Arrow y pruebas sobre "a real agent task", lo que sugiere soporte, aunque sin detalles técnicos.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Servicio de inferencia en GPU de consumo: el modelo cabe en 8 GB de VRAM con 32 GB de RAM de sistema y 262k de contexto usando el llama.cpp parcheado incluido, lo que permite desplegar un MoE de 56B en un portátil con RTX 3070 Ti Laptop.
- Procesamiento de documentos largos: con 262.144 tokens de contexto se pueden ingerir libros completos, bases de código o expedientes y hacer preguntas sobre ellos sin truncar, manteniendo la caché KV en q8_0 (perplejidad 1,7620 frente a 1,7614 de una caché q8_0 completa).
- Agentes autónomos de larga duración: el contexto extendido y la aceleración de copia verbatim (170 t/s frente a 73,3 t/s sin parches) reducen el coste de arrastrar historial y repetir fragmentos en sesiones de agente.
- Investigación sobre alineación y rechazo: el modelo sirve como caso de estudio controlado de abliteración direccional, con metodología documentada (edición en float64, re-cuantización con imatrix, verificación byte a byte) y comparación de tasas de rechazo antes y después.
- Generación de código en pipelines locales: el modelo mantiene respuestas de código sin cambios tras la edición y puede integrarse en flujos de autocompletado o revisión con llama.cpp, aunque sin confirmación de tool calling.
- Edición y reescritura de texto a gran escala: la ruta de "edit (copy with changes)" alcanza 112,7 t/s con los parches, adecuada para tareas de reescritura masiva con instrucciones.
- Evaluación de cuantizaciones: el repo documenta el impacto de la cuantización por tensor (Q8_0/Q6_K/Q5_K) con métricas de error relativo (0,018053 frente a 0,018051 en un experto Q6_K), útil para quien compare esquemas de cuantización.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento de inferencia y de calidad de cuantización, no benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K). Se recogen a continuación los datos disponibles.

Rendimiento en RTX 3070 Ti Laptop 8 GB (cp3 vs cp4):

| Metrica | cp3 | cp4 |
|---|---|---|
| Contexto | 262.144 tokens | 262.144 tokens |
| Cache KV | q4_0 | q8_0 |
| Perplejidad en código (menor es mejor) | 1,7655 | 1,7620 |
| Prompt de 20,7k tokens | 955 t/s | 1.064 t/s |
| Prompt de 50k tokens | ~600-650 t/s | ~890-930 t/s |
| Prompt de 204k tokens | no disponible | 824 t/s |
| Decode | 35,4 t/s | 35,3 t/s |

Rendimiento en Linux, RTX 5070 12 GB: prompt de 20,7k tokens, 1.083 t/s (cp3) frente a 1.473 t/s (cp4).

Comparativa llama-q4-cp4 frente a llama.cpp estándar (misma build, parches off vs on):

| Metrica | Parches off | llama-q4-cp4 |
|---|---|---|
| Cache KV a 262k en 8 GB | q4_0 (q8_0 no cabe) | q8_0 |
| Decode, contexto corto | 32,4 t/s | 37,2 t/s |
| Decode a 93,6k de contexto | 24,6 t/s | 33,3 t/s |
| Copia verbatim (borradores n-gram) | 73,3 t/s | 170,0 t/s |
| Edición (copia con cambios) | 67,6 t/s | 112,7 t/s |
| Prefill, prompt de 50k | ~600-650 t/s (q4_0, ubatch 1.792) | ~890-930 t/s (q8_0, ubatch 3.328) |
| Prefill, prompt de 204k | no disponible | 824 t/s (q8_0) |

Calidad de cuantización: error relativo de 0,0245 (de-cuantizar, editar, re-cuantizar) frente a 0,0178 (re-cuantizar desde BF16 con imatrix de Unsloth) en un tensor experto de la capa 20 en Q6_K. La edición se recupera del fichero con un 2,4% de error a lo largo de B. Divergencia KL no medida.

## Requisitos de hardware

- VRAM estimada: 8 GB de VRAM con 32 GB de RAM de sistema para el modelo completo a 262k de contexto y caché KV q8_0 (configuración probada por el autor).
- GPU recomendadas: RTX 3070 Ti Laptop 8 GB (probada), RTX 5070 12 GB (probada en Linux). Para la variante high-precision se necesitan 10,6 GB adicionales de disco, no de VRAM.
- Cabe en GPU de consumo: sí, en 8 GB con el llama.cpp parcheado y los launchers incluidos; en GPUs con menos VRAM habría que reducir `$uBatch`/`UBATCH` o el contexto.
- Opciones de despliegue: llama.cpp (binario `llama-q4-cp4` incluido, basado en upstream b12973 con parches), llama.cpp estándar (sin los parches de rendimiento), y presumiblemente cualquier runtime compatible con GGUF; vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: prefill de 824 t/s a 204k tokens y decode de ~35 t/s en RTX 3070 Ti Laptop; decode de 33,3 t/s a 93,6k de contexto; copia verbatim de 170 t/s. La variante high-precision mantiene el mismo decode pero provoca compactaciones de contexto más frecuentes en sesiones de agente largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF | 56,38B totales, 3B activos | 262.144 | Apache-2.0 | GGUF en HF | Abliterado, llama.cpp parcheado incluido |
| unsloth/Qwen4-35B-A3B-GGUF | 56,38B totales, 3B activos | no disponible | Apache-2.0 | GGUF en HF | Modelo base sin editar; rechaza peticiones dañinas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,38B totales, 3B activos | no disponible | no disponible | safetensors en HF | Fuente de la edición de ablación (`edit.safetensors`) |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento entre estas variantes; las diferencias documentadas se limitan a la tasa de rechazo y a la metodología de edición.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo: el modelo responde a peticiones dañinas que el original rechaza. El usuario es responsable del uso que haga del modelo.
- No se midió divergencia KL; el impacto de la edición sobre la calidad general más allá de los conjuntos reportados (MMLU, SQuAD 2.0, código) es desconocido.
- El autor reporta que MMLU y la abstención en SQuAD 2.0 no cambian, pero no publica los valores numéricos.
- Idiomas soportados no documentados; no hay garantía de comportamiento multilingüe.
- Tool calling y function calling no confirmados explícitamente.
- El cabezal MTP está desactivado en los launchers por falta de VRAM en prefill de 16k en 8 GB; activarlo requiere más memoria.
- La variante high-precision consume 10,6 GB más de disco y provoca compactaciones de contexto más frecuentes en sesiones de agente largas.
- Los parches de llama.cpp están construidos sobre upstream b12973; versiones posteriores pueden no ser compatibles sin recompilar.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de factualidad para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF
- Variante high-precision: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/high-precision
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente de la edición de ablación: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio upstream de llama.cpp (build b12973, commit 59b716523f): no disponible como enlace en la información proporcionada.
