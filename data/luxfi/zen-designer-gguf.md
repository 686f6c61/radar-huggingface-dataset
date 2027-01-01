# luxfi/zen-designer-gguf

## Resumen

Zen Designer 235B-A22B (GGUF) es la version cuantizada en formato GGUF de un modelo vision-lenguaje especializado en diseno visual, OCR y comprension de documentos e interfaces de usuario. Lo desarrollan conjuntamente Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, dentro de la familia Zen LM, y se distribuye bajo licencia Apache-2.0.

Con 235.093.634.560 parametros totales en los metadatos del Hub y una arquitectura MoE (mixture of experts) con aproximadamente 22.000 millones de parametros activos segun la nomenclatura A22B, el modelo esta pensado para ejecucion local de tareas de comprension visual y flujos de diseno. El repositorio ocupa 143,3 GB y la model card no detalla la longitud de contexto ni el esquema de cuantizacion exacto de los ficheros.

Su relevancia actual radica en combinar capacidades multimodales (vision, OCR, document understanding) con un formato GGUF desplegable en entornos locales, y en una variante descrita como "abliterated" que elimina ciertos mecanismos de rechazo. Existen tambien variantes instruct y thinking de los checkpoints completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal vision-lenguaje |
| Parametros totales | 235.093.634.560 (~235B) |
| Parametros activos | Aproximadamente 22B segun la nomenclatura A22B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (esquemas concretos no disponibles) |
| Idiomas soportados | en, zh, ja, ko, fr, de, es, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de tipo transformer con capacidades multimodales: procesa tanto texto como imagenes, con especial enfasis en OCR y comprension de documentos. La nomenclatura 235B-A22B indica el total de parametros y la porcion activa por token, coherente con un modelo disperso de gran escala.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco detalla innovaciones tecnicas especificas mas alla de la cuantizacion GGUF y la variante abliterated, que segun la taxonomia del repositorio implica la eliminacion de mecanismos de rechazo (refusal). Se menciona una plantilla de razonamiento dedicada para la variante Thinking.

## Capacidades

- Generacion de texto y comprension multimodal de imagenes.
- OCR y comprension de documentos.
- Flujos de diseno y analisis de interfaces de usuario.
- Capacidades conversacionales multi-turno.
- Soporte multilingue en ocho idiomas: ingles, chino, japones, coreano, frances, aleman, espanol y portugues.
- Variante abliterated orientada a reducir rechazos en respuestas.
- Variante Thinking con plantilla de razonamiento dedicada.
- No se confirma explicitamente soporte de tool calling ni de agentes multi-paso; no disponible.

## Casos de uso

- Digitalizacion de documentos: extraccion automatica de texto y estructura de facturas, formularios o contratos mediante las capacidades de OCR y document understanding del modelo.
- Revision de interfaces de usuario: analisis de capturas de pantalla para detectar problemas de diseno, accesibilidad o coherencia visual en pipelines de control de calidad.
- Generacion de textos multilingues de marketing: redaccion de contenidos en los ocho idiomas soportados para campanas regionales.
- Asistentes conversacionales especializados: atencion al cliente con entrada de imagenes, por ejemplo capturas de errores o comprobantes.
- Prototipado de diseno asistido: generacion de descripciones y especificaciones de diseno a partir de bocetos o referencias visuales.
- Extraccion estructurada de datos de imagenes: conversion de tablas e imagenes de documentos a texto para pipelines de datos.
- Experimentacion local con modelos abliterated en entornos de investigacion sobre comportamiento y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio GGUF ocupa 143,3 GB, por lo que la inferencia completa requiere memoria muy superior a la de cualquier GPU de consumo.
- Con cuantizacion en 4 bits, una estimacion razonable es superior a 120 GB entre pesos y estado de la cache KV; los ficheros concretos disponibles en el repo no se detallan.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en estaciones de trabajo de gama alta habituales como la RTX 6000 Ada (48 GB) salvo con cuantizaciones extremas y riesgo de degradacion.
- GPU recomendadas para despliegue completo: configuraciones multi-GPU como 8x A100 80GB o 8x H100 80GB, en funcion de la cuantizacion.
- Opciones de despliegue: llama.cpp y el CLI de Hanzo (`hanzo model serve`), indicado en la model card con el puerto 36900; compatibilidad con otros runners GGUF no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de fichas de modelos comparables en la informacion proporcionada; no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen Designer 235B-A22B (GGUF) | 235B MoE (~22B activos) | No disponible | Apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al tratarse de un modelo entrenado con datos web es esperable que los reproduzca.
- Riesgo de alucinacion en OCR y document understanding: conviene validar la salida en produccion.
- La condicion "abliterated" indica que se han eliminado mecanismos de rechazo, lo que reduce las salvaguardas de seguridad y aumenta el riesgo de generar contenido inapropiado.
- No hay informacion sobre la longitud de contexto efectiva, relevante para documentos largos.
- El tamano del modelo (143,3 GB en GGUF) limita su despliegue a infraestructura con multiples GPU de alta VRAM.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los ficheros LICENSE y NOTICE del repositorio.
- La fecha de creacion y actualizacion del repositorio es muy reciente y no hay metricas de descargas ni de adopcion publica (0 descargas, 0 likes), lo que reduce la evidencia sobre su calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen-designer-gguf
- Modelo instruct: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Modelo thinking: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Coleccion Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
