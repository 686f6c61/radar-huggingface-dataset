# mradermacher/Weird-Small-3.2-24B-Abliterated-v1-bf16-GGUF

## Resumen

Weird-Small-3.2-24B-Abliterated-v1-bf16-GGUF es un repositorio de cuantizaciones GGUF publicadas por mradermacher a partir del modelo base Yrkelia/Weird-Small-1.5-3.2-24B-Abliterated-v1-bf16. El modelo original es, segun las etiquetas del Hub, el resultado de una fusion (merge) realizada con mergekit, con aproximadamente 23.572 millones de parametros en pesos completos y un tamano de repositorio de 161,4 GB.

Este repositorio no contiene un modelo entrenado de forma independiente, sino conversiones estaticas a formato GGUF del checkpoint bf16 original, orientadas a su ejecucion en entornos de inferencia local como llama.cpp, Ollama o LM Studio. La utilidad practica es permitir desplegar un modelo de ~24B de parametros en hardware consumer mediante cuantizaciones que van desde Q2_K (9,0 GB) hasta Q8_0 (25,2 GB).

La relevancia actual radica en que las cuantizaciones GGUF son el mecanismo estandar para llevar modelos de este tamano a GPU de consumo y a CPU con memoria RAM suficiente, reduciendo el requisito de VRAM en mas de un 60 % respecto al bf16 completo. La model card no documenta datos de entrenamiento, licencia, contexto ni benchmarks, por lo que la evaluacion tecnica queda limitada a los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas del Hub: transformers, mergekit, merge) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en bf16 |
| Tamano del repositorio | 161,4 GB |
| Modelo base | Yrkelia/Weird-Small-1.5-3.2-24B-Abliterated-v1-bf16 |
| Libreria | transformers |
| Pipeline | no disponible |
| Descargas | 2.253 |
| Likes | 0 |
| Fecha de creacion | 2026-12-04 |
| Fecha de actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas del Hub indican que el checkpoint original fue generado mediante mergekit, es decir, es una fusion de pesos de dos o mas modelos, no un entrenamiento desde cero. El nombre del modelo ("Abliterated") sugiere que el checkpoint base ha sido sometido a un proceso de abliteracion, una tecnica que modifica los pesos para eliminar direcciones de activacion asociadas a rechazos o comportamientos de seguridad, aunque la model card no lo documenta explicitamente.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF, DPO o SFT, ni de innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se indica si el modelo emplea atencion completa o alguna variante eficiente, ni la longitud de contexto maxima soportada. Toda esta informacion figura como no disponible en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del Hub indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y generacion de codigo: no documentado en la model card; no se puede confirmar.
- Matematicas: no documentado.
- Vision: no disponible; el repositorio no incluye proyector multimodal (la model card no menciona mmproj).
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card ("language: en").
- Capacidades especiales (thinking mode, audio, vision): no documentadas.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que el modelo puede servirse mediante la infraestructura de endpoints de Hugging Face.

## Casos de uso

- Inferencia local en GPU de consumo: las cuantizaciones Q4_K_S (13,6 GB) y Q4_K_M (14,4 GB) permiten ejecutar un modelo de ~24B en GPU con 16 GB de VRAM, como una RTX 4080 o 4090, mediante llama.cpp u Ollama, con calidad cercana al bf16 para tareas conversacionales.
- Despliegue en estaciones de trabajo sin GPU dedicada: la cuantizacion Q2_K (9,0 GB) o Q3_K_S (10,5 GB) permite cargar el modelo en RAM de sistema y ejecutarlo en CPU con llama.cpp, util para prototipos y pruebas de concepto en equipos con 16-32 GB de RAM.
- Experimentacion con modelos fusionados: investigadores interesados en estudiar el efecto de las fusiones mergekit y de la abliteracion pueden comparar el comportamiento del checkpoint original bf16 con sus versiones cuantizadas para medir la degradacion introducida por la cuantizacion.
- Generacion de texto conversacional en ingles: el modelo puede emplearse en chatbots o asistentes de proposito general en ingles, aprovechando su etiqueta "conversational" y su ventana de contexto (no documentada) para mantener dialogos multi-turno.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion del mismo checkpoint, lo que permite medir empiricamente el impacto de Q2_K frente a Q8_0 en perplejidad y calidad de generacion, usando la grafica de ikawrakow y el analisis de Artefact2 enlazados en la model card.
- Servido mediante endpoints compatibles: la etiqueta "endpoints_compatible" permite integrar el modelo en infraestructuras de inferencia gestionada de Hugging Face o en servidores compatibles con la API de transformers, util para pruebas A/B de modelos fusionados en entornos de desarrollo.
- Base para fine-tuning o merge posterior: el checkpoint bf16 original puede servir como punto de partida para nuevos merges o ajustes, aunque este repositorio solo contiene las versiones GGUF, no los pesos bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones con modelos similares. Tampoco se proporcionan datos de perplejidad para las distintas cuantizaciones, mas alla de la grafica generica de ikawrakow enlazada en la model card, que compara tipos de cuantizacion de forma general y no especifica para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del archivo GGUF, sin contar overhead de contexto):
  - Q2_K: 9,0 GB
  - Q3_K_S: 10,5 GB
  - Q3_K_M: 11,6 GB
  - Q3_K_L: 12,5 GB
  - IQ4_XS: 13,0 GB
  - Q4_K_S: 13,6 GB
  - Q4_K_M: 14,4 GB
  - Q5_K_S: 16,4 GB
  - Q5_K_M: 16,9 GB
  - Q6_K: 19,4 GB
  - Q8_0: 25,2 GB
- GPU recomendadas: no documentadas en la model card. Por tamano de cuantizacion, Q4_K_M (14,4 GB) encaja en GPU consumer de 16 GB (RTX 4080, RTX 4090, RTX 5080) y en GPU profesionales como A100 40 GB, H100 80 GB o L40S. Q8_0 (25,2 GB) requiere GPU de 24 GB o mas (RTX 3090, RTX 4090, A6000) o descarga parcial a CPU.
- Cabe en GPU consumer: si, en cuantizaciones Q2_K a Q5_K_M con GPU de 12-16 GB; Q6_K y Q8_0 requieren 24 GB o mas o inferencia hibrida GPU+CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, kobold.cpp y cualquier runtime compatible con GGUF. La model card enlaza las instrucciones de TheBloke para el uso de archivos GGUF y la concatenacion de archivos multiparte.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de tokens por segundo para este modelo en ninguna configuracion de hardware.
- Nota sobre cuantizaciones ponderadas: la model card indica que las cuantizaciones weighted/imatrix no estan disponibles en el momento de la publicacion y que podrian solicitarse mediante una discusion comunitaria.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parametros, formato y disponibilidad. Se comparan alternativas de tamano similar (~24B) y formato GGUF ampliamente disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Weird-Small-3.2-24B-Abliterated-v1-bf16-GGUF | ~23,6B | no disponible | no disponible | GGUF (11 cuantizaciones) | Merge via mergekit; solo ingles; sin benchmarks |
| Mistral Small 24B (referencia) | ~24B | no disponible en esta ficha | Apache 2.0 (segun el modelo original) | safetensors, GGUF | Modelo comercial con documentacion completa y benchmarks publicados |
| Qwen2.5-32B (referencia) | ~32B | no disponible en esta ficha | Apache 2.0 (segun el modelo original) | safetensors, GGUF | Mayor tamano, multilingue, benchmarks publicados |
| Gemma 2 27B (referencia) | ~27B | no disponible en esta ficha | Gemma Terms of Use | safetensors, GGUF | Licencia con restricciones de uso comercial |

Los datos de las filas de referencia se incluyen solo como orientacion general de categoria; no se dispone de comparaciones directas publicadas entre Weird-Small-3.2-24B-Abliterated-v1 y estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al tratarse de un merge de modelos y de un proceso de abliteracion, es previsible que el modelo herede sesgos de sus componentes originales y que la abliteracion altere el comportamiento de rechazo, pero no hay evaluacion publicada que lo cuantifique.
- Riesgo de alulcinacion: no evaluado. No se han publicado benchmarks de veracidad ni de fidelidad factual.
- Limitaciones de contexto e idioma: la model card solo declara ingles ("language: en"); no se documenta la longitud de contexto maxima ni el rendimiento en otros idiomas. No se recomienda su uso en produccion multilingue sin evaluacion previa.
- Restricciones de licencia: la licencia figura como no disponible. Esto impide determinar si el uso comercial esta permitido; es un bloqueo critico para cualquier despliegue en produccion y debe resolverse consultando el repositorio del modelo base (Yrkelia/Weird-Small-1.5-3.2-24B-Abliterated-v1-bf16) antes de usarlo.
- Caveats para produccion: el modelo no tiene benchmarks publicados, no tiene likes ni evaluaciones comunitarias visibles (0 likes), y la model card no documenta el proceso de entrenamiento ni la composicion del dataset. La ausencia de cuantizaciones imatrix ponderadas reduce la calidad potencial frente a otros repositorios GGUF del mismo autor.
- Proceso de abliteracion: el nombre "Abliterated" sugiere que se han modificado los pesos para eliminar mecanismos de rechazo. Esto puede derivar en respuestas a solicitudes que otros modelos rechazarian, con implicaciones legales y de seguridad que deben evaluarse antes de cualquier despliegue publico.
- Cuantizaciones de baja precision: Q2_K y Q3_K_S introducen degradacion de calidad significativa; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M como opciones rapidas y recomendadas.
- Repositorio de 161,4 GB: el espacio en disco necesario para descargar todas las cuantizaciones es elevado; conviene descargar solo la variante requerida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Weird-Small-3.2-24B-Abliterated-v1-bf16-GGUF
- Modelo base: https://huggingface.co/Yrkelia/Weird-Small-1.5-3.2-24B-Abliterated-v1-bf16
- Pagina de descarga y vision general del autor: https://hf.tst.eu/model#Weird-Small-3.2-24B-Abliterated-v1-bf16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
