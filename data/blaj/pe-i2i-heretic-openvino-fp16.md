# blaj/PE-I2I-Heretic-OpenVINO-FP16

## Resumen

PE-I2I Heretic OpenVINO FP16 es una conversión al formato OpenVINO en FP16 del checkpoint Heretic de darrellbest, un modelo derivado de Qwen-Image 2.1 especializado en reescritura de prompts para edición imagen-a-imagen (image-to-image, I2I). No es un modelo generador de imágenes: su función es tomar una instrucción de edición y una imagen de referencia, y producir un prompt reescrito y enriquecido que después se usaría con un modelo de difusión para ejecutar la edición. El autor de la conversión es blaj, y el modelo se distribuye bajo licencia qwen-research.

El modelo se publica como artefacto OpenVINO listo para inferencia con el pipeline `VLMPipeline` de OpenVINO GenAI, con los pesos convertidos de BF16 a FP16 mediante Optimum y con la configuración de staging normalizada para anular el recuento de capas MTP nulas. El repositorio ocupa 18,9 GB, lo que es coherente con un modelo multimodal de gran tamaño en FP16.

Su relevancia es acotada pero concreta: ofrece una vía de despliegue en hardware Intel (CPU/GPU integrada o dedicada) de un componente de reescritura de prompts para flujos de edición de imagen, con un rendimiento medido de 4,36 a 4,74 tokens/s en decodificación sobre GPU en dos reescrituras de referencia única ejecutadas en procesos nuevos. Está pensado para investigación y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen-Image 2.1; capas MTP anuladas en la configuracion de exportacion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (unico formato publicado en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other, con LICENSE incluida en el repo) |
| Formato de pesos | OpenVINO IR (exportado con Optimum; origen BF16 convertido a FP16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal de tipo image-text-to-text construido sobre Qwen-Image 2.1 y afinado por darrellbest en el checkpoint Heretic. El pipeline declarado es `image-text-to-text`, lo que implica un codificador visual y un decodificador de lenguaje que procesan conjuntamente imagenes de referencia e instrucciones de edicion.

El proceso de publicacion consistio en convertir los pesos originales de BF16 a FP16 y exportarlos a OpenVINO IR mediante Optimum, normalizando el recuento de capas MTP (multi-token prediction) nulas a cero en la configuracion de staging. No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset, ni sobre si hubo RLHF, DPO u otras fases de alineamiento. El termino "Heretic" en el nombre del checkpoint base sugiere un ajuste orientado a eliminar comportamientos de rechazo o censura del modelo original, pero la model card no lo confirma ni lo detalla.

## Capacidades

- Reescritura de prompts de edicion de imagen: recibe una instruccion de edicion y una o varias imagenes de referencia, y devuelve un prompt reformulado y enriquecido para un modelo de difusion.
- Procesamiento multimodal image-text-to-text: combina entrada visual y textual en una sola pasada.
- Conversacion multi-turno: la etiqueta `conversational` indica soporte de dialogos, aunque no se detalla el comportamiento.
- Integracion con OpenVINO GenAI mediante `VLMPipeline`, con un `system_prompt.txt` incluido en el repositorio.
- No renderiza imagenes: la model card lo indica explicitamente; es un componente de preprocesado de prompts, no un generador.
- Soporte de tool calling, agentes, vision general, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Preprocesado en pipelines de edicion de imagen: insertar el modelo antes de un modelo de difusion para transformar instrucciones breves del usuario en prompts detallados, mejorando la fidelidad de la edicion sin cambiar el generador.
- Herramientas de retoque asistido en aplicaciones de escritorio: al ejecutarse en OpenVINO, puede desplegarse en equipos con CPU o GPU Intel sin depender de CUDA, reescribiendo la instruccion del usuario antes de invocar el motor de difusion.
- Normalizacion de instrucciones en productos SaaS de edicion: unificar el estilo y la estructura de los prompts generados por distintos usuarios antes de enviarlos al backend de generacion.
- Evaluacion e investigacion sobre reescritura de prompts: servir como componente reproducible para estudiar como la reformulacion de instrucciones afecta a la calidad de la edicion imagen-a-imagen.
- Prototipado en hardware Intel: validar flujos de edicion con imagen de referencia en entornos sin GPU NVIDIA, usando la ruta OpenVINO GenAI.
- Traduccion de intenciones vagas a prompts tecnicos: convertir peticiones coloquiales ("quita el fondo", "ponlo en blanco y negro") en descripciones tecnicas que el modelo de difusion interprete mejor.
- Integracion en cadenas de agentes multimodales: usar el modelo como paso intermedio que recibe una imagen y una orden y emite el prompt final para el siguiente componente de la cadena.

## Benchmarks y rendimiento

La model card unicamente reporta una medida de rendimiento de inferencia, no benchmarks de calidad:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de decodificacion (GPU) | 4,36–4,74 tokens/s | Dos reescrituras de referencia unica, procesos nuevos |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 18,9 GB en FP16, por lo que se requiere memoria suficiente para cargar los pesos completos mas las activaciones del codificador visual.
- GPU recomendadas: la model card solo menciona ejecucion en GPU con OpenVINO, sin especificar modelos. Al ser OpenVINO, el objetivo natural son GPU Intel (integradas o dedicadas como Arc) y CPU Intel con extensiones adecuadas.
- GPU de consumo: no se confirma compatibilidad con GPU NVIDIA consumer; la ruta soportada es OpenVINO, no CUDA.
- Opciones de despliegue: OpenVINO GenAI `VLMPipeline` con el `system_prompt.txt` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,36–4,74 tokens/s en decodificacion sobre GPU en las pruebas del autor; no se reporta latencia por peticion ni throughput agregado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos de reescritura de prompts imagen-a-imagen ni cifras comparables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No genera imagenes: solo reescribe prompts; usarlo como generador produciria resultados incorrectos.
- Licencia qwen-research: restringe el uso; la model card indica que es solo para investigacion o evaluacion bajo la licencia incluida. Verificar los terminos antes de cualquier uso comercial.
- Idiomas soportados no declarados: no hay garantia de calidad en castellano ni en otros idiomas distintos del que se uso en el ajuste.
- Sin datos de benchmarks de calidad: no hay evidencia publicada sobre la fidelidad de las reescrituras frente a alternativas.
- Riesgo de alucinacion: al ser un modelo de lenguaje, puede introducir elementos no presentes en la imagen de referencia o en la instruccion original al reescribir el prompt.
- Rendimiento bajo en decodificacion (4,36–4,74 tokens/s): puede ser limitante en flujos interactivos con prompts largos.
- Formato unico FP16 en OpenVINO: no se ofrecen variantes cuantizadas a INT8/INT4 en este repositorio, lo que limita el despliegue en equipos con poca memoria.
- Repositorio con muy poca traccion (7 descargas, 0 likes) y sin validacion comunitaria: tratar como artefacto experimental.
- El ajuste "Heretic" del checkpoint base puede implicar una reduccion de los filtros de seguridad del modelo original; evaluar los riesgos de contenido antes de exponerlo a usuarios finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/PE-I2I-Heretic-OpenVINO-FP16
- Checkpoint base: https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic/tree/0402e068524500b29633ccc4f85b90779fe73092
- Licencia incluida en el repositorio: LICENSE (referenciada en la model card)
- OpenVINO GenAI: no se proporciona enlace en la informacion disponible
