# losercheers/Qwen3.5-9B-Base-CPT-0.25newcoding-0.2newmath-0.18newstem-seed2333

## Resumen

Qwen3.5-9B-Base es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo base preentrenado, no ajustado para conversación directa, pensado para fine-tuning, experimentos de aprendizaje en contexto y desarrollo de investigación. Combina una arquitectura híbrida de Gated Delta Networks (atención lineal) con atención con compuertas y una FFN de tipo Mixture-of-Experts disperso, lo que permite inferencia de alto rendimiento con baja latencia.

El modelo tiene 9.000 millones de parámetros, dimensión oculta de 4096, 32 capas y un vocabulario de 248.320 tokens. Su contexto nativo es de 262.144 tokens, extensible hasta 1.010.000. La versión publicada por el usuario losercheers es un checkpoint derivado (CPT, continued pre-training) con mezcla de datos de código, matemáticas y STEM, identificada en el nombre del repositorio.

La relevancia actual radica en su enfoque multimodal unificado (fusión temprana de tokens de visión y texto), su arquitectura híbrida eficiente y su cobertura de 201 idiomas y dialectos, lo que lo posiciona como base para agentes multimodales y despliegues globales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention + FFN (MoE disperso) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers/vLLM) |
| Idiomas soportados | 201 idiomas y dialectos (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 17,9 GB) |

Otros datos técnicos de la model card: dimensión oculta 4096, 32 capas, layout oculto 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimensión 128), Gated Attention con 16 cabezas Q y 4 KV (dimensión 256, RoPE 64), FFN con dimensión intermedia 12288, embedding y salida LM de 248.320 (padded), MTP entrenado con multi-steps.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido. El layout alterna bloques de Gated DeltaNet (atención lineal con estado recurrente) y Gated Attention (atención completa con compuertas), intercalados con FFN. Esta combinación busca reducir el coste computacional de la atención en contextos largos manteniendo capacidad expresiva. El modelo incluye un codificador de visión con fusión temprana de tokens multimodales, lo que le permite procesar entradas de imagen y texto de forma conjunta.

El entrenamiento consta de preentrenamiento y postentrenamiento. La model card menciona escalado de reinforcement learning en entornos de millones de agentes con distribuciones de tareas progresivamente complejas, así como infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto. No se detallan el número exacto de tokens de entrenamiento ni la composición del dataset. El checkpoint concreto de losercheers añade continued pre-training con proporciones indicadas en el nombre (0.25 coding, 0.2 math, 0.18 stem, seed 2333), aunque no se especifica el volumen de tokens ni el procedimiento exacto.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 262.144 tokens (extensible a más de un millón).
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión con fusión temprana.
- Capacidades de código, matemáticas y STEM reforzadas en este checkpoint concreto por el continued pre-training.
- Soporte multilingüe amplio: 201 idiomas y dialectos según la model card.
- Tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir LoRA/PEFT eficiente con la plantilla de chat oficial, sin necesidad de reentrenar embeddings.
- Compatibilidad con tool calling y agentes multietapa según las capacidades declaradas del modelo base Qwen3.5 (la model card destaca entrenamiento con RL en entornos de agentes).
- MTP (multi-token prediction) entrenado con multi-steps, útil para decodificación especulativa.
- Modo de razonamiento extendido: no disponible en la información proporcionada para este checkpoint base.

## Casos de uso

- Fine-tuning para dominio específico: al ser un modelo base con tokens de control entrenados, se puede aplicar LoRA/PEFT sobre la plantilla de chat oficial sin reentrenar embeddings, reduciendo coste y tiempo de adaptación.
- Generación de código en producción: el checkpoint incorpora continued pre-training con 0,25 de peso en coding; puede integrarse en pipelines de CI/CD para autocompletado, revisión de código y generación de tests.
- Razonamiento matemático y STEM: la mezcla de entrenamiento incluye 0,2 de math y 0,18 de STEM, adecuado para asistentes de resolución de problemas técnicos y educativos.
- Atención al cliente multimodal: con contexto de 262.144 tokens y entrada de imagen, puede gestionar conversaciones multi-turno largas con adjuntos visuales (capturas, documentos escaneados).
- Agentes autónomos multietapa: el entrenamiento con RL en entornos de agentes y el soporte de tool calling lo hacen adecuado para orquestación de tareas con múltiples llamadas a herramientas.
- Análisis de documentos extensos: la ventana de contexto extensible hasta 1.010.000 tokens permite procesar informes, contratos o bases de código completas en una sola pasada.
- Despliegue multilingüe global: con 201 idiomas y dialectos, sirve para aplicaciones de traducción, atención al cliente y generación de contenido en mercados regionales.
- Investigación en aprendizaje en contexto: la model card indica explícitamente que el uso previsto incluye experimentos de in-context learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18 GB en FP16/BF16 (9B parámetros × 2 bytes); ~9-10 GB en cuantización de 8 bits; ~5-6 GB en cuantización de 4 bits.
- GPU recomendadas: A100 40/80 GB, H100, H200 para producción con contexto largo; L40S o RTX A6000 para despliegue intermedio.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto moderado, o en RTX 3090/4080 con cuantización 4/8 bits.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang (mencionados en la model card); llama.cpp y Ollama no están confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles. La arquitectura híbrida (Gated DeltaNet) está diseñada para reducir latencia y coste en contextos largos, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-Base (este checkpoint) | ~9B | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face |
| Qwen3-8B | ~8B | 32.768 (extensible) | Apache 2.0 | Hugging Face |
| Llama 3.1 8B | ~8B | 131.072 | Llama 3.1 Community | Hugging Face |
| Gemma 2 9B | ~9B | 8.192 | Gemma Terms | Hugging Face |

Nota: los datos de Qwen3-8B, Llama 3.1 8B y Gemma 2 9B son de referencia general; no se dispone de comparativas de rendimiento publicadas para este checkpoint concreto. La principal ventaja diferencial de Qwen3.5-9B-Base es la ventana de contexto (262.144 nativo, extensible a más de un millón), la arquitectura híbrida con atención lineal y el soporte multimodal nativo.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no está ajustado para interacción directa; su uso previsto es fine-tuning e investigación, no chat sin adaptación.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de fiabilidad para este checkpoint.
- El checkpoint de losercheers es una derivación con continued pre-training sobre código, matemáticas y STEM; el impacto de esa mezcla en capacidades generales no está documentado.
- No se especifican sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 puede tener términos adicionales; se recomienda revisar el LICENSE enlazado en la model card.
- La arquitectura híbrida (Gated DeltaNet + Gated Attention) puede no estar soportada por todas las herramientas de inferencia; la model card solo confirma Transformers, vLLM y SGLang.
- El tamaño del repo (17,9 GB) implica pesos en precisión completa; el despliegue en producción requiere cuantización para reducir huella de memoria.
- No se han publicado benchmarks ni evaluaciones de rendimiento para este checkpoint concreto.

## Enlaces

- Hugging Face: https://huggingface.co/losercheers/Qwen3.5-9B-Base-CPT-0.25newcoding-0.2newmath-0.18newstem-seed2333
- Modelo base Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/main/LICENSE
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
