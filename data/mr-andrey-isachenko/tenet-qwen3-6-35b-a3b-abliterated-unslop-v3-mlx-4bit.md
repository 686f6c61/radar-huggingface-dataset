# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversión a 4 bits para MLX del fine-tune Tenet-Unslop-v3 sobre el modelo base Qwen/Qwen3.6-35B-A3B. Lo publica mr-andrey-isachenko, un laboratorio de investigación unipersonal que opera bajo la marca Tenet Lab. El modelo está pensado para ejecutarse de forma nativa en Apple Silicon mediante las librerías `mlx`, `mlx-lm` y `mlx-vlm`, y se distribuye como pesos safetensors cuantizados con la receta mixta Strata-MLX en lugar de una cuantización uniforme de 4 bits.

El modelo parte de una arquitectura MoE (mixture of experts) de Qwen con 35.107.181.936 parámetros totales, etiquetada en Hugging Face como `qwen3_5_moe`, y conserva capacidades multimodales de tipo image-text-to-text, además de decodificación especulativa con MTP (multi-token prediction). El fine-tune se orienta a eliminar comportamientos de rechazo y "slop" (respuestas genéricas y de baja calidad) del modelo base, según la propia model card, que lo describe como un ajuste quirúrgico de de-refusal y de-slop con el motor Lancet.

La relevancia práctica de esta ficha está en que ofrece un modelo de 35B con mezcla de expertos ejecutable en hardware de Apple, con licencia Apache 2.0 y una batería de evaluaciones publicadas por el autor (IFEval, MATH-500, GSM8K, GPQA Diamond y MMLU-Pro). No obstante, conviene tratarlo como un artefacto de investigación: las métricas no están verificadas de forma independiente y el modelo es una conversión de un fine-tune de terceros, no un modelo oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (`qwen3_5_moe`), multimodal image-text-to-text, con MTP y decodificacion especulativa |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX con receta mixta Strata-MLX (routers MoE y `shared_expert` preservados en BF16/8 bits) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); existe una escalera GGUF separada para llama.cpp/Ollama |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del checkpoint Tenet-35B-A3B-Qwen3.6-Unslop-v3, que a su vez deriva de Qwen/Qwen3.6-35B-A3B. La arquitectura subyacente es una mezcla de expertos de tipo transformer con capacidades multimodales (pipeline image-text-to-text) y soporte de multi-token prediction para decodificación especulativa. La conversión emplea la receta Strata-MLX, que mantiene en BF16 o 8 bits los pesos frágiles —los routers de los expertos (`ffn_gate_inp`) y el `shared_expert`— y solo comprime la capacidad "fría" a 4 bits, de modo que el enrutamiento de expertos no pierde precisión.

En cuanto al entrenamiento, la información disponible solo indica que el modelo base fue sometido a un fine-tune de de-refusal y de-slop (Unslop-v3) mediante el motor Lancet, con datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Las evaluaciones publicadas se midieron sobre el checkpoint padre en FP8 y, según el autor, la conversión Strata-MLX a 4 bits las conserva dentro del ruido de medición.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Razonamiento matemático y resolución de problemas cuantitativos (MATH-500, GSM8K).
- Comprensión de imágenes y tareas image-text-to-text (descripción de gráficos, preguntas sobre imágenes).
- Capacidades multilingües en inglés, chino y ruso.
- Decodificación especulativa mediante MTP, orientada a reducir latencia en Apple Silicon.
- Comportamiento de de-refusal: el fine-tune busca reducir rechazos innecesarios del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking y etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos con imágenes en local: el modelo puede recibir un gráfico o captura y generar una descripción o extracción de datos, ejecutándose íntegramente en un Mac sin enviar datos a la nube, gracias a la pipeline image-text-to-text y a los pesos MLX.
- Asistente conversacional privado en Apple Silicon: con licencia Apache 2.0 y pesos de 22,4 GB en el repositorio, es adecuado para desplegar un chatbot multi-turno en un equipo de sobremesa con memoria unificada amplia, sin dependencia de servicios externos.
- Tutoría de matemáticas y resolución de problemas: sus resultados en MATH-500 (0,824) y GSM8K (0,944 en strict match) lo hacen utilizable para explicar pasos intermedios en problemas cuantitativos, siempre con verificación humana.
- Prototipado de investigación sobre de-refusal: al ser un fine-tune explícito de de-refusal, sirve para estudiar cómo cambia el comportamiento de rechazo respecto al Qwen3.6-35B-A3B original en entornos controlados de evaluación.
- Generación de código y consultas SQL en pipelines internos: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste orientado a tareas de SQL e incidentes; puede emplearse para redactar consultas y borradores de diagnóstico, revisándolos antes de ejecutarlos en producción.
- Evaluación comparativa de cuantizaciones: al existir una escalera GGUF paralela y esta versión MLX 4 bits, resulta útil para medir la degradación entre precisiones en tareas de instrucciones (IFEval) y razonamiento (MMLU-Pro).
- Experimentación multimodal en notebooks: la model card incluye un cuaderno de Colab de un clic, lo que facilita probar el modelo en entornos efímeros antes de invertir en hardware local.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (medidos sobre el checkpoint padre FP8; la conversión 4 bits los conserva, según el autor, dentro del ruido de medición). No están verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level strict accuracy | 0,828096 |
| IFEval | Instruction-level strict accuracy | 0,882494 |
| MATH-500 | Accuracy | 0,824 |
| GSM8K | Strict match | 0,943897 |
| GSM8K | Accuracy | 0,943139 |
| GSM8K | Flexible extract | 0,943139 |
| GPQA Diamond | Accuracy (zero-shot) | 0,434343 |
| MMLU-Pro | Accuracy | 0,746032 |

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 22,4 GB, por lo que se necesita al menos esa cantidad de memoria unificada libre para cargar los pesos en 4 bits; el espacio de trabajo para contexto y caché KV añade overhead adicional no especificado.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada suficiente; el modelo se ejecuta nativamente con `mlx`, `mlx-lm` y `mlx-vlm`. No está pensado para CUDA directamente.
- GPU consumer: no cabe en GPUs de 8-16 GB; requiere equipos Apple con 32 GB o más de memoria unificada como mínimo razonable, y 48-64 GB para trabajar con comodidad.
- Despliegue: `mlx-vlm` (Python y CLI), LM Studio (buscando el nombre del modelo), y para CUDA/Linux/Windows existe la escalera GGUF oficial en el repositorio Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks destacados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit | 35,1B (MoE) | no disponible | IFEval 0,83; GSM8K 0,94; MMLU-Pro 0,75 | Apache 2.0 | Hugging Face, MLX 4 bits |
| Qwen/Qwen3.6-35B-A3B (base) | 35B (MoE) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF | 35B (MoE) | no disponible | mismas evaluaciones del autor | Apache 2.0 | Hugging Face, GGUF |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B (MoE) | no disponible | no disponible | no disponible | Hugging Face, GGUF (~9,7 GiB) |

La comparativa con alternativas de otros desarrolladores no está disponible en la información proporcionada; los modelos citados son variantes del mismo linaje Tenet o el base de Qwen.

## Limitaciones y advertencias

- Las métricas de benchmarks son declaradas por el autor y no están verificadas de forma independiente; además se midieron sobre el checkpoint padre en FP8, no directamente sobre esta conversión 4 bits.
- El fine-tune de de-refusal puede aumentar la probabilidad de generar contenido que el modelo base rechazaría; requiere políticas de uso y filtros propios en producción.
- Riesgo de alucinación inherente a un modelo de 35B: los resultados en GPQA Diamond (0,43) indican un rendimiento moderado en preguntas científicas de nivel experto.
- Idiomas limitados a inglés, chino y ruso; el castellano no figura entre los idiomas soportados oficialmente.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Es un artefacto de investigación de un laboratorio unipersonal: sin garantías de mantenimiento, soporte ni actualizaciones.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen subyacente antes de explotarlo en producción.
- La cuantización Strata-MLX preserva routers y `shared_expert` en mayor precisión, pero no hay datos públicos sobre la degradación exacta frente al checkpoint FP8 en tareas distintas de las evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Escalera GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Variante compacta 16B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-14B-A4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Variante Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Cuaderno Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
