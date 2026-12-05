# mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-i1-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 es un modelo de lenguaje desarrollado por NVIDIA, distribuido originalmente en formato BF16 y aquí publicado en cuantizaciones GGUF por el usuario mradermacher bajo el identificador `mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-i1-GGUF`. Se trata de una variante de la familia Nemotron 3.5 con 4.647 millones de parámetros totales (según los pesos en safetensors del modelo base), orientada a conversación, generación de texto y, según la model card del cuantizador, también a tareas de visión.

La relevancia de esta ficha radica en que ofrece el modelo en un abanico amplio de cuantizaciones GGUF (desde IQ1_S de 2,4 GB hasta Q5_K_M), lo que permite desplegarlo en hardware de consumo con llama.cpp u Ollama. El modelo base está entrenado con los datasets de preentrenamiento y postentrenamiento de NVIDIA (nemotron-pre-training-datasets y nemotron-post-training-datasets) y declara soporte para 33 idiomas, incluido el castellano.

La licencia es OpenMDW 1.1, una licencia abierta de pesos de modelo promovida por NVIDIA. Cabe señalar que la información pública disponible sobre arquitectura interna, contexto y benchmarks es limitada en la model card proporcionada; los apartados correspondientes indican "no disponible" cuando el dato no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Nemotron 3.5; transformer, detalles no especificados) |
| Parametros totales | 4.647.450.147 (4,65 B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; version estatica en repo separado |
| Idiomas soportados | en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh (33 idiomas) |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (cuantizado); modelo base en BF16 safetensors |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna (tipo de transformer, atencion, posible mezcla de expertos, etc.) del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`. El sufijo "E2B" y el nombre "Bolt" sugieren una variante compacta de la familia Nemotron 3.5, pero la model card no confirma si emplea arquitectura densa o MoE, ni el numero de tokens de entrenamiento.

Lo que si consta es la composicion del entrenamiento a nivel de datasets: NVIDIA emplea `nemotron-pre-training-datasets` para la fase de preentrenamiento y `nemotron-post-training-datasets` para el postentrenamiento (alineamiento, instrucciones y conversacion). La model card del cuantizador no detalla si hubo RLHF, DPO u otras tecnicas de alineamiento especificas, ni innovaciones como decodificacion especulativa o atencion lineal. Esta publicacion de mradermacher es una cuantizacion con imatrix (pesos ponderados) del modelo BF16 original, no un reentrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational` en los metadatos).
- Capacidades multimodales de vision: la model card indica explicitamente "This is a vision model", con ficheros mmproj (si existen) en el repositorio estatico.
- Soporte multilingue amplio: 33 idiomas declarados, incluido el castellano.
- Razonamiento e instrucciones: entrenado sobre los datasets de postentrenamiento de NVIDIA, lo que implica ajuste a instrucciones.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en castellano: el modelo declara soporte de espanol y puede desplegarse con llama.cpp u Ollama en una GPU de consumo usando la cuantizacion Q4_K_M (3,5 GB), adecuada para prototipos y uso personal.
- Procesamiento de documentos con componente visual: al ser un modelo de vision, puede emplearse para describir imagenes o extraer informacion de capturas y diagramas, siempre que se descarguen los ficheros mmproj del repositorio estatico.
- Traduccion y atencion multilingue: con 33 idiomas soportados, encaja en pipelines de traduccion o atencion al cliente en mercados europeos y asiaticos.
- Generacion de texto en entornos con VRAM limitada: las cuantizaciones IQ2/IQ3 (2,5-3,4 GB) permiten ejecucion en GPUs de 4-6 GB o incluso en CPU con llama.cpp, util para demos y entornos embebidos.
- Filtrado y clasificacion de contenido: modelo pequeno (4,65 B) que puede ejecutarse a alta concurrencia en una sola GPU para tareas de etiquetado, moderacion o resumen.
- Base para fine-tuning ligero: al ser un modelo compacto con licencia abierta OpenMDW 1.1, sirve como punto de partida para adaptaciones de dominio con LoRA sobre el modelo BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada de inferencia segun cuantizacion GGUF: ~2,4-2,7 GB (IQ1/IQ2), ~3,0-3,4 GB (Q2_K a Q3_K_L), ~3,4-3,6 GB (IQ4/Q4), ~4-4,5 GB (Q5), ~5-6 GB (Q6_K, estimado).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o A100/H100 para mayor throughput y contexto.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 6-8 GB o mas; las cuantizaciones IQ2/IQ3 caben incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF; el modelo base BF16 puede servirse con vLLM o TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo orientativo de categoria, el modelo se situa en el segmento de modelos compactos de ~4-5 B parametros con soporte multilingue y vision, pero no se aportan cifras de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E2B (este) | 4,65 B | no disponible | OpenMDW 1.1 | GGUF / BF16 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; como todo modelo entrenado con datos web a gran escala, es probable que herede sesgos de esos corpus.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la informacion disponible.
- La longitud de contexto no esta especificada, lo que impide garantizar conversaciones o documentos largos.
- Las cuantizaciones IQ1/IQ2 degradan notablemente la calidad (la propia model card las etiqueta como "for the desperate" o "very low quality").
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; la model card remite a openmdw.ai/license/1-1/ y no se detallan aqui sus terminos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de comunidad ni validacion independiente de las cuantizaciones.
- Para usar la funcionalidad de vision es necesario descargar los ficheros mmproj del repositorio estatico (`mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF`), no incluidos necesariamente en este repositorio i1.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-i1-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-datasets
