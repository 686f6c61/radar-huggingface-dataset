# kakoka/Slonik-27B-Q4_K_M-GGUF

## Resumen

Slonik-27B-Q4_K_M es una cuantización GGUF en formato Q4_K_M del checkpoint Slonik-27B publicado por Postgres Professional (bajo el identificador upstream `dglhf/Slonik`). El modelo base deriva de Qwen3.8-27B y está orientado a generación de texto, con atención especial al ecosistema PostgreSQL, como indican sus etiquetas. Esta ficha corresponde a la conversión realizada por el usuario kakoka, no al modelo original en BF16.

La relevancia de esta versión radica en que reduce el peso del checkpoint original (27.320.697.856 parámetros) a un único archivo GGUF de 17.005.350.976 bytes, lo que permite ejecutarlo con llama.cpp en hardware más modesto, incluidos equipos con GPU integrada. Se distribuye en dos variantes: una estándar para llama.cpp y otra adaptada al fork Gufo, que reorganiza determinadas matrices fusionadas para su motor de inferencia.

La información disponible es limitada: la model card no documenta composición del dataset, número de tokens de entrenamiento ni resultados de benchmarks. Los datos técnicos que se recogen a continuación provienen de la model card, los metadatos de Hugging Face y el identificador de arquitectura GGUF (`qwen35`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B; identificador GGUF `qwen35`; incluye bloque MTP embebido y 48 bloques de atención lineal con matrices SSM |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no especificada por el autor; los ejemplos de la model card usan 8.192 tokens en llama.cpp y 32.768 en Gufo |
| Tipos de cuantizacion | Q4_K_M (única incluida en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: estándar y variante Gufo) |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Qwen3.8-27B, con un identificador de arquitectura GGUF propio (`qwen35`). La model card menciona 48 bloques de atención lineal que contienen matrices SSM fusionadas (beta y alpha), así como matrices fusionadas de query/key/value y de gate. El checkpoint conserva un bloque MTP (multi-token prediction) embebido, lo que sugiere soporte de decodificación especulativa, aunque el autor solo documenta pruebas breves con el draft DFlash2 de Qwen3.8-27B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card tampoco detalla innovaciones de entrenamiento. La variante Gufo difiere únicamente en el layout: divide por filas las matrices fusionadas en los 48 bloques de atención lineal, preservando los valores codificados, para que el fork de Gufo pueda leerlas.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en Hugging Face).
- Razonamiento multi-turno dentro de la ventana de contexto configurada.
- Modo de razonamiento controlable mediante el parámetro `--think` del runtime Gufo (activado o desactivado).
- Decodificación especulativa opcional con el draft DFlash2 de Qwen3.8-27B en Gufo.
- Ejecución compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no documentadas.
- Tool calling, function calling, visión o audio: no documentados en la información disponible.

## Casos de uso

- Asistencia conversacional en local: el modelo puede mantener diálogos multi-turno con 8.192 tokens de contexto en llama.cpp o 32.768 en Gufo, adecuado para prototipos y entornos sin conexión.
- Despliegue en hardware de consumo: al ocupar unos 17 GB en Q4_K_M, cabe en equipos con 24 GB de VRAM o en configuraciones con GPU integrada, como el Ryzen con gfx1151 citado por el autor.
- Experimentación con decodificación especulativa: el bloque MTP embebido y el soporte de DFlash2 en Gufo permiten probar aceleración de generación con un draft del mismo linaje Qwen3.8.
- Servicio de inferencia local vía API compatible: el comando `gufo serve llm` expone el modelo en un puerto local con nombre de servicio, útil para integrarlo en aplicaciones internas.
- Evaluación de modelos derivados de Qwen3.8: sirve como punto de comparación para estudiar el efecto de la cuantización Q4_K_M frente al checkpoint BF16 original.
- Flujos relacionados con PostgreSQL: las etiquetas del modelo sugieren un enfoque hacia el ecosistema de bases de datos, aunque la model card no detalla tareas concretas; conviene validar su comportamiento antes de usarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB para el archivo GGUF Q4_K_M (17.005.350.976 bytes); el repo completo ocupa 34 GB por incluir ambas variantes.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en GPU con 24 GB o más (RTX 3090, RTX 4090, A100 40 GB, H100).
- GPU de consumo: sí cabe en tarjetas de 24 GB; el autor lo probó en una GPU integrada AMD gfx1151 (Ryzen) con contexto de 32.768 tokens.
- Opciones de despliegue: llama.cpp (probado con build b13098) y Gufo (fork en el commit eefb07b). No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Slonik-27B Q4_K_M (este) | 27,3 B | hasta 32.768 en Gufo (no oficial) | GGUF | Apache 2.0 | Cuantización de un derivado de Qwen3.8-27B |
| Slonik-27B BF16 (dglhf/Slonik) | 27,3 B | no disponible | safetensors | Apache 2.0 | Checkpoint original sin cuantizar |
| Qwen3.8-27B | 27 B (aprox.) | no disponible | no disponible | no disponible | Modelo del que deriva Slonik |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos, por lo que se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al checkpoint BF16 original.
- La variante Gufo requiere un fork específico de llama.cpp; la estándar no es intercambiable con ella sin ajustes de layout.
- El soporte de decodificación especulativa con DFlash2 solo se probó en dos generaciones deterministas cortas, según el autor.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse el aviso upstream y los archivos de licencia incluidos en el repo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kakoka/Slonik-27B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/dglhf/Slonik
- Checkpoint BF16 upstream: https://huggingface.co/dglhf/Slonik/tree/dd2ecf1a5f368451700951318bfc9c7de9d05fce/27B
- llama.cpp (build b13098): https://github.com/ggml-org/llama.cpp/tree/7b9a6d7ec0d29416186e768d3e8c3800f7f06821
- Fork Gufo (commit eefb07b): https://github.com/mikealanni/gufo/tree/eefb07b454dd27e7e238ec4312d59aec57129075
- Draft DFlash2 de Qwen3.8-27B: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF/tree/2d9571f8ce46e151f61c6499c99dee6079e1d610
