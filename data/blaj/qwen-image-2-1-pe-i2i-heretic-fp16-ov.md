# blaj/Qwen-Image-2.1-PE-I2I-Heretic-fp16-ov

## Resumen

PE-I2I Heretic OpenVINO FP16 es una conversión del checkpoint comunitario `darrellbest/Qwen-Image-2.1-PE-I2I-Heretic`, publicada por el usuario `blaj`. Se trata de un modelo derivado de la familia Qwen (el tag `qwen3_5` sugiere una base de la serie Qwen 3.5) especializado en una tarea muy concreta: reescribir instrucciones de edición de imagen a partir de una imagen de referencia y un prompt de entrada. No es un modelo generador de imágenes; su función es producir el prompt de edición que después consumiría un modelo de difusión. La conversión se ha realizado a formato OpenVINO en FP16 mediante Optimum, partiendo de pesos BF16, con el objetivo de ejecutar la inferencia en hardware Intel.

El interés de esta ficha es acotado: se trata de un artefacto de investigación con 7 descargas y 0 likes en el momento de la consulta, pensado para evaluación más que para producción. La model card es explícita al respecto ("research or evaluation only"). El modelo hereda la licencia `qwen-research`, que restringe el uso comercial. Su relevancia actual es la de un ejemplo de pipeline de reescritura de prompts condicionada por imagen desplegable en OpenVINO GenAI, no la de un modelo de propósito general.

La información técnica publicada es mínima: no se detallan parámetros, longitud de contexto ni composición del dataset de entrenamiento. Lo que sí se documenta es el rendimiento medido en GPU con OpenVINO, que resulta modesto (4,36–4,74 tokens/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen, tag `qwen3_5`); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (unico formato publicado en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | `qwen-research` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | OpenVINO IR (exportado con Optimum desde BF16) |
| Tamano del repositorio | 18,9 GB |
| Libreria | openvino |
| Pipeline | image-text-to-text |
| Modelo base | darrellbest/Qwen-Image-2.1-PE-I2I-Heretic |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de identificarla como un modelo image-text-to-text de la familia Qwen y de mencionar una capa MTP (multi-token prediction). Durante la exportación se normalizó a cero el recuento de capas MTP nulas, un detalle de la configuración de staging que sugiere que el checkpoint original incluía capas de predicción multi-token no utilizadas en la inferencia estándar. Los pesos se convirtieron de BF16 a FP16 antes de la exportación con Optimum a OpenVINO.

No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El sufijo "Heretic" en el nombre del checkpoint base indica una intervención de fine-tuning orientada a reducir rechazos o comportamientos de censura, práctica habitual en la comunidad, pero no se documenta el método concreto empleado. Tampoco se especifica el proceso de entrenamiento de la tarea de reescritura de prompts condicionada por imagen.

## Capacidades

- Reescritura de instrucciones de edición de imagen: recibe una imagen de referencia y un prompt de edición, y devuelve un prompt reescrito.
- Comprensión image-text-to-text: procesa pares imagen-texto en una sola pasada conversacional.
- Modo conversacional: el pipeline declarado es `conversational`.
- Integración con OpenVINO GenAI mediante `VLMPipeline`, con un `system_prompt.txt` incluido en el repositorio.
- Soporte de múltiples imágenes de referencia (la model card menciona "reference images" en plural).
- No renderiza imágenes: es exclusivamente un reescritor de prompts.
- Soporte de tool calling, agentes, matemáticas o código: no disponible en la información publicada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Pipeline de edición de imagen en dos etapas: el modelo reescribe la instrucción del usuario en un prompt optimizado que se pasa a un modelo de difusión. Es adecuado porque su única función es esa reescritura condicionada por la imagen de referencia.
- Despliegue en hardware Intel: al estar en formato OpenVINO IR, encaja en entornos con CPU o GPU Intel donde no se dispone de CUDA, usando `VLMPipeline` de OpenVINO GenAI.
- Prototipado de interfaces de edición conversacional: permite construir un front-end donde el usuario describe un cambio sobre una imagen y el sistema genera la instrucción técnica para el generador.
- Evaluación de técnicas de "abliteration" o fine-tuning heretic: el checkpoint sirve para estudiar el efecto de estas intervenciones en un modelo multimodal pequeño, en contexto de investigación.
- Normalización de prompts en lote: para conjuntos de ediciones predefinidas sobre imágenes de referencia, se puede preprocesar cada par imagen-instrucción y almacenar los prompts reescritos.
- Investigación académica sobre reescritura de prompts: como baseline reproducible en FP16 sobre OpenVINO para comparar con otras estrategias de reescritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la velocidad de decodificación medida en GPU con OpenVINO:

| Metrica | Valor |
|---|---|
| Throughput de decodificacion (GPU, OpenVINO) | 4,36–4,74 tokens/s |
| Condiciones de medida | Dos reescrituras con una sola imagen de referencia, en procesos nuevos |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 18,9 GB en FP16, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos (más overhead de activaciones y del runtime).
- GPU recomendadas: no especificadas por el autor; el formato OpenVINO apunta a GPU Intel (Arc, integradas) y CPU Intel con soporte de extensiones.
- Cabe en GPU de consumo: probablemente no en tarjetas con 8–12 GB en FP16; se necesitaría una GPU con 24 GB o más, o bien una conversión adicional a INT8/INT4 no publicada en este repositorio.
- Opciones de despliegue: OpenVINO GenAI `VLMPipeline` (método documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI; su compatibilidad con estos runtimes no está confirmada.
- Latencia y throughput: 4,36–4,74 tokens/s en decodificación sobre GPU con OpenVINO, según la model card.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El checkpoint base (`darrellbest/Qwen-Image-2.1-PE-I2I-Heretic`) es el referente directo, pero no se publican sus especificaciones ni sus métricas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| blaj/Qwen-Image-2.1-PE-I2I-Heretic-fp16-ov | no disponible | no disponible | qwen-research | OpenVINO IR FP16 | Hugging Face, 7 descargas |
| darrellbest/Qwen-Image-2.1-PE-I2I-Heretic (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `qwen-research`: restringe el uso comercial; la model card indica "research or evaluation only".
- No genera imágenes: un uso incorrecto esperando salida visual producirá resultados inválidos.
- Throughput bajo (4,36–4,74 tokens/s) que limita su uso interactivo en tiempo real.
- Solo se publica FP16 en OpenVINO; no hay variantes cuantizadas a INT8/INT4 en este repositorio, lo que dificulta el despliegue en hardware modesto.
- Repositorio de 18,9 GB: requiere almacenamiento y ancho de banda considerables para su descarga.
- Sin datos publicados sobre sesgos, tasas de alucinación ni cobertura idiomática.
- El fine-tuning "heretic" puede haber alterado el comportamiento de rechazo del modelo base de formas no documentadas; conviene evaluarlo antes de cualquier uso.
- Adopción mínima (7 descargas, 0 likes) y sin mantenimiento documentado: no hay garantías de soporte ni de actualizaciones.
- La normalización del recuento de capas MTP a cero durante la exportación es un detalle no verificado que podría afectar a la fidelidad respecto al checkpoint original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaj/Qwen-Image-2.1-PE-I2I-Heretic-fp16-ov
- Checkpoint base: https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic
- Revisión concreta del checkpoint base citada en la model card: https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic/tree/0402e068524500b29633ccc4f85b90779fe73092
- OpenVINO GenAI (`VLMPipeline`): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible
