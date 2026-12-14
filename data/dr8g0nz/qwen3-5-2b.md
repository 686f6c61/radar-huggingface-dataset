# Dr8g0nZ/Qwen3.5-2B

## Resumen

Qwen3.5-2B es un modelo de lenguaje causal con codificador de visión de 2B parámetros desarrollado por el equipo Qwen (Alibaba). Se distribuye como modelo post-entrenado en formato Hugging Face Transformers bajo licencia Apache 2.0, y esta ficha concreta corresponde a un repositorio de terceros (Dr8g0nZ/Qwen3.5-2B) que replica los pesos del modelo base Qwen/Qwen3.5-2B-Base.

La propuesta técnica de Qwen3.5 combina una arquitectura híbrida de Gated Delta Networks (atención lineal) con atención con compuertas y una mezcla dispersa de expertos, orientada a inferencia de alto rendimiento con baja latencia. El modelo integra visión y lenguaje mediante fusión temprana sobre tokens multimodales, y declara soporte para 201 idiomas y dialectos con una ventana de contexto nativa de 262.144 tokens.

Su relevancia radica en que, con solo 2B parámetros, compite con modelos de la generación anterior de mayor tamaño en razonamiento, código, agentes y comprensión visual, lo que lo hace adecuado para prototipado, ajuste fino específico y despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Gated Attention, con FFN y MTP; codificador de visión |
| Parametros totales | 2.274.069.824 (2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16/fp16; cuantizaciones GGUF/AWQ no publicadas en la información disponible) |
| Idiomas soportados | 201 idiomas y dialectos (declarado por el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador de visión. El bloque de lenguaje tiene 24 capas con dimensión oculta 2048, layout 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), dimensión intermedia de FFN de 6144 y embedding de tokens de 248.320 (con padding, atado a la salida LM). La Gated DeltaNet usa 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. Incluye MTP (multi-token prediction) entrenado con varios pasos.

El entrenamiento pasa por pre-entrenamiento y post-entrenamiento, con fusión temprana sobre tokens multimodales y un pipeline de RL escalado a entornos de millones de agentes con distribuciones de tareas progresivamente complejas. La infraestructura de entrenamiento declara una eficiencia multimodal cercana al 100 % respecto al entrenamiento solo de texto. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO de forma explícita.

## Capacidades

- Generación de texto y razonamiento en modo instructivo, con modo "thinking" opcional (etiquetas think).
- Comprensión de imágenes y texto (pipeline image-text-to-text), incluyendo razonamiento visual.
- Generación y razonamiento de código, matemáticas y tareas de agentes.
- Soporte de tool calling / function calling y razonamiento multi-paso.
- Capacidades multilingües declaradas en 201 idiomas y dialectos.
- Contexto largo nativo de 262.144 tokens, útil para documentos extensos.
- Compatibilidad con vLLM, SGLang, KTransformers y Transformers.
- Decodificación especulativa mediante MTP (multi-token prediction).

## Casos de uso

- Prototipado rápido de asistentes conversacionales: con 2B parámetros y contexto de 262.144 tokens, permite iterar prompts y flujos multi-turno en portátiles o GPUs de consumo antes de escalar a modelos mayores.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con historial largo y puede consultar bases de conocimiento extensas sin truncar contexto.
- Generación de código asistida en pipelines de CI/CD: el soporte de tool calling permite integrarlo en agentes que ejecutan tests, abren PRs o consultan documentación.
- Ajuste fino específico de dominio: al ser un modelo pequeño y con licencia Apache 2.0, es viable reentrenar con LoRA/QLoRA sobre datos propios (legal, médico, soporte interno) en una sola GPU.
- Análisis de documentos con imágenes: el codificador de visión permite extraer información de capturas, formularios o diagramas junto con texto en un único pipeline.
- Agentes autónomos de bajo coste: el entrenamiento con RL en entornos multi-agente y el soporte de MTP lo hacen adecuado para orquestaciones con muchas llamadas y presupuesto ajustado.
- Evaluación comparativa y benchmarking interno: útil como baseline ligero para medir regresiones antes de desplegar modelos más grandes.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo instructivo, sin thinking):

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

El resto de la tabla de benchmarks (código, matemáticas, visión y modo thinking) no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 4,6 GB para los pesos (tamaño del repo), más overhead de activaciones y KV cache; en la práctica, 6-8 GB para contexto moderado.
- En cuantización de 8 bits: en torno a 2,5-3 GB; en 4 bits: en torno a 1,5-2 GB (estimaciones, no publicadas en la información disponible).
- GPU recomendadas para producción: A100 40 GB, H100 80 GB o L40S para servir con vLLM/SGLang a concurrencia alta.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; también en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers; llama.cpp/Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura híbrida con atención lineal y MTP está orientada a reducir latencia y coste.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro (instruct) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B | 2B | 262.144 | 55,3 | Apache 2.0 | Hugging Face (este repo y Qwen oficial) |
| Qwen3-1.7B | 1,7B | no disponible | 40,2 | Apache 2.0 | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible | 69,6 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B | 0,8B | no disponible | 29,7 | Apache 2.0 | Hugging Face |

Frente a Qwen3-1.7B, Qwen3.5-2B mejora claramente en MMLU-Pro (+15,1), MMLU-Redux (+4,8) y C-Eval (+4,2) con un tamaño similar. Frente a Qwen3-4B-2507, queda por debajo en conocimiento general pero con la mitad de parámetros y contexto nativo mucho mayor.

## Limitaciones y advertencias

- Es un modelo de 2B parámetros: el conocimiento factual y el razonamiento complejo son limitados en comparación con modelos de 7B-70B; se recomienda validar salidas en dominios críticos.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en preguntas abiertas y contextos largos.
- La model card indica que los usos previstos son prototipado, ajuste fino específico e investigación; no está pensado como modelo de producción de alta exigencia sin evaluación previa.
- El repositorio Dr8g0nZ/Qwen3.5-2B es una réplica de terceros con 0 descargas y 0 likes; para producción conviene usar el repositorio oficial Qwen/Qwen3.5-2B.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar el LICENSE enlazado en el repo oficial por si incluye términos adicionales.
- No se han publicado en la información disponible detalles sobre sesgos, idiomas con cobertura desigual ni comportamiento en contextos de 262.144 tokens más allá de la declaración del autor.
- El modo thinking consume más tokens y latencia; en despliegues con presupuesto ajustado conviene desactivarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dr8g0nZ/Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Modelo oficial (referenciado en la licencia): https://huggingface.co/Qwen/Qwen3.5-2B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
