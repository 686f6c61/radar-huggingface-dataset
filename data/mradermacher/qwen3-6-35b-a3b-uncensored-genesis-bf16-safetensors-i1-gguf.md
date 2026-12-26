# mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-i1-GGUF

## Resumen

Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-i1-GGUF es una version cuantizada en formato GGUF del modelo LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors, una variante "uncensored" de la familia Qwen 3.6 con arquitectura de mezcla de expertos (MoE) y 35.505.251.456 parametros totales. La cuantizacion la realiza mradermacher usando el metodo i1 (imatrix cuantizada) sobre los pesos BF16 originales, orientada a ejecucion local con llama.cpp y entornos compatibles con GGUF.

El modelo base combina capacidades multimodales (vision), soporte de agentes y programacion, con etiquetas que indican modo de razonamiento "mtp" (multi-token prediction) y ausencia de filtros de censura conversacional. Esta disponible en ingles, chino y otros idiomas. La relevancia practica de esta publicacion es que permite ejecutar localmente un modelo MoE de 35B totales con solo 3B parametros activos (segun la nomenclatura A3B) usando cuantizaciones desde Q2_K hasta Q5_K_M segun el catalogo.

La ficha se centra en los datos verificables de los metadatos y la model card del repositorio. Muchos detalles tecnicos (contexto exacto, datos de entrenamiento, benchmarks) no aparecen publicados en la informacion disponible y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de la familia Qwen 3.6, con vision y MTP; detalles internos no disponibles |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere aproximadamente 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S (metodo i1 imatrix) |
| Idiomas soportados | ingles (en), chino (zh), multilingue |
| Licencia | apache-2.0-with-hauhaucs-attribution |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base presenta una arquitectura MoE con etiquetas que sugieren vision (multimodal), soporte agentico y prediccion multi-token (mtp). La nomenclatura Qwen3.6-35B-A3B indica aproximadamente 35.5B parametros totales y en torno a 3B activos por token, lo que permite un coste de inferencia mas cercano a un modelo de 3B que a uno de 35B. El repositorio cuantizado de mradermacher aplica el metodo i1 (imatrix cuantizada) por encima de los pesos BF16 originales, generando un archivo imatrix propio de 0.5 GB para cuantizaciones personalizadas.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco hay informacion verificable sobre innovaciones como decodificacion especulativa o mecanismos de atencion concreta. Las etiquetas "uncensored" y "roleplay" indican que el ajuste fino del modelo base elimina o reduce las negativas de contenido sensible, pero no se especifica la metodologia.

## Capacidades

- Generacion de texto conversacional y roleplay, incluidas conversaciones multi-turno.
- Programacion y tareas agenticas, con soporte indicado para tool calling y reasoning multi-paso (segun etiquetas).
- Capacidades multimodales con vision: el modelo base es un modelo de vision y las cuantizaciones indican que los archivos mmproj se publican en el repositorio de cuantizaciones estaticas.
- Razonamiento "mtp" (multi-token prediction), segun las etiquetas del repositorio.
- Capacidades multilingues con ingles y chino como idiomas principales.
- Modo "uncensored" para contenido sin filtros, orientado a roleplay y conversaciones abiertas.
- Compatible con endpoints de inferencia (tag endpoints_compatible).

## Casos de uso

- Asistente de roleplay local: el modelo esta ajustado explicitamente para roleplay y conversacion, con contenido sin censura, pensado para ejecucion en equipos propios con llama.cpp.
- Generacion de codigo asistida en local: el modelo base con etiqueta agentic y coding permite usar el GGUF en entornos de desarrollo sin conexion o con privacidad estricta.
- Desarrollo con agentes: la combinacion de tool calling, reasoning multi-paso y ventana de contexto (no disponible) permite integrarlo en flujos agenticos que requieran ejecucion local.
- Analisis de imagenes y documentos con vision: el modelo base soporta vision y las cuantizaciones incluyen mmproj, lo que permite pipelines multimodales con llama.cpp o servidores compatibles con GGUF.
- Prototipado rapido en consumer GPU: con parametros activos reducidos (según nomenclatura A3B), la cuantizacion permite probar un MoE de 35B en GPUs de consumo.
- Experimentacion academica y evaluacion de seguridad: util para estudiar el comportamiento de modelos sin filtros frente a variantes alineadas.
- Inferencia en entornos multilingues (ingles/chino) para atencion al cliente o generacion de contenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, la cuantizacion i1-Q2_K ocupa 13.4 GB en disco; las cuantizaciones mayores (Q4_K_M, Q5_K_M, Q6_K) requeriran proporcionalmente mas memoria. El modelo base BF16 completo en safetensors tiene un repo de 114.9 GB, lo que exige aproximadamente 71 GB de VRAM solo para pesos.
- GPU recomendadas: no disponible. Con cuantizaciones de 13-25 GB podria ejecutarse en GPUs de 24 GB (RTX 3090, RTX 4090) y en GPUs de centro de datos (A100, H100) para versiones mayores.
- GPU de consumo: si, las cuantizaciones Q2_K a Q4_K_M caben en GPUs de 16-24 GB, sujeto a pruebas empíricas no disponibles.
- Despliegue: llama.cpp (formato GGUF), servidores compatibles con GGUF, y el modelo base en vLLM/transformers con safetensors BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored-Genesis (este) | 35.5B (MoE, ~3B activos) | no disponible | apache-2.0-with-hauhaucs-attribution | GGUF i1 y BF16 safetensors |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas concretas de la misma categoria para esta comparativa.

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido sensible, ofensivo o no apto para todos los publicos; no se recomienda su despliegue sin filtros de salida en aplicaciones abiertas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como cualquier LLM, puede producir informacion falsa.
- Licencia apache-2.0-with-hauhaucs-attribution: impone condiciones de atribucion adicionales sobre Apache 2.0; revisar el archivo LICENSE antes de uso comercial.
- Contexto e idiomas: la longitud de contexto no esta documentada; los idiomas principales son ingles y chino, por lo que el rendimiento en castellano puede ser inferior.
- Cuantizacion agresiva: las versiones i1-Q2_K (13.4 GB) degradan notoriamente la calidad; el propio autor recomienda IQ3_XXS frente a Q2_K.
- Archivos mmproj: para usar vision es necesario descargar los archivos mmproj del repositorio de cuantizaciones estaticas, no incluidos en el repositorio i1.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: sin validacion comunitaria.

## Enlaces

- Repositorio principal: https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-i1-GGUF
- Modelo base: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Cuantizaciones estaticas (mmproj): https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
