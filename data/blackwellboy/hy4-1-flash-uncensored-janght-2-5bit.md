# BlackwellBoy/Hy4.1-flash-UNCENSORED-JANGHT-2.5bit

## Resumen

Hy4.1-flash-UNCENSORED-JANGHT-2.5bit es una cuantizacion de 2,5 bits del modelo Hy4.1-flash-UNCENSORED-NVFP4, publicada por el usuario BlackwellBoy en Hugging Face. Se trata de una variante "uncensored" (sin los filtros de seguridad habituales) de la familia Hy4.1-flash, un modelo de arquitectura Mixture of Experts (MoE) con licencia Tencent HY. El repositorio ocupa 64,4 GB en formato safetensors y esta etiquetado para su uso en DGX Spark.

La relevancia de esta ficha radica en dos factores: por un lado, la cuantizacion JANGHT a 2,5 bits busca reducir el peso del modelo lo suficiente para ejecutarlo en hardware de consumo o estaciones de trabajo con VRAM limitada; por otro, la naturaleza "uncensored" del modelo base implica que los filtros de contenido han sido eliminados o reducidos, lo que exige evaluar cuidadosamente los riesgos antes de un despliegue en produccion.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. El modelo no registra descargas ni likes en el momento de redactar esta ficha, lo que sugiere una publicacion reciente (creado el 26 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits (JANGHT) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo Mixture of Experts (MoE), segun indican las etiquetas del repositorio ("moe"). No se dispone de informacion detallada sobre el numero de expertos, el mecanismo de enrutamiento, la dimension de los embeddings ni el numero total de tokens empleados en el preentrenamiento. Tampoco consta si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineacion.

La informacion disponible indica que este repositorio es una cuantizacion derivada del modelo `lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4`, que a su vez es una version sin censura del modelo original Hy4.1-flash (familia Hy4.1 de Tencent, segun la licencia). La cuantizacion JANGHT a 2,5 bits es una tecnica de compresion de pesos que reduce la precision de los parametros para disminuir el tamano del modelo, con el objetivo de facilitar su ejecucion en hardware con memoria limitada, como indica la etiqueta "dgx-spark".

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline: text-generation, conversational).
- Razonamiento y generacion de codigo: capacidades propias de la familia Hy4.1-flash, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: los idiomas no estan listados en el repositorio.
- Modo "uncensored": el modelo base ha sido modificado para eliminar o reducir los filtros de contenido, lo que implica respuestas sin las restricciones de seguridad habituales.
- Cuantizacion a 2,5 bits (JANGHT) para reducir el consumo de memoria.

## Casos de uso

- Investigacion sobre cuantizacion de modelos MoE: este repositorio permite estudiar el impacto de la cuantizacion a 2,5 bits en un modelo MoE, comparando la calidad de las respuestas con el modelo base NVFP4 y con el original de mayor precision.
- Despliegue en estaciones de trabajo con VRAM limitada: la cuantizacion JANGHT a 2,5 bits y la etiqueta "dgx-spark" sugieren que el modelo esta pensado para ejecutarse en hardware como el DGX Spark, con memoria reducida. Se usaria para prototipos de generacion de texto en local.
- Evaluacion de riesgos de modelos "uncensored": al carecer de filtros de seguridad, este modelo es adecuado para estudiar sesgos, toxicidad y alucinaciones en entornos controlados de investigacion, nunca en atencion al cliente ni en aplicaciones de cara al publico sin moderacion previa.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido creativo donde los filtros de seguridad del modelo base limitarian las respuestas. Requiere revision humana posterior.
- Experimentos de ajuste fino (fine-tuning) sobre un modelo cuantizado: el formato safetensors permite cargar los pesos en frameworks como PyTorch o transformers para experimentar con adaptadores LoRA, aunque la cuantizacion a 2,5 bits puede complicar el entrenamiento.
- Banco de pruebas de pipelines de inferencia: util para medir latencia y throughput de la cuantizacion JANGHT en motores de inferencia compatibles, comparando con el modelo NVFP4 original.
- Desarrollo de asistentes conversacionales internos: en entornos privados y con moderacion externa, el modelo puede gestionar conversaciones multi-turno (pipeline "conversational") sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 64,4 GB en safetensors; con cuantizacion a 2,5 bits, la carga en memoria deberia ser cercana a ese tamano mas el overhead de la KV cache (no disponible con exactitud). Se requiere al menos ~64-70 GB de VRAM o memoria unificada.
- GPU recomendadas: la etiqueta "dgx-spark" apunta al NVIDIA DGX Spark (memoria unificada de 128 GB). No se especifican otras GPU compatibles.
- Cabe en GPU de consumo: no cabe en GPU consumer de 24 GB (RTX 4090) ni de 48 GB (RTX A6000) sin offloading a RAM o disco; el tamano de 64,4 GB supera la VRAM de cualquier GPU consumer actual.
- Opciones de despliegue: no se especifican en la informacion disponible. Por el formato safetensors y la etiqueta text-generation, deberia ser compatible con transformers y potencialmente con vLLM, pero no hay confirmacion en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlackwellBoy/Hy4.1-flash-UNCENSORED-JANGHT-2.5bit | no disponible (MoE) | no disponible | 2,5 bits (JANGHT), 64,4 GB | tencent-hy-license | Gated en Hugging Face |
| lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4 (modelo base) | no disponible (MoE) | no disponible | NVFP4 | tencent-hy-license | no disponible |
| Hy4.1-flash (original) | no disponible | no disponible | no disponible | tencent-hy-license | no disponible |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo es "uncensored": los filtros de seguridad del modelo base han sido eliminados o reducidos, por lo que puede generar contenido toxico, sesgado o inapropiado sin restricciones. No es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; la cuantizacion a 2,5 bits puede degradar la precision respecto al modelo original.
- La cuantizacion agresiva a 2,5 bits puede provocar perdida de calidad en tareas de razonamiento y codigo; no hay benchmarks que lo confirmen.
- Licencia tencent-hy-license: es una licencia "other" con condiciones especificas que deben revisarse antes de cualquier uso comercial. El acceso esta restringido (gated), lo que implica aceptar terminos adicionales en Hugging Face.
- Idiomas soportados: no disponibles; se desconoce si el modelo funciona correctamente en castellano.
- Longitud de contexto: no disponible; no se puede garantizar el rendimiento en conversaciones o documentos largos.
- El repositorio no registra descargas ni likes, lo que dificulta validar su calidad mediante la comunidad.
- La fecha de creacion (26 de diciembre de 2026) indica una publicacion muy reciente; puede haber cambios en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/BlackwellBoy/Hy4.1-flash-UNCENSORED-JANGHT-2.5bit
- Modelo base: https://huggingface.co/lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4
