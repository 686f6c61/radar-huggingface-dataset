# mradermacher/AMKemma-3.3-Write-GGUF

## Resumen

AMKemma-3.3-Write es un modelo de lenguaje especializado en tareas de escritura y reescritura de texto, desarrollado por el usuario amkkk y distribuido en formato GGUF por mradermacher. El modelo parte de una base Gemma (etiquetada como gemma-4 en los tags del repositorio) y ha sido adaptado mediante una tecnica de programacion en el espacio de pesos (weight-space programming, WSP), un enfoque sin gradientes que modifica los pesos del modelo base para inducir un comportamiento especializado sin necesidad de reentrenamiento completo.

Con 4.647.450.147 parametros totales (aproximadamente 4,65 mil millones), el modelo se situa en la categoria de modelos de tamano medio, adecuado para despliegue en hardware de consumo. La adaptacion WSP busca mejorar la calidad de generacion en tareas de redaccion y reescritura, un nicho concreto dentro de las capacidades generales del modelo base.

La relevancia de esta ficha radica en que combina dos elementos poco habituales: por un lado, una tecnica de adaptacion sin gradientes (WSP) que evita el coste de un fine-tuning tradicional; por otro, la disponibilidad de cuantizaciones GGUF en multiples formatos (desde Q2_K hasta f16), lo que facilita su ejecucion en entornos con recursos limitados mediante llama.cpp u Ollama. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma; detalles exactos no disponibles) |
| Parametros totales | 4.647.450.147 (~4,65 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de la familia Gemma, segun indican los tags del repositorio (gemma-4) y el nombre del modelo base (AMKemma-3.3-Write). No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto nativa en la informacion proporcionada.

El aspecto diferencial del modelo es su metodo de adaptacion: weight-space programming (WSP), una tecnica sin gradientes (gradient-free) que modifica directamente los pesos del modelo base para inducir comportamientos especializados en escritura y reescritura. Este enfoque contrasta con el fine-tuning tradicional (SFT, RLHF o DPO) y, segun los tags, no requiere un proceso de entrenamiento basado en descenso de gradiente. No se especifican en la informacion disponible el volumen de datos utilizados, la composicion del dataset ni si hubo etapas de alineacion adicionales. Tampoco se detalla si el modelo conserva capacidades multimodales del base, aunque la presencia de ficheros mmproj (multi-modal supplement) en el repositorio sugiere que el modelo base podria tener componentes de vision; no obstante, este extremo no se confirma en la model card.

## Capacidades

- Generacion de texto en ingles, con especializacion declarada en tareas de escritura y reescritura.
- Reescritura y reformulacion de textos, segun los tags writing y rewriting.
- Conversacion multi-turno (tag conversational en el repositorio).
- Posible soporte multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que apunta a capacidades de vision heredadas del modelo base, aunque no se detalla su alcance.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, matematicas o generacion de codigo en la informacion proporcionada.

## Casos de uso

- Reescritura de articulos y posts de blog: el modelo puede reformular borradores manteniendo el significado y mejorando el estilo, aprovechando su especializacion declarada en rewriting. Adecuado para flujos editoriales donde se parte de un texto base en ingles.
- Asistencia en redaccion de documentacion tecnica: dado su enfoque en writing, puede generar y pulir secciones de documentacion en ingles, integrándose en pipelines de documentacion como paso de post-procesado.
- Correccion de estilo y claridad en textos corporativos: reescritura de correos, informes y comunicaciones internas para mejorar legibilidad, ejecutable localmente gracias a las cuantizaciones Q4_K_M (3,5 GB).
- Generacion de variantes de copy para marketing: produccion de multiples versiones de un mismo mensaje publicitario en ingles, con despliegue en servidores modestos mediante llama.cpp.
- Preprocesado de datasets de texto: normalizacion y reformulacion de corpus en ingles antes de usarlos en otros pipelines de entrenamiento o analisis.
- Prototipado rapido en entornos sin GPU dedicada: al caber en cuantizaciones de 3-5 GB, permite experimentar con generacion y reescritura en portatiles con CPU o GPUs de gama media.
- Asistente de reescritura en aplicaciones de escritorio: integrable mediante Ollama o llama.cpp en herramientas de edicion de texto que requieran procesamiento local sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~3,1 GB; Q4_K_M ~3,5 GB; Q6_K ~3,9 GB; Q8_0 ~5,1 GB; f16 ~9,4 GB. Los ficheros mmproj anaden 0,7 GB (Q8_0) o 1,1 GB (f16) si se usa el componente multimodal.
- GPU recomendadas: para Q4_K_M o Q5_K_M basta una GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070). Para Q8_0 se recomienda 8 GB o mas (RTX 3070/4070). Para f16, 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, A100, H100).
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones (Q2_K a Q8_0) en GPUs con 6 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base (safetensors) es compatible con transformers y, previsiblemente, con vLLM y TGI, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AMKemma-3.3-Write (este) | ~4,65 B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en escritura/reescritura via WSP |
| Gemma 2 2B | ~2,6 B | 8K | Gemma license | safetensors, GGUF | Modelo base generalista de menor tamano |
| Gemma 2 9B | ~9 B | 8K | Gemma license | safetensors, GGUF | Modelo base generalista de mayor tamano |
| Qwen2.5 3B | ~3 B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa generalista con contexto amplio |

Nota: la comparativa se ofrece como referencia de categoria; no se dispone de datos de rendimiento comparativo para AMKemma-3.3-Write en la informacion proporcionada. La fila de Gemma 2 9B y Qwen2.5 3B se incluye por similitud de tamano y licencia, no por equivalencia de tarea.

## Limitaciones y advertencias

- Idioma: el modelo declara soporte unicamente de ingles (en). Su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Especializacion estrecha: al estar adaptado mediante WSP para escritura y reescritura, puede degradar capacidades generales del modelo base (razonamiento, codigo, matematicas) respecto al original.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factual para esta adaptacion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al derivar de Gemma, puede heredar sesgos del modelo base.
- Contexto: se desconoce la longitud de contexto efectiva; conviene verificarla experimentalmente antes de usarlo en produccion con documentos largos.
- Componente multimodal: la presencia de ficheros mmproj sugiere vision, pero no se confirma su funcionamiento ni calidad; tratarlo como no verificado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Gemma, que puede imponer restricciones adicionales segun su propia licencia.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado recientemente; no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AMKemma-3.3-Write-GGUF
- Modelo base: https://huggingface.co/amkkk/AMKemma-3.3-Write
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/AMKemma-3.3-Write-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#AMKemma-3.3-Write-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
