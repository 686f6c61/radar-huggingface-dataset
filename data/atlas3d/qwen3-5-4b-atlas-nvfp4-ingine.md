# Atlas3D/Qwen3.5-4B-atlas-nvfp4-ingine

## Resumen
Atlas3D/Qwen3.5-4B-atlas-nvfp4-ingine es un derivado del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario Atlas3D en Hugging Face. Se trata de un modelo multimodal de tipo imagen-texto-a-texto, pensado para conversación y con licencia Apache 2.0. El autor lo distribuye en formato transformers con pesos safetensors, con un total de 3.289.343.488 parámetros y un tamaño de repositorio de 4,8 GB. El sufijo "nvfp4" del identificador apunta a una cuantización FP4 (formato NVFP4), aunque la model card no ofrece una ficha técnica específica de ese proceso.

El modelo hereda la arquitectura híbrida de Qwen3.5: una combinación de Gated DeltaNet (atención lineal) con atención con compuerta y una red feed-forward, organizada en un patrón de 8 bloques de (3 × Gated DeltaNet → FFN) y (1 × Gated Attention → FFN). Dispone de un contexto nativo de 262.144 tokens, extensible hasta 1.010.000, y soporte de MTP entrenado en varios pasos. La model card declara soporte para 201 idiomas y dialectos.

Su relevancia práctica es doble: por un lado, permite desplegar un modelo multimodal de rango 4B con ventanas de contexto muy largas; por otro, la versión cuantizada en NVFP4 reduce el consumo de memoria, lo que facilita considerar GPUs de gama de consumo con 4.8 GB de pesos. No obstante, el repositorio tiene 0 descargas y 0 likes, y no se han publicado resultados de benchmarks específicos para esta variante cuantizada, por lo que debe tratarse como un artefacto experimental hasta validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Gated Attention + FFN, con codificador visual; transformer causal multimodal |
| Parámetros totales | 3.289.343.488 (metadatos del Hub); 4B según la model card del modelo base |
| Parámetros activos | No disponible (no se especifica que sea MoE en esta ficha) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantización | NVFP4 (según el identificador); pesos safetensors en el repo |
| Idiomas soportados | 201 idiomas y dialectos según la model card del base; idiomas de esta variante no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
La arquitectura combina bloques de Gated DeltaNet con atención lineal y bloques de Gated Attention clásica. Según los datos heredados del base, la dimensión oculta es 2560, hay 32 capas y el embedding de tokens tiene 248.320 entradas (con padding), compartido con la salida del LM (tied embeddings). En Gated DeltaNet hay 32 cabezas lineales para V y 16 para QK, con dimensión de cabeza 128. En Gated Attention hay 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de RoPE 64. La FFN tiene dimensión intermedia 9216. El modelo incorpora un codificador visual para tareas imagen-texto-a-texto y soporta MTP entrenado en varios pasos.

El entrenamiento del modelo base Qwen3.5 contempla preentrenamiento y postentrenamiento con fusión temprana de tokens multimodales, y la model card menciona escalado de RL en entornos multimillonarios en cuanto a agentes, además de una cobertura lingüística de 201 idiomas. No se dispone de detalles del proceso de cuantización NVFP4 que dio lugar a esta variante específica, ni del volumen de tokens, composición exacta del dataset, ni si se aplicó RLHF/DPO en la variante cuantizada. Conviene tratar la cuantización como una modificación del entorno de inferencia, sin información pública del procedimiento.

## Capacidades
- Generación de texto y razonamiento multimodal (entrada imagen + texto, salida texto).
- Comprensión visual: la model card y el pipeline_tag `image-text-to-text` indican capacidades de entendimiento de imágenes.
- Razonamiento, matemáticas y conocimiento STEM según los benchmarks del modelo base (MMLU-Pro, MMLU-Redux).
- Generación de código y agentes: la model card del base menciona mejoras en reasoning, coding y agents.
- Soporte multilingüe amplio (201 idiomas y dialectos en el modelo base).
- Capacidad de conversación multi-turno.
- Contexto muy largo: 262.144 tokens nativos y extensión hasta 1.010.000, útil para documentos extensos o vídeo/imagen de larga duración.
- MTP (multi-token prediction) para decodificación acelerada.
- Tool calling / function calling: no confirmado explícitamente en la información disponible para esta variante.
- Modo "thinking": la model card del base menciona etiquetas think en modelos relacionados; no se confirma en esta variante.
- Compatibilidad declarada con transformers, vLLM, SGLang y KTransformers según la model card del base.

## Casos de uso
- Atención al cliente multimodal: el modelo permite conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto, recibos) y un contexto de 262.144 tokens, adecuado para historiales de conversación largos con varias imágenes.
- Análisis de documentos largos con imágenes: extracción y razonamiento sobre informes extensos con gráficos o diagramas, gracias al contexto nativo de 262.000 tokens y su extensión hasta 1 millón.
- Generación de código asistida desde diagramas: el modelo multimodal puede interpretar diagramas de arquitectura o capturas de errores y combinar la salida con tareas de programación, integrable en pipelines de desarrollo.
- Agentes en entornos con contexto largo: con MTP y atención lineal, se reduce el coste de inferencia en contextos prolongados, útil para agentes que mantienen estado extenso a lo largo de varios pasos.
- Procesamiento de capturas de aplicaciones en bolsas de trabajo: clasificación y descripción de imágenes en flujos de soporte, con salida en castellano u otros de los 201 idiomas declarados.
- Despliegue en GPU de consumo: la cuantización NVFP4 reduce los pesos a 4.8 GB, permitiendo ejecutar el modelo en una GPU consumer, por ejemplo RTX 4090 con 24 GB, y usar el resto de VRAM para KV cache en contextos largos.
- Análisis de documentos con OCR y razonamiento: lectura de texto en imagen y razonamiento posterior, útil en digitalización de archivos o extracción de datos estructurados.
- Evaluación e investigación: el modelo sirve como banco de pruebas para técnicas de cuantización FP4 o para comparar la preservación de calidad tras cuantizar un multimodal de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta variante cuantizada. Como referencia, la model card del modelo base Qwen3.5-4B muestra los siguientes resultados, comparados con modelos similares de la misma generación:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | 91.5* | 90.9* |

Los valores de MMLU-Redux de Qwen3.5-4B marcados con asterisco corresponden al corte del extracto disponible; no se incluyen en la fuente proporcionada con más precisión. No hay datos de benchmarks específicos para esta variante NVFP4 (por ejemplo, caída de calidad tras cuantizar).

## Requisitos de hardware
- VRAM estimada para inferencia: 4.8 GB de pesos en NVFP4, más sobrecostes de activaciones y KV cache; con contexto corto puede ejecutarse en 8 GB de VRAM, y con contexto largo se recomienda 12–24 GB.
- GPUs recomendadas: NVIDIA H100, A100 o L40S para despliegues en producción; GPUs con soporte FP4 nativo (serie Blackwell) maximizan las ventajas de NVFP4.
- GPU consumer: cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y previsiblemente en RTX 4070 Ti / 4080 (16 GB) para contextos moderados; en GPUs de 8 GB el margen para KV cache es muy reducido.
- Opciones de despliegue: transformers con safetensors (librería declarada); la model card del base menciona vLLM, SGLang y KTransformers. Para GGUF/Ollama no se confirma soporte NVFP4.
- Latencia y throughput: no disponibles para esta variante. El modelo base declara una arquitectura híbrida con alto throughput y baja latencia, y MTP para decodificación especulativa, pero no hay cifras concretas.
- Nota: la cuantización NVFP4 requiere kernels específicos; no todos los backends (por ejemplo, llama.cpp estándar) ejecutan FP4 de forma nativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atlas3D/Qwen3.5-4B-atlas-nvfp4-ingine | 3.289.343.488 (4B según base) | 262.144 (ext. 1M) | Apache 2.0 | Hugging Face (transformers, safetensors, NVFP4) |
| Qwen/Qwen3.5-4B-Base | 4B | 262.144 (ext. 1M) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B (según model card del base) | 262.144 (ext. 1M) | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | 20B | No disponible | No disponible en la fuente | No disponible en la fuente |

Comparativa cualitativa: el modelo Qwen3.5-4B base obtiene 79.1 en MMLU-Pro y 90.9 en MMLU-Redux según la tabla de la model card; el Qwen3.5-9B obtiene 82.5 y 91.5*, con un coste de memoria aproximadamente el doble. La variante de Atlas3D se diferencia del base por el formato NVFP4, con menor huella de memoria y 4.8 GB de repo, a costa de no tener públicamente datos de degradación de calidad por cuantización. No hay un modelo directamente equivalente en NVFP4 publicado en la información disponible.

## Limitaciones y advertencias
- Variante cuantizada sin benchmarks propios: no hay evidencia pública de la caída de precisión respecto al base; debe validarse en la tarea objetivo.
- Repositorio sin adopción ni validación comunitaria: 0 descargas y 0 likes en el momento de la ficha, por lo que conviene verificar integridad y reproducibilidad antes de pasar a producción.
- Riesgo de alucinación propio de un modelo de 4B: en tareas de conocimiento general y razonamiento de varios pasos hay mayor riesgo de errores que en modelos de mayor tamaño.
- Contexto largo: aunque se declaran 262.144 tokens nativos y extensión hasta 1.010.000, el rendimiento efectivo y el coste de KV cache a esas longitudes no están verificados en esta variante.
- Soporte multilenguaje: los 201 idiomas se atribuyen al modelo base; el impacto de la cuantización NVFP4 en idiomas de bajos recursos no está documentado.
- Licencia: Apache 2.0 permite uso comercial, pero la model card enlaza al LICENSE de Qwen3.5-4B; conviene revisar las notas adicionales de licencia, si las hubiera.
- Dependencia de kernels FP4: el despliegue NVFP4 exige soporte de frameworks y hardware; en entornos sin Blackwell puede convertirse en FP8/FP16, perdiendo la ventaja de memoria.
- Function calling y modo thinking: no confirmados específicamente para esta variante; la presencia de etiquetas think en el linaje no garantiza su comportamiento tras la cuantización.
- Entrada de imagen: la resolución, número de imágenes por turno y preprocesado visual no están documentados en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Atlas3D/Qwen3.5-4B-atlas-nvfp4-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
