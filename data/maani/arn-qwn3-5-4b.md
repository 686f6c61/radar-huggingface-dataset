# Maani/ARN.QWN3.5-4B

## Resumen

ARN.QWN3.5-4B es una cuantización GGUF publicada por el usuario Maani a partir de los pesos de Qwen3.5-4B, un modelo multimodal de tipo imagen-texto-a-texto desarrollado por el equipo Qwen (Alibaba). El repositorio redistribuye los pesos cuantizados originalmente por Unsloth (Unsloth Dynamic 2.0) y está pensado para ejecución local con llama.cpp y derivados, no para entrenamiento.

El modelo base Qwen3.5-4B integra un codificador de visión con un modelo de lenguaje causal de 4.205.751.296 parámetros, arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención con compuertas, y un contexto nativo de 262.144 tokens extensible hasta 1.010.000. La versión cuantizada ocupa 7,7 GB en el repositorio y mantiene la licencia Apache 2.0 del modelo original.

Su relevancia actual radica en que permite desplegar un modelo multimodal con contexto muy largo en hardware de consumo, algo que las versiones en precisión completa (BF16) no permiten en GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Gated Attention, con codificador de visión |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | No aplica (no es MoE en esta variante; el modelo base emplea FFN denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 2.0, con imatrix) |
| Idiomas soportados | 201 idiomas y dialectos según la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7,7 GB); el modelo base está en safetensors para Transformers |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de 32 capas con dimensión oculta 2560 y layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE de dimensión 64. El FFN tiene dimensión intermedia 9216, el vocabulario es de 248.320 tokens (embeddings atados a la salida) y se entrenó con MTP (multi-token prediction) en varios pasos.

El entrenamiento del modelo base combina preentrenamiento y postentrenamiento con fusión temprana de tokens multimodales, RL a escala en entornos multiagente y cobertura lingüística ampliada a 201 idiomas. La cuantización de este repositorio se generó con Unsloth Dynamic 2.0 e imatrix, técnica que ajusta la precisión por capa según la importancia de los pesos. No se dispone de detalle sobre el dataset exacto, número de tokens de entrenamiento ni si hubo DPO o RLHF específico en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Comprensión visual: la pipeline es image-text-to-text, con codificador de visión integrado.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think en el modelo base).
- Generación de código y matemáticas, según los benchmarks del modelo base.
- Soporte de tool calling y function calling (capacidad heredada de la familia Qwen3.5).
- Uso en agentes y entornos multi-paso, con RL entrenado en entornos multiagente.
- Multilingüe: 201 idiomas y dialectos según la model card.
- Predicción multi-token (MTP) entrenada en el modelo base.
- Compatible con endpoints de Hugging Face y con la librería transformers.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos de productos junto con texto en conversaciones multi-turno, aprovechando la ventana de 262.144 tokens para mantener historial extenso.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o informes escaneados combinando OCR visual y razonamiento textual en una sola pasada.
- Asistentes de código en local: integración en editores o pipelines de CI/CD mediante tool calling, con la ventaja de ejecutarse en GPU de consumo gracias a la cuantización GGUF.
- Automatización de agentes con contexto largo: tareas de investigación o navegación donde se acumulan muchos documentos e imágenes y se necesita contexto de cientos de miles de tokens.
- Despliegue en entornos con privacidad estricta: al ejecutarse localmente con llama.cpp, permite procesar datos sensibles (imágenes médicas, documentos internos) sin salida a la nube.
- Prototipado rápido de aplicaciones visión-lenguaje: la cuantización GGUF reduce la barrera de entrada para probar pipelines multimodales en estaciones de trabajo sin GPUs de datacenter.
- Traducción y atención multilingüe: cobertura de 201 idiomas para sistemas de soporte o contenido en mercados internacionales.

## Benchmarks y rendimiento

La model card del modelo base incluye una tabla comparativa de benchmarks de lenguaje frente a GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507 y Qwen3.5-9B, pero los valores numéricos no están disponibles en la información proporcionada (la tabla aparece truncada). No se han publicado resultados de benchmarks específicos para esta cuantización GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 7,7 GB; según la cuantización elegida (Q4, Q5, Q8), la inferencia requiere aproximadamente entre 4 y 8 GB de VRAM, más overhead de contexto KV.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4080 o superiores para cuantizaciones altas; GPUs de 8-12 GB (RTX 3060 12GB, RTX 4070) para cuantizaciones Q4.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 8 GB o más usando cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo base en safetensors), SGLang y KTransformers según la model card del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARN.QWN3.5-4B (esta cuantización) | 4B | 262.144 (extensible a 1.010.000) | Sí | Apache 2.0 | GGUF en HF |
| Qwen3.5-4B (base) | 4B | 262.144 (extensible a 1.010.000) | Sí | Apache 2.0 | Safetensors en HF |
| Qwen3.5-9B | 9B | 262.144 (extensible a 1.010.000) | Sí | Apache 2.0 | HF |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | No disponible | No | Apache 2.0 | HF |

La comparativa de rendimiento frente a estos modelos aparece en la model card del base, pero sin valores numéricos disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización GGUF introduce pérdida de precisión respecto al modelo base en BF16; el impacto exacto en tareas multimodales no está documentado en este repo.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas de razonamiento complejo o contextos muy largos.
- La información sobre sesgos específicos no está disponible en la documentación proporcionada.
- El contexto extensible a 1.010.000 tokens puede degradar la calidad si no se ajusta correctamente la configuración de RoPE.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen3.5-4B.
- El repositorio tiene 0 likes y 1335 descargas; es una cuantización de terceros, no oficial de Qwen ni de Unsloth, por lo que la reproducibilidad y el soporte dependen del autor.
- No se especifican idiomas concretos ni evaluación de calidad por idioma en esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maani/ARN.QWN3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos GGUF originales de Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Guía de ejecución local de Qwen3.5 (Unsloth): https://unsloth.ai/docs/models/qwen3.5
- Documentación de Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guía de fine-tuning de Qwen3.5: https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
