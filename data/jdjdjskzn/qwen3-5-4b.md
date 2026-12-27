# Jdjdjskzn/Qwen3.5-4B

## Resumen
Qwen3.5-4B es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Qwen (Alibaba), en este caso redistribuido en el Hub bajo el identificador Jdjdjskzn/Qwen3.5-4B como finetune del modelo base Qwen/Qwen3.5-4B-Base. Con 4.659.865.088 parámetros totales y un repositorio de 9,3 GB en formato safetensors, está orientado a tareas conversacionales que combinan texto e imagen.

El modelo emplea una arquitectura híbrida que combina Gated Delta Network (atención lineal) con atención con compuertas y una red de alimentación con expertos dispersos, lo que reduce el coste de inferencia frente a un transformer denso equivalente. La ventana de contexto nativa es de 262.144 tokens, extensible hasta 1.010.000, y la model card declara soporte para 201 idiomas y dialectos.

Su relevancia actual reside en que integra visión y lenguaje en una misma base preentrenada con fusión temprana, compitiendo con modelos densos de mayor tamaño en razonamiento, código y comprensión visual. Se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales declaradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated Delta Network (atención lineal) + Gated Attention + FFN con MoE disperso; encoder de visión incluido |
| Parámetros totales | 4.659.865.088 (etiquetado como 4B en la model card) |
| Parámetros activos | No disponible de forma explícita; la model card indica MoE disperso pero no cuantifica expertos activos por token |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; compatible con cuantización en runtime vía vLLM, SGLang y KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos según la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El bloque de lenguaje tiene 32 capas con una distribución interna de 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), dimensión oculta de 2.560 y FFN con dimensión intermedia de 9.216. La Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE de dimensión 64. El vocabulario tiene 248.320 entradas con embedding atado (tied) a la salida y relleno (padded).

El entrenamiento combina preentrenamiento y postentrenamiento con fusión temprana multimodal, de forma que los tokens de imagen y texto se procesan conjuntamente desde las primeras fases. La model card menciona escalado de RL en entornos multimillonarios en número de agentes y entrenamiento con multi-steps de MTP (multi-token prediction), además de una infraestructura de RL asíncrona. No se detalla el número exacto de tokens de entrenamiento ni la composición del dataset, ni si se aplicó DPO.

## Capacidades
- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Comprensión visual: descripción, análisis y respuesta sobre imágenes dentro de la misma interfaz conversacional.
- Razonamiento y conocimiento STEM según los benchmarks publicados por Qwen.
- Capacidad de código y agentes, evaluada por el autor en comparativas con GPT-OSS y Qwen3.
- Contexto largo: 262.144 tokens nativos, extensible a más de un millón.
- Multilingüe: 201 idiomas y dialectos declarados.
- Compatibilidad con tool calling y despliegue agéntico: la model card menciona scaffolds de agentes y orquestación de entornos, aunque no detalla el formato exacto de function calling.
- Multi-token prediction (MTP) entrenado con múltiples pasos, orientado a decodificación especulativa y mayor throughput.
- Etiquetas think soportadas según el ecosistema Qwen3.5; la model card no detalla su funcionamiento para la variante 4B.

## Casos de uso
- Atención al cliente automatizada: conversaciones multi-turno con 262.144 tokens de contexto permiten mantener historial extenso de tickets, adjuntos y transcripciones sin truncado.
- Análisis documental con imágenes: extracción y resumen de documentos escaneados, capturas de pantalla o informes con gráficos, combinando el encoder de visión con el bloque de lenguaje en una sola llamada.
- Asistente de código en pipeline de CI/CD: el modelo puede recibir imágenes de errores de build o logs y proponer correcciones, integrándose mediante vLLM o SGLang con compatibilidad con tool calling.
- Moderación multimodal: revisión de imágenes y texto asociados para detectar contenido inapropiado, apoyándose en soporte multilingüe de 201 idiomas.
- Procesamiento de flujos agénticos: su arquitectura híbrida con atención lineal reduce el coste de contexto largo, apta para agentes que acumulan historial de pasos y observaciones.
- Accesibilidad: descripción automática de imágenes y generación de texto alternativo en 201 idiomas para plataformas de contenido.
- Análisis de tablas y figuras científicas: razonamiento STEM con entrada visual para resumir resultados en figuras o interpretar gráficas.
- Despliegue en GPU de consumo: con ~4,66B de parámetros, puede ejecutarse en tarjetas como RTX 4090 o RTX 3090 en cuantización de 4-8 bits para aplicaciones locales de visión y chat.

## Benchmarks y rendimiento
Resultados publicados en la model card para la familia Qwen3.5 (columna Qwen3.5-4B) frente a GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507 y Qwen3.5-9B:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | 82,5 (dato no disponible en la tabla original para 9B en este campo) | no disponible |

La información proporcionada está truncada tras la fila de MMLU-Redux, por lo que el resto de resultados (STEM, código, visión, agentes) no están disponibles en el material recibido. No se han publicado en la información disponible resultados de HumanEval, GSM8K ni benchmarks de visión concretos.

## Requisitos de hardware
- VRAM estimada: en fp16/bf16, los pesos requieren aproximadamente 9,3 GB; en cuantización de 8 bits, alrededor de 5 GB; en 4 bits, en torno a 2,5-3 GB, sin contar el espacio para KV cache.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para producción con contexto largo; RTX 4090/3090 (24 GB) suficientes en fp16 para contexto moderado y en cuantización 4-8 bits para contexto extendido.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 o superiores en cuantización de 4-8 bits; en GPUs de 16 GB es viable en 4 bits con contexto reducido.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers según la model card; también es compatible con llama.cpp/Ollama mediante conversión a GGUF, aunque no está declarado explícitamente en la documentación.
- Latencia y throughput: no disponibles. La model card menciona inferencia de alto rendimiento por la arquitectura híbrida pero no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro (publicado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (este repositorio) | ~4,66B | 262.144 nativo, hasta 1.010.000 | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | No disponible en la información recibida | No disponible | 82,5 | Apache 2.0 | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B totales, 3B activos | No disponible | 80,9 | Apache 2.0 | Hugging Face |
| Qwen3-Next-80B-A3B-Thinking | 80B totales, 3B activos | No disponible | 82,7 | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | 20B | No disponible | 74,8 | No disponible | No disponible |
| GPT-OSS-120B | 120B | No disponible | 80,8 | No disponible | No disponible |

La comparativa muestra que Qwen3.5-4B queda por debajo de los modelos de mayor tamaño en MMLU-Pro, pero con un coste de parámetros muy inferior. No se dispone en el material recibido de comparativas con modelos de la misma categoría multimodal (por ejemplo, Llama 3.2 Vision, Gemma 3 o Phi-4-multimodal).

## Limitaciones y advertencias
- Sesgos: la model card no documenta sesgos específicos; al ser un modelo entrenado con web a gran escala y 201 idiomas, es esperable sesgo cultural y lingüístico desigual entre idiomas.
- Riesgo de alucinación: como modelo generativo de 4B, puede producir contenido incorrecto en conocimiento factual, análisis de imágenes o razonamiento matemático, especialmente en dominios poco representados.
- Idiomas: aunque declara 201 idiomas y dialectos, no se detalla el rendimiento por idioma; el soporte puede ser desigual y el rendimiento en español/lenguas regionales no se ha medido aquí.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio se atribuye a un usuario distinto del autor original (Jdjdjskzn) sobre Qwen/Qwen3.5-4B-Base; conviene verificar la correspondencia de pesos y configuración antes de uso en producción.
- Contexto extensible: la extensión hasta 1.010.000 tokens no está acompañada en la información recibida de datos sobre degradación de calidad en longitudes extremas.
- Visión: la model card no detalla resolución de imagen, número máximo de imágenes por prompt ni política de entrada multimodal; deben comprobarse en la configuración del modelo.
- Reputación del repositorio: 0 descargas y 0 likes en el momento de la consulta; se recomienda contrastar con el repositorio oficial de Qwen antes de adoptarlo.

## Enlaces
- Repositorio del modelo: https://huggingface.co/Jdjdjskzn/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia referenciada: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog oficial de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Logo/referencia de la familia: https://qianwen-res.oss-accelerate.aliyuncs.com/logo_qwen3.5.png
- Gráfica de benchmarks: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
