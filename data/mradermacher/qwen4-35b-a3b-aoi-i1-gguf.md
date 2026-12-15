# mradermacher/Qwen4-35B-A3B-Aoi-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Aoi-i1-GGUF` es una coleccion de cuantizaciones GGUF en formato imatrix (etiquetadas como `i1`) del modelo base `Kandandan/Qwen4-35B-A3B-Aoi`, una variante de la familia Qwen4 con arquitectura MoE (Mezcla de Expertos) de 35B parametros totales y 3B parametros activos por token. El modelo base esta orientado a conversacion multilingue (japones, ingles y otros idiomas) y presenta capacidades multimodales, segun las etiquetas de la model card.

El trabajo de cuantizacion lo firma mradermacher, un publicador conocido de cuantizaciones GGUF para llama.cpp. El repositorio ofrece 24 variantes de cuantizacion que van desde IQ1_S (20,8 GB) hasta Q6_K (52,0 GB), lo que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante tecnicas de cuantizacion agresiva con matrices de importancia (imatrix).

La relevancia de esta publicacion radica en que facilita el despliegue local de un modelo MoE de ultima generacion con licencia Apache 2.0, algo poco comun en modelos de este tamano. El modelo base incorpora RLVR (Reinforcement Learning with Verifiable Rewards) segun las etiquetas, lo que sugiere un entrenamiento orientado a tareas verificables como matematicas o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos), transformer, multimodal (vision) |
| Parametros totales | 56.376.690.560 (56,4B) segun metadatos del Hub; 35B segun el nombre del modelo |
| Parametros activos | 3B (segun nombre "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, ademas de fichero imatrix |
| Idiomas soportados | Japones (ja), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base `Kandandan/Qwen4-35B-A3B-Aoi` emplea una arquitectura de Mezcla de Expertos (MoE) con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de tamano equivalente. Las etiquetas indican que es un modelo multimodal (vision) y que se ha entrenado con RLVR (Reinforcement Learning with Verifiable Rewards), una tecnica de refuerzo que utiliza recompensas verificables automaticamente, tipica de entrenamientos orientados a razonamiento y tareas con respuesta comprobable.

La model card del autor de la cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales. Las cuantizaciones `i1` de mradermacher se generan con matrices de importancia (imatrix) que ponderan la precision de cada tensor segun su impacto en la perplejidad, lo que permite obtener cuantizaciones de baja precision (IQ2, IQ3) con perdida de calidad menor que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en japones, ingles y otros idiomas (multilingue).
- Razonamiento y tareas verificables gracias al entrenamiento con RLVR.
- Capacidades multimodales (vision): el autor indica que es un modelo de vision y que los ficheros `mmproj` estan en el repositorio estatico.
- Soporte de conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en japones e ingles: el modelo puede gestionar conversaciones multi-turno en ambos idiomas gracias a su entrenamiento multilingue y su etiqueta `conversational`, desplegandose en local con llama.cpp o Ollama mediante las cuantizaciones Q4_K_M (37 GB).
- Asistente de vision por computador en local: al ser un modelo multimodal con ficheros `mmproj`, puede emplearse para descripcion de imagenes, extraccion de informacion de documentos escaneados o moderacion de contenido visual en entornos con requisitos de privacidad.
- Razonamiento verificable en entornos educativos: el entrenamiento con RLVR lo hace adecuado para tutoria de matematicas o resolucion de problemas con comprobacion automatica de respuestas.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 (22-31 GB) permiten ejecutar el modelo en GPUs de 24 GB como la RTX 4090 o en configuraciones con memoria unificada, algo inviable con el modelo en precision completa.
- Generacion de codigo asistida en IDE local: la arquitectura MoE con 3B parametros activos reduce la latencia por token, lo que facilita su integracion en asistentes de codigo con requisitos de respuesta interactiva.
- Investigacion sobre cuantizacion extrema: el repositorio incluye 24 variantes y el fichero imatrix, lo que lo convierte en un banco de pruebas para estudiar el compromiso entre tamano, velocidad y calidad en modelos MoE.
- Procesamiento de documentos multilingues en pipelines internos: con licencia Apache 2.0 y formato GGUF, puede integrarse en servidores sin GPU dedicada mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): IQ1_S ~20,8 GB; IQ2_M ~25,0 GB; IQ3_M ~28,2 GB; Q4_K_S ~35,3 GB; Q4_K_M ~37,0 GB; Q5_K_M ~41,9 GB; Q6_K ~52,0 GB. Hay que sumar overhead de contexto KV cache.
- GPU recomendadas: A100 80 GB o H100 para cuantizaciones Q5/Q6 con contexto largo; A100 40 GB o RTX 6000 Ada para Q4_K_M; RTX 4090 (24 GB) solo con cuantizaciones IQ1/IQ2 y contexto reducido.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con IQ1_S/IQ1_M/IQ2_XXS/IQ2_XS y contexto limitado; en GPUs de 32 GB (RTX 5090 si disponible) con IQ3/IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en transformers: vLLM o TGI (no confirmado para esta arquitectura).
- Latencia y throughput estimados: no disponible. Al ser MoE con 3B activos, el throughput por token deberia ser superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Aoi (i1-GGUF) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Multimodal, RLVR, japones/ingles |
| Modelo base Kandandan/Qwen4-35B-A3B-Aoi | 56,4B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Precision completa |
| Cuantizaciones estaticas mradermacher/Qwen4-35B-A3B-Aoi-GGUF | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Incluye mmproj para vision |
| Otros MoE de ~30-50B (p. ej. familia Qwen3-MoE) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Las cuantizaciones IQ1/IQ2 (20-25 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality". Para produccion se recomienda Q4_K_M o superior.
- El repositorio pesa 697,8 GB en total por incluir todas las variantes; hay que descargar solo el fichero GGUF deseado.
- Los ficheros `mmproj` para vision no estan en este repositorio, sino en el repositorio estatico enlazado; sin ellos no funcionan las capacidades multimodales.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar despliegues con ventanas largas.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base puede tener terminos adicionales no reflejados aqui; conviene revisar la model card de `Kandandan/Qwen4-35B-A3B-Aoi`.
- El modelo esta especialmente optimizado para japones e ingles; el rendimiento en castellano no esta documentado.
- Los metadatos del Hub indican 56,4B parametros totales frente a los 35B del nombre, discrepancia que debe verificarse antes de dimensionar hardware.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Aoi-i1-GGUF
- Modelo base: https://huggingface.co/Kandandan/Qwen4-35B-A3B-Aoi
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Aoi-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Aoi-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
