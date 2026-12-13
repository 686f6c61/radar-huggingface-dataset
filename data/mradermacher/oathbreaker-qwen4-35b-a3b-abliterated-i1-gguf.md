# mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF

## Resumen

oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated, publicada por mradermacher. Se trata de una variante "abliterated" (con los rechazos del alineamiento suprimidos mediante la tecnica de abliteration) de un modelo de arquitectura Mixture of Experts (MoE) etiquetado como qwen4, con un total de 55.518.065.792 parametros reales segun los pesos en safetensors del modelo base. El nombre comercial "35b-a3b" indica aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque el recuento real de safetensors es superior.

El modelo resuelve el problema de disponer de un LLM conversacional sin filtros de rechazo, empaquetado en cuantizaciones de bajo peso que permiten su ejecucion en hardware de consumo mediante llama.cpp y derivados. La publicacion incluye un conjunto amplio de cuantizaciones con imatrix (IQ1, IQ2, IQ3, IQ4, Q2 a Q6), pensadas para equilibrar tamano, velocidad y calidad en distintos presupuestos de VRAM.

Es relevante ahora porque combina tres tendencias: la popularidad de los modelos MoE con pocos parametros activos, la demanda de variantes sin censura para investigacion sobre alineamiento y el ecosistema maduro de cuantizacion GGUF que permite desplegar modelos de decenas de miles de millones de parametros en GPUs consumer. El repositorio acumula mas de 53.000 descargas, lo que indica un uso extendido pese a tener un solo like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; etiquetado qwen4 |
| Parametros totales | 55.518.065.792 (55,5 B segun safetensors del modelo base) |
| Parametros activos | aproximadamente 3 B por token (segun nomenclatura a3b; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (ademas de fichero imatrix) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es una arquitectura Mixture of Experts etiquetada como qwen4, con una nomenclatura de 35b-a3b que sugiere unos 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque el recuento real de safetensors asciende a 55,5 B. No se dispone de detalles sobre el numero de expertos, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento en la informacion proporcionada.

La variante es "abliterated": se ha aplicado la tecnica de abliteration, que identifica la direccion en el espacio de activaciones asociada al rechazo de peticiones y la proyecta fuera de los pesos, eliminando el comportamiento de negativa sin reentrenar el modelo. El autor de la cuantizacion ha generado los ficheros GGUF a partir del modelo base con cuantizacion de tipo i1 (imatrix), que emplea una matriz de importancia calculada sobre datos de calibracion para preservar mejor la calidad en tasas de bits bajas. No se dispone de informacion sobre RLHF, DPO ni innovaciones de atencion o decodificacion en la documentacion consultada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Comportamiento "uncensored": la abliteration suprime los rechazos del alineamiento, por lo que responde a peticiones que el modelo original declinaria.
- Capacidad multimodal: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico hermano.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: solo se declara ingles; no hay datos de otros idiomas.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el modelo permite estudiar como la abliteration afecta a la distribucion de respuestas y a las negativas, comparando con el modelo base original en experimentos controlados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin las negativas del alineamiento, ejecutable en local con llama.cpp.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (36,1 GB) e i1-IQ3_M (27,8 GB) permiten ejecutar un MoE de decenas de miles de millones de parametros en GPUs consumer de gama alta o en configuraciones multi-GPU.
- Prototipado de asistentes conversacionales en ingles: gracias a su naturaleza MoE con pocos parametros activos, ofrece latencia de decodificacion relativamente baja por token en comparacion con modelos densos del mismo tamano total.
- Analisis de contenido y clasificacion de texto: uso como modelo de referencia en pipelines de procesamiento de lenguaje natural en ingles donde se prioriza el rendimiento por vatio.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de veinte variantes, lo que lo convierte en un banco de pruebas para medir la degradacion de calidad segun la tasa de bits en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: desde 19,9 GB (i1-IQ1_S) hasta aproximadamente 50 GB o mas (i1-Q6_K, no listado en el extracto). Las opciones recomendadas por el autor son i1-Q4_K_M (36,1 GB) e i1-Q4_K_S (34,8 GB), descritas como "fast, recommended" y "optimal size/speed/quality" respectivamente.
- GPU recomendadas: para i1-Q4_K_M se necesita al menos una GPU con 40-48 GB (A100 40 GB, A6000 48 GB) o dos GPUs de 24 GB (RTX 3090/4090) con offload por capas. Las cuantizaciones IQ2 (21-24 GB) caben en una RTX 4090 de 24 GB con margen ajustado para el contexto.
- GPU consumer: si, las cuantizaciones IQ1, IQ2 e IQ3 caben en GPUs de 24 GB; las Q4 requieren 32-48 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con aproximadamente 3 B activos, se espera una velocidad de decodificacion superior a la de un modelo denso de 55 B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF | 55,5 B totales, ~3 B activos | no disponible | apache-2.0 | GGUF | Variante abliterated, solo ingles declarado |
| oathbreaker-qwen4-35b-a3b-abliterated (base) | 55,5 B totales, ~3 B activos | no disponible | apache-2.0 | safetensors | Modelo original sin cuantizar |
| oathbreaker-qwen4-35b-a3b-abliterated-GGUF (estatico) | 55,5 B totales, ~3 B activos | no disponible | apache-2.0 | GGUF | Cuantizaciones estaticas del mismo autor, incluye mmproj |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad, lo que implica riesgo de generar contenido danino, ilegal o sesgado sin filtro; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: no hay datos de entrenamiento ni evaluaciones publicadas que permitan estimar su fiabilidad factual.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea deficiente.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas.
- Las cuantizaciones de baja tasa de bits (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las describe como "for the desperate" o "very low quality".
- La licencia apache-2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o normativa de moderacion de contenido segun la jurisdiccion.
- El modelo base tiene un solo like y una model card muy escueta; la trazabilidad del entrenamiento y la procedencia de los datos no estan documentadas.
- El repositorio ocupa 678 GB, lo que exige planificar el almacenamiento si se descargan varias cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
