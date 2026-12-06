# mradermacher/CaptainEris-DavidAU-Fusion-12B-GGUF

## Resumen

CaptainEris-DavidAU-Fusion-12B-GGUF es la distribucion en formato GGUF del modelo CaptainEris-DavidAU-Fusion-12B, un merge de modelos de 12.247.782.400 parametros creado por el usuario mrcuddle mediante mergekit. El modelo original es un fusion de modelos base orientados a generacion de texto en ingles, y esta version ha sido cuantizada por mradermacher, un conocido distribuidor de cuantizaciones GGUF para llama.cpp y ecosistemas compatibles.

La relevancia de esta ficha es practica: el repositorio ofrece hasta doce variantes de cuantizacion (desde Q2_K de 4,9 GB hasta Q8_0 de 13,1 GB), lo que permite ejecutar un modelo de 12B en hardware de consumo. Al tratarse de un merge sin model card tecnica detallada, la informacion sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada.

El modelo esta etiquetado unicamente para ingles y no declara licencia en el repositorio, lo que supone una advertencia importante para cualquier uso en produccion. Su interes es principalmente experimental: probar merges de la comunidad en local con llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base; detalles no disponibles) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (tambien existen quants i1 con imatrix en repositorio aparte) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un merge realizado con mergekit a partir de modelos base no especificados en la informacion disponible. No se documenta la receta de fusion (tipo de merge, pesos, capas interpoladas), ni el numero de tokens de entrenamiento, ni si hubo fases de RLHF o DPO. Tampoco se detalla la arquitectura exacta del transformer subyacente (numero de capas, dimensiones, atencion, tokenizer).

La unica informacion tecnica verificable es el recuento de parametros (12.247.782.400) y el proceso de cuantizacion estatica aplicado por mradermacher, que genera variantes GGUF con distintos niveles de compresion. No se dispone de datos sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento y conversacion general, heredados de los modelos fusionados (sin datos verificables de rendimiento).
- Capacidades de codigo y matematicas: no documentadas; no se puede confirmar su nivel.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta del repositorio.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Experimentacion local con merges de la comunidad: descargar la variante Q4_K_M (7,6 GB) y probarla en llama.cpp para evaluar cualitativamente el comportamiento del merge frente a sus modelos de origen.
- Prototipado de chatbots en ingles sobre hardware de consumo: con Q4_K_S (7,2 GB) cabe en GPUs de 8-12 GB y permite iterar en local sin coste de API.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes, lo que permite medir la degradacion de calidad entre Q2_K y Q8_0 en tareas concretas.
- Generacion de texto creativo en ingles: escritura de borradores, relatos o descripciones donde no se requiere precision factual estricta.
- Pruebas de integracion con endpoints compatibles: la etiqueta endpoints_compatible sugiere uso con servidores tipo OpenAI-compatible, util para validar pipelines de inferencia.
- Docencia e investigacion sobre tecnicas de merge: sirve como caso de estudio de mergekit y de cuantizacion GGUF, no como modelo de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~5-6 GB; Q4_K_M ~8-9 GB; Q5_K_M ~9-10 GB; Q6_K ~11-12 GB; Q8_0 ~14-15 GB (incluyendo overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q4_K_M; RTX 4090 24 GB para Q6_K/Q8_0 con contexto amplio; A100/H100 solo si se necesita alto throughput en servidor.
- Cabe en GPU de consumo: si, en la mayoria de variantes hasta Q5_K_M; Q8_0 requiere 16 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con API OpenAI (endpoints_compatible); vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CaptainEris-DavidAU-Fusion-12B-GGUF | 12,2B | no disponible | no disponible | GGUF | Merge comunitario, solo ingles |
| Mistral Nemo 12B (referencia de tamano) | 12,2B | 128K (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Modelo base con soporte multilingue |
| Gemma 2 9B | 9B | 8K | Gemma license | safetensors, GGUF | Menor tamano, licencia restrictiva |
| Qwen2.5 14B | 14,7B | 128K (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Mayor tamano, multilingue |

La comparacion es orientativa por tamano y categoria; no hay datos de rendimiento del modelo fusionado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor del modelo base antes de cualquier despliegue en produccion.
- Modelo solo en ingles: no se debe esperar calidad en castellano ni en otros idiomas.
- Sin benchmarks ni evaluaciones publicadas: el rendimiento real es desconocido y puede degradarse respecto a los modelos de origen por el proceso de merge.
- Riesgo de alucinacion: al no haber datos de entrenamiento ni de alineacion documentados, no se puede estimar su fiabilidad factual.
- Contexto desconocido: no se debe asumir una ventana larga; conviene probar el limite practico antes de usarlo con documentos extensos.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad de forma notable; para uso real se recomienda Q4_K_M o superior.
- Repositorio con muy poca traccion (82 descargas, 0 likes): sin validacion de la comunidad ni mantenimiento garantizado.
- El modelo base original no incluye model card tecnica detallada, lo que impide auditar sesgos o composicion del dataset.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CaptainEris-DavidAU-Fusion-12B-GGUF
- Modelo base: https://huggingface.co/mrcuddle/CaptainEris-DavidAU-Fusion-12B
- Quants i1 (imatrix): https://huggingface.co/mradermacher/CaptainEris-DavidAU-Fusion-12B-i1-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#CaptainEris-DavidAU-Fusion-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
