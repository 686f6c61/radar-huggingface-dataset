# ian139/Qwen4-35B-A3B-MLX-8bit-gs32

## Resumen

Qwen4-35B-A3B-MLX-8bit-gs32 es una cuantización de 8 bits en formato MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario ian139 y orientada específicamente a Apple Silicon. El modelo base es un transformer de mezcla de expertos (MoE) con capacidades de visión y lenguaje, pensado para tareas de razonamiento, generación de código, function calling y flujos agénticos. Esta versión cuantizada aplica una receta "architecture-aware" que preserva en BF16 sin pérdida todas las capas sensibles (Gated DeltaNet, Qwen Sparse Attention, expertos compartidos, encoder de visión, embeddings, `lm_head`, routers, hyper-connections y normalizaciones) y cuantiza a 8 bits con `group_size=32` los 256 expertos MoE enrutados y las tablas de embeddings PLE.

La innovación principal es la compatibilidad con el almacenamiento PLE externo por mmap sobre SSD que ofrece `mlx-vlm`, lo que reduce la memoria unificada activa de 65,8 GB a 44,02 GB de RAM y permite ejecutar el modelo en Macs de 64 GB. Según el autor, mantiene una perplejidad en WikiText-2 de 8,6809 frente a 8,7042 del BF16 original, con una velocidad de decodificación de 60,8 tok/s en un Apple M5 Ultra.

El modelo es relevante ahora porque demuestra que un MoE multimodal de gran tamaño puede desplegarse en hardware de consumo de Apple con pérdida de calidad mínima, algo crítico para desarrolladores que quieren experimentar con modelos de razonamiento y visión sin infraestructura de GPU dedicada. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4, con Gated DeltaNet, Qwen Sparse Attention y PLE) |
| Parámetros totales | 55.964.637.075 (según safetensors) |
| Parámetros activos | 35B (denominación A3B del modelo base; no se detalla el desglose exacto en la información disponible) |
| Longitud de contexto | Hasta 64K tokens verificados en pruebas Needle-in-a-Haystack (8K, 32K y 64K) |
| Tipos de cuantización | 8-bit affine con `group_size=32`; capas sensibles en BF16 sin pérdida |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 256 expertos enrutados y expertos compartidos, combinada con mecanismos propios de la familia Qwen4 como Gated DeltaNet, Qwen Sparse Attention y tablas de embeddings PLE (N-gram). El desglose de pesos BF16 del modelo original (113,65 GB, 1.466 tensores) muestra que los 256 expertos MoE enrutados ocupan 66,04 GB (58,1%) y las tablas PLE 41,00 GB (36,1%), mientras que las 1.227 capas sensibles suman solo 6,60 GB (5,8%). La receta de cuantización de esta ficha cuantiza a 8 bits los dos primeros grupos y mantiene el tercero íntegro en BF16.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La model card sí documenta que el modelo base incluye un encoder de visión y está etiquetado como vision-language e image-text-to-text, lo que confirma su naturaleza multimodal. La innovación técnica destacable de esta versión es el uso de almacenamiento PLE externo por mmap sobre SSD mediante `mlx-vlm`, que reduce la huella de memoria activa sin requerir espacio adicional en disco.

## Capacidades

- Generación de texto y razonamiento multi-paso, con etiquetas think para modos de razonamiento explícito.
- Generación de código: evaluado en HumanEval y HumanEval+ con resultados cercanos al modelo BF16.
- Matemáticas: resolución de problemas aritméticos de varios pasos (GSM8K).
- Visión y multimodalidad: pipeline image-text-to-text, con encoder de visión preservado en BF16; evaluado en ChartQA.
- Function calling y tool calling, según las etiquetas del modelo.
- Capacidades agénticas y razonamiento multi-paso (etiqueta `agentic`).
- Instrucciones y seguimiento de formato (IFEval).
- Contexto largo: recuperación exacta verificada hasta 64K tokens.
- Multilingüe limitado a inglés y chino.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede generar y completar código con una retención del 102,5% en HumanEval frente al BF16, integrándose en editores o pipelines locales sin GPU dedicada.
- Análisis de documentos e imágenes técnicas: gracias a su encoder de visión y a la ventana de 64K tokens, permite extraer información de gráficos, tablas e informes extensos en una sola pasada; en ChartQA retiene el 90,9% del rendimiento BF16.
- Agentes autónomos de múltiples pasos en estación de trabajo: el soporte de function calling y razonamiento agéntico permite orquestar herramientas y APIs en local, con la ventaja de privacidad de no enviar datos a la nube.
- Atención al cliente y asistentes conversacionales: la ventana de 64K tokens admite conversaciones multi-turno con historial largo y documentos adjuntos, ejecutándose en un Mac de 64 GB con 44 GB de RAM.
- Investigación y prototipado de modelos MoE multimodales: sirve como banco de pruebas para estudiar el impacto de la cuantización architecture-aware y del almacenamiento PLE externo en la calidad y la memoria.
- Procesamiento de código y matemáticas en entornos educativos o de análisis: con GSM8K al 99,7% de retención, es adecuado para tutores automáticos o verificación de soluciones paso a paso.
- Despliegue en hardware Apple para demos y pruebas de concepto: la velocidad de 60,8 tok/s en M5 Ultra y la compatibilidad con `mlx-vlm` facilitan prototipos interactivos sin infraestructura adicional.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M5 Ultra de 96 GB con `mlx-vlm 0.8.2`, comparando con el modelo BF16 y la variante de 6 bits:

| Benchmark | Muestras | BF16 | 6bit-gs32 | 8bit-gs32 (esta ficha) | Retención 8bit |
|---|---:|---:|---:|---:|---:|
| ARC-Challenge | 1.144 | 94,32% | 93,88% | 94,14% | 99,8% |
| GSM8K (5-shot strict) | 1.319 | 86,43% | 85,37% | 86,20% | 99,7% |
| HumanEval (pass@1) | 164 | 72,6% | 75,6% | 74,4% | 102,5% |
| HumanEval+ (pass@1) | 164 | 68,9% | 72,0% | 70,7% | 102,6% |
| IFEval (inst-level loose) | 541 | 63,79% | 65,47% | 62,71% | 98,3% |
| IFEval (prompt-level strict) | 541 | 42,51% | 43,44% | 43,62% | 102,6% |
| ChartQA (50 imágenes) | 50 | 66,0% | 48,0% | 60,0% | 90,9% |
| WikiText-2 PPL | 12.288 tok | 8,7042 | 8,6399 | 8,6809 | — |
| KL vs BF16 | — | 0,0000 | 0,2469 | 0,2579 | — |

Pruebas de contexto largo (Needle-in-a-Haystack):

| Contexto | Recuperación | Prefill (tok/s) | Decode (tok/s) | RAM pico |
|---:|---:|---:|---:|---:|
| 8K | PASS | 443,5 | 60,4 | 45,18 GB |
| 32K | PASS | 1.206,6 | 54,7 | 46,17 GB |
| 64K | PASS | 1.845,2 | 50,1 | 47,55 GB |

## Requisitos de hardware

- RAM pico con PLE externo: 44,02 GB en modo residente estándar; 47,55 GB con contexto de 64K.
- RAM pico sin PLE externo (modo residente): aproximadamente 66 GB.
- Espacio en disco del repo: 65,8 GB; el modo PLE externo no requiere espacio adicional en disco.
- Hardware objetivo: Apple Silicon; el autor reporta 60,8 tok/s de decodificación en un Apple M5 Ultra de 96 GB.
- Cabe en Macs de 64 GB gracias al almacenamiento PLE externo por mmap; en Macs de 96 GB o más puede ejecutarse en modo residente estándar.
- No está diseñado para GPU NVIDIA; el formato MLX es específico de Apple Silicon.
- Despliegue mediante `mlx-vlm>=0.8.2` con `xgrammar` para decodificación restringida.
- Throughput de prefill: 443,5 tok/s a 8K, 1.206,6 tok/s a 32K y 1.845,2 tok/s a 64K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ian139/Qwen4-35B-A3B-MLX-8bit-gs32 | 55,96B totales (35B activos) | 64K | 99,8% ARC, 99,7% GSM8K vs BF16 | Apache 2.0 | Hugging Face, MLX |
| ian139/Qwen4-35B-A3B-MLX-6bit-gs32 | 55,96B totales (35B activos) | 64K | 99,5% ARC, 98,8% GSM8K vs BF16; menor RAM (53,89 GB) pero mayor que 8bit con extPLE | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (BF16) | 55,96B totales (35B activos) | 64K | Referencia (100%) | Apache 2.0 | Hugging Face, MLX |

No se dispone en la información proporcionada de comparaciones con modelos de otros fabricantes o de otros formatos de despliegue.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- La cuantización introduce una degradación medible: KL de 0,2579 frente al BF16 y caída al 90,9% en ChartQA, la tarea más afectada.
- El modo PLE externo depende de `mlx-vlm>=0.8.2` y del flujo `prepare_external_ple_model`; no es un despliegue estándar y requiere seguir los pasos del autor.
- Exclusivo para Apple Silicon; no es portable a CUDA ni a otros ecosistemas sin reconversión.
- El rendimiento de 60,8 tok/s está medido en un M5 Ultra de gama alta; en Macs inferiores será menor.
- No se han publicado datos sobre sesgos demográficos, sociales o culturales.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- Las capacidades agénticas y de function calling no están cuantificadas con benchmarks específicos en la información disponible.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/ian139/Qwen4-35B-A3B-MLX-8bit-gs32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 6 bits: https://huggingface.co/ian139/Qwen4-35B-A3B-MLX-6bit-gs32
