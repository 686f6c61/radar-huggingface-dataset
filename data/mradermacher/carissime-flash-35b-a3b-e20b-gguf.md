# mradermacher/Carissime-Flash-35B-A3B-E20B-GGUF

## Resumen

Carissime-Flash-35B-A3B-E20B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Carissime-Flash-35B-A3B-E20B, publicado por el autor Indexnusrefather y cuantizado por mradermacher. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) etiquetado con la familia `qwen4_moe`, con fines orientados a roleplay y generacion creativa (tags RP, Roleplay, Creative) y entrenado sobre el dataset Indexnusrefather/DSV-4.1-1017-RP-COT. El nombre indica aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token y una variante E20B en el identificador, aunque la model card no detalla esa nomenclatura.

Su relevancia practica radica en que las cuantizaciones GGUF permiten ejecutar en local un modelo MoE grande (los repositorios de cuantizacion completos suman 299,2 GB, pero los ficheros individuales van desde 25,7 GB en Q2_K hasta 60,4 GB en Q8_0) mediante llama.cpp, Ollama u otros motores compatibles. Al ser una cuantizacion derivada, no aporta mejoras de calidad sobre el modelo base: su valor es la disponibilidad de pesos cuantizados con una licencia Apache 2.0 y compatibilidad con text-generation-inference y transformers.

El modelo esta documentado solo en ingles y la informacion tecnica disponible es escasa: no se publican detalles de arquitectura, contexto, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia qwen4_moe), detalles no disponibles |
| Parametros totales | 56.376.690.560 (pesos completos segun metadatos del Hub); ~35B segun el nombre del modelo |
| Parametros activos | ~3B (segun el nombre, A3B); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16, IQ4_XS, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en transformers/safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Carissime-Flash-35B-A3B-E20B emplea una arquitectura Mixture-of-Experts etiquetada como `qwen4_moe`, segun los tags del repositorio. El identificador sugiere del orden de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, aunque la model card no aporta la configuracion de capas, numero de expertos ni mecanismo de enrutamiento. Los metadatos del Hub registran 56.376.690.560 pesos completos, cifra que no coincide exactamente con el nombre del modelo y que no se explica en la documentacion.

El proceso de cuantizacion fue realizado por mradermacher mediante cuantizaciones estaticas (quantize_version 2, output_tensor_quantised, convert_type hf), sin cuantizaciones ponderadas ni con imatrix disponibles en el momento de publicar. El dataset de entrenamiento referenciado es Indexnusrefather/DSV-4.1-1017-RP-COT, orientado a roleplay con cadenas de razonamiento; no se han publicado el numero de tokens, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documenta ninguna innovacion tecnica como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto orientada a roleplay y escritura creativa, segun los tags RP, Roleplay y Creative.
- Razonamiento en cadena (COT) inferido del nombre del dataset de entrenamiento, no confirmado en la documentacion.
- Capacidad multimodal potencial: el repositorio incluye ficheros mmproj (proyeccion multimodal) en Q8_0 y f16, lo que sugiere soporte de entrada visual, aunque la model card no lo describe.
- Idiomas: solo ingles declarado; no hay soporte multilingue documentado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo "thinking": no disponible; el nombre del dataset menciona COT, pero no se documentan etiquetas think.

## Casos de uso

- Personajes conversacionales y roleplay en local: el modelo esta afinado especificamente sobre un dataset de RP, por lo que es adecuado para chatbots de personaje y narrativa interactiva ejecutados con llama.cpp u Ollama.
- Escritura creativa asistida: generacion de ficcion, dialogos y relatos con continuidad conversacional, aprovechando las cuantizaciones Q6_K o Q8_0 (51,8 y 60,4 GB) para mantener calidad.
- Prototipado de aplicaciones de chat sin coste de API: las cuantizaciones Q3_K_S (27,9 GB) y Q4_K_S (35,3 GB) caben en estaciones de trabajo con 32-48 GB de memoria unificada o VRAM, permitiendo desarrollo offline.
- Investigacion sobre cuantizacion de modelos MoE: el repositorio ofrece una matriz amplia de tipos de cuantizacion (de Q2_K a Q8_0) para estudiar el efecto de la cuantizacion en la calidad de generacion con la misma familia de pesos.
- Generacion de datos sinteticos de roleplay: el modelo puede producir conversaciones y turnos narrativos para construir datasets de RP, aunque con supervision humana dada la ausencia de benchmarks publicados.
- Despliegue en entornos con memoria limitada: con Q2_K (25,7 GB) o Q3_K_S (27,9 GB) se puede ejecutar en GPUs de 24-32 GB, algo inviable con el modelo sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye puntuaciones en MMLU, HumanEval, GSM8K ni en pruebas especificas de roleplay.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion; aproximadamente 25,7 GB (Q2_K), 27,9 GB (Q3_K_S), 29,6 GB (Q3_K_M), 31,0 GB (Q3_K_L), 35,3 GB (Q4_K_S), 51,8 GB (Q6_K) y 60,4 GB (Q8_0), mas la memoria de contexto y la cache KV.
- GPU recomendadas: A100 80GB o H100 para Q8_0 con contexto largo; A100 40GB o RTX 6000 Ada para Q4_K_S; multi-GPU con tensor parallelism para los ficheros grandes.
- Consumer GPU: Q2_K y Q3_K_S caben en GPUs de 24-32 GB (RTX 4090, RTX 3090 con offloading parcial o hardware de 32 GB); las cuantizaciones Q6_K y Q8_0 quedan fuera de una unica consumer GPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), text-generation-inference y transformers (tags del repositorio); vLLM no esta documentado para este modelo.
- Latencia y throughput estimados: no disponibles; al ser un MoE con ~3B activos segun el nombre, el coste por token deberia ser inferior al de un modelo denso de tamano equivalente, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carissime-Flash-35B-A3B-E20B (GGUF) | ~35B / ~3B (segun nombre; 56,4B en metadatos como totales) | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| Modelos Qwen MoE de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar con alternativas concretas: la model card no ofrece benchmarks ni detalles que permitan emparejar el modelo con alternativas verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; un modelo afinado sobre un dataset de roleplay puede presentar sesgos propios del corpus.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no se puede caracterizar su fiabilidad factual.
- Limitaciones de contexto e idioma: contexto maximo no disponible; solo ingles declarado, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las etiquetas del modelo no son afirmaciones verificables sobre el origen de los datos de entrenamiento.
- Documentacion escasa: la model card no describe arquitectura, datos de entrenamiento ni evaluaciones; ademas los metadatos de parametros (56,4B) no coinciden con el nombre (~35B), lo que exige cautela.
- Cuantizaciones no ponderadas ni imatrix: mradermacher indica que no estan disponibles; las cuantizaciones Q2_K y Q3_K pueden degradar la calidad, y los propios metadatos marcan Q3_K_M como "lower quality".
- Sin soporte multimodal documentado: los ficheros mmproj existen pero la model card no describe su uso.
- Repositorio sin traccion (0 descargas, 0 likes) y creado el 1 de enero de 2027: no hay validacion comunitaria.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/mradermacher/Carissime-Flash-35B-A3B-E20B-GGUF
- Modelo base: https://huggingface.co/Indexnusrefather/Carissime-Flash-35B-A3B-E20B
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
- Vista de descargas de cuantizaciones: https://hf.tst.eu/model#Carissime-Flash-35B-A3B-E20B-GGUF
- Guia de uso de GGUF referenciada: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Pagina de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del cuantizador: https://www.nethype.de/
