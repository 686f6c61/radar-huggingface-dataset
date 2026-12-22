# eepos/Poro-3-35B-A3B-Basalt

## Resumen
Poro-3-35B-A3B-Basalt es una cuantizacion NVFP4 del modelo Poro-3-35B-A3B, publicado por el usuario eepos en Hugging Face. El modelo base lo desarrolla LumiOpen y esta entrenado para lengua finesa, segun indica la model card. La arquitectura subyacente es de tipo MoE (35B parametros totales y 3B activos, segun la nomenclatura del identificador), derivada de Qwen3.5-35B-A3B.

El aporte de esta variante es empaquetar los pesos en formato NVFP4 para su ejecucion con Basalt, una build reciente del runtime citado por el autor. La model card aclara que el archivo ha sido probado con esa build y que el modelo no incluye MTP (multi-token prediction). El autor declara ser un aficionado finlandes sin afiliacion con LumiOpen.

Su relevancia es limitada pero concreta: permite ejecutar un MoE de 35B en configuraciones con restricciones de memoria gracias a la cuantizacion de 4 bits, con licencia Apache 2.0 y foco exclusivo en fines. El repo ocupa 22,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen3.5-35B-A3B (detalle interno no disponible) |
| Parametros totales | 35B (segun identificador; no confirmado en la model card) |
| Parametros activos | 3B (segun identificador; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato de punto flotante de NVIDIA) |
| Idiomas soportados | fines (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | NVFP4 para Basalt (formato concreto de archivo no disponible) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base. Por el identificador y por la referencia explicita a Qwen3.5-35B-A3B, se trata de un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, entrenado por LumiOpen para fines. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF, DPO u otras tecnicas de alineacion.

La intervencion de eepos consiste unicamente en cuantizar los pesos a NVFP4 y empaquetarlos para Basalt. La model card indica que el archivo se ha probado con una build muy reciente de Basalt y que el modelo no incorpora MTP, por lo que no se debe asumir decodificacion especulativa multi-token nativa.

## Capacidades
- Generacion de texto en fines, idioma objetivo declarado del modelo.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no documentadas en la model card de esta cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al fines segun la etiqueta de idioma; no se declaran otros idiomas.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- MTP (multi-token prediction): explicitamente ausente segun el autor.

## Casos de uso
- Procesamiento de texto en fines en entornos con GPU de memoria limitada: la cuantizacion NVFP4 reduce el peso de los pesos respecto a BF16, lo que permite cargar un MoE de 35B en GPUs de gama profesional con menos VRAM que la necesaria para el modelo original.
- Generacion de contenido editorial en fines: redaccion, resumen y reescritura de textos en fines, aprovechando que el modelo base esta entrenado especificamente en ese idioma.
- Asistentes conversacionales en fines: integracion en aplicaciones de chat para usuarios finlandeses, siempre que la longitud de contexto del modelo base (no documentada aqui) sea suficiente para el historial de conversacion.
- Traduccion y adaptacion de contenidos hacia fines: el modelo puede emplearse como generador de borradores en fines a partir de instrucciones, con revision humana posterior.
- Clasificacion y etiquetado de documentos en fines: tareas de extraccion de informacion o categorizacion de textos fineses en pipelines internos, ejecutadas con Basalt como runtime.
- Experimentacion e investigacion en cuantizacion NVFP4: este repo sirve como referencia para evaluar la calidad de NVFP4 sobre un MoE de 35B en fines, comparando con el modelo base en BF16.
- Prototipado en estaciones de trabajo con GPU Blackwell: NVFP4 es un formato nativo de las GPU NVFP4-capaces de NVIDIA, por lo que el caso natural es la inferencia local en ese hardware con Basalt.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 22,1 GB, por lo que los pesos en NVFP4 requieren del orden de 22 GB de VRAM, mas overhead de activaciones y cache KV (no cuantificado en la informacion disponible).
- GPU recomendadas: no disponible en la informacion proporcionada. NVFP4 es un formato de NVIDIA pensado para GPU con soporte nativo de ese tipo de dato; el autor solo menciona compatibilidad con Basalt.
- Cabe en GPU de consumo: no confirmado. Con 22,1 GB de pesos, solo cabria en GPUs de consumo con 24 GB o mas de VRAM, y aun asi el overhead de activaciones y cache KV podria exceder ese margen.
- Opciones de despliegue: Basalt (runtime citado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| eepos/Poro-3-35B-A3B-Basalt | 35B totales / 3B activos (segun identificador) | no disponible | fi | Apache 2.0 | NVFP4 (Basalt) |
| LumiOpen/Poro-3-35B-A3B | 35B totales / 3B activos (segun identificador) | no disponible | fi | no disponible en esta ficha | no disponible en esta ficha |
| Qwen3.5-35B-A3B | 35B totales / 3B activos (segun identificador) | no disponible | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

La comparativa se limita a los tres modelos citados en la informacion disponible; no hay datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias
- Idioma: el modelo esta orientado exclusivamente al fines; no se declaran capacidades en castellano ni en otros idiomas.
- Sesgos: no hay informacion sobre sesgos del modelo base ni sobre el efecto de la cuantizacion NVFP4 en la calidad de las respuestas.
- Alucinacion: riesgo no evaluado en la informacion disponible; al ser una cuantizacion de 4 bits, puede degradar la fidelidad respecto al modelo original en tareas de razonamiento o codigo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base LumiOpen/Poro-3-35B-A3B, no incluida en esta ficha.
- Runtime: el autor solo garantiza el funcionamiento con una build muy reciente de Basalt; otras herramientas de inferencia no estan soportadas de forma declarada.
- MTP ausente: no hay decodificacion especulativa multi-token nativa, lo que puede reducir el throughput frente a variantes que si la incluyen.
- Repo sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria del artefacto.
- Fecha de creacion del repo: 22 de diciembre de 2026, segun los metadatos de Hugging Face.

## Enlaces
- Hugging Face: https://huggingface.co/eepos/Poro-3-35B-A3B-Basalt
- Modelo base: https://huggingface.co/LumiOpen/Poro-3-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
