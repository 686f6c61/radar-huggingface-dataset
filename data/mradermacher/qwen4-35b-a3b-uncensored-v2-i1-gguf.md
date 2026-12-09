# mradermacher/Qwen4-35B-A3B-Uncensored-v2-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v2-i1-GGUF es una cuantizacion GGUF del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v2, un fine-tune sin censura (uncensored) de la familia Qwen4 de Alibaba. El modelo original emplea una arquitectura Mixture of Experts (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token (de ahi el sufijo A3B), lo que permite una inferencia mucho mas rapida que un modelo denso de tamano equivalente. Segun los safetensors del modelo base, el recuento real de parametros asciende a 56.376.690.560, un dato que conviene tener en cuenta frente al "35B" del nombre comercial.

El trabajo de mradermacher consiste en generar cuantizaciones con imatrix (importance matrix) a partir del modelo base, ofreciendo un abanico muy amplio de niveles de compresion, desde IQ1_S (20,8 GB) hasta Q6_K (52,0 GB). Esto permite desplegar el modelo en hardware muy diverso, incluido equipo de consumo, manteniendo en los niveles altos una calidad practicamente identica al original.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales: licencia Apache 2.0 (permisiva para uso comercial), capacidades multimodales (el autor indica que es un modelo de vision) y un ajuste orientado a eliminar la censura politica y de contenido. Esta ultima caracteristica condiciona fuertemente su uso responsable y su idoneidad para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; modelo multimodal (vision) segun la model card |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); el nombre comercial indica 35B |
| Parametros activos | 3B (sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); repositorio original en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: de los aproximadamente 56.400 millones de parametros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia de forma notable. La model card del cuantizador indica que se trata de un modelo de vision, por lo que el repositorio estatico asociado incluiria los ficheros mmproj necesarios para el procesamiento de imagenes (este repositorio i1 solo contiene los pesos cuantizados).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original. El fine-tune de InterpreticAI se presenta explicitamente como "uncensored" y etiquetado con "political-censorship", lo que sugiere un ajuste deliberado para eliminar los filtros de rechazo y la censura politica presentes en el Qwen4 original. Las cuantizaciones i1 de mradermacher usan matrices de importancia (imatrix) calculadas sobre el propio modelo, lo que mejora la calidad de los niveles bajos frente a las cuantizaciones estaticas tradicionales.

## Capacidades

- Generacion de texto conversacional multi-turno (tag "conversational").
- Procesamiento de vision: la model card del cuantizador lo describe como modelo de vision, con ficheros mmproj en el repositorio estatico.
- Razonamiento y generacion de codigo heredados del Qwen4 base (no verificado con benchmarks en la informacion disponible).
- Modo sin censura: responde a peticiones que el modelo original rechazaria, incluidos temas politicos.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: la model card solo declara ingles (en).

## Casos de uso

- Investigacion sobre alineacion y censura: permite estudiar empiricamente como cambia el comportamiento de un modelo al eliminar los filtros de rechazo, comparando respuestas con el Qwen4 original en el mismo prompt.
- Analisis de discurso politico: util para proyectos de investigacion que necesitan que el modelo no eluda temas politicos sensibles, con la debida supervision humana y revision etica.
- Despliegue local en estaciones de trabajo: los cuants Q4_K_M (37,0 GB) o Q4_K_S (35,3 GB) permiten ejecutar el modelo en equipos con 48 GB de VRAM o con offloading parcial a RAM, usando llama.cpp u Ollama.
- Prototipado de asistentes conversacionales: el tag "conversational" y la licencia Apache 2.0 facilitan iterar sobre productos internos sin restricciones de licencia.
- Procesamiento de documentos con imagenes: al ser un modelo multimodal, puede emplearse para extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados (requiere los ficheros mmproj del repositorio estatico).
- Evaluacion comparativa de cuantizaciones: el amplio abanico de niveles (de IQ1_S a Q6_K) sirve para medir la degradacion de calidad por nivel de compresion en tareas concretas.
- Fine-tuning posterior sobre dominio: el modelo base en safetensors (Apache 2.0) puede reentrenarse para dominios especializados sin obligaciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero, mas overhead de contexto y cache KV):
  - IQ1_S: 20,8 GB; IQ2_M: 25,0 GB; IQ3_M: 28,2 GB.
  - Q4_K_S: 35,3 GB; Q4_K_M: 37,0 GB (recomendado por el autor).
  - Q5_K_M: 41,9 GB; Q6_K: 52,0 GB.
- GPU recomendadas: A100 80 GB o H100 para los cuants altos sin offloading; RTX 6000 Ada / L40S (48 GB) para Q4_K_M; RTX 4090 (24 GB) solo con offloading parcial a RAM para cuants bajos o mediante ejecucion hibrida CPU+GPU.
- En GPU de consumo: posible con IQ1/IQ2 en 24 GB con offloading, y Q4_K_M en 48 GB. El caracter MoE (3B activos) reduce el coste de computo, aunque la memoria necesaria sigue determinada por los parametros totales.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF e imatrix; vLLM y TGI requeririan los pesos safetensors del modelo base, no el GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2 (i1-GGUF) | ~56,4B | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (original, sin uncensor) | ~56,4B | 3B | no disponible | Apache 2.0 (segun familia) | safetensors |
| Cuantizaciones estaticas del mismo modelo (mradermacher/Qwen4-35B-A3B-Uncensored-v2-GGUF) | ~56,4B | 3B | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina deliberadamente los filtros de rechazo: puede generar contenido ofensivo, politicamente sesgado o inseguro. No es apto para produccion orientada al publico sin una capa de moderacion adicional.
- Riesgo elevado de alucinacion en temas donde el modelo original rechazaria responder; la ausencia de filtros no implica mayor veracidad.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta documentada en la informacion disponible, lo que complica el dimensionamiento de la cache KV en produccion.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura conlleva riesgos reputacionales y de cumplimiento normativo (por ejemplo, en la UE respecto a contenidos ilicitos).
- El recuento real de parametros (~56,4B) difiere del "35B" del nombre; planificar la memoria en funcion del dato real.
- Los cuants por debajo de Q3 degradan la calidad de forma notable; el propio autor desaconseja IQ1 salvo como ultimo recurso.
- Los ficheros mmproj para vision no estan en este repositorio i1, sino en el estatico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v2-i1-GGUF
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v2-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-v2-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc
