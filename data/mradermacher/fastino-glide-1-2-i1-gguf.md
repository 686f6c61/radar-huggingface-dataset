# mradermacher/Fastino-GLiDE-1.2-i1-GGUF

## Resumen

Fastino-GLiDE-1.2-i1-GGUF es la version cuantizada en formato GGUF del modelo Fastino-GLiDE-1.2, un modelo de decision y clasificacion multimodal desarrollado por Fastino (repositorio original alojado bajo el usuario XinyiYu). El modelo base cuenta con aproximadamente 26.900 millones de parametros segun los metadatos del Hub y esta etiquetado como "decision-model", "classification" y "multimodal", lo que indica que su proposito principal no es la generacion de texto abierta sino la toma de decisiones estructuradas y la clasificacion sobre entradas que pueden incluir imagenes.

Esta ficha corresponde especificamente a la cuantizacion realizada por mradermacher, un tercero conocido en el ecosistema por publicar versiones GGUF de modelos populares. La relevancia de esta variante radica en que permite ejecutar un modelo de 26,9B parametros en hardware de consumo mediante cuantizaciones que van desde 7,8 GB (IQ1_S) hasta 22,2 GB (Q6_K), frente a los 306,6 GB del repositorio completo. Incluye cuantizaciones con imatrix (metodo i1), que mejoran la calidad respecto a las cuantizaciones estaticas equivalentes.

El modelo esta disponible bajo licencia "fastino-community" (categoria "other"), lo que implica que su uso comercial esta sujeto a los terminos del titular original y no es una licencia permisiva estandar como Apache 2.0 o MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como decision-model multimodal; no se detalla si es transformer, MoE o hibrido) |
| Parametros totales | 26.895.998.464 (aprox. 26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix, prefijo i1) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | fastino-community (categoria "other") |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en safetensors en el repositorio base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Fastino-GLiDE-1.2. Los metadatos lo clasifican como "decision-model", "classification" y "multimodal", y la model card indica que se trata de un modelo de vision ("This is a vision model"), lo que sugiere la presencia de un componente de codificacion de imagenes junto con un backbone de lenguaje. No se especifica si la arquitectura es un transformer denso, un modelo de mezcla de expertos (MoE), un modelo hibrido o alguna variante especializada para tareas de decision. Tampoco se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones.

En cuanto a la cuantizacion, esta variante ha sido generada por mradermacher mediante el metodo i1 (imatrix), que utiliza una matriz de importancia calculada sobre un corpus de calibracion para asignar mas precision a los pesos mas relevantes. La model card indica que las cuantizaciones i1 suelen superar en calidad a las cuantizaciones estaticas de tamano similar, y que las cuantizaciones IQ son preferibles frente a las no-IQ de tamano equivalente. Para el modelo de vision, los archivos mmproj (proyeccion multimodal) no se incluyen en este repositorio y deben obtenerse del repositorio estatico enlazado.

## Capacidades

- Clasificacion y toma de decisiones estructuradas, segun las etiquetas "decision-model" y "classification".
- Procesamiento multimodal con soporte de vision (el modelo base es un modelo de vision; los archivos mmproj estan en el repositorio estatico).
- Conversacion (la etiqueta "conversational" aparece en los metadatos del Hub).
- Generacion de texto en ingles.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking ni capacidades de audio.

## Casos de uso

- Clasificacion automatica de documentos e imagenes en pipelines de back-office: el modelo, al estar etiquetado como "decision-model" y "classification" con soporte multimodal, puede emplearse para categorizar entradas que combinen texto e imagen en flujos de tramitacion.
- Enrutamiento de tickets o solicitudes: aprovechando su naturaleza de modelo de decision, puede asignar solicitudes entrantes a categorias o colas concretas dentro de un sistema de gestion.
- Moderacion de contenido multimodal: al procesar imagenes y texto, puede evaluar si una publicacion cumple las politicas de una plataforma y emitir una decision categorica.
- Verificacion de documentos con imagen: extraccion de decisiones a partir de capturas, formularios escaneados o fotografias en procesos de validacion.
- Sistemas de recomendacion basados en clasificacion: asignacion de etiquetas a items multimodales para alimentar un motor de recomendaciones.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones GGUF desde 7,8 GB, puede ejecutarse en estaciones de trabajo con GPU de consumo para tareas de clasificacion en produccion, evitando el coste de infraestructura del modelo completo de 306,6 GB.
- Evaluacion comparativa de decisiones en investigacion: util como modelo de referencia cuantizado para experimentos de clasificacion multimodal en entornos academicos con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8 GB (cuantizacion IQ1_S, 7,8 GB) y 24 GB (Q6_K, 22,2 GB), mas el margen para el contexto y los archivos mmproj de vision.
- Cuantizaciones recomendadas: Q4_K_M (16,9 GB) para un equilibrio calidad/velocidad; IQ4_XS (15,5 GB) como alternativa de menor tamano con calidad comparable; Q5_K_M (19,5 GB) si se dispone de mas VRAM.
- GPU recomendadas: A100 40/80 GB o H100 para el modelo sin cuantizar o cuantizaciones altas con contexto largo; RTX 4090 (24 GB) para Q5_K_M y Q6_K; RTX 3090 (24 GB) equivalente; RTX 4080 (16 GB) para Q4_K_M o IQ4_XS; GPUs de 12 GB para cuantizaciones IQ3 o inferiores con calidad reducida.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores con cuantizaciones Q4; en tarjetas de 8-12 GB solo con cuantizaciones IQ1/IQ2/IQ3, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los archivos mmproj deben cargarse desde el repositorio estatico para las funciones de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria (decision-model multimodal de ~27B) en la informacion proporcionada. Como referencia estructural, el modelo base comparte rango de parametros con modelos densos de ~27B, pero no se han encontrado datos de rendimiento ni especificaciones de alternativas que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fastino-GLiDE-1.2 (base) | 26,9B | no disponible | fastino-community | Hugging Face (XinyiYu/Fastino-GLiDE-1.2) |
| Fastino-GLiDE-1.2-i1-GGUF (esta ficha) | 26,9B | no disponible | fastino-community | Hugging Face (mradermacher) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia "fastino-community" (categoria "other") no es una licencia permisiva estandar; es necesario revisar el enlace de licencia del repositorio original antes de cualquier uso comercial.
- El modelo esta orientado a tareas de decision y clasificacion, no a generacion de texto abierta; su uso como chatbot generico puede dar resultados pobres.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de robustez.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "very low quality".
- Los archivos mmproj necesarios para la funcionalidad de vision no estan en este repositorio y deben descargarse del repositorio estatico; sin ellos, el modelo solo procesa texto.
- El repositorio completo ocupa 306,6 GB; es necesario seleccionar una unica cuantizacion y no descargar el repositorio entero.
- No se dispone de datos de benchmarks que permitan validar el rendimiento en produccion.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Fastino-GLiDE-1.2-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Fastino-GLiDE-1.2-GGUF
- Modelo base: https://huggingface.co/XinyiYu/Fastino-GLiDE-1.2
- Licencia: https://huggingface.co/fastino/GLiDE/blob/main/LICENSE
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Fastino-GLiDE-1.2-i1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
