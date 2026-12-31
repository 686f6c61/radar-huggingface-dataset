# hletrd/Qwen3.5-2B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple MLX del modelo Qwen3.5-2B, publicada por el usuario hletrd. Se distribuye como un modelo multimodal image-text-to-text con capacidad conversacional, derivado de la arquitectura Qwen3.5 de Qwen y ajustado mediante tecnicas de "abliteration" para eliminar las capas de rechazo (uncensored). El repositorio tiene un tamano de 2,7 GB y se distribuye en formato safetensors bajo la libreria mlx y la licencia apache-2.0.

El modelo resuelve el problema de ejecutar inferencia multimodal de Qwen3.5 en hardware Apple Silicon (chips M-series) con una cuantizacion de 8 bits que reduce la huella de memoria respecto a los pesos originales, manteniendo una fidelidad razonable. Su relevancia actual radica en que permite ejecutar localmente un modelo de 2 mil millones de parametros con capacidades de vision y texto en Mac, con acceso restringido (gated) que requiere aceptar condiciones en Hugging Face.

No se dispone de informacion detallada sobre la arquitectura interna, el dataset de entrenamiento ni los benchmarks en la informacion proporcionada; los datos que se listan a continuacion reflejan unicamente los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, segun etiquetas); detalles internos no disponibles |
| Parametros totales | 2B (segun nombre del modelo y modelo base Qwen/Qwen3.5-2B; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); no se detallan otros esquemas |
| Idiomas soportados | en (segun metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia Qwen3.5 y que el modelo base es Qwen/Qwen3.5-2B. Se trata de un modelo multimodal de tipo image-text-to-text con capacidad conversacional, cuantizado a 8 bits para MLX. Las etiquetas incluyen "qwen3_5", "mlx-vlm", "abliterated" y "uncensored", lo que indica que se aplico un proceso de abliteration sobre el modelo base y que la inferencia se realiza mediante la libreria mlx-vlm (vision-language) para modelos MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, attention linear, etc.). El proceso de abliteration consiste en identificar y neutralizar las direcciones de activacion asociadas al rechazo de peticiones, pero no se detalla el metodo concreto aplicado en este repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno (segun tags "conversational").
- Procesamiento de imagen y texto (pipeline "image-text-to-text").
- Capacidades de razonamiento y codigo: no detalladas en la informacion disponible; heredadas potencialmente del modelo base Qwen3.5-2B, pero no confirmadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a "en" segun los metadatos del repositorio.
- Modo "sin censura": el ajuste "uncensored" reduce los rechazos a peticiones; no se especifica el alcance ni las salvaguardas restantes.
- Capacidad de vision: si, integrada en el pipeline image-text-to-text.

## Casos de uso

- Descripcion de imagenes local en macOS: ejecutar el modelo con MLX en Apple Silicon para generar descripciones y respuestas sobre imagenes sin enviar datos a servicios en la nube, aprovechando el formato 8-bit para reducir el consumo de memoria unificada.
- Asistente conversacional offline en Mac: desplegar un chatbot multi-turno en local para desarrollo y pruebas, con acceso a conversaciones sin restricciones de rechazo excesivas en contextos tecnicos.
- Prototipado de pipelines vision-lenguaje: validar rapido arquitecturas de VLM en entornos de investigacion con hardware Apple, antes de escalar a modelos mayores o a GPUs dedicadas.
- Generacion de texto en aplicaciones de escritorio: integrar el modelo mediante la libreria mlx en aplicaciones Mac nativas para tareas de redaccion, resumen y extraccion de informacion de imagenes y texto combinados.
- Investigacion sobre modelos "abliterated": estudiar el efecto de la abliteration en modelos cuantizados, comparando el comportamiento del modelo base con la version sin censura en tareas de evaluacion de seguridad y sesgo.
- Extraccion de informacion de documentos con imagenes: procesar capturas de pantalla o fotos de documentos en local para extraer texto y responder preguntas sobre el contenido, manteniendo la privacidad en flujos de trabajo sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 2,7 GB; los pesos en 8-bit para un modelo de 2B requieren aproximadamente 2-3 GB de memoria unificada en Apple Silicon, mas overhead de ejecucion (estimacion, no confirmada por la informacion).
- GPU recomendadas: hardware Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX. No es compatible con GPUs NVIDIA/AMD mediante MLX.
- Cabe en consumer GPU: no aplica en el sentido tradicional (no es formato CUDA); cabe en Macs con memoria unificada de 8 GB o superior como orientacion general (no confirmado).
- Opciones de despliegue: libreria MLX y mlx-vlm (segun tags del repositorio). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-MLX-8bit | 2B (no verificado) | no disponible | safetensors (MLX, 8-bit) | apache-2.0 | Gated en HF |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | no disponible | no disponible en la informacion | no disponible | no disponible |
| Otros modelos de la familia Qwen3.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables (mismo tamano o misma tarea) en la informacion proporcionada para establecer una comparativa con datos verificados.

## Limitaciones y advertencias

- El modelo es un "uncensored/abliterated": se han reducido los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado, peligroso o sesgado sin advertencia. No recomendado para aplicaciones de cara al publico sin filtros adicionales.
- Idiomas soportados limitados a "en" segun los metadatos; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a modelos de 2B parametros, agravado potencialmente por la cuantizacion a 8 bits.
- Sesgos conocidos: no documentados en la informacion disponible, pero heredados previsiblemente del modelo base y de los datos de entrenamiento no detallados.
- Licencia apache-2.0: permite uso comercial con atribucion; sin embargo, el acceso esta restringido (gated) en Hugging Face y requiere aceptar condiciones, lo que puede limitar la distribucion automatizada.
- Formato exclusivamente MLX: no ejecutable directamente en GPUs NVIDIA/AMD ni en entornos fuera de Apple Silicon sin conversion.
- No se detallan los terminos especificos del acceso gated ni si imponen restricciones adicionales al uso comercial.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas sin verificacion previa.
- El recuento de parametros no esta verificado por Hugging Face; el tamano de pesos no debe inferirse del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Libreria MLX: no se proporciona enlace en la informacion disponible
- Libreria mlx-vlm: no se proporciona enlace en la informacion disponible
