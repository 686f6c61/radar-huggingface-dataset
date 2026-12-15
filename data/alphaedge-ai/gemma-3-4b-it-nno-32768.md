# alphaedge-ai/gemma-3-4b-it-nno-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-nno-32768` es una version podada (trimmed) del modelo multimodal `google/gemma-3-4b-it` de Google, optimizada para noruego nynorsk mediante reduccion del vocabulario. El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Hugging Face para recortar el vocabulario original de 262.144 tokens hasta 32.768, eliminando los tokens poco frecuentes en el idioma objetivo.

El resultado es un modelo un 13,66% mas pequeno en parametros (3.712.713.072 frente a 4.300.079.472 del original) y con una huella de memoria notablemente inferior, manteniendo la arquitectura y el comportamiento del Gemma 3 4B instruct original para el idioma seleccionado. La reduccion del vocabulario abarata las capas de embedding y la cabeza de salida, que en modelos de este tamano suponen una fraccion significativa del total de parametros.

Es relevante para despliegues en produccion orientados a noruego nynorsk donde el ahorro de memoria y el tamano del repositorio (7,4 GB) importan, y como ejemplo practico de especializacion linguistica por poda de vocabulario sin reentrenamiento completo. Hereda la licencia Gemma y las capacidades multimodales (image-text-to-text) del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3), con vision encoder |
| Parametros totales | 3.712.713.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | noruego nynorsk (codigo `nn`); el resto de idiomas degradados por la poda de vocabulario |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-it`, un transformer decoder-only multimodal de la familia Gemma 3 (informe tecnico arXiv:2503.19786) con capacidad image-text-to-text. Sobre esa base no se realiza un reentrenamiento completo: se aplica la tecnica de trimming, que consiste en identificar los tokens del vocabulario original (262.144) que son relevantes para el idioma objetivo y descartar el resto, reconstruyendo las matrices de embedding y de proyeccion de salida con un vocabulario reducido a 32.768 tokens (reduccion del 87,50%).

La seleccion de tokens se hizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Al eliminar filas y columnas de las capas de embedding y de la cabeza LM, el numero total de parametros baja de 4.300.079.472 a 3.712.713.072 (13,66% menos). No se documentan en la informacion disponible detalles sobre RLHF, DPO ni sobre reajuste fino posterior a la poda; se asume que el comportamiento instruct se hereda del modelo base para los tokens conservados.

## Capacidades

- Generacion de texto conversacional en noruego nynorsk, con plantilla de chat (`apply_chat_template`).
- Capacidad multimodal image-text-to-text heredada del Gemma 3 4B instruct base.
- Razonamiento, codigo y matematicas en la medida en que el modelo base los soporta, siempre que el vocabulario recortado cubra los tokens necesarios.
- Soporte de tool calling / function calling heredado del modelo base (no verificado especificamente tras la poda).
- Uso en pipelines de agentes y razonamiento multi-paso, sujeto a las mismas limitaciones que el modelo base.
- Capacidades multilingues muy reducidas: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera de nynorsk se degrada.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.

## Casos de uso

- Atencion al cliente en noruego nynorsk: el modelo gestiona conversaciones multi-turno mediante la plantilla de chat, con un coste de memoria inferior al del Gemma 3 4B original gracias a la reduccion del vocabulario.
- Generacion de contenido editorial en nynorsk: redaccion de articulos, resumenes y textos administrativos para medios o instituciones que publican en esta variante del noruego.
- Clasificacion y etiquetado de documentos en nynorsk: uso como base para tareas de extraccion y categorizacion en corpus noruegos, aprovechando el menor tamano del repositorio (7,4 GB) para despliegues en servidores modestos.
- Asistentes locales en dispositivos con VRAM limitada: al reducir las capas de embedding y la cabeza LM, el modelo puede ejecutarse en GPUs de consumo con cuantizacion, algo mas ajustado que el original.
- Traduccion y adaptacion de contenidos hacia nynorsk: generacion de borradores y post-edicion en un pipeline de localizacion linguistica.
- Investigacion sobre trimming de vocabulario: el modelo sirve como referencia reproducible para estudiar el impacto de la poda de vocabulario en modelos multimodales de 4B.
- Procesamiento de imagenes con texto en nynorsk: aprovechando la capacidad image-text-to-text del base para tareas de descripcion o extraccion de informacion en documentos escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.712.713.072 parametros, en fp16 rondaria los 7,4 GB de pesos, y en cuantizacion de 8 bits o 4 bits bajaría aproximadamente a 3,7 GB y 1,9 GB respectivamente (estimacion basada en el numero de parametros, no en datos publicados).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encaja en GPUs de consumo tipo RTX 4090 en fp16 y en GPUs de gama media con cuantizacion.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 y GPUs con 8-16 GB segun cuantizacion (no confirmado por el autor).
- Opciones de despliegue: transformers (ejemplo incluido en la model card), text-generation-inference y endpoints compatibles segun los tags; no se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-nno-32768 | 3.712.713.072 | no disponible | nynorsk (nn) | Gemma Terms of Use | Version podada del Gemma 3 4B it |
| google/gemma-3-4b-it | 4.300.079.472 | no disponible | multilingue | Gemma Terms of Use | Modelo base original, vocabulario de 262.144 tokens |
| Otros modelos podados de la familia Gemma 3 | no disponible | no disponible | segun idioma | Gemma Terms of Use | Existen variantes de trimming para otros idiomas en el ecosistema HF, sin datos concretos aqui |

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens poco frecuentes fuera del nynorsk, por lo que el rendimiento en otros idiomas (incluido el noruego bokmal o el ingles) puede degradarse de forma notable.
- Riesgo de alucinacion inherente a los modelos de 4B; no se han publicado evaluaciones especificas tras el trimming.
- Sesgos heredados del modelo base Gemma 3, no reevaluados en esta version.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- No se documentan detalles sobre el contexto maximo tras la poda ni sobre el comportamiento del encoder de vision con el vocabulario reducido.
- El numero de descargas (155) y likes (0) indica un uso muy limitado y poca validacion comunitaria.
- No hay benchmarks publicados que confirmen que el rendimiento en nynorsk iguala al del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-nno-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
