# maternion/Groot-19B-A3B-NVFP4-GGUF

## Resumen

Groot-19B-A3B-NVFP4-GGUF es la conversión no oficial a formato GGUF del checkpoint multimodal Groot-19B-A3B-261023-NVFP4, desarrollado por GrootTeam. Se trata de un modelo de razonamiento con arquitectura Mixture of Experts (MoE) que cuenta con 19.000 millones de parámetros totales y activa aproximadamente 3.000 millones por token. El modelo parte de Qwen3.6-35B-A3B y fue post-entrenado con menos de 0,1 miles de millones de tokens de datos de código abierto. La conversión, realizada por el usuario maternion, preserva los pesos NVFP4 y FP8 originales sin recuantizar, lo que evita pérdida adicional de precisión.

La relevancia de esta ficha radica en que el GGUF permite ejecutar un modelo multimodal MoE de 19B en tarjetas de consumo: 12,66 GB de pesos del modelo de lenguaje caben en una GPU de 16 GB con contexto moderado, y el contexto completo de 256K es viable en una RTX 4090 o 3090 de 24 GB. Además, incorpora la cabeza MTP (multi-token prediction) fusionada en el mismo archivo, lo que habilita decodificación especulativa sin un archivo draft separado.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para cargas de razonamiento, uso de herramientas y tareas multimodales imagen-texto. La conversión requiere una build de llama.cpp igual o posterior a b12818 (commit a38695013), que añade soporte para escalas de cuantización FP8 y NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención completa y atención lineal (linear-attention), más torre de visión y cabeza MTP |
| Parametros totales | 18.985.738.749 (aproximadamente 19B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 256K tokens (completo); 128K en GPU de 16 GB según el autor |
| Tipos de cuantizacion | NVFP4 (expertos), F8_E4M3 (atención), BF16 (embeddings y torre de visión), F32 (escalas, normas y sesgos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal de 11,79 GiB / 12,66 GB y mmproj de 0,84 GiB / 903 MB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 19B parámetros totales y aproximadamente 3B activos por token. Combina capas de atención completa con capas de atención lineal (linear-attention), lo que reduce el coste computacional en contextos largos. La torre de visión quedó fuera de la configuración de cuantización y se mantiene en BF16, por lo que el proyector se distribuye como un mmproj BF16/F32 convencional. La cabeza MTP procedente de `mtp.safetensors` se fusiona en el mismo GGUF como bloque 40, con `nextn_predict_layers = 1`, de modo que un único archivo contiene tanto el modelo como la cabeza draft para decodificación especulativa.

El entrenamiento parte de Qwen3.6-35B-A3B y se realiza un post-entrenamiento con menos de 0,1 miles de millones de tokens de datos de código abierto. No se especifican en la información disponible detalles sobre RLHF, DPO ni la composición exacta del dataset. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` en modo `--outtype auto`, preservando los 241 tensores NVFP4, los 130 tensores F8_E4M3 y 371 escalas, verificados con `GGUFReader`.

## Capacidades

- Generación de texto y razonamiento complejo, con respuestas más cortas que las de Qwen3.6-35B-A3B y Gemma-4-26B-A4B según el autor.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text) mediante la torre de visión en BF16 y el proyector correspondiente.
- Razonamiento multi-paso y cargas de uso de herramientas (tool-using workloads), según la model card original.
- Decodificación especulativa mediante la cabeza MTP integrada en el mismo archivo GGUF.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): la model card no detalla etiquetas específicas; no disponible.

## Casos de uso

- Asistente multimodal en local: con `llama-mtmd-cli` y el mmproj, el modelo puede describir imágenes y responder preguntas sobre ellas en una GPU de 16 GB, lo que resulta adecuado para prototipos de visión por computador sin depender de la nube.
- Razonamiento y resolución de problemas en estaciones de trabajo: los 256K tokens de contexto permiten analizar documentos extensos o bases de código completas en una RTX 4090 o 3090 de 24 GB.
- Agentes con uso de herramientas: el modelo está orientado a cargas tool-using, por lo que puede integrarse en pipelines que requieran llamadas a funciones y razonamiento multi-paso con presupuestos de tokens ajustados.
- Generación de código asistida: al estar post-entrenado desde Qwen3.6-35B-A3B, hereda capacidades de código y puede desplegarse en CI/CD mediante llama.cpp con backend CUDA o ROCm.
- Despliegue en hardware de consumo: con 12,66 GB de pesos, cabe en tarjetas de 16 GB (por ejemplo, RTX 4060 Ti) con contexto de 128K, lo que facilita entornos de desarrollo y demos.
- Inferencia en equipos de memoria unificada: el autor indica que funciona con 256K en máquinas de 128 GB de memoria unificada como NVIDIA DGX Spark, portátiles RTX Spark, mini PC AMD Strix Halo y Mac M5 Max.
- Decodificación especulativa en producción: la cabeza MTP fusionada permite acelerar la generación sin gestionar un archivo draft independiente, útil en servicios de inferencia con llama.cpp.

## Benchmarks y rendimiento

El autor afirma que Groot-19B-A3B-261023 supera a Qwen3.6-35B-A3B y Gemma-4-26B-A4B en una media no ponderada de 16 benchmarks, y que usa un 45,7% menos de parámetros totales que Qwen3.6-35B-A3B y un 26,9% menos que Gemma-4-26B-A4B. Sin embargo, no se proporcionan los valores numéricos por benchmark en la información disponible.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,66 GB para los pesos del modelo de lenguaje; 903 MB adicionales para el mmproj de visión.
- GPU recomendadas: RTX 5090 para contexto completo de 256K en FP8/NVFP4; RTX 4090 o 3090 (24 GB) para 256K en GGUF; RTX 4060 Ti (16 GB) para 128K.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con contexto moderado y en 24 GB con contexto completo.
- Memoria unificada: 256K en máquinas de 128 GB (NVIDIA DGX Spark, GB10, RTX Spark, AMD Strix Halo, Mac M5 Max).
- Opciones de despliegue: llama.cpp (build b12818 o posterior), con `llama-mtmd-cli` para multimodal y `llama-cli` para texto. Backends soportados: CPU, CUDA/HIP (ROCm), Metal y Vulkan. Vulkan requiere la PR #29791 (commit 779b413a6) para FP8 y matmul con escalas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Groot-19B-A3B | 19B | ~3B | 256K | Apache 2.0 | BF16, FP8, NVFP4, GGUF |
| Qwen3.6-35B-A3B | 35B | ~3B | 64K en RTX 5090 según el autor | no disponible | no disponible |
| Gemma-4-26B-A4B | 26B | ~4B | no disponible | no disponible | no disponible |

Según el autor, Groot usa un 45,7% menos de parámetros totales que Qwen3.6-35B-A3B y un 26,9% menos que Gemma-4-26B-A4B, y obtiene una media superior en 16 benchmarks. Los datos numéricos por benchmark no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por GrootTeam; la model card original se reproduce en el repositorio.
- Requiere llama.cpp b12818 o posterior (commit a38695013); builds anteriores rechazan los tipos o cargan sin las escalas.
- El contexto completo de 256K necesita más memoria que los pesos solos; en GPU de 16 GB el contexto práctico baja a 128K.
- El modelo fue post-entrenado con menos de 0,1B tokens, lo que puede limitar la cobertura de dominios especializados.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de idiomas distintos del inglés.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de los componentes base (Qwen3.6) y de la torre de visión.
- En esta build de llama.cpp no existe `-no-cnv`; debe usarse `-st` o `--single-turn` para una sola interacción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maternion/Groot-19B-A3B-NVFP4-GGUF
- Modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023-NVFP4
- Licencia del modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023-NVFP4/blob/main/LICENSE
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de soporte NVFP4/FP8: https://github.com/ggml-org/llama.cpp/commit/a38695013
- PR de soporte de escalas FP8 y NVFP4: https://github.com/ggml-org/llama.cpp/pull/28898
- PR de soporte Vulkan FP8: https://github.com/ggml-org/llama.cpp/pull/29791
- Commit Vulkan FP8: https://github.com/ggml-org/llama.cpp/commit/779b413a6
