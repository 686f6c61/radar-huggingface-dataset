# mradermacher/heretic-gemma-4-26B-A4B-it-i1-GGUF

## Resumen

`heretic-gemma-4-26B-A4B-it-i1-GGUF` es una cuantizacion GGUF del modelo `logos-flux/heretic-gemma-4-26B-A4B-it`, un derivado de Gemma 4 con tecnicas de abliteration y decensoring (etiquetado como heretic, abliterated, uncensored). El autor de la cuantizacion es mradermacher, conocido por publicar versiones GGUF y quants con imatrix de modelos populares para su uso con llama.cpp y derivados.

El modelo base parte de una arquitectura Gemma 4 de tipo Mixture of Experts (MoE) con 26B de parametros totales y aproximadamente 4B activos por token (segun la nomenclatura A4B del nombre). El dato real de safetensors indica 25.233.142.046 parametros totales. Esta pensado para inferencia conversacional sin filtros de seguridad, orientado a desarrolladores que necesitan un modelo sin rechazos para tareas creativas, de investigacion o de generacion libre.

La relevancia de esta ficha radica en que combina tres factores poco habituales: una arquitectura MoE eficiente (bajo coste de inferencia por token activo), una ventana de contexto amplia propia de la familia Gemma 4, y un proceso de abliteration que elimina las capas de rechazo del modelo original. La licencia Apache 2.0 facilita su uso comercial, aunque con las advertencias habituales de los modelos decensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Gemma 4 |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (segun nomenclatura A4B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1-Q2_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_L, IQ4_XS, IQ4_NL, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (quants i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts de la familia Gemma 4, con 25,2B parametros totales y aproximadamente 4B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La cuantizacion publicada por mradermacher usa quants i1 con imatrix (importance matrix), generados a partir del modelo base `logos-flux/heretic-gemma-4-26B-A4B-it`, que a su vez aplica tecnicas de abliteration y decensoring sobre Gemma 4.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El proceso de abliteration suele consistir en identificar y neutralizar las direcciones de activacion asociadas al rechazo, lo que elimina las respuestas de negativa del modelo original. La model card menciona que es un modelo de vision (vision model) y que los ficheros mmproj, si existen, estan en el repositorio estatico de quants.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y generacion de codigo heredados del modelo Gemma 4 base.
- Capacidades de vision (el autor indica explicitamente que es un modelo de vision; los mmproj estan en el repo estatico).
- Comportamiento sin filtros de rechazo (uncensored/decensored) gracias a la abliteration.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o sensibles, donde el modelo original rechazaria la peticion y este no lo hace.
- Investigacion sobre alineacion y seguridad: estudio comparativo del comportamiento de un modelo abliterated frente a su version original para analizar que capacidades se degradan o se preservan tras eliminar las capas de rechazo.
- Asistencia conversacional en ingles: chatbot de proposito general con contexto multi-turno, desplegado localmente con llama.cpp u Ollama.
- Analisis de imagenes con descripcion libre: al ser un modelo de vision, puede usarse para tareas de captioning o VQA donde se necesite evitar rechazos por contenido sensible.
- Generacion de codigo en entornos locales: con cuantizaciones Q4_K_M o Q5_K_M cabe en GPUs de consumo y sirve para autocompletado o generacion de scripts en pipelines de desarrollo.
- Prototipado rapido de agentes conversacionales: al ser MoE con ~4B activos, ofrece latencia baja en hardware modesto, adecuado para iterar en prototipos antes de pasar a modelos mayores.
- Red teaming y pruebas de robustez: util como modelo "sin censura" de referencia para evaluar clasificadores de contenido o filtros de seguridad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el quant i1-Q2_K ocupa 10,7 GB; los quants Q4_K_M y Q5_K_M, habituales en esta familia, se situarian aproximadamente entre 15 y 20 GB (estimacion segun el tamano del repo de 38,6 GB y los 25,2B parametros; no confirmado en la informacion proporcionada).
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24 GB) para quants Q4/Q5; RTX 3090 (24 GB) tambien suficiente para Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con quants Q2/Q3, y en GPUs de 12 GB solo con quants muy agresivos (IQ2_XXS, IQ2_XS).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; los quants i1 requieren versiones recientes de llama.cpp.
- Latencia y throughput: no disponible en la informacion proporcionada. Al ser MoE con ~4B activos, el throughput por token deberia ser notablemente superior al de un denso de 25B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| heretic-gemma-4-26B-A4B-it-i1-GGUF | 25,2B | ~4B | no disponible | Apache 2.0 | GGUF |
| Gemma 4 26B-A4B (original) | 25,2B | ~4B | no disponible | Gemma license | safetensors/GGUF |
| Modelos abliterated de la familia Llama | variable | densos | variable | Llama license | GGUF |

La comparacion con el Gemma 4 original es la mas directa: misma arquitectura y tamano, pero con filtros de rechazo eliminados y licencia Apache 2.0 en esta version. Frente a otros modelos abliterated de la comunidad, la ventaja principal es la arquitectura MoE, que reduce el coste de inferencia. No se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- Modelo decensored: no aplica filtros de seguridad, por lo que puede generar contenido ofensivo, ilegal o danino; no apto para exposicion directa al publico sin moderacion externa.
- La abliteration puede degradar capacidades de razonamiento, coherencia o instruccion en comparacion con el modelo original; conviene validar con benchmarks propios.
- Solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, sin mitigaciones especificas documentadas.
- No hay informacion sobre sesgos del modelo base ni sobre como la abliteration los afecta.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo del contenido generado.
- Los quants i1 requieren versiones recientes de llama.cpp; versiones antiguas pueden no cargarlos correctamente.
- Los ficheros mmproj para vision estan en el repositorio estatico, no en este; hay que descargarlos aparte.
- El modelo fue creado y actualizado el 2026-12-08 y no tiene descargas ni likes registrados, por lo que carece de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/heretic-gemma-4-26B-A4B-it-i1-GGUF
- Modelo base: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it
- Quants estaticos: https://huggingface.co/mradermacher/heretic-gemma-4-26B-A4B-it-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#heretic-gemma-4-26B-A4B-it-i1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de quant (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
