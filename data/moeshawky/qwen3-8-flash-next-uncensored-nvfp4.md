# moeshawky/Qwen3.8-Flash-Next-Uncensored-NVFP4

## Resumen

Qwen3.8-Flash-Next-Uncensored-NVFP4 es una versión cuantizada y modificada del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario moeshawky en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 180.000 millones de parámetros totales, derivado del modelo base de Qwen, al que se le ha aplicado una técnica de "abliteration" para eliminar los mecanismos de rechazo y censura, dando lugar a una variante "uncensored". La cuantización empleada es NVFP4 (formato de punto flotante de 4 bits de NVIDIA), lo que reduce significativamente el peso del modelo respecto a los pesos originales.

El modelo está empaquetado en formato safetensors con compresión mediante compressed-tensors y está diseñado para servirse con SGLang, con receta de despliegue personalizada y orientación a ejecución en una sola GPU. Incorpora capacidades de razonamiento, function calling y generación de texto conversacional, y soporta los idiomas inglés y chino. Su licencia es Apache 2.0, aunque el acceso al repositorio está restringido y requiere aceptar las condiciones en Hugging Face.

La relevancia de esta ficha radica en que combina varias tendencias actuales: modelos MoE de gran escala, cuantización agresiva a 4 bits para reducir requisitos de VRAM, y la eliminación de alineamiento de seguridad mediante abliteration, un aspecto que condiciona fuertemente su uso en producción. El repositorio es reciente (creado en noviembre de 2026) y cuenta con un número muy bajo de descargas (29) y cero likes, lo que indica que se trata de una publicación de nicho y con escasa validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; etiqueta qwen4_exp en el repositorio |
| Parametros totales | 179.999.981.459 (~180 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), con etiqueta adicional fp8 y compressed-tensors; marcado como 8-bit en los tags |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), empaquetado para SGLang |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next, un transformer con arquitectura Mixture of Experts según la etiqueta `moe` del repositorio y el prefijo `qwen4_exp`, que sugiere una variante experimental de la familia Qwen 4. El número de parámetros totales confirmado por los safetensors es de aproximadamente 180.000 millones. No se dispone de información sobre el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo original.

La modificación principal respecto al modelo base consiste en una técnica de abliteration, orientada a eliminar las direcciones de activación asociadas al rechazo de peticiones, lo que produce la variante "uncensored". Sobre esa versión se aplica una cuantización NVFP4, un formato de 4 bits con escalado por bloques pensado para aceleradores NVIDIA, y se empaqueta con compressed-tensors para su carga eficiente en SGLang. El repositorio incluye una receta de serving personalizada (`custom-serving-recipe`) y está optimizado para despliegue en una sola GPU. No se han publicado detalles sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y modo de pensamiento (etiquetas think), según los tags `reasoning` del repositorio.
- Function calling y tool calling, indicado por el tag `function-calling`.
- Capacidades de agente y razonamiento multi-paso, derivadas del soporte de tool calling.
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible, aunque es esperable en la familia Qwen; no disponible como dato verificado.
- Visión y audio: no disponible; el repositorio solo declara text-generation.
- Modo sin censura (abliterated): el modelo no aplica los rechazos típicos del modelo base alineado.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el modelo base Qwen3.8-Flash-Next, en un entorno controlado y con acceso restringido.
- Generación de texto creativo sin restricciones de rechazo: útil para experimentación con narrativa o guiones donde el modelo base tiende a declinar peticiones, siempre con revisión humana posterior.
- Despliegue en una sola GPU con SGLang: la cuantización NVFP4 y la receta de serving permiten servir un MoE de 180.000 millones de parámetros en un único acelerador NVIDIA, reduciendo costes de infraestructura frente a los pesos en precisión completa.
- Asistentes conversacionales en inglés y chino: el soporte bilingüe permite construir chatbots multi-turno para esos dos mercados, con la ventana de contexto que ofrezca el modelo base (no disponible en esta ficha).
- Pipelines de function calling y agentes: el soporte de tool calling permite integrar el modelo en flujos que consultan APIs o bases de datos y encadenan varias llamadas.
- Evaluación de cuantización NVFP4: sirve como banco de pruebas para medir la degradación de calidad de un MoE grande al pasar a 4 bits, comparando con el modelo base en tareas de razonamiento y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos NVFP4 de 4 bits, el peso teórico ronda los 90 GB (180.000 millones de parámetros × 0,5 bytes), aunque el repositorio ocupa 183,5 GB, por lo que se necesita al menos una GPU con 96 GB o más, o varias GPUs, para cargar el modelo completo.
- GPU recomendadas: NVIDIA H100 (80 GB, insuficiente en una sola unidad), H200 (141 GB), B200 (192 GB) o configuraciones multi-GPU con A100/H100. El formato NVFP4 está pensado para aceleradores NVIDIA con soporte de FP4.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en una sola unidad; requeriría particionado en varias GPUs de consumo, lo cual no está documentado.
- Opciones de despliegue: SGLang es la librería declarada y la receta recomendada; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este formato NVFP4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-NVFP4 | ~180 mil millones (MoE) | no disponible | NVFP4 | Apache 2.0 | Restringido (gated) |
| Qwen/Qwen3.8-Flash-Next (base) | ~180 mil millones (MoE) | no disponible | Original (no disponible) | Apache 2.0 | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con modelos alternativos de la misma categoría; los datos de benchmarks y de parámetros activos del modelo base no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; no es apta para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala, agravado por la falta de benchmarks publicados que permitan estimar su fiabilidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Licencia Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y sujeto a las condiciones de Hugging Face; conviene revisar los términos del modelo base.
- El repositorio tiene muy pocas descargas (29) y ningún like, por lo que carece de validación comunitaria; no se recomienda su uso en producción sin una evaluación propia.
- El formato NVFP4 y la receta de SGLang limitan la portabilidad a otros motores de inferencia; no se confirma compatibilidad con llama.cpp, Ollama o TGI.
- No se dispone de información sobre la longitud de contexto, los parámetros activos ni el proceso de entrenamiento, lo que dificulta estimar su comportamiento en tareas de contexto largo.
- Al ser una cuantización de 4 bits, es esperable cierta degradación de calidad respecto al modelo base, aunque no se han publicado mediciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moeshawky/Qwen3.8-Flash-Next-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Documentación de SGLang: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
- Repositorio de compressed-tensors: no disponible en la información proporcionada
