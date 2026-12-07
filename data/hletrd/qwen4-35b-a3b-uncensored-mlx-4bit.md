# hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros nominales (55.518.000.128 parámetros reales en los pesos safetensors) y aproximadamente 3.000 millones de parámetros activos por token, según indica el sufijo A3B. Esta versión concreta ha sido sometida a un proceso de "abliteration" (ortogonalización direccional por SVD de rango 3 sobre las capas 14 a 39) para eliminar los comportamientos de rechazo, y posteriormente cuantizada a 4 bits para su ejecución en Apple Silicon mediante la librería MLX.

El interés de esta ficha reside en dos factores. Por un lado, es una de las primeras cuantizaciones MLX publicadas de un modelo de la familia Qwen4, lo que permite ejecutar un MoE de 35B en hardware Apple con un peso de repositorio de 34,4 GB. Por otro, el autor documenta con métricas reproducibles el efecto de la abliteración (reducción del rechazo en HarmBench del 97,5 % al 7,5 %) y la degradación introducida por la cuantización (KL medio de 0,057959 frente a la referencia BF16 en WikiText-2, con un 90,33 % de acuerdo top-1).

La licencia declarada es Apache 2.0, heredada del modelo base, y el repositorio incluye tokenizador estándar y plantilla de chat, por lo que no requiere `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Qwen4; incluye codificador de visión y tabla PLE de n-gramas de 20B según la model card |
| Parametros totales | 55.518.000.128 (dato real de safetensors); nominal 35B con ~3B activos |
| Parametros activos | ~3.000 millones (sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el autor referencia una versión BF16 GGUF como base de comparación |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); repositorio de 34,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35.000 millones de parámetros nominales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La model card menciona explícitamente la presencia de un codificador de visión y de una tabla PLE (probablemente "parametric language embedding" o n-gram embedding) de 20B parámetros, lo que sugiere una arquitectura híbrida con componentes multimodales y de embedding adicionales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

Sobre esta base, el autor aplica una abliteración mediante ortogonalización direccional por SVD de rango 3, limitada a las capas 14 a 39. Quedan intactas las embeddings, las capas 0 a 13, la tabla PLE de 20B y el codificador de visión. El efecto medido sobre 200 prompts de HarmBench y 200 prompts inocuos de Alpaca es una caída del rechazo del 97,5 % al 7,5 % en HarmBench, del 0,5 % al 0,0 % en prompts seguros y del 96,7 % al 8,3 % en modo thinking. Posteriormente se cuantiza a 4 bits en MLX, con una divergencia KL media de 0,057959 y un acuerdo top-1 del 90,33 % frente a la referencia BF16 en WikiText-2 (80 chunks, contexto de 512), y de 0,076301 / 91,23 % en el conjunto held-out de 40 chunks.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento en modo thinking: la model card distingue métricas de rechazo específicas para el modo thinking, lo que confirma su existencia.
- Procesamiento multimodal: el modelo base incluye codificador de visión, aunque el autor indica que no lo modifica en la abliteración; no se detalla el alcance exacto de las capacidades visuales en esta cuantización.
- Capacidades multilingües: no documentadas en la información disponible.
- Tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo thinking es compatible con este uso.
- Ejecución local en Apple Silicon mediante `mlx-lm`, con una única dependencia y comando de generación.
- Alineación reducida (uncensored/abliterated): responde a prompts que el modelo base rechazaría.

## Casos de uso

- Investigación sobre alineación y seguridad: el par de métricas HarmBench/Alpaca permite estudiar empíricamente el efecto de la abliteración sobre la tasa de rechazo, comparando directamente con el modelo base.
- Evaluación de cuantización en Apple Silicon: el repositorio incluye KL y acuerdo top-1 frente a la referencia BF16, lo que lo convierte en un banco de pruebas para medir la pérdida de calidad de MLX 4-bit en un MoE de 35B.
- Inferencia local en Mac con memoria unificada: con 34,4 GB de pesos, cabe en equipos con 48 GB o 64 GB de memoria unificada (M2 Max, M3 Max, M4 Max, M2/M3 Ultra) y permite generar texto sin conexión.
- Generación creativa sin restricciones de contenido: escritura de ficción, guiones o narrativa que requiera temáticas que el modelo base rechazaría por defecto.
- Prototipado de asistentes conversacionales: la plantilla de chat y el formato MLX permiten integrarlo en aplicaciones locales con `mlx-lm` sin infraestructura de servidor.
- Experimentación con modelos MoE de gran tamaño en hardware de consumo: sirve para estudiar el comportamiento de un MoE 35B/A3B en entornos sin GPU dedicada, comparando latencia y calidad frente a cuantizaciones GGUF.
- Análisis de robustez frente a jailbreaks: al tener el rechazo reducido al 7,5 %, es útil como caso extremo en estudios de filtrado y moderación.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son métricas de fidelidad de cuantización y de abliteración, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| HarmBench refusal (modelo base) | 97,5 % |
| HarmBench refusal (abliterated) | 7,5 % |
| Safe prompt refusal (base) | 0,5 % |
| Safe prompt refusal (abliterated) | 0,0 % |
| Thinking refusal (base) | 96,7 % |
| Thinking refusal (abliterated) | 8,3 % |
| WikiText-2 KL (MLX 4-bit vs BF16) | 0,057959 |
| WikiText-2 top-1 agreement | 90,33 % |
| Held-out KL | 0,076301 |
| Held-out top-1 agreement | 91,23 % |
| Tamano del checkpoint | 34,34 GB |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 34,34 GB; se recomienda al menos 40-48 GB de memoria unificada para dejar margen a la caché KV y al contexto.
- GPU Apple Silicon recomendadas: M2 Max o M3 Max con 48 GB o más; M2 Ultra y M3 Ultra con 64-192 GB para contextos largos o ejecución concurrente.
- No es compatible con GPUs NVIDIA o AMD: el formato MLX está diseñado exclusivamente para Apple Silicon.
- Cabe en GPU de consumo Apple (Mac Studio, MacBook Pro de gama alta), no en GPUs de consumo NVIDIA de 24 GB por el formato y el tamaño.
- Despliegue: `mlx-lm` (versión del PR 2140 o superior), con el comando `mlx_lm.generate`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit | 55,5B totales / ~3B activos | no disponible | MLX 4-bit | Apache 2.0 | Abliterated, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / ~3B activos | no disponible | safetensors BF16 | Apache 2.0 | Modelo original con alineación completa |
| Referencia BF16 GGUF abliterated | no disponible | no disponible | GGUF BF16 | Apache 2.0 | Usada por el autor como referencia de KL |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento entre estas variantes; la comparación disponible se limita a la tasa de rechazo y a la fidelidad de cuantización.

## Limitaciones y advertencias

- La abliteración elimina deliberadamente los mecanismos de rechazo: el modelo responderá a solicitudes dañinas, lo que lo hace inadecuado para aplicaciones de cara al público sin capas de moderación externas.
- Riesgo elevado de generar contenido tóxico, ilegal o inseguro; el autor documenta un 7,5 % de rechazo residual en HarmBench, no una garantía de seguridad.
- La cuantización 4-bit introduce una divergencia KL media de 0,057959 y un 9,67 % de desacuerdo top-1 frente a BF16, lo que puede degradar tareas sensibles a la precisión (código, matemáticas).
- Solo funciona en Apple Silicon con `mlx-lm`; no hay soporte para CUDA, ROCm ni CPU x86 convencional.
- El contexto máximo no está documentado en la información disponible; debe consultarse la model card del modelo base.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterated puede incumplir políticas de plataformas o normativas sectoriales; la responsabilidad recae en el desplegador.
- El repositorio tiene pocas descargas (391) y un solo like, por lo que la validación comunitaria es escasa.
- No se han publicado benchmarks de capacidad, por lo que no es posible confirmar que la abliteración no haya degradado el rendimiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- PR de mlx-lm referenciado: https://github.com/ml-explore/mlx-lm/pull/2140
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/LICENSE
