# GrillingWithJorge/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantización de 4 bits del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario GrillingWithJorge. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo mixture-of-experts (MoE) con 56.823.261.843 parámetros totales según los safetensors del repositorio, de los cuales aproximadamente 3.000 millones se activan por token (de ahí el sufijo A3B). La cuantización está pensada específicamente para Apple Silicon y se distribuye en formato MLX, conservando la cabeza de predicción multi-token (MTP) para decodificación especulativa y la torre de visión para entrada image-text-to-text.

El interés de esta ficha radica en que demuestra el estado del arte de la cuantización para hardware de Apple: el autor publica métricas de divergencia KL y perplejidad frente al modelo base en bfloat16, además de curvas de velocidad de prefill y decode en un M4 Pro. El resultado es un artefacto de 33 GB que mantiene una perplejidad de 9.298 frente a 9.280 del base (un incremento del 0,19 %) y una tasa de acuerdo top-1 del 89,06 %, lo que lo convierte en una opción viable para servir un modelo MoE de casi 57.000 millones de parámetros en un Mac de 48 GB de memoria unificada.

La relevancia actual es doble: por un lado, valida que las técnicas de cuantización con imatrix y niveles oQ de oMLX conservan calidad en modelos MoE multimodales; por otro, ofrece datos de rendimiento reales (entre 63 y 106 tokens por segundo en decode según la longitud del prompt, y entre 651 y 829 tokens por segundo en prefill) que permiten evaluar si un Mac de gama alta puede sustituir a una GPU dedicada para cargas de inferencia interactivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con cabeza MTP y torre de visión |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B del nombre; cifra exacta no disponible) |
| Longitud de contexto | Hasta 131.072 tokens (128k) probados en los benchmarks de velocidad del autor |
| Tipos de cuantizacion | oQ nivel 4 enhanced (oQ4e) en bfloat16; existe variante fp16 en otro repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería mlx), 33 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 56.823 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Incluye una torre de visión que habilita la entrada image-text-to-text y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa con varios tokens candidatos por paso. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información no está disponible en el material proporcionado.

Esta publicación concreta no reentrena el modelo, sino que aplica una cuantización de 4 bits con la herramienta oMLX 0.8.6rc1 mediante `quantize_oq_streaming` con `oq_level=4`, `enhanced=True`, `hadamard=False` y `preserve_mtp=True`, reutilizando la caché de imatrix. La innovación técnica destacable es la preservación de la cabeza MTP tras la cuantización, lo que mantiene la decodificación especulativa funcional en el artefacto cuantizado. El autor reporta que los drafters MTP y DFlash2 no alteran la salida, por lo que las métricas de divergencia KL y perplejidad publicadas representan la pérdida completa de serving en oMLX. La decodificación especulativa se apoya en un modelo drafter externo (RadixArk/Qwen4-35B-A3B-Dflash2) para prompts largos.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking activable (el autor recomienda `thinking on` en la configuración de muestreo).
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión incluida en la cuantización.
- Decodificación especulativa mediante cabeza MTP integrada y, opcionalmente, drafter DFlash2 para prompts de 32k tokens o más.
- Contexto largo de hasta 128k tokens, con degradación moderada de velocidad en decode (de 81,4 a 63,5 tokens por segundo entre 1k y 128k con MTP).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente, aunque el contexto largo y el modo thinking son compatibles con flujos agénticos.

## Casos de uso

- Asistente de código en local sobre Mac: el modelo puede generar y revisar código en un portátil o sobremesa Apple Silicon sin conexión a la nube, con 33 GB de pesos y 22 GiB de memoria pico a 1k tokens, lo que encaja en un M4 Pro de 48 GB.
- Análisis de documentos largos con imágenes: gracias al contexto de 128k tokens y a la entrada multimodal, se pueden procesar informes, contratos o papers con figuras y tablas en una sola pasada, usando DFlash2 para mantener el throughput en prompts largos.
- Atención al cliente automatizada: conversaciones multi-turno con historial extenso se benefician del contexto de 128k y del modo thinking para respuestas razonadas; el prefill de 767 a 829 tokens por segundo permite absorber prompts largos en tiempos razonables.
- Investigación y prototipado en estaciones de trabajo Apple: equipos que ya tienen Macs de gama alta pueden servir el modelo con oMLX sin adquirir GPUs dedicadas, con una pérdida de perplejidad de solo el 0,19 % frente al base en bfloat16.
- Resumen y extracción de información de corpus visual: la torre de visión permite describir capturas, diagramas o documentos escaneados y generar resúmenes estructurados, con la ventaja de que los datos no salen del dispositivo.
- Generación asistida con decodificación especulativa en producción local: la cabeza MTP preservada y el drafter DFlash2 permiten servir el modelo con latencias interactivas (63 a 106 tokens por segundo en decode) en un único Mac, adecuado para demos y entornos de desarrollo.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de KL y perplejidad frente a bf16 y frente a un GGUF UD-Q4_K_M de Unsloth, lo que lo convierte en un artefacto de referencia para estudiar el impacto de la cuantización en modelos MoE.

## Benchmarks y rendimiento

Calidad frente al modelo base en bfloat16, medida sobre wikitext-2 (test), 256 ventanas de 512 tokens (130.816 tokens evaluados):

| Modelo | KL media | KL p99 | Acuerdo top-1 con bf16 | Perplejidad | Cambio vs bf16 |
|---|---:|---:|---:|---:|---:|
| bf16 base | 0 | 0 | 100 % | 9,280 | — |
| oQ4e-mtp | 0,0637 | 0,755 | 89,06 % | 9,298 | +0,19 % |
| oQ4h-mtp | 0,0599 | 0,707 | 89,48 % | 9,303 | +0,25 % |
| Unsloth GGUF UD-Q4_K_M (referencia, llama.cpp) | 0,0471 | 0,566 | 90,47 % | 9,290 | +0,11 % |

Velocidad en Apple M4 Pro (GPU de 20 núcleos, 48 GB), macOS 27.2.1, oMLX 0.8.6rc1, 128 tokens de salida por ejecución:

| Prompt | Decode MTP (tok/s) | Decode DFlash2 (tok/s) | Prefill MTP (tok/s) | Prefill DFlash2 (tok/s) |
|---|---:|---:|---:|---:|
| 1k | 81,4 | 73,2 | 651 | 683 |
| 4k | 78,4 | 69,6 | 789 | 819 |
| 8k | 94,6 | 96,4 | 829 | 859 |
| 16k | 106,2 | 93,9 | 813 | 843 |
| 32k | 87,5 | 88,7 | 791 | 813 |
| 64k | 67,2 | 73,4 | 784 | 812 |
| 128k | 63,5 | 75,7 | 767 | 802 |

Memoria pico: 22 GiB a 1k tokens y 26,6 GiB a 128k con MTP; el drafter DFlash2 añade unos 0,9 GiB a 128k. Tiempo hasta el primer token a 128k: aproximadamente 170 s con MTP y 163 s con DFlash2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 22 GiB a 1k tokens y 26,6 GiB a 128k con MTP; el drafter DFlash2 suma unos 0,9 GiB a 128k.
- Objetivo principal: Macs con M3 o posteriores, por el uso de bfloat16 nativo. En M1 y M2 hay que usar la variante fp16 del mismo autor.
- Configuración de referencia probada: Apple M4 Pro con GPU de 20 núcleos y 48 GB de memoria unificada.
- En un Mac de 48 GB se recomienda mantener `qwen4_ple_ssd_offload` activo; con PLE en memoria, los prompts de 16k o más superan el límite de memoria Metal por defecto.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que los pesos están en formato MLX; para CUDA habría que recurrir al modelo base o a una cuantización GGUF.
- Opciones de despliegue: oMLX 0.8.6rc1 (entorno probado), con ajustes recomendados de MTP activo hasta 16k y DFlash2 activo a partir de 32k. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta publicación.
- Throughput observado: 63 a 106 tokens por segundo en decode y 651 a 859 tokens por segundo en prefill, según longitud de prompt y drafter.
- Muestreo recomendado por el autor: temperatura 1,0, top_p 0,95, top_k 20, thinking activo. Sin ganancia medida con profundidad MTP 5, modo verify "dflash" ni ajuste ANE. TurboQuant KV no tiene efecto en oMLX 0.8.6rc1 y la caché KV se mantiene a precisión completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp (este) | 56,8B totales, ~3B activos | 128k probados | MLX bfloat16, Apple Silicon M3+ | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-oQ4e-fp16-mtp | 56,8B totales, ~3B activos | 128k probados | MLX float16, Apple Silicon M1/M2 | Apache 2.0 | Hugging Face, mismo autor |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | no disponible | Safetensors bf16, GPU o Mac de gama alta | Apache 2.0 | Hugging Face, modelo oficial |
| Unsloth GGUF UD-Q4_K_M del base | 56,8B totales, ~3B activos | no disponible | GGUF 4 bits, llama.cpp | Apache 2.0 | Hugging Face, 35,2 GB |

El GGUF de Unsloth obtiene mejor KL media (0,0471 frente a 0,0637) y mejor acuerdo top-1 (90,47 % frente a 89,06 %), pero está pensado para llama.cpp y no aprovecha la cabeza MTP ni la torre de visión en el mismo runtime. La variante fp16 del mismo autor es la opción para M1 y M2, con la misma calidad esperada pero mayor tamaño en disco. El modelo base en bfloat16 requiere más memoria y no está optimizado para Apple Silicon.

## Limitaciones y advertencias

- Requiere ejecución de código remoto (`trust_remote_code=True`), lo que implica revisar el código del repositorio antes de cargarlo en entornos sensibles.
- Solo funciona en Apple Silicon con M3 o posterior por el uso de bfloat16; en M1 y M2 hay que usar la variante fp16.
- El formato es MLX, por lo que no es directamente desplegable en GPUs NVIDIA o AMD sin reconvertir los pesos.
- La cuantización introduce una divergencia medible: KL media de 0,0637, KL p99 de 0,755 y un 10,94 % de posiciones donde el token más probable difiere del base. En tareas de alta precisión (código crítico, matemáticas exactas) conviene validar las salidas.
- El autor advierte de una variabilidad de decode de hasta el 20 % entre ejecuciones; diferencias inferiores al 10 % deben considerarse ruido.
- El tiempo hasta el primer token a 128k es de unos 170 s, lo que hace inviable el uso interactivo con prompts muy largos sin caché previa.
- En Macs de 48 GB es necesario el offload de PLE a SSD para prompts de 16k o más; sin él se supera el límite de memoria Metal.
- No hay información sobre sesgos, idiomas soportados ni calidad en lenguas distintas del inglés; la model card no los documenta.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización; no se han publicado evaluaciones de fidelidad factual.
- Licencia Apache 2.0 permite uso comercial, pero se heredan los términos del modelo base Qwen/Qwen4-35B-A3B, que deben consultarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante fp16 para M1 y M2: https://huggingface.co/GrillingWithJorge/Qwen4-35B-A3B-oQ4e-fp16-mtp
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
