# hoodllm/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es un conjunto de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicadas por el usuario independiente hoodllm bajo licencia Apache-2.0. El modelo base es un MoE híbrido de 35B parámetros totales con aproximadamente 3,8B activos por token, desarrollado por el equipo Qwen de Alibaba, que combina Gated DeltaNet con Qwen Sparse Attention y 256 expertos, e incorpora una tabla de embeddings n-gram por capa de unos 20B parámetros ("engram") que se carga de forma perezosa desde disco.

La relevancia de este repositorio concreto es que cubre huecos del lanzamiento oficial de GGUF: mientras que el release oficial incluye Q4_K_M, Q6_K y Q8_0, este set añade Q3_K_M y Q5_K_M, y ofrece la escalera completa de Q3 a Q8. Todos los ficheros aplican protección de tensores sensibles en BF16 (hc_*, ssm_beta_alpha, ple_conv1d y las cabezas MTP) que el `llama-quantize` estándar no exime por defecto, con una reducción de KL de aproximadamente 25-29% para menos del 1% de tamaño adicional.

El modelo soporta entrada nativa de texto, imagen y vídeo, una ventana de contexto de 1M tokens y decodificación especulativa mediante la cabeza MTP incluida en cada fichero. Las mediciones del autor en una AMD Strix Halo (Ryzen AI Max+ 395, 128 GB unificados) muestran una decodificación de entre 41,7 y 46,3 t/s según cuantización, con una caída mínima entre Q3 y Q8, lo que indica que el modelo está limitado por ancho de banda de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + Qwen Sparse Attention), 256 expertos, con embeddings n-gram por capa ("engram") |
| Parámetros totales | 56.376.690.560 (dato de safetensors); 35B según la model card del modelo base |
| Parámetros activos | ~3,8B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (BF16 para tensores sensibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base combina capas de atención lineal Gated DeltaNet con Qwen Sparse Attention en una arquitectura MoE de 256 expertos, de los cuales se activan aproximadamente 3,8B parámetros por token sobre un total de 35B. Una innovación destacable es la tabla "engram" de embeddings n-gram por capa de unos 20B parámetros, que en estas cuantizaciones GGUF puede mantenerse en disco y leerse bajo demanda mediante `-ot per_layer_token_embd=CPU --lazy-mode on`, evitando cargarla entera en RAM. El modelo incluye además una cabeza MTP (multi-token prediction) embebida en cada fichero, que permite decodificación especulativa con `--spec-type draft-mtp`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada. Las cuantizaciones de este repositorio son sin imatrix (calibración cero): aplican la protección BF16 de tensores sensibles pero no una matriz de importancia, por lo que el autor advierte que quedarán ligeramente por detrás de releases calibrados con imatrix al mismo tamaño, especialmente en Q3.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento con modo thinking y niveles de esfuerzo configurables: `low`, `high` (por defecto) y `xhigh`, o desactivable con `--reasoning off`.
- Entrada nativa de imagen y vídeo (requiere `mmproj-BF16.gguf` de ggml-org para la parte de visión).
- Capacidades de código y uso agéntico, según la tabla de muestreo recomendada por Qwen para "thinking (coding/agentic)".
- Decodificación especulativa mediante cabeza MTP integrada, con tasas de aceptación de 0,42 a 0,56 según cuantización.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local con contexto largo: el modelo puede mantener conversaciones de varios ficheros y razonar sobre repositorios completos gracias a su ventana de 1M tokens, con el modo thinking activado y sampling recomendado (temperature 1.0, top_p 0.95, top_k 20).
- Despliegue en estaciones de trabajo con memoria unificada: en equipos como AMD Strix Halo con 128 GB, la cuantización Q8_0 (57 GB) ofrece 41,7 t/s de decodificación con el engram en NVMe, adecuado para uso interactivo individual.
- Servicio de inferencia en servidores de 32-48 GB: las cuantizaciones Q3_K_M (28 GB) y Q5_K_M (39 GB) permiten servir el modelo en máquinas modestas manteniendo entre 45 y 46 t/s de decodificación, útil para prototipos y entornos de desarrollo.
- Procesamiento de documentos con imágenes: con el mmproj de visión, el modelo puede extraer información de capturas, diagramas o fotogramas de vídeo en pipelines de análisis documental.
- Agentes multi-paso: la cabeza MTP y el modo thinking con esfuerzo `high` o `xhigh` permiten cadenas de razonamiento y llamadas a herramientas en tareas agénticas, con decodificación especulativa que reduce la latencia.
- Investigación y evaluación de cuantizaciones: el repositorio incluye mediciones reproducibles de decode/prefill y tasas de aceptación MTP por cuantización, útil para estudiar el impacto de la cuantización en arquitecturas MoE híbridas con tablas engram.
- Generación de texto en entornos con restricciones de memoria: la carga perezosa del engram desde SSD permite ejecutar el modelo en máquinas de 32 GB aunque la tabla de embeddings supere esa cifra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia en AMD Strix Halo (Ryzen AI Max+ 395, 128 GB unificados, engram en NVMe, thinking mode, `--spec-draft-n-max 2`):

| Cuantización | Tamaño | Decode (t/s) | Prefill (t/s) | Aceptación MTP |
|---|---|---|---|---|
| Q3_K_M | 28 GB | 46,3 | 423 | 0,45 |
| Q4_K_M | 35 GB | 45,1 | 248-400 | 0,42 |
| Q5_K_M | 39 GB | 45,5 | 307 | 0,47 |
| Q6_K | 49 GB | 42,3 | 335 | 0,50 |
| Q8_0 | 57 GB | 41,7 | 370 | 0,56 |

El autor advierte que son cifras indicativas, no de laboratorio, y que el prefill varía con la longitud del prompt.

## Requisitos de hardware

- VRAM/RAM estimada: 28 GB (Q3_K_M), 35 GB (Q4_K_M), 39 GB (Q5_K_M), 49 GB (Q6_K) y 57 GB (Q8_0), asumiendo carga perezosa del engram desde SSD.
- GPU recomendadas: no se especifican modelos concretos; las mediciones se hicieron en AMD Strix Halo (Ryzen AI Max+ 395, 128 GB unificados). Para GPU discretas se requiere al menos la memoria indicada por cuantización.
- En GPU de consumo: Q3_K_M y Q4_K_M caben en equipos de 32 GB; Q5_K_M en 32-48 GB; Q6_K en 48 GB; Q8_0 en 64 GB. No se detalla compatibilidad con RTX 4090 u otras GPU de consumo concretas.
- Opciones de despliegue: llama.cpp (llama-server) desde master actual con soporte Qwen4 (PR ggml-org/llama.cpp#33626); visión mediante mmproj-BF16.gguf de ggml-org/Qwen4-35B-A3B-GGUF.
- Latencia y throughput: 41,7-46,3 t/s de decodificación y 248-423 t/s de prefill en Strix Halo; la decodificación apenas cae de Q3 a Q8, lo que indica que el modelo está limitado por ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este GGUF) | 35B (56,4B en safetensors) | ~3,8B | 1M | Apache-2.0 | GGUF Q3-Q8 en este repo |
| Qwen4-35B-A3B GGUF oficial | 35B | ~3,8B | 1M | Apache-2.0 | Q4_K_M, Q6_K, Q8_0 (con imatrix) |
| Qwen4-35B-A3B GGUF de ggml-org | 35B | ~3,8B | 1M | Apache-2.0 | GGUF con mmproj para visión |

La comparación con modelos de otros fabricantes no está disponible en la información proporcionada. La diferencia principal frente al release oficial es la cobertura de Q3_K_M y Q5_K_M y la protección BF16 explícita, a costa de carecer de imatrix.

## Limitaciones y advertencias

- Cuantizaciones sin imatrix: el autor advierte que quedarán ligeramente por detrás de releases calibrados al mismo tamaño, sobre todo en Q3.
- En Q3 y cuantizaciones menores, el autor recomienda `min_p 0.01` para evitar bucles de repetición.
- Requiere llama.cpp desde master con soporte Qwen4; versiones anteriores no cargarán el modelo.
- La tabla engram de ~20B parámetros debe gestionarse con `-ot per_layer_token_embd=CPU --lazy-mode on`; sin esa configuración se carga entera en RAM y puede superar la memoria disponible.
- La visión requiere descargar el mmproj por separado desde ggml-org; no está incluido en este repositorio.
- Las cifras de rendimiento son indicativas y medidas en un único hardware (Strix Halo), no de laboratorio.
- No se dispone de información sobre sesgos, tasas de alucinación ni cobertura idiomática.
- Licencia Apache-2.0 permite uso comercial, pero los pesos originales son © del equipo Qwen de Alibaba; este repositorio es una conversión independiente no afiliada a Qwen, ggml-org ni Unsloth.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hoodllm/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial con mmproj (visión): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
