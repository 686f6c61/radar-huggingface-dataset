# catplusplus/Inkling-2-Nano-160K-v2

## Resumen

Inkling-2-Nano-160K-v2 es una cuantización experimental del modelo multimodal Inkling-2-Mini de Thinking Machines, publicada por el usuario independiente catplusplus. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto. El repositorio contiene 19.126.734.384 parámetros totales almacenados en safetensors, con un tamaño de 12,1 GB, lo que refleja el uso de formatos de cuantización agresivos.

La aportación principal de esta ficha no es el modelo base, sino la metodología de cuantización: el autor aplica un esquema de cuantización por capas basado en formatos con aceleración hardware nativa en NVIDIA Blackwell (sm_120 en RTX 50-series y sm_110 en Jetson Thor), combinando NVFP4 denso y NVFP4 4:8 sparse, además de MXFP8 y FP8-Block32 en capas sensibles como `lm_head`, embeddings y proyecciones de atención. El resultado es un modelo de aproximadamente 2,75 bits efectivos por peso en las capas sparse.

Es relevante ahora porque explora el uso de sparse FP4 en LLMs, un formato presente en el silicio Blackwell pero apenas utilizado en pesos abiertos, y porque propone sustituir heurísticas informales de cuantización por una búsqueda sistemática de recetas óptimas por capa. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con núcleo recurrente tipo loop, según tag `inkling2_loop`; transformer con atención híbrida lineal/completa y ventanas deslizantes |
| Parametros totales | 19.126.734.384 |
| Parametros activos | no disponible |
| Longitud de contexto | 160K (según el nombre del modelo); no confirmado en la model card |
| Tipos de cuantizacion | BF16, MXFP8 (8,25 bpw), FP8-Block32 (8,50 bpw), NVFP4 denso (4,50 bpw), 4:8 Sparse NVFP4 (2,75 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 12,1 GB), etiquetado como 8-bit y modelopt |

## Arquitectura y entrenamiento

El modelo base, Inkling-2-Mini de Thinking Machines, es un MoE con un componente recurrente o "loop" (tag `inkling2_loop`), atención híbrida que combina capas lineales y completas, ventanas deslizantes y convoluciones cortas. Esta versión Nano-160K-v2 no reentrena el modelo: aplica una cuantización post-entrenamiento por capas. La metodología del autor mide la divergencia de cada capa sobre un conjunto de sondas multi-contexto y asigna a cada una el formato con aceleración hardware nativa en Blackwell que mejor equilibra precisión y tamaño, en lugar de aplicar reglas heurísticas como "no tocar atención ni `lm_head`".

Los formatos empleados incluyen NVFP4 denso (E2M1 con escala E4M3 por cada 16 pesos, 4,50 bpw) y NVFP4 4:8 sparse (2 de cada 4 pares adyacentes en la dimensión K, 50 % activos, 2,75 bpw efectivos), ambos con soporte nativo en los Tensor Cores sparse FP4 de Blackwell. Las capas de la "espina" en BF16 (embeddings, `lm_head` y algunas proyecciones de atención) se cuantizan a FP8-Block32 con escala BF16 por cada 32 pesos. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Razonamiento y respuesta a partir de entradas multimodales.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo puede recibir una imagen junto con una pregunta y generar una descripción o respuesta, adecuado para entornos con GPU Blackwell de consumo donde no se quiere depender de la nube.
- Prototipado de asistentes multimodales en Jetson Thor: gracias a los formatos NVFP4 y sparse NVFP4 con aceleración nativa en sm_110, puede desplegarse en kits de desarrollo embebidos para demos de visión-lenguaje.
- Evaluación de recetas de cuantización: el repositorio sirve como referencia práctica para investigadores que quieran medir el impacto de asignar formatos distintos por capa en un MoE con capas recurrentes.
- Investigación sobre sparse FP4 en LLMs: útil para estudiar si el formato 4:8 sparse NVFP4 es viable en capas concretas (expertos MoE, proyecciones) y comparar su degradación frente a NVFP4 denso.
- Generación de texto asistida por imagen en pipelines de documentación: el modelo puede resumir capturas, diagramas o figuras técnicas y producir texto descriptivo en un flujo automatizado.
- Base para ajuste fino ligero: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para experimentos de adaptación sobre el modelo cuantizado, aunque la cuantización limita el entrenamiento directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 12,1 GB en safetensors; en la práctica, la VRAM necesaria ronda los 12-14 GB para pesos más overhead de activaciones y caché KV con contexto largo, aunque no se especifica en la model card.
- GPU recomendadas: NVIDIA Blackwell, es decir, RTX 50-series (sm_120) y Jetson Thor (sm_110), por ser los formatos NVFP4 y sparse NVFP4 nativos de esa generación.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 5070 Ti, 5080 y 5090 por capacidad de VRAM; en GPUs anteriores (Ampere, Ada) los kernels NVFP4 no tienen aceleración nativa y el rendimiento sería muy inferior.
- Opciones de despliegue: transformers (librería declarada), con soporte de modelopt para los formatos cuantizados; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Nano-160K-v2 | 19,1B | 160K (según nombre) | NVFP4 denso y 4:8 sparse, MXFP8, FP8-Block32 | Apache 2.0 | Hugging Face, 39 descargas |
| Inkling-2-Mini (base) | no disponible | no disponible | BF16 original | no disponible | Hugging Face (thinkingmachines) |
| Qwen3.8-Flash-Next-uncensored-NVFP4-mixed | no disponible | no disponible | NVFP4 mixto | no disponible | Hugging Face (catplusplus) |
| GLM-5.3-Flash-UniqueREAP-128-GrandHybrid-NVFP4-MXFP8 | no disponible | no disponible | NVFP4 y MXFP8 | no disponible | Hugging Face (catplusplus) |

Los dos últimos son cuantizaciones del mismo autor mencionadas en la model card como trabajos previos sobre hardware similar; no se dispone de sus especificaciones completas.

## Limitaciones y advertencias

- Es una cuantización agresiva (hasta 2,75 bpw efectivos en capas sparse): la degradación de calidad frente al modelo base no está cuantificada en la información disponible.
- La cuantización sparse 4:8 depende de kernels específicos de Blackwell; en GPUs sin soporte nativo el modelo puede no ejecutarse o hacerlo con rendimiento muy pobre.
- El modelo base es de Thinking Machines y la model card no detalla sesgos, datos de entrenamiento ni evaluación de seguridad.
- Riesgo de alucinación inherente a modelos generativos, agravado por la falta de benchmarks publicados para esta versión cuantizada.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Inkling-2-Mini antes de uso comercial.
- Repositorio con muy poca tracción (39 descargas, 0 likes) y creado recientemente; no hay garantía de mantenimiento ni de soporte.
- El pipeline image-text-to-text requiere procesamiento de imágenes; no se documentan resoluciones ni formatos admitidos.

## Enlaces

- Hugging Face: https://huggingface.co/catplusplus/Inkling-2-Nano-160K-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización previa del autor (Qwen): https://huggingface.co/catplusplus/Qwen3.8-Flash-Next-uncensored-NVFP4-mixed
- Cuantización previa del autor (GLM): https://huggingface.co/catplusplus/GLM-5.3-Flash-UniqueREAP-128-GrandHybrid-NVFP4-MXFP8
- Paper SVDQuant: https://arxiv.org/abs/2411.05007
- Repositorio nunchaku: https://github.com/mit-han-lab/nunchaku
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
