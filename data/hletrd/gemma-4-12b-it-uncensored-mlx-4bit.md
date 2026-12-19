# hletrd/gemma-4-12B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-MLX-4bit` es una cuantización en 4 bits para MLX del modelo `google/gemma-4-12B-it`, publicada por el usuario hletrd. Se trata de una versión "abliterated" (sin mecanismos de rechazo) del modelo instructivo de 12B de la familia Gemma 4 de Google DeepMind, convertida al formato MLX de Apple para su ejecución en `mlx-lm` sobre hardware Apple Silicon. Esta variante elimina los codificadores de visión y audio del modelo original, por lo que solo conserva los pesos de texto.

El modelo base pertenece a la familia Gemma 4, que incluye arquitecturas densas y MoE, ventanas de contexto de hasta 256K tokens para los modelos medianos, soporte multilingüe en más de 140 idiomas y capacidades multimodales nativas. La versión de 12B Unified del modelo base es densa, con 11,95B de parámetros y 48 capas.

La relevancia de esta ficha radica en que combina tres transformaciones sobre el modelo original: abliteration (eliminación de la capacidad de rechazo), cuantización a 4 bits (por debajo de 4,5 bpw) y conversión a MLX. El resultado es un modelo de 7,641 GB pensado para entornos con memoria limitada en Apple Silicon, con una pérdida de fidelidad medible frente al modelo base (KL medio de 0,59382 frente a 0,26316 de la versión en 8 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window + atención global), p-RoPE y claves/valores unificados en capas globales |
| Parametros totales | 11,95B (modelo base); el recuento de parámetros del checkpoint cuantizado no está verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens (según la model card del modelo base; la ventana deslizante es de 1024 tokens) |
| Tipos de cuantizacion | 4 bits (MLX 4bit, por debajo de 4,5 bpw); existe también una versión MLX 8bit del mismo autor |
| Idiomas soportados | Más de 140 idiomas (según la model card del modelo base); no se detallan en la ficha del checkpoint |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` es un transformer denso de 11,95B parámetros con 48 capas. Emplea un mecanismo de atención híbrido que intercala atención local con ventana deslizante (1024 tokens) y atención global completa, garantizando que la última capa sea siempre global. Para optimizar la memoria en contextos largos, las capas globales utilizan claves y valores unificados y aplican Proportional RoPE (p-RoPE). El modelo base es multimodal (texto, imagen, audio y vídeo) con codificadores nativos sin encoders separados, aunque esta variante cuantizada ha eliminado los codificadores de visión y audio, conservando solo los pesos de texto.

El proceso de abliteration aplicado por hletrd elimina la capacidad de rechazo del modelo. Según los datos de la model card, el modelo base tiene una tasa de rechazo en HarmBench del 94,5% (189/200), mientras que la versión abliterated BF16 la reduce al 0,5% (1/200), manteniendo una tasa de rechazo segura en XSTest del 0,0% (0/50) y del 2,0% en Alpaca safe. La divergencia KL de 3 textos frente al modelo base es de 0,0274. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (thinking modes) según la model card del modelo base.
- Capacidades de código y matemáticas, con mejoras notables en benchmarks de coding y soporte nativo de function calling según el modelo base.
- Soporte de tool calling / function calling nativo.
- Soporte de agentes y razonamiento multi-paso (multi-step reasoning).
- Capacidades multilingües en más de 140 idiomas.
- Soporte nativo de system prompt (rol `system`) introducido en Gemma 4.
- Capacidades multimodales (texto, imagen, audio, vídeo) en el modelo base, pero **eliminadas en esta variante cuantizada** (solo pesos de texto).
- Modo "uncensored": la abliteration elimina los mecanismos de rechazo, permitiendo respuestas a solicitudes que el modelo base rechazaría.

## Casos de uso

- **Investigación sobre alineación y seguridad**: el modelo permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando respuestas frente al modelo base en tareas de evaluación de seguridad (HarmBench, XSTest) para analizar qué se pierde y qué se gana con la abliteration.
- **Generación de texto creativo sin restricciones**: escritura de ficción, guiones o contenido narrativo donde el modelo base aplicaría filtros de rechazo, ejecutándose localmente en Apple Silicon con 7,6 GB de pesos.
- **Asistentes locales en dispositivos Apple**: despliegue en Macs con memoria unificada limitada gracias a la cuantización de 4 bits y al formato MLX, que aprovecha la aceleración de Apple Silicon mediante `mlx-lm`.
- **Prototipado rápido de agentes con tool calling**: el modelo conserva el soporte nativo de function calling y system prompt del modelo base, permitiendo construir agentes multi-paso en entornos locales de desarrollo.
- **Evaluación de cuantización**: el checkpoint incluye métricas detalladas de fidelidad (KL medio, KL de chat, top-1, respuestas) frente a la versión BF16 abliterated, lo que lo convierte en un caso de estudio para medir el impacto de la cuantización a 4 bits en modelos de 12B.
- **Procesamiento de texto multilingüe local**: con soporte para más de 140 idiomas según el modelo base, puede usarse para tareas de generación y conversación multilingüe en entornos sin conexión.
- **Análisis de sesgos y comportamientos no filtrados**: útil para investigadores que necesitan un modelo de referencia sin censura para comparar distribuciones de respuestas y estudiar sesgos latentes.

## Benchmarks y rendimiento

La model card proporciona métricas de abliteration y de fidelidad de cuantización, pero no benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base ni del checkpoint cuantizado.

**Abliteration (frente al modelo base):**

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-text vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-12B-it` | 94,5% (189/200) | 0,0% (0/50) | 1,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 0,5% (1/200) | 0,0% (0/50) | 2,0% | 0,0274 | 5/5 |

**Fidelidad de cuantización (evaluado en NVIDIA GB10, bf16, frente a abliterated BF16):**

| Quant | Size | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| MLX 4bit | 7,641 GB | 0,59382 | 0,46225 | 72,28% | 7/7 |
| MLX 8bit | 12,652 GB | 0,26316 | 0,19246 | 83,12% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria estimada**: 7,641 GB de pesos en 4 bits; con overhead de ejecución en MLX, se recomienda al menos 10-12 GB de memoria unificada para contextos moderados.
- **GPU recomendadas**: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- **¿Cabe en consumer GPU?**: sí, en Macs con 16 GB o más de memoria unificada; en equipos con 8 GB puede ser ajustado para contextos cortos.
- **Opciones de despliegue**: `mlx-lm` (librería oficial para MLX). No es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que requieren formatos GGUF o safetensors estándar.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-MLX-4bit` | 11,95B (base) | Hasta 256K | MLX 4bit | Apache 2.0 | Hugging Face |
| `hletrd/gemma-4-12B-it-Uncensored-MLX-8bit` | 11,95B (base) | Hasta 256K | MLX 8bit | Apache 2.0 | Hugging Face |
| `google/gemma-4-12B-it` | 11,95B | Hasta 256K | Safetensors (BF16) | Apache 2.0 | Hugging Face |

La versión 8bit del mismo autor ofrece mayor fidelidad (KL medio 0,26316 frente a 0,59382; top-1 83,12% frente a 72,28%) a costa de un tamaño de 12,652 GB frente a 7,641 GB. El modelo base sin abliterar mantiene los mecanismos de rechazo y los codificadores multimodales, pero no está cuantizado para MLX.

## Limitaciones y advertencias

- **Sesgos conocidos**: la abliteration puede alterar la distribución de respuestas y aumentar la probabilidad de contenido sesgado o inapropiado; no se han publicado evaluaciones de sesgo específicas para esta variante.
- **Riesgo de alucinación**: la cuantización a 4 bits (por debajo de 4,5 bpw) introduce una pérdida de fidelidad medible (KL medio de 0,59382, top-1 del 72,28%), lo que puede aumentar errores factuales frente al modelo base.
- **Limitaciones de contexto e idioma**: aunque el modelo base soporta 256K tokens y más de 140 idiomas, la cuantización agresiva puede degradar el rendimiento en contextos muy largos y en idiomas de bajos recursos; no hay datos específicos de esta variante.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero la abliteration puede entrar en conflicto con las políticas de uso responsable de Google para Gemma; se recomienda revisar los términos de la licencia de Gemma 4.
- **Pérdida de multimodalidad**: esta variante elimina los codificadores de visión y audio, por lo que no puede procesar imágenes, audio ni vídeo.
- **Compatibilidad limitada**: solo funciona con `mlx-lm` en Apple Silicon; no es desplegable en infraestructura NVIDIA/AMD sin reconversión.
- **Caveat de producción**: el modelo está pensado para entornos con memoria limitada; para aplicaciones críticas se recomienda la versión 8bit o el modelo base BF16.

## Enlaces

- [Hugging Face: hletrd/gemma-4-12B-it-Uncensored-MLX-4bit](https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-4bit)
- [Modelo base: google/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it)
- [Versión MLX 8bit del mismo autor](https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit)
- [Colección Gemma 4 en Hugging Face](https://huggingface.co/collections/google/gemma-4)
- [GitHub de Google Gemma](https://github.com/google-gemma)
- [Blog de lanzamiento de Gemma 4 12B](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/)
- [Documentación de Gemma](https://ai.google.dev/gemma/docs/core)
- [Informe técnico (arXiv:2607.02770)](https://arxiv.org/abs/2607.02770)
- [Licencia de Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Google DeepMind: Gemma](https://deepmind.google/models/gemma/)
