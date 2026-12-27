# FastFlowLM/Qwen3.5-2B-NPU2

## Resumen
Qwen3.5-2B-NPU2 es un paquete cuantizado del modelo Qwen3.5-2B preparado por FastFlowLM para ejecutarse sobre la NPU XDNA2 de los procesadores AMD Ryzen AI mediante el runtime FastFlowLM (FLM). El modelo subyacente, desarrollado por el equipo Qwen de Alibaba, es un modelo causal de lenguaje y visión de 2.000 millones de parámetros con una ventana de contexto nativa de 262.144 tokens. Esta variante NPU2 aplica cuantización Q4_K en el cuerpo del modelo y Q8_0 en la proyección de salida y el embedding atado, con el objetivo de reducir el consumo de memoria y acelerar la inferencia en silicio dedicado.

El interés de esta ficha reside en que permite desplegar un modelo multimodal moderno (imagen-texto a texto) en hardware de consumo AMD sin GPU dedicada, con velocidades de decodificación de entre 19 y 29 tokens por segundo según la longitud de contexto, y una fidelidad frente al modelo original en BF16 de 91,1 % en coincidencia top-1. Requiere FLM version 1.0.3 o superior.

Al tratarse de una cuantización derivada del modelo base Qwen3.5-2B, la arquitectura y el entrenamiento descritos corresponden al modelo original, mientras que el paquete NPU2 se limita a los artefactos de pesos cuantizados y su configuración de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal language model híbrido con encoder de visión: Gated DeltaNet (atención lineal) combinado con Gated Attention (atención estándar) y FFN; layout de 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 2B (dimensión oculta 2048, 24 capas) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q4_K (cuerpo) + Q8_0 (token embedding y lm_head atados) |
| Idiomas soportados | 201 idiomas y dialectos (según la documentación del modelo base Qwen3.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (paquete FLM para NPU XDNA2; el modelo base se distribuye en formato Hugging Face Transformers) |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-2B emplea una arquitectura híbrida que alterna capas de Gated DeltaNet, un mecanismo de atención lineal con 16 cabezas para V y 16 para QK (dimensión de cabeza 128), con capas de Gated Attention estándar de 8 cabezas para Q y 2 para KV (dimensión de cabeza 256, RoPE con dimensión 64). Las FFN tienen dimensión intermedia 6144 y el embedding de tokens, con 248.320 entradas rellenadas, está atado a la proyección de salida. El modelo incorpora un encoder de visión y fue entrenado con fusión temprana de tokens multimodales, además de predicción multi-token (MTP) con varios pasos.

El entrenamiento del modelo base incluye una fase de preentrenamiento y otra de postentrenamiento, con aprendizaje por refuerzo escalado a entornos de millones de agentes y distribuciones de tareas progresivamente más complejas, según la documentación de Qwen. La variante NPU2 no modifica el entrenamiento: únicamente cuantiza los pesos del modelo postentrenado para su ejecución mediante FLM. La fidelidad de esta cuantización se midió en 0,056 de divergencia KL media y 91,1 % de coincidencia top-1 frente a BF16 sobre 1.283 posiciones de 39 prompts en ocho familias de tareas.

## Capacidades
- Generación de texto y razonamiento multimodal: procesa entradas de texto e imagen (pipeline image-text-to-text).
- Razonamiento de múltiples pasos y modo de pensamiento (etiquetas think), evaluado en las familias de tareas de chat, razonamiento y contexto largo del informe de cuantización.
- Generación de código y resolución de problemas matemáticos.
- Soporte de tool calling y function calling, verificado en la familia de tareas de llamadas a herramientas del benchmark de cuantización.
- Conversaciones multiturno con ventana de contexto amplia (hasta 262.144 tokens nativos).
- Cobertura multilingüe de 201 idiomas y dialectos heredada del modelo base.
- Capacidad de visión integrada mediante el encoder de visión del modelo base.

## Casos de uso
- Asistentes locales en portátiles con AMD Ryzen AI: el paquete NPU2 permite ejecutar un asistente conversacional en la NPU sin ocupar la GPU ni consumir batería con aceleración dedicada, gracias a los cerca de 29 tok/s de decodificación a contexto corto.
- Análisis de documentos e imágenes en el dispositivo: el encoder de visión y los 262.144 tokens de contexto permiten resumir páginas escaneadas o capturas con texto largo sin enviar datos a la nube.
- Automatización de llamadas a herramientas en flujos locales: el soporte de tool calling, validado en la familia de tareas correspondiente, habilita agentes que invocan APIs locales en scripts de escritorio.
- Prototipado de aplicaciones multimodales: el tamaño de 2B y la cuantización Q4_K permiten iterar rápidamente sobre tareas específicas antes de pasar a modelos mayores.
- Clasificación y etiquetado de contenido local: inferencia de baja latencia (TTFT de 0,14 s a contexto de 1k) adecuada para procesar lotes de imágenes y textos en pipelines de escritorio.
- Educación y accesibilidad sin conexión: generación de explicaciones, corrección de texto y respuesta a preguntas sobre imágenes en equipos sin acceso a Internet, con soporte para 201 idiomas.
- Investigación sobre cuantización y despliegue en NPU: el paquete incluye métricas de fidelidad frente a BF16 útiles para estudiar el impacto de Q4_K/Q8_0 en hardware dedicado.

## Benchmarks y rendimiento

Rendimiento en NPU (AMD Ryzen AI MAX+ 395, 64 GB DRAM, Linux, FLM v1.0.18, `flm bench qwen3.5:2b -c 32768 --bench-iterations 2`):

| Contexto | TTFT (s) | Velocidad de prefill (tok/s) | Velocidad de decodificación (tok/s) |
|---:|---:|---:|---:|
| 1k | 0,14 | 7405,76 | 29,24 |
| 2k | 0,22 | 9130,03 | 28,87 |
| 4k | 0,41 | 9654,39 | 27,84 |
| 8k | 0,84 | 9351,72 | 26,37 |
| 16k | 1,83 | 8537,77 | 23,85 |
| 32k | 4,39 | 7122,84 | 19,91 |

Fidelidad de la cuantización frente a BF16 (NPU, teacher-forced, top-20 logprobs, 1.283 posiciones, 39 prompts, 8 familias de tareas): divergencia KL media de 0,056 y coincidencia top-1 del 91,1 %.

La model card del modelo base incluye una tabla de benchmarks de lenguaje (MMLU-Pro y otros) que compara Qwen3.5-2B con Qwen3-4B-2507, Qwen3-1.7B y Qwen3.5-0.8B en modo instruct sin pensamiento; los valores numéricos de esa tabla aparecen truncados en la información disponible, por lo que no se reproducen.

## Requisitos de hardware
- NPU AMD Ryzen AI (XDNA2) con runtime FLM 1.0.3 o superior; el rendimiento documentado se midió con FLM 1.0.18.
- Plataforma de referencia: AMD Ryzen AI MAX+ 395 (Strix Halo) con 64 GB de DRAM y Linux en modo de energía Performance.
- VRAM: no disponible de forma explícita; el modelo se ejecuta en NPU y memoria del sistema. El repositorio ocupa 10,6 GB, y la cuantización Q4_K más Q8_0 en el lm_head reduce sustancialmente el requisito frente a BF16.
- GPU dedicada: no es necesaria para esta variante; el modelo base Qwen3.5-2B puede ejecutarse en GPU de consumo, pero no se aportan cifras concretas en la información disponible.
- Opciones de despliegue: FastFlowLM mediante `flm run qwen3.5:2b` y `flm serve qwen3.5:2b`; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: TTFT de 0,14 s (1k) a 4,39 s (32k); decodificación de 29,24 tok/s (1k) a 19,91 tok/s (32k); prefill de hasta 9.654,39 tok/s (4k).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendi. en NPU XDNA2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-NPU2 (este) | 2B | 262.144 | 29,24 tok/s decod. a 1k (FLM 1.0.18) | Apache 2.0 | Hugging Face, 841 descargas |
| Qwen3.5-2B (base) | 2B | 262.144 | No disponible (sin cuantización NPU) | Apache 2.0 | Hugging Face (mismo autor Qwen) |
| Qwen3-1.7B | 1,7B | No disponible en la información | No disponible | Apache 2.0 | Hugging Face |
| Qwen3-4B-2507 | 4B | No disponible en la información | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- La model card del modelo base indica que, por su escala de parámetros, los usos previstos son prototipado, ajuste fino para tareas específicas e investigación o desarrollo, no despliegues de máxima exigencia.
- La cuantización Q4_K/Q8_0 introduce una pérdida medible frente a BF16 (KL media 0,056; coincidencia top-1 del 91,1 %), lo que puede afectar a tareas sensibles a la precisión como el razonamiento matemático fino o el código complejo.
- Riesgo de alucinación inherente a modelos de 2B; no se proporcionan datos de tasas de alucinación.
- La ejecución en NPU depende de FLM 1.0.3 o superior y de hardware AMD Ryzen AI XDNA2; no es portable a GPU NVIDIA sin usar el paquete base en Transformers.
- El paquete no indica idiomas soportados en los metadatos de Hugging Face; la cifra de 201 idiomas proviene de la documentación del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-2B enlazada en la model card antes de producción.
- Los valores de benchmarks de lenguaje del modelo base están truncados en la información disponible; no deben citarse como cifras verificadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/FastFlowLM/Qwen3.5-2B-NPU2
- Runtime FastFlowLM: https://github.com/ROCm/FastFlowLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Qwen Chat: https://chat.qwen.ai
