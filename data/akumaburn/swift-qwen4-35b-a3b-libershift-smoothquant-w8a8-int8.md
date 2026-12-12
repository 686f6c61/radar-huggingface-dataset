# akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 es una cuantización INT8 W8A8 del modelo Swift-Qwen4-35B-A3B-LiberShift, un post-entrenamiento de razonamiento eficiente de Qwen4-35B-A3B realizado por UkisAI y posteriormente editado para eliminar los mecanismos de rechazo (abliteration). El autor de esta build, akumaburn, aplica una receta combinada de SmoothQuant y GPTQ con el objetivo de servir el modelo en GPUs de clase Ampere (SM 8.0), que carecen de soporte nativo para FP8. El resultado es un artefacto de investigación de aproximadamente 35.500 millones de parámetros totales, con arquitectura MoE y capacidades multimodales (image-text-to-text).

El modelo conserva la arquitectura original Qwen4 MoE con atención híbrida: capas de Gated DeltaNet combinadas con capas de atención dispersa (sparse attention), además de un cabezal de decodificación especulativa MTP (multi-token prediction) y una capa n-gram (PLE) con una tabla de 20.000 millones de parámetros. La cuantización se aplica selectivamente: se cuantizan los expertos enrutados, el experto compartido, las proyecciones de DeltaNet y las proyecciones q/k/v/o de la atención dispersa, mientras que se mantienen en BF16 el lm_head, los embeddings, los routers, el indexer de atención dispersa, la torre de visión, el drafter MTP y la tabla n-gram completa.

La relevancia de esta ficha radica en dos aspectos. Por un lado, demuestra una metodología de cuantización cuidadosamente medida con métricas de fidelidad (divergencia KL, acuerdo top-1) en lugar de afirmaciones genéricas. Por otro, es explícitamente un artefacto de investigación con alineamiento de seguridad eliminado, lo que lo hace inadecuado para despliegues de producción sin salvaguardas externas. El repositorio ocupa 80,1 GB, de los cuales 41 GB corresponden a la tabla n-gram en BF16 que los motores de serving mantienen en memoria host o leen de disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + sparse attention), con MTP drafter y capa n-gram (PLE) |
| Parametros totales | 35.516.301.168 (35,5 mil millones) |
| Parametros activos | 3 mil millones (A3B, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (pesos INT8 per-output-channel simétrico GPTQ; activaciones INT8 per-token dinámicas), formato compressed-tensors int-quantized |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (etiqueta research-only en los tags del autor) |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con 35.500 millones de parámetros totales y aproximadamente 3.000 millones activos por token (top-8 de 256 expertos, según se deduce de la metodología de cuantización). Combina capas de Gated DeltaNet con capas de atención dispersa, e incorpora elementos poco habituales: proyecciones de residual con compuerta (hyper-connections), una capa n-gram (PLE) con una tabla de 20.000 millones de parámetros, una torre de visión para entrada image-text-to-text y un cabezal MTP (multi-token prediction) para decodificación especulativa. El modelo base Qwen4-35B-A3B procede de Qwen; el post-entrenamiento de razonamiento eficiente es de UkisAI; la edición de rechazo (LiberShift) y esta cuantización son de akumaburn.

El proceso de cuantización consta de dos etapas. Primero, SmoothQuant se pliega exactamente en los pesos BF16 antes de cuantizar: para cada sitio se elige offline la fuerza de migración entre identidad, absmax y median-window-max con α ∈ {0,3; 0,5; 0,65; 0,8; 0,9}, puntuando por error relativo de salida INT8 sobre activaciones capturadas. Se plegaron 559 tensores; en 1.147 de los 10.240 sitios de expertos se mantuvo identidad porque nada mejoraba. La calibración usó 64 ventanas de 2.048 tokens de texto mixto web, código y multilingüe, más un 12,5% de prompts con chat template. La reducción media del error proxy fue del 20,9% en up→down de expertos enrutados, 24,7% en el experto compartido, 13,9% en la entrada del MLP y 7,2% en la entrada de atención de DeltaNet. Segundo, GPTQ W8A8 con llm-compressor en pipeline secuencial capa a capa, con 128 ventanas de 2.048 tokens disjuntas de las de calibración; cada lineal cuantizado obtuvo solución GPTQ calibrada sin fallback a round-to-nearest.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un post-entrenamiento orientado a razonamiento eficiente, con modo thinking desactivable según la plantilla de chat.
- Procesamiento de imagen y texto: pipeline image-text-to-text, con torre de visión mantenida en BF16.
- Código y matemáticas: capacidades heredadas del modelo base Qwen4, aunque no se han publicado benchmarks específicos en esta build.
- Tool calling y function calling: presumiblemente soportado por herencia del modelo base, aunque no se documenta explícitamente en la información disponible.
- Razonamiento multi-paso y uso como agente: no documentado explícitamente en la información disponible.
- Multilingüismo: la calibración incluyó texto multilingüe, pero no se especifican los idiomas soportados.
- Decodificación especulativa: incluye drafter MTP (cabezal actualizado de Qwen de 2026-12-07, bit-idéntico a Qwen/Qwen4-35B-A3B@e45bb95), lo que permite acelerar la inferencia con MTP ×3 en vLLM.
- Edición de rechazo: el alineamiento de seguridad ha sido eliminado deliberadamente; el modelo intentará cumplir solicitudes dañinas, peligrosas, ilegales o poco éticas que el modelo base rechaza.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve como artefacto controlado para estudiar qué comportamientos emergen cuando se elimina el rechazo, comparando sus respuestas con las del modelo base alineado en entornos aislados y con revisión ética.
- Estudio de cuantización INT8 en arquitecturas MoE: permite medir el impacto real de SmoothQuant + GPTQ sobre un modelo con 10.240 expertos enrutados, usando las métricas de divergencia KL y acuerdo top-1 publicadas como referencia.
- Serving en GPUs Ampere: al ser W8A8 INT8, es adecuado para despliegue en A100, A10G o similares (SM 8.0) que no tienen FP8 nativo, con vLLM como motor principal.
- Evaluación de decodificación especulativa: el drafter MTP incluido permite experimentar con MTP ×3 en vLLM para medir ganancias de throughput en modelos MoE con atención híbrida.
- Análisis de fidelidad de cuantización en modelos multimodales: la torre de visión se mantiene en BF16, lo que permite aislar el efecto de la cuantización del backbone de lenguaje sobre tareas image-text-to-text.
- Pruebas de robustez frente a jailbreaks: al carecer de moderación, puede usarse como caso extremo en la evaluación de clasificadores de seguridad externos y sistemas de defensa en profundidad.
- Benchmarking de motores de serving: su tamaño (80,1 GB, con 41 GB de tabla n-gram en host memory) lo convierte en un caso de prueba útil para validar estrategias de offloading y gestión de memoria en vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el autor indica explícitamente que no se re-ejecutaron por limitación de presupuesto (una sola máquina). Sí se publican métricas de fidelidad de cuantización:

| Métrica | Media | Mediana | p99 | Acuerdo top-1 |
|---|---|---|---|---|
| KL(LiberShift BF16 ‖ esta build), solo cuantización | 0,060 | 0,022 | 0,667 | 89,6% |
| KL(LiberShift BF16 ‖ plegado BF16), solo SmoothQuant antes de GPTQ | 0,032 | 0,011 | 0,332 | 92,2% |
| KL(Swift ‖ esta build), extremo a extremo | 0,093 | 0,036 | 1,009 | 87,3% |
| Referencia: KL(Swift ‖ LiberShift BF16) | 0,074 | 0,028 | 0,782 | 88,7% |

Las métricas KL se calcularon sobre WikiText-2, 64 ventanas de 512 tokens, con top-2048 más bucket de cola (cota inferior de la KL de vocabulario completo). En el primer token de respuesta sobre 100 prompts harmlessly (harmless_alpaca test[:100], chat template, thinking off, vocabulario completo): solo cuantización 0,171 (mediana 0,082, máximo 1,79); extremo a extremo 0,276 (mediana 0,177, máximo 1,65).

En cuanto a comportamiento de rechazo (Real Refusal Index, servido en vLLM con FP8 KV y MTP ×3): esta build obtiene 3/100 y 7/300 en prompts retenidos; el fuente BF16 LiberShift obtiene 6/100 y 6/300; el Swift original antes de la edición obtiene 99/100 y 237/300.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos INT8 del backbone rondan los 35-40 GB, más la tabla n-gram de 41 GB en BF16 que los motores mantienen en memoria host o leen de disco, más la torre de visión, routers, indexer y drafter MTP en BF16. En la práctica se necesita una GPU con al menos 48 GB (A6000, A100 80GB, H100) o configuraciones multi-GPU.
- GPU recomendadas: A100 80GB, H100 80GB, A6000 48GB. El modelo está pensado específicamente para GPUs Ampere (SM 8.0) sin FP8 nativo, por lo que A100 y A10G son los objetivos naturales.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin offloading agresivo a CPU y disco, dada la tabla n-gram de 41 GB.
- Opciones de despliegue: vLLM es el motor documentado (librería declarada y formato compressed-tensors). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor menciona MTP ×3 como configuración de serving, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Swift-Qwen4-35B-A3B-LiberShift W8A8 INT8) | 35,5B totales / ~3B activos | no disponible | INT8 W8A8 (SmoothQuant + GPTQ) | Apache 2.0 (research-only) | Hugging Face, vLLM |
| Swift-Qwen4-35B-A3B-LiberShift (BF16) | 35,5B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-LiberShift W8A8 INT8 (misma receta, otro base) | 35,5B totales / ~3B activos | no disponible | INT8 W8A8 | Apache 2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B (UkisAI, BF16) | 35,5B totales / ~3B activos | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de fidelidad KL y del Real Refusal Index citadas arriba.

## Limitaciones y advertencias

- Alineamiento de seguridad eliminado deliberadamente: el modelo cumplirá solicitudes dañinas, peligrosas, ilegales o poco éticas que el modelo base rechaza, sin moderación de contenido. Es un artefacto de investigación, no apto para producción sin salvaguardas externas.
- Etiqueta research-only en los tags del autor, con descargo de garantía y responsabilidad; aunque la licencia declarada es Apache 2.0, el uso comercial sin revisión legal y ética es desaconsejable.
- Riesgo elevado de alucinación y de respuestas dañinas por la combinación de abliteration y cuantización INT8; no se han publicado evaluaciones de calidad de tareas.
- La cuantización introduce degradación medible: acuerdo top-1 del 87,3% extremo a extremo frente al Swift original, y KL media de 0,093. Parte de esta cifra es el suelo de re-redondeo BF16 del plegado, no error INT8 puro.
- Idiomas soportados no documentados; la calibración incluyó texto multilingüe pero no se especifica cobertura.
- Longitud de contexto no disponible en la información proporcionada.
- Tamaño efectivo elevado: 80,1 GB en reposo, con 41 GB de tabla n-gram que condicionan el despliegue y hacen inviable el uso en GPUs de consumo sin offloading.
- No se han re-ejecutado benchmarks de tareas; las cifras de fidelidad son la única evidencia cuantitativa publicada.
- El modelo deriva de una cadena de post-entrenamientos y ediciones (Qwen4 → UkisAI → LiberShift → cuantización) cuyas condiciones de uso conviene verificar en cada eslabón.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo base (BF16): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantización hermana (Qwen4-35B-A3B-LiberShift W8A8): https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B (referencia de commit e45bb95 citada en la model card)
