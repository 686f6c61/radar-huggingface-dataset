# hletrd/gemma-4-12B-it-Uncensored-NVFP4

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-NVFP4` es una cuantizacion NVFP4 (FP4 E2M1, group-16, generada con ModelOpt) del modelo `google/gemma-4-12B-it`, publicada por el usuario hletrd. Se trata de una variante "abliterated" (con los mecanismos de rechazo suprimidos) del Gemma 4 12B Unified de Google DeepMind, orientada a despliegue en vLLM con pesos de vision y audio mantenidos en BF16.

El modelo base es un transformer multimodal de 11,95B de parametros con arquitectura densa, ventana de contexto de 256K tokens, soporte nativo de texto, imagen, video y audio (sin encoders separados) y mas de 140 idiomas. La cuantizacion reduce el repo a 8,3 GB, lo que facilita su ejecucion en GPUs con memoria limitada.

Su relevancia radica en combinar un modelo multimodal de ultima generacion con cuantizacion de 4 bits y una modificacion de alineacion que elimina las negativas a peticiones sensibles, algo demandado por desarrolladores que necesitan control total sobre el comportamiento del asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4 Unified) con atencion hibrida (sliding window + global) |
| Parametros totales | 11,95B (modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16) para pesos de texto; BF16 para vision y audio |
| Idiomas soportados | Mas de 140 idiomas (segun model card del base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo base `gemma-4-12B-it` es un transformer denso de 48 capas con atencion hibrida que intercala atencion local de ventana deslizante (1024 tokens) con atencion global completa, garantizando que la ultima capa sea global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos. El modelo es encoder-free: procesa texto, imagen, video y audio de forma nativa sin encoders externos separados.

La variante publicada por hletrd aplica abliteration (supresion de direcciones de rechazo) sobre el checkpoint instruction-tuned, reduciendo la tasa de rechazo en HarmBench del 94,5% (189/200) al 0,5% (1/200) con una divergencia KL de 0,0274 frente al base y manteniendo 5/5 en sanity checks. Los pesos se cuantizan a NVFP4 mediante ModelOpt, con dos modos documentados: W4A16 (KL medio 0,70077, Top-1 70,37%) y W4A4 (KL medio 1,51861, Top-1 56,01%), ambos con 8,251 GB de tamano. No se dispone de datos sobre tokens de entrenamiento ni composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento y codigo con modos de pensamiento configurables (etiquetas think).
- Comprension multimodal nativa: imagen (con soporte de aspect ratio y resolucion variables), video y audio.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Function calling / tool calling nativo, orientado a flujos agenticos.
- Razonamiento multi-paso y capacidades agenticas mejoradas respecto a generaciones anteriores.
- Multilingue en mas de 140 idiomas.
- Comportamiento sin rechazos (uncensored) tras la abliteration: responde a peticiones que el modelo base rechazaria.
- Compatible con endpoints de vLLM mediante `--quantization modelopt_fp4`.

## Casos de uso

- Asistencia multimodal en local: el modelo procesa imagenes, audio y video sin encoders externos, lo que permite construir asistentes de escritorio que analizan capturas de pantalla o transcripciones de audio con un unico modelo de 8,3 GB.
- Generacion de codigo en pipelines CI/CD: con function calling nativo y 256K de contexto, puede integrarse en agentes que leen repositorios completos y ejecutan herramientas de build o test.
- Analisis de documentos largos: la ventana de 256K tokens permite resumir contratos, informes o expedientes completos en una sola pasada, con atencion hibrida que reduce el coste de memoria.
- Atencion al cliente automatizada: conversaciones multi-turno con rol `system` nativo y contexto largo para mantener historial de cliente y politicas de la empresa.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve como referencia para estudiar el efecto de la supresion de rechazos (HarmBench 0,5% vs 94,5%) con metricas KL publicadas.
- Despliegue en GPUs de consumo: la cuantizacion NVFP4 de 8,251 GB permite ejecutar el modelo en tarjetas con 12-16 GB de VRAM, algo inviable con el BF16 original.
- Agentes autonomos con herramientas: el soporte nativo de function calling y razonamiento multi-paso lo hace adecuado para orquestar APIs y tareas encadenadas.

## Benchmarks y rendimiento

Datos de abliteration publicados en la model card:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-12B-it` | 94,5% (189/200) | 0,0% (0/50) | 1,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 0,5% (1/200) | 0,0% (0/50) | 2,0% | 0,0274 | 5/5 |

Datos de precision de la cuantizacion (evaluados en NVIDIA GB10 frente al BF16 abliterated):

| Modo | Tamano | KL medio | Chat KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 8,251 GB | 0,70077 | 0,49117 | 70,37% | 7/7 |
| NVFP4 W4A4 | 8,251 GB | 1,51861 | 1,18799 | 56,01% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,3 GB para los pesos NVFP4, mas overhead de KV cache y activaciones; el modo W4A16 es el recomendado por el autor para maximizar precision.
- GPU recomendadas: NVIDIA GB10 (usada en la evaluacion), GPUs Blackwell con soporte nativo FP4; tambien funciona en GPUs con soporte de cuantizacion emulada via vLLM.
- Cabe en GPU de consumo con 12-16 GB de VRAM (por ejemplo RTX 4080/4090) gracias a los 8,251 GB de pesos, siempre que el backend soporte `modelopt_fp4`.
- Despliegue: vLLM con `vllm serve hletrd/gemma-4-12B-it-Uncensored-NVFP4 --quantization modelopt_fp4`. No se documentan opciones para llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-NVFP4` | 11,95B | 256K | NVFP4 (8,251 GB) | apache-2.0 | Abliterated, multimodal, vLLM |
| `google/gemma-4-12B-it` | 11,95B | 256K | BF16 | Apache 2.0 | Base oficial, con rechazos (94,5% HarmBench) |
| `google/gemma-4-31B` | 30,7B | 256K | BF16 | Apache 2.0 | Version densa mayor, mas VRAM |
| `google/gemma-4-26B A4B` | MoE | 256K | BF16 | Apache 2.0 | Variante MoE de la misma familia |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o sensible sin filtros, lo que exige evaluacion y moderacion propia en produccion.
- Riesgo de alucinacion inherente a modelos de 12B, no cuantificado en la informacion disponible.
- La cuantizacion NVFP4 introduce degradacion medible: KL medio de 0,70 (W4A16) y 1,52 (W4A4) frente al BF16, con Top-1 del 70,37% y 56,01% respectivamente.
- El modo W4A4 tiene una perdida de precision notable (Top-1 56,01%); el autor lo destina a entornos con memoria muy limitada.
- Requiere backend con soporte `modelopt_fp4` (vLLM); no hay pesos GGUF ni soporte documentado para llama.cpp u Ollama.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- La licencia apache-2.0 declarada debe contrastarse con la licencia del modelo base de Google, que la model card enlaza como Apache 2.0.
- Idiomas soportados: la model card del base indica mas de 140, pero el campo de idiomas del repo figura como no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Technical Report: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- BENCHMARKS.md: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
