# dealignai/Ling-3.1-flash-UNCENSORED-EXL3-3.05bpw

## Resumen

Ling-3.1-flash-UNCENSORED-EXL3-3.05bpw es una cuantizacion de 3,05 bits por peso (bpw) en formato EXL3 del modelo base inclusionAI/Ling-3.1-flash, publicada por el usuario dealignai. Se trata de una variante "uncensored" (sin las capas de rechazo o alineamiento de seguridad del modelo original) pensada para ejecutarse con la libreria ExLlamaV3 sobre GPU de consumo y estaciones de trabajo. El modelo base pertenece a la familia Ling de InclusionAI (Ant Group) y emplea una arquitectura MoE hibrida denominada bailing_hybrid con atencion lineal y expertos enrutados, ademas de un modulo de prediccion multi-token (MTP).

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de gran tamano (111.041.518.400 parametros totales, es decir, unos 111 mil millones) comprimido a apenas 3,05 bpw, lo que reduce el peso en disco a 222,3 GB frente a los cientos de GB del modelo en BF16; la eliminacion del alineamiento de seguridad; y el soporte nativo de ExLlamaV3, que permite inferencia rapida en GPU con kernels optimizados. El resultado es un checkpoint orientado a experimentacion e investigacion, con acceso restringido en Hugging Face y una licencia propia (dealignai-community-model-license-v0.3) que conviene revisar antes de cualquier uso.

La cuantizacion EXL3 de 3,05 bpw es agresiva: prioriza que el modelo quepa en memoria de GPU de gama alta (o en varias) manteniendo una calidad razonable, a costa de una perdida de fidelidad respecto al original que no ha sido documentada con metricas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (MoE hibrida, base bailing_moe_v3), con modulo MTP |
| Parametros totales | 111.041.518.400 (aprox. 111 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,05 bpw (cuantizacion de pesos de ExLlamaV3) |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-model-license-v0.3 (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (EXL3), libreria exllamav3, requiere custom_code |

## Arquitectura y entrenamiento

El modelo base Ling-3.1-flash emplea la arquitectura bailing_hybrid, una variante MoE (mixture of experts) con atencion hibrida que combina mecanismos de atencion lineal con atencion tradicional, segun los tags del repositorio (bailing_hybrid, bailing_moe_v3, moe). El checkpoint incluye un modulo de prediccion multi-token (MTP, multi-token prediction), que en modelos de esta familia se usa habitualmente para decodificacion especulativa y aceleracion de la generacion. Los detalles exactos de composicion del dataset, numero de tokens de entrenamiento y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

Esta publicacion concreta no es un modelo entrenado desde cero, sino una cuantizacion EXL3 del modelo base, seguida de un proceso de "desalineamiento" (uncensoring) por parte de dealignai que no se detalla en la informacion disponible. La cuantizacion a 3,05 bpw implica que los pesos se almacenan con muy baja precision, lo que introduce un error de cuantizacion que no ha sido cuantificado en la model card. El uso de ExLlamaV3 como libreria de inferencia sugiere kernels especificos para GPU con soporte de esta cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Ling-3.1-flash, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo "uncensored": el modelo ha sido modificado para eliminar los rechazos de seguridad del original, por lo que responde a peticiones que el modelo base rechazaria.
- Modulo MTP para decodificacion especulativa (aceleracion de inferencia), segun los tags del repositorio.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar el comportamiento de un modelo sin capas de rechazo y comparar sus respuestas con las del modelo base, util para analisis de robustez y de sesgos.
- Evaluacion de cuantizacion extrema: sirve para medir la degradacion de calidad de un MoE de 111 mil millones de parametros comprimido a 3,05 bpw frente al original en BF16, en tareas de razonamiento y codigo.
- Despliegue en estaciones de trabajo con varias GPU: los 222,3 GB del checkpoint caben en configuraciones de 4 GPU de 80 GB o similares, lo que permite servir el modelo en local con ExLlamaV3 sin depender de la nube.
- Generacion de texto creativo sin restricciones de contenido: escritura de ficcion, guiones o material editorial donde el autor necesita respuestas sin filtros de seguridad, asumiendo la responsabilidad del contenido.
- Experimentacion con decodificacion especulativa: el modulo MTP permite probar tecnicas de aceleracion de inferencia en un MoE grande y comparar throughput con y sin MTP.
- Pruebas de red teaming: uso controlado para generar prompts adversarios y evaluar la eficacia de filtros de seguridad de otros sistemas, en entornos de investigacion cerrados.
- Benchmarking de kernels EXL3: comparar el rendimiento de ExLlamaV3 con otras librerias (vLLM, llama.cpp) sobre un modelo MoE de este tamano y cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 222,3 GB en disco; en EXL3 a 3,05 bpw la VRAM necesaria ronda los 222-230 GB, mas overhead de cache KV y contexto.
- GPU recomendadas: configuraciones multi-GPU de gama alta, como 4x A100 80 GB, 4x H100 80 GB o 3x H200 141 GB; tambien puede intentarse en 8x RTX 4090 24 GB (192 GB) solo si el reparto por capas permite ajustar el modelo, lo que es ajustado y no esta confirmado.
- Cabe en consumer GPU: no en una sola GPU de consumo; requiere agregacion de varias.
- Opciones de despliegue: ExLlamaV3 es la libreria nativa del checkpoint (exllamav3); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este formato EXL3 con custom_code.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.1-flash-UNCENSORED-EXL3-3.05bpw | 111,04 mil millones (MoE) | no disponible | EXL3 3,05 bpw | dealignai-community-model-license-v0.3 | Restringida (gated) |
| inclusionAI/Ling-3.1-flash (base) | 111,04 mil millones (MoE) | no disponible | BF16 original | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,05 bpw degrada la calidad respecto al modelo base; no se han publicado metricas que cuantifiquen esa perdida.
- El proceso de "uncensoring" elimina los rechazos de seguridad, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado; no es apto para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva.
- Idiomas soportados y longitud de contexto no documentados; no se puede garantizar un comportamiento correcto en castellano ni en contextos largos.
- Licencia dealignai-community-model-license-v0.3: es una licencia propia distinta de las licencias open source habituales; es imprescindible leer sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la distribucion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.
- Requiere la libreria exllamav3 y codigo personalizado (custom_code); la compatibilidad con otros runners no esta garantizada.
- El modelo base es de InclusionAI; los terminos de la licencia del modelo base pueden seguir aplicando en cascada.

## Enlaces

- Hugging Face: https://huggingface.co/dealignai/Ling-3.1-flash-UNCENSORED-EXL3-3.05bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.1-flash
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
