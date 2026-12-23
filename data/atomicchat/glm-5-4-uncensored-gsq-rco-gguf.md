# AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF

## Resumen

GLM-5.4-Uncensored-GSQ-RCO-GGUF es un proyecto de cuantizacion independiente de AtomicChat sobre el checkpoint base zai-org/GLM-5.4-BF16, el modelo de lenguaje de gran escala de Z.ai (Zhipu AI). Se trata de una edicion orientada a inferencia local que combina cuantizacion de baja precision (GSQ, con tipos IQ1_M e IQ2_XXS) con una modificacion de pesos para reducir rechazos ("uncensored"). El modelo base es un transformer de tipo mixture-of-experts (MoE), segun indican las etiquetas del repositorio.

El repositorio se encuentra en estado de vista previa: no hay archivos GGUF descargables todavia y los pesos estan en desarrollo. Los objetivos de tamano en disco son de 175-190 GB para la variante IQ1_M y de 200-215 GB para IQ2_XXS, lo que implica un modelo base de varios cientos de miles de millones de parametros. La propuesta es relevante para desarrolladores que quieran ejecutar un MoE de gran escala en hardware de consumo (objetivo de prueba: GPU de 12 GB, 64 GB de RAM y SSD NVMe) mediante offload de expertos a disco.

La licencia es la GLM-5.4 License de Z.AI, con restricciones que deben revisarse antes de cualquier uso comercial. El proyecto es independiente de Z.ai y no cuenta con datos publicados de rendimiento ni de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE); reutiliza un grupo de capas dos veces (dos pasadas) |
| Parametros totales | No disponible (implicito: varios cientos de miles de millones, por el tamano de 175-215 GB en cuantizacion de 1-2 bits) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; planificados IQ1_M (expertos enrutados, proyecciones gate y up) e IQ2_XXS (proyeccion down); cabeza de salida en Q5_K |
| Idiomas soportados | No disponible (la model card menciona tareas multilingues en la evaluacion prevista) |
| Licencia | GLM-5.4 License (Z.AI), etiqueta "other" |
| Formato de pesos | GGUF (shards; todavia no publicados) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con una caracteristica estructural destacada: reutiliza un grupo de capas dos veces, de modo que los runtimes de inferencia deben manejar correctamente esas dos pasadas antes de poder recomendar una build. La model card indica que los expertos enrutados se cuantizan a IQ1_M en las proyecciones gate y up, y a IQ2_XXS en la proyeccion down, con una estimacion de 168 GB solo para los expertos enrutados. El resto del presupuesto de descarga corresponde a atencion, expertos compartidos, embeddings y cabeza de salida.

En cuanto al entrenamiento, no hay informacion disponible sobre el numero de tokens, la composicion del dataset ni si el modelo base uso RLHF o DPO. La modificacion "uncensored" consiste en una edicion de pesos (no un adaptador separado) cuyo objetivo declarado es reducir los rechazos; la comparacion entre la version editada y la original se hara sobre los mismos prompts (peticiones benignas, codigo, uso de herramientas y tareas multilingues). GSQ se evaluara sobre la cabeza de salida Q5_K frente al redondeo estandar, manteniendo fijos los pesos de los expertos. No se ha documentado aun que tensores cambian ni en que capas.

## Capacidades

- Generacion de texto en el modelo base; el proyecto se enfoca en una edicion compacta y solo de texto.
- Razonamiento y generacion de codigo: la model card cita pruebas previstas en tareas de codigo y uso de herramientas.
- Soporte de tool calling / function calling: mencionado como parte del conjunto de evaluacion, sin resultados publicados.
- Capacidades multilingues: mencionadas en el plan de evaluacion, sin lista de idiomas.
- Reduccion de rechazos ("uncensored"): objetivo de la edicion de pesos, con la advertencia de que pueden persistir algunos rechazos y de que el modelo editado puede producir contenido sensible.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia local de un MoE de gran escala en equipos modestos: el objetivo declarado es ejecutar el modelo en una GPU de 12 GB con 64 GB de RAM y SSD NVMe, manteniendo los expertos mas usados en memoria y leyendo el resto desde disco. Es el caso de uso central del proyecto.
- Asistentes de programacion en local: el modelo base esta orientado a generacion de codigo y el proyecto contempla pruebas de tool use; la cuantizacion IQ1_M/IQ2_XXS permite desplegarlo en estaciones de trabajo sin GPU de datacenter.
- Evaluacion de tecnicas de cuantizacion extrema: el repositorio documenta la comparacion entre GSQ y redondeo estandar sobre la cabeza de salida, lo que lo convierte en referencia para investigadores que estudian el impacto de 1-2 bits en modelos MoE.
- Estudio de edicion de pesos para reducir rechazos: permite comparar builds editadas y no editadas sobre el mismo conjunto de prompts, util para investigar alineacion y comportamiento de rechazo.
- Integracion en pipelines con llama.cpp: los shards GGUF estan pensados para llama.cpp y para Atomic Chat (Atomic Engine y Maya), de modo que pueden integrarse en flujos de texto ya existentes basados en GGUF.
- Escenarios de investigacion con contenido sensible: la edicion uncensored esta pensada para casos donde los rechazos del modelo base interfieren con la tarea (analisis de seguridad, redaccion de ficcion, evaluacion de contenido), siempre bajo la responsabilidad del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que se reportaran velocidades de procesamiento de prompt y de generacion por separado, junto con memoria pico, longitud de contexto, hardware y revisiones exactas de los runtimes, pero esas mediciones aun no existen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El objetivo de prueba declarado es una GPU de 12 GB, 64 GB de RAM de sistema y SSD NVMe, con un segundo test en 32 GB de RAM.
- Estrategia de memoria prevista: mantener en memoria los expertos de uso frecuente y leer el resto desde SSD (offload de expertos), lo que exige un NVMe con buen ancho de banda.
- Tamano en disco: 175-190 GB para la build IQ1_M (primer candidato) y 200-215 GB para IQ2_XXS (en consideracion tras la primera evaluacion).
- GPU recomendadas: no disponible; el proyecto apunta a hardware de consumo con GPU de 12 GB como minimo.
- Opciones de despliegue: llama.cpp y Atomic Chat (Atomic Engine y Maya). Ambos runtimes deben soportar correctamente la reutilizacion de capas (dos pasadas) del modelo base.
- Latencia y throughput: no disponibles; se publicaran junto con el hardware y las revisiones de runtime.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones completas de modelos comparables de la misma categoria (MoE de gran escala cuantizado a 1-2 bits para inferencia local).

## Limitaciones y advertencias

- Estado del proyecto: vista previa sin archivos GGUF descargables; los pesos estan en desarrollo y los tamanos son objetivos, no mediciones reales.
- Rendimiento desconocido: no hay datos de velocidad, memoria pico ni calidad tras la cuantizacion a IQ1_M/IQ2_XXS.
- Riesgo de degradacion por cuantizacion extrema: 1-2 bits en los expertos enrutados puede afectar la calidad; GSQ solo se evalua sobre la cabeza de salida, no sobre el resto de los pesos.
- Contenido sensible: la edicion uncensored puede producir contenido que el modelo base rechazaria; pueden persistir rechazos en algunos casos.
- Licencia: GLM-5.4 License de Z.AI con etiqueta "other"; deben revisarse las restricciones de uso comercial antes de desplegar.
- Idiomas y contexto: no hay lista de idiomas ni longitud de contexto documentada.
- Dependencia de runtime: la reutilizacion de capas exige versiones de llama.cpp o Atomic Engine que la soporten; versiones sin ese soporte pueden dar resultados incorrectos.
- Hardware: el offload de expertos a SSD exige NVMe; el rendimiento dependera fuertemente del almacenamiento y de la RAM disponible.
- Sesgos: no hay informacion sobre sesgos del modelo base ni sobre el efecto de la edicion de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- Modelo base (GLM-5.4-BF16, Z.ai): https://huggingface.co/zai-org/GLM-5.4-BF16
- Revision del checkpoint base: https://huggingface.co/zai-org/GLM-5.4-BF16/tree/cc29741e07738f2658a64edb0279031cff54cac4
- Licencia GLM-5.4: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/cc29741e07738f2658a64edb0279031cff54cac4/LICENSE
- Perfil del autor: https://huggingface.co/AtomicChat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Atomic Chat: https://atomic.chat/
- Proyecto Maya: https://github.com/mw00/project-maya
