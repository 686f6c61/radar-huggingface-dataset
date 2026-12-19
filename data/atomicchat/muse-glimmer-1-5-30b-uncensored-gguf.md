# AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una ficha de cuantizacion en formato GGUF publicada por AtomicChat sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text de 30.000 millones de parametros atribuido a Meta. El objetivo declarado de esta edicion es reducir el comportamiento de rechazo (refusal) mediante una edicion experimental del modelo base, etiquetada como "abliteration" en los metadatos del repositorio.

El repositorio se encuentra en estado de preparacion: la model card indica explicitamente que todavia no hay archivos GGUF disponibles y que los efectos de la edicion sobre la precision y sobre el tratamiento de peticiones benignas no se han medido. Por tanto, no existe en la informacion proporcionada ningun artefacto descargable ni evaluacion de rendimiento asociada a esta variante.

Su relevancia actual es limitada y de caracter prospectivo: sirve como punto de referencia para quienes sigan la disponibilidad futura de cuantizaciones GGUF del modelo base bajo licencia Apache 2.0, pero no es un modelo utilizable en produccion en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B (segun el nombre del modelo; no se detalla en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (formatos concretos no disponibles; no hay archivos publicados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (planificado); el checkpoint original del modelo base es BF16 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base en la documentacion disponible: no se indica si emplea un transformer denso, una arquitectura MoE o un diseno hibrido, ni se detallan el numero de capas, la dimension del estado oculto o el mecanismo de atencion. El pipeline declarado es image-text-to-text, lo que implica soporte multimodal de entrada de imagen y texto, pero no se especifica el codificador visual ni como se integra con el modelo de lenguaje.

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del corpus, uso de RLHF, DPO u otras tecnicas de alineacion. La unica informacion tecnica relevante es que esta variante aplica una edicion orientada a reducir rechazos, descrita en los tags como "abliteration", sobre la revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa del modelo base. El autor advierte que esta edicion puede alterar la precision y el comportamiento ante peticiones benignas, y que dichos efectos no han sido medidos.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational".
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Reduccion esperada del comportamiento de rechazo, si bien no verificada ni cuantificada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think), vision o audio: no disponible mas alla del pipeline multimodal declarado.

## Casos de uso

- Evaluacion comparativa de cuantizaciones GGUF: una vez publicados los archivos, el modelo permitiria medir el impacto de la cuantizacion sobre un modelo multimodal de 30B en tareas de descripcion de imagenes y dialogo, comparando frente al checkpoint BF16 original.
- Despliegue local en equipos de sobremesa: el formato GGUF esta pensado para llama.cpp y derivados, lo que facilitaria ejecutar el modelo en GPU de consumo con cuantizaciones agresivas, siempre que el tamano final lo permita.
- Estudio de tecnicas de abliteration: el repositorio documenta una edicion orientada a reducir rechazos, por lo que puede servir como caso de analisis para investigar como afecta esa intervencion a la calibracion y a la tasa de rechazos en peticiones benignas.
- Experimentacion con pipelines image-text-to-text en entornos offline: la propuesta de Atomic Chat es ejecutar modelos de pesos abiertos localmente y sin conexion, escenario en el que un GGUF multimodal resulta directamente aplicable.
- Prototipado de asistentes conversacionales con requisitos de privacidad: al ejecutarse en local, el modelo encajaria en flujos donde los datos no pueden salir de la infraestructura del usuario, sujeto a la licencia Apache 2.0.
- Base para ajuste fino o destilacion posterior: el checkpoint original en BF16 y la licencia permisiva permiten derivar variantes propias, aunque esta cuantizacion concreta no es el punto de partida adecuado para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de tareas multimodales, y advierte explicitamente de que los efectos de la edicion sobre la precision no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia general para un modelo de 30B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 18-20 GB de VRAM, pero este dato no procede de la informacion proporcionada y debe verificarse con los archivos reales cuando se publiquen.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende de la cuantizacion final y del componente visual.
- Opciones de despliegue: llama.cpp, segun los tags del repositorio; no se documentan otras.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas del modelo base, por lo que no es posible establecer una comparativa fundamentada con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene archivos GGUF: la model card indica que esta "in preparation" y que no hay descargas disponibles todavia.
- La edicion orientada a reducir rechazos puede degradar la precision y alterar el comportamiento ante peticiones benignas; el autor no ha medido estos efectos.
- Ausencia total de benchmarks: no hay evidencia publicada del rendimiento de esta variante ni del modelo base en la informacion disponible.
- Riesgo de alucinacion: no evaluado; al tratarse de una modificacion no medida, el riesgo es desconocido.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base remite ademas a una politica de uso de Meta que debe revisarse antes de desplegar.
- Al estar etiquetado como "uncensored" y "abliteration", conviene aplicar filtros y salvaguardas adicionales en cualquier despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 original (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Politica de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Release de GGUF estandar: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
