# ArtemFH/Muse-Glimmer-1.5-30B-UD-IQ4_XS-Basalt

## Resumen

Muse-Glimmer-1.5-30B-UD-IQ4_XS-Basalt es una cuantizacion GGUF en formato IQ4_XS del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario ArtemFH bajo la libreria Basalt. El modelo base, desarrollado por meta-models, es un modelo de 30.000 millones de parametros con capacidad de vision y pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto como salida.

La ficha corresponde a una variante cuantizada de 21,4 GB en el repositorio, lo que la hace apta para despliegue local en GPU de consumo con suficiente VRAM, algo inviable con los pesos en precision completa. La cuantizacion sigue el esquema Unsloth Dynamic (UD) y el formato IQ4_XS de la familia llama.cpp/Basalt, orientado a reducir el tamano manteniendo la calidad relativa del modelo original.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0. En el momento de la consulta el repositorio registra 0 descargas y 1 like, y fue creado y actualizado el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (Unsloth Dynamic, UD), formato GGUF/Basalt |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria Basalt) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la informacion proporcionada. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text, con soporte de vision, y que el modelo base pertenece a meta-models. El tamano nominal es de 30.000 millones de parametros.

La variante publicada por ArtemFH es una cuantizacion de cuarta generacion IQ4_XS generada con el esquema Unsloth Dynamic, partiendo del GGUF de referencia de unsloth (`unsloth/Muse-Glimmer-1.5-30B-GGUF`). No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni innovaciones tecnicas especificas del modelo base.

## Capacidades

- Generacion de texto a partir de entrada multimodal (imagen y texto), segun el pipeline image-text-to-text declarado.
- Comprension de imagenes: el tag `vision` confirma soporte de entrada visual.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas figura como no disponible).
- Modo thinking o capacidades especiales adicionales: no disponible.

## Casos de uso

- Analisis de imagenes en local: el modelo puede recibir una imagen y una pregunta en texto y devolver una descripcion o respuesta, lo que permite construir asistentes de análisis visual sin enviar datos a la nube, gracias a que la cuantizacion IQ4_XS reduce el peso a 21,4 GB.
- Procesamiento de documentos escaneados: integrado en un pipeline image-text-to-text, permite extraer informacion de capturas, formularios o paginas escaneadas y generar resumenes o campos estructurados en texto.
- Asistentes de accesibilidad: generacion de descripciones textuales de imagenes para usuarios con discapacidad visual, ejecutandose en hardware propio con GPU de consumo.
- Moderacion y clasificacion de contenido visual: el modelo puede etiquetar o describir imagenes en un flujo de revision, combinando la entrada visual con instrucciones textuales.
- Prototipado de agentes multimodales: al ser un GGUF ejecutable en Basalt/llama.cpp, sirve para experimentar con flujos de vision-lenguaje en entornos de desarrollo sin depender de APIs externas.
- Investigacion academica reproducible: el formato GGUF y la licencia Apache 2.0 facilitan la replicacion de experimentos y la comparacion de cuantizaciones (IQ4_XS frente a otras) en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en IQ4_XS ocupan 21,4 GB en el repositorio, por lo que se necesita al menos ~22-24 GB de VRAM para cargar el modelo completo en GPU, mas el margen para el contexto y la cache KV.
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) para carga ajustada; A6000 (48 GB), A100 (40/80 GB) o H100 (80 GB) para mayor margen de contexto y concurrencia.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 de 24 GB, con contexto limitado; no cabe en GPUs de 16 GB o menos sin descarga parcial a RAM/CPU.
- Opciones de despliegue: Basalt (libreria declarada del repositorio), llama.cpp y servidores compatibles con GGUF; Ollama, vLLM o TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-UD-IQ4_XS-Basalt (esta ficha) | 30B | no disponible | GGUF IQ4_XS | Apache 2.0 | Gated en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | 30B | no disponible | no disponible | no disponible | Referenciado como base |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | GGUF | no disponible | Referenciado como origen de la cuantizacion |

No se dispone de datos de rendimiento ni de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas en la informacion disponible que cuantifiquen este riesgo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento concreto en castellano.
- Contexto: la longitud de contexto no esta documentada, lo que limita la planificacion de cargas con entradas largas.
- Cuantizacion IQ4_XS: la perdida de precision frente a los pesos originales puede afectar tareas sensibles; se recomienda validar en el caso de uso concreto.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de meta-models antes de producción.
- Madurez del repo: 0 descargas y 1 like en el momento de la consulta; es una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/ArtemFH/Muse-Glimmer-1.5-30B-UD-IQ4_XS-Basalt
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en los metadatos, sin URL directa en la informacion proporcionada)
- GGUF de origen: unsloth/Muse-Glimmer-1.5-30B-GGUF (referenciado en los metadatos, sin URL directa en la informacion proporcionada)
