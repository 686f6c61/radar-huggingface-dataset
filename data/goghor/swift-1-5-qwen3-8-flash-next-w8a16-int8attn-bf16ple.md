# Goghor/Swift-1.5-Qwen3.8-Flash-Next-W8A16-INT8Attn-BF16PLE

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-W8A16-INT8Attn-BF16PLE es una requantización ligera del modelo ukisai/Swift-1.5-Qwen3.8-Flash-Next-W4A16-AutoRound, publicada por el usuario Goghor. Se trata de un derivado de la familia Qwen3.8-Flash-Next (arquitectura QFN, variante Flash-Next) con pipeline image-text-to-text, es decir, un modelo multimodal que acepta imagen y texto como entrada y genera texto. El autor lo describe como una versión servida sobre tres GPU CMP 170 HX, con expertos MoE cuantizados a W8A16, atención en INT8 y componentes PLE en BF16.

La relevancia de esta ficha es doble. Por un lado, documenta una receta de cuantización mixta concreta (Auto-Round W8A16 con 200 iteraciones para los expertos MoE, INT8 para la atención y BF16 para el PLE) sobre un modelo base ya cuantizado en W4A16. Por otro, aporta mediciones de rendimiento reales en hardware poco habitual (tres CMP 170 HX con VRAM desbloqueada a 64 GB cada una), lo que resulta útil para quien evalúe despliegues con paralelismo de pipeline en vLLM.

El modelo tiene 86.351.247.891 parámetros totales según los safetensors del repositorio, con un tamaño de repo de 235,7 GB. La información pública disponible no detalla la longitud de contexto nativa del modelo base, el número de parámetros activos ni la composición del dataset de entrenamiento; la model card solo reporta el contexto de servicio configurado (262.144 tokens) y métricas de throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Qwen3.8-Flash-Next, arquitectura QFN), con atención INT8 y PLE en BF16 |
| Parametros totales | 86.351.247.891 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como contexto nativo; la model card reporta 262.144 tokens de contexto en la configuración de servicio medida |
| Tipos de cuantizacion | W8A16 en expertos MoE (Auto-Round, 200 iteraciones), INT8 en atención, BF16 en PLE |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como other) |
| Formato de pesos | safetensors (librería vLLM) |
| Pipeline | image-text-to-text |
| Modelo base | ukisai/Swift-1.5-Qwen3.8-Flash-Next-W4A16-AutoRound |
| Descargas / likes | 52 / 0 |
| Fecha de creación | 2026-11-24 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) multimodal de la familia Qwen3.8-Flash-Next, identificada en las etiquetas como QFN. El autor no documenta la arquitectura interna más allá de la receta de cuantización: expertos MoE en W8A16 mediante Auto-Round con 200 iteraciones, atención cuantizada a INT8 y el componente PLE (probablemente positional/language embedding, aunque la model card no lo expande) mantenido en BF16. El modelo incorpora MTP (multi-token prediction) como mecanismo de decodificación especulativa, con 3 tokens especulativos configurados en vLLM.

No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base pasó por RLHF, DPO u otras etapas de alineamiento. Tampoco se detalla la innovación arquitectónica concreta de la variante Flash-Next más allá del nombre. Lo que sí está documentado es el proceso de cuantización: se parte de un W4A16 Auto-Round y se re-cuantiza a W8A16, lo que implica una mayor precisión en los pesos a costa de mayor huella de memoria (235,7 GB de repo frente a lo que ocuparía el W4A16 original).

## Capacidades

- Generación de texto conversacional multimodal: el pipeline image-text-to-text indica entrada de imagen y texto con salida de texto.
- Razonamiento con modo thinking: la configuración medida usa `"enable_thinking": true` y `"reasoning_effort": "xhigh"`, lo que sugiere soporte de etiquetas think y control del esfuerzo de razonamiento.
- Decodificación especulativa mediante MTP con 3 tokens borrador, con una tasa de aceptación medida del 80,4 % en tráfico de chat real.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el contexto largo de servicio lo permiten en principio.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales: cuantización mixta W8A16 + INT8 attention + BF16 PLE, pensada para despliegue en vLLM con paralelismo de pipeline.

## Casos de uso

- Servicio de chat multimodal en producción: el modelo acepta imagen y texto, y la configuración medida soporta 8 secuencias concurrentes con 262.144 tokens de contexto y un pool de KV de 1.266.538 tokens, lo que permite conversaciones multi-turno con historial largo e imágenes intercaladas.
- Asistencia sobre documentos escaneados: al combinar entrada de imagen con contexto de 262.144 tokens, puede procesar lotes de páginas o capturas y responder preguntas sobre ellas en una sola ventana.
- Despliegue en clústeres de GPU de gama antigua: las mediciones sobre 3× CMP 170 HX con VRAM desbloqueada a 64 GB demuestran que el modelo es viable en hardware no convencional mediante PP=3 en vLLM, útil para laboratorios con presupuesto limitado.
- Razonamiento extendido con esfuerzo configurable: el parámetro `reasoning_effort: xhigh` permite usarlo en tareas de análisis que requieren cadenas de razonamiento largas, aceptando mayor latencia a cambio de profundidad.
- Evaluación de recetas de cuantización: sirve como referencia para estudiar el impacto de pasar de W4A16 a W8A16 con atención INT8 y PLE en BF16 sobre un mismo modelo base, comparando precisión y throughput.
- Benchmarking de decodificación especulativa: con MTP de 3 tokens y una aceptación del 80,4 %, es un caso práctico para medir el rendimiento de speculative decoding en vLLM con tráfico conversacional real.
- Prototipado de pipelines image-text-to-text en vLLM: la librería declarada es vLLM, y la configuración documentada (`--max-num-seqs 8`, `--max-num-batched-tokens 2048`, `--gpu-memory-utilization 0.96`) sirve como plantilla de arranque.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Sí aporta mediciones de throughput y latencia del despliegue en 3× CMP 170 HX con vLLM 0.33.0rc1 y llama-benchy 0.4.1:

| Metrica | Resultado |
|---|---|
| Pool de KV | 1.266.538 tokens (contexto 262.144), concurrencia 4,83x |
| Prefill pp32768, 1 stream | 8.178 ± 38 tok/s (TTFT 4.009 ms) |
| Prefill pp32768, 8 streams | 8.031 ± 385 tok/s total, 2.611 por stream (TTFT 18.393 ms) |
| Decode prosa, 1 stream (prompt corto) | 133,9 ± 6,2 tok/s (pico 174,3 ± 18,2) |
| Decode prosa, 8 streams | 481,8 ± 10,9 tok/s total, 68,7 ± 7,3 por stream (pico 613,3) |
| Aceptación MTP (chat real) | 80,4 % de tokens borrador aceptados, longitud media de aceptación 3,41 |

El autor advierte que las pruebas son solo de prosa, sin benchmark de código, por lo que MTP podría no activarse durante la decodificación en esos casos. No se midieron prefill en frío a 10K, 50K ni 100K, solo pp32768, ni decodificación de código.

## Requisitos de hardware

- VRAM estimada: el repo pesa 235,7 GB en safetensors; en la configuración medida se usan 3 GPU con 64 GB cada una (192 GB totales) con `--gpu-memory-utilization 0.96`, es decir, unos 184 GB efectivos para pesos, KV cache y overhead.
- GPU recomendadas: el autor lo sirve en 3× NVIDIA CMP 170 HX con VRAM desbloqueada a 64 GB cada una, a PCIe Gen2 x4 y limitadas a 180 W. Por tamaño, también requeriría múltiples A100 80 GB o H100 80 GB en PP o TP.
- ¿Cabe en consumer GPU? No en una sola. Con 86.351 millones de parámetros y 235,7 GB de pesos, no cabe en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta de consumo; haría falta un despliegue multi-GPU o una cuantización más agresiva (el W4A16 del que deriva).
- Opciones de despliegue: vLLM es la librería declarada y la única con configuración documentada (PP=3, MTP con 3 tokens especulativos, `--max-num-seqs 8`, `--max-num-batched-tokens 2048`, `--gpu-memory-utilization 0.96`). No se documentan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: TTFT de 4.009 ms con un stream a pp32768 y de 18.393 ms con 8 streams; decodificación de 133,9 tok/s en un stream y 481,8 tok/s agregados con 8 streams en prosa.
- Entorno medido: Intel Xeon Gold 6138 a 2,00 GHz, 188 GB DDR4 2400 MT/s, SSD NVMe Samsung de 2 TB.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next-W8A16-INT8Attn-BF16PLE (este) | 86.351.247.891 | 262.144 en servicio (nativo no disponible) | W8A16 MoE + INT8 attention + BF16 PLE | swift-open-license-1.0 | Hugging Face, 52 descargas |
| ukisai/Swift-1.5-Qwen3.8-Flash-Next-W4A16-AutoRound (base) | no disponible | no disponible | W4A16 Auto-Round | no disponible | Hugging Face |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (original) | no disponible | no disponible | BF16 presumiblemente | no disponible | Hugging Face |

No se dispone de datos de benchmarks de calidad para ninguno de los tres, por lo que la comparación se limita a la receta de cuantización y al linaje. No se han identificado en la información proporcionada otros modelos de la misma categoría con los que comparar parámetros, contexto y rendimiento de forma rigurosa.

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados: no se puede afirmar nada sobre MMLU, HumanEval, GSM8K ni tareas multimodales; las únicas métricas son de throughput y latencia.
- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluación de seguridad.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingüe sin evaluación.
- Contexto nativo no disponible: los 262.144 tokens son la configuración de servicio medida, no necesariamente el máximo del modelo base.
- Licencia swift-open-license-1.0 etiquetada como "other": es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- El modelo es una requantización de una requantización (W4A16 → W8A16), lo que puede acumular pérdida de precisión respecto al original en BF16; no se aportan evaluaciones comparativas de calidad.
- Las mediciones se hicieron con VRAM desbloqueada en CMP 170 HX, un mod no oficial; los resultados no son directamente trasladables a GPU de serie.
- El hardware de prueba usa PCIe Gen2 x4 y límite de 180 W por GPU, lo que puede infraestimar el rendimiento en plataformas con PCIe Gen4/Gen5.
- El benchmark es solo de prosa: no hay datos de decodificación de código ni de prefill en frío a 10K, 50K o 100K, y el propio autor advierte que MTP podría no activarse en esos escenarios.
- El modo `reasoning_effort: xhigh` implica cadenas de razonamiento largas y, por tanto, mayor latencia y consumo de tokens de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Goghor/Swift-1.5-Qwen3.8-Flash-Next-W8A16-INT8Attn-BF16PLE
- Modelo base (W4A16 Auto-Round): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-W4A16-AutoRound
- Modelo original de la familia: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia: archivo LICENSE dentro del repositorio de Hugging Face
- vLLM: https://github.com/vllm-project/vllm
- Auto-Round: https://github.com/intel/auto-round
- llama-benchy: https://github.com/ggml-org/llama-benchy
