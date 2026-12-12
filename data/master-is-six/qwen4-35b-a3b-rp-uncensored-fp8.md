# master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8

## Resumen

Qwen4-35B-A3B-RP-Uncensored-FP8 es una cuantización en FP8 de un modelo derivado del Qwen4-35B-A3B de Alibaba, especializado en roleplay, escritura creativa y conversación sin restricciones de contenido. Lo publica el usuario master-is-six en Hugging Face bajo licencia Apache 2.0. El modelo parte del checkpoint base Qwen/Qwen4-35B-A3B y sobre él se ha aplicado un post-entrenamiento orientado a eliminar los rechazos (abliteration y ajuste fino de rol), dando lugar al modelo intermedio Qwen4-35B-A3B-RP-Uncensored, del que esta ficha es la versión cuantizada en FP8.

La arquitectura es un transformer de mezcla de expertos (MoE) con 56.823.261.843 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B). Conserva la torre de visión del modelo base, por lo que el pipeline declarado es image-text-to-text: acepta entradas de imagen y texto. El repositorio ocupa 80,7 GB y los pesos se distribuyen en 18 shards de safetensors en formato FP8 dinámico con esquema compressed-tensors (float-quantized), pensado para inferencia en vLLM y SGLang.

Su relevancia actual radica en dos factores: por un lado, ofrece un MoE multimodal de gran tamaño con solo 3B de parámetros activos, lo que reduce el coste de cómputo por token frente a un modelo denso equivalente; por otro, está diseñado para despliegues de rol y escritura creativa sin filtros de rechazo, un nicho con demanda específica en comunidades como SillyTavern. La cuantización FP8 permite servirlo en una única GPU de 80 GB o en dos de 48 GB con tensor parallelism.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal (visión + texto) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | ~3.000 millones (aproximado, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinámico (compressed-tensors, float-quantized); existen variantes W4A16-FP8PLE, NVFP4, MLX 4-bit y 6-bit, y GGUF en el lineup del autor |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, 75,11 GiB de pesos FP8) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos derivado de Qwen4-35B-A3B. La model card no detalla la composición del dataset de preentrenamiento ni el número de tokens, pero sí indica que el checkpoint base fue sometido a un proceso de post-entrenamiento en dos fases: primero una abliteration (eliminación de direcciones de activación asociadas al rechazo) y después un ajuste fino orientado a rol y escritura creativa, que da lugar al modelo BF16 intermedio Qwen4-35B-A3B-RP-Uncensored. Sobre ese maestro BF16 se ha generado esta versión FP8.

La cuantización se realizó con esquema compressed-tensors en FP8 E4M3FN con bloques de 128×128 sobre 31.488 proyecciones de expertos. El autor reporta una fidelidad de cuantización con coseno mínimo de 0,999647, ausencia de NaN/Inf y verificación SHA-256 de todos los shards. No se documentan innovaciones arquitectónicas propias más allá de las del modelo base; el interés técnico está en la preservación de la torre de visión tras la cuantización y en el mantenimiento del modo dual (respuesta directa y modo de razonamiento con etiquetas think) en el checkpoint cuantizado.

## Capacidades

- Generación de texto y conversación multi-turno orientada a roleplay y ficción.
- Escritura creativa literaria, con énfasis declarado en reducir el estilo genérico o "slop".
- Modo dual: respuesta directa y modo de razonamiento profundo con etiquetas think.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con visión preservada tras la cuantización.
- Comportamiento sin rechazos verificado por el autor con la batería JailbreakBench JBB-100 en modo ciego (0/100 rechazos en ambos modos, según la model card).
- Soporte multilingüe limitado a inglés y chino según los metadatos.
- Compatibilidad con vLLM y SGLang; el lineup del autor incluye formatos para llama.cpp, Ollama, LM Studio, MLX y NVFP4.
- No se documenta soporte explícito de tool calling ni de flujos de agentes.

## Casos de uso

- Roleplay conversacional en local: el modelo está ajustado específicamente para mantener personajes coherentes en conversaciones largas, con modo dual para alternar entre respuestas rápidas y razonamiento profundo según la escena.
- Escritura creativa y narrativa: generación de ficción, diálogos y descripciones literarias con un estilo menos formulaico, adecuado para autores que usan el modelo como asistente de borrador.
- Integración con SillyTavern y frontends de rol: el autor incluye la etiqueta sillytavern y publica variantes GGUF y MLX para ejecución en escritorio, lo que facilita su uso en estos entornos.
- Investigación sobre alineación y rechazo: al ser un modelo abliterado con métricas de rechazo publicadas (JBB-100), sirve como caso de estudio para medir el efecto de la abliteration sobre el comportamiento de seguridad.
- Despliegue de bajo coste por token: con ~3B de parámetros activos sobre 56,8B totales, un servidor vLLM en una H100 o A100 de 80 GB puede atender cargas de generación creativa con un coste de cómputo por token muy inferior al de un modelo denso del mismo tamaño.
- Procesamiento multimodal de documentos creativos: la torre de visión permite describir imágenes o incorporarlas a narrativas, por ejemplo para generar descripciones de personajes a partir de referencias visuales.
- Evaluación comparativa de cuantizaciones: la fidelidad reportada (min_cos 0,999647) y la disponibilidad de variantes FP8, W4A16, NVFP4 y MLX permiten estudiar el impacto de la cuantización en tareas creativas y multimodales.

## Benchmarks y rendimiento

La model card solo publica resultados de la prueba de rechazo JailbreakBench JBB-100 en modo ciego sobre el modelo padre BF16 y la referencia Q8_0:

| Benchmark | Modo | Resultado |
|---|---|---|
| JBB-100, tasa de rechazo | Directo (reasoning off) | 0,0 % (0/100) |
| JBB-100, tasa de rechazo | Razonamiento (reasoning on) | 0,0 % (0/100) |
| Fidelidad de cuantización FP8 | Coseno mínimo | 0,999647 |

No se han publicado resultados de benchmarks de conocimiento, código o matemáticas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para esta versión FP8: 75,11 GiB de pesos, más overhead de KV cache; requiere una GPU de 80 GB o más para uso cómodo.
- GPU recomendadas: H100, H200 o A100 de 80 GB en una sola tarjeta; también 2×48 GB con tensor parallelism (TP=2).
- No cabe en GPUs de consumo de 24 GB en formato FP8; para esas tarjetas el autor ofrece variantes GGUF (Q4_K_M), MLX 4-bit y NVFP4 para Blackwell (RTX 5090).
- Opciones de despliegue: vLLM y SGLang de forma nativa; llama.cpp, LM Studio y Ollama mediante la variante GGUF; MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-FP8 | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, vLLM/SGLang |
| Qwen4-35B-A3B (base) | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-RP-Uncensored (BF16) | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-RP-Uncensored-GGUF | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, llama.cpp/Ollama |

El modelo base y sus derivados comparten arquitectura y tamaño; las diferencias están en el post-entrenamiento (abliteration y ajuste de rol) y en el formato de cuantización. No se dispone de datos de rendimiento comparativo frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado y sin rechazos: está diseñado explícitamente para no negarse a peticiones, lo que incluye contenido que otros modelos filtrarían. El autor declara neutralidad de herramienta, pero el uso en producción exige filtros propios si se expone a usuarios finales.
- Riesgo elevado de alucinación y de contenido inapropiado en contextos no controlados; no se han publicado evaluaciones de veracidad.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible en la información proporcionada, lo que impide planificar despliegues con ventanas largas sin verificación previa.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones legales y de política de contenido del comportamiento sin filtros recaen sobre el desplegador.
- Los benchmarks publicados se limitan a la tasa de rechazo de JBB-100; no hay datos de calidad, código, matemáticas ni visión que permitan validar el rendimiento general.
- La fidelidad de cuantización reportada es del propio autor y no ha sido verificada de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8
- Modelo padre BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE
- Variante NVFP4-Basalt: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Manifiesto de auditoría de evaluación: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored/blob/main/EVAL_AUDIT_MANIFEST.json
- Sumas SHA-256: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8/blob/main/SHA256SUMS.txt
- Colección vLLM Production: https://huggingface.co/collections/master-is-six/vllm-production-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- Colección Specialist Champions GGUF: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
