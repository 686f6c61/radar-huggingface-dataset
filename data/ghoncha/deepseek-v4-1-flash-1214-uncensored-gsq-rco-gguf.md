# ghoncha/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF en formato de siete shards de una variante "uncensored" del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario ghoncha a partir de los pesos GSQ-RCO de AtomicChat. El modelo base es un transformer de DeepSeek etiquetado como "Flash", con proyecciones `engram_kv` y expertos enrutados (arquitectura MoE, segun se deduce de la mencion a "40 routed expert tensors"), aunque la model card no detalla el numero de parametros ni la longitud de contexto.

La relevancia de esta publicacion es practica: ofrece seis builds cuantizados de 222,88 GB a 303,70 GB en total, con un adaptador de rango uno (abliteration sobre la direccion de rechazo) ya fusionado en los pesos, de modo que el usuario no necesita cargar el LoRA por separado. El repositorio ocupa 902,1 GB e incluye componentes opcionales (proyector de vision y modelo borrador DSpark) no contabilizados en los tamanos de cada build.

Se trata de un modelo experimental, con cero descargas y cero likes en el momento de la consulta, y con una unica prueba de generacion documentada (build IQ2_XXS en una A100 80 GB con offload a CPU), que produjo respuestas con deriva de idioma y repeticiones. No es una opcion recomendada para produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y proyecciones `engram_kv`; detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_XXS, IQ2_XS, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K, Q2_K-Fast; tablas Engram en Q2_K, Q3_K e IQ4_NL |
| Idiomas soportados | no disponibles |
| Licencia | MIT (la misma que el modelo base) |
| Formato de pesos | GGUF en 7 shards por build, mas LoRA GGUF opcional, proyector de vision y modelo borrador DSpark |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Cuantizado por | AtomicChat (GSQ-RCO) |
| Tamano del repositorio | 902,1 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni los datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de edicion: se fusiono un adaptador de rango uno (`DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf`) sobre los pesos GSQ-RCO de AtomicChat con escala 2.0. Se aplicaron 82 de los 122 pares de tensores del adaptador en los 40 bloques del modelo, cubriendo 40 tensores `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`.

La fusion se realizo en aritmetica FP32 y las filas editadas se reconvirtieron a Q5_K; los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1 a 3 son identicos a los del modelo base y los shards 4 a 7 contienen las ediciones. El autor advierte que cargar el adaptador completo sobre el modelo original tambien modifica esos expertos, por lo que no debe volver a aplicarse el LoRA una vez descargado el build editado.

## Capacidades

- Generacion de texto autoregresiva en ingles y, segun la unica prueba documentada, con capacidad de responder en otros idiomas aunque con deriva (una pregunta inicial en ruso se respondio en ingles).
- Razonamiento y conocimiento factual basico: el test de generacion identifico correctamente Paris.
- Soporte multimodal declarado: el repositorio incluye un proyector de vision opcional y la guia del autor menciona ejecucion "with text and images".
- Decodificacion especulativa mediante un modelo borrador DSpark opcional.
- Edicion "uncensored" mediante abliteration sobre la direccion de rechazo, orientada a reducir negativas del modelo.
- Soporte de tool calling, agentes, modo de razonamiento o capacidades multilingues detalladas: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con modelos abliterados: investigadores que estudian el efecto de eliminar la direccion de rechazo pueden comparar estos pesos con el modelo base sin censura y medir cambios en calidad, seguridad y coherencia.
- Evaluacion de cuantizaciones extremas (1 a 2 bits): los seis builds permiten medir la degradacion de perplexity y de calidad de generacion entre IQ1_M, IQ2_XXS, IQ2_XS y Q2_K-Fast sobre un mismo modelo.
- Despliegue local en servidores con memoria unificada o multi-GPU: con `llama-server` y `-ngl 99`, los builds de 222 a 303 GB pueden servirse en nodos con suficiente VRAM o con offload a CPU, como demuestra la prueba en una A100 80 GB.
- Investigacion de arquitecturas MoE con tablas Engram: los builds con tablas Q2_K o Q3_K permiten estudiar el impacto de cuantizar las tablas Engram por separado frente a IQ4_NL.
- Generacion de texto sin restricciones de contenido en entornos controlados: el ajuste de abliteration reduce los rechazos, util en pruebas de red teaming y analisis de robustez de filtros.
- Integracion en pipelines de inferencia via API: el autor enlaza un endpoint de AIMLAPI para la variante uncensored, util para prototipado sin descargar cientos de gigabytes.
- Vision-lenguaje experimental: con el proyector opcional, se pueden probar tareas de descripcion de imagenes o VQA, aunque no hay pruebas documentadas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion cualitativa documentada es una prueba de generacion sobre el build IQ2_XXS con Atomic Engine atomic-v0.1.66-r7 (Linux, CUDA 13, Maya DS4 1.2.16) en una A100 80 GB con offload a CPU: el modelo identifico Paris correctamente, pero respondio en ingles a una pregunta inicial en ruso y se repitio. Los otros cinco builds no tienen prueba de generacion en esta revision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; los tamanos de archivo de cada build (222,88 a 303,70 GB) dan una cota inferior de memoria necesaria, a la que hay que sumar KV cache y buffers de contexto.
- GPU recomendadas: la unica configuracion probada es una A100 80 GB con offload a CPU y librerias de compatibilidad CUDA 13. Para cargar los pesos completos en VRAM haria falta un nodo multi-GPU o memoria unificada de al menos ~250-310 GB segun build.
- GPU de consumo (RTX 4090, 24 GB): no cabe en ninguna configuracion, ni siquiera con offload agresivo, dado el tamano minimo de 222,88 GB.
- Opciones de despliegue: `llama.cpp` / `llama-server` (comando de ejemplo con `-ngl 99 --jinja -c 8192`), Atomic Chat y Atomic Engine. Maya DS4 en la version probada solo soporta tablas Engram IQ4_NL; para los builds con tablas Q2_K o Q3_K hay que usar `llama.cpp`.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | no disponible | no disponible | GGUF (7 shards, 222-304 GB) | MIT | Abliteration fusionada, 6 builds, 0 descargas |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | GGUF | MIT | Version sin editar, recomendada por el autor para descargas mas pequenas |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | GGUF | MIT | Version anterior del modelo uncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | safetensors (modelo base) | MIT | Modelo original de DeepSeek |

## Limitaciones y advertencias

- La unica prueba de generacion documentada mostro deriva de idioma (pregunta en ruso respondida en ingles) y repeticiones, lo que sugiere degradacion por la cuantizacion extrema y/o por la edicion.
- Las cuantizaciones IQ1_M e IQ2_XXS implican perdida de calidad sustancial; no hay evaluaciones cuantitativas que la midan.
- El ajuste de abliteration elimina parte de la direccion de rechazo, lo que aumenta el riesgo de generar contenido danino o no deseado; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Licencia MIT: permite uso comercial, pero el modelo base y los componentes derivados pueden estar sujetos a las condiciones de DeepSeek; conviene revisar la licencia del modelo base antes de desplegar.
- El repositorio pesa 902,1 GB e incluye componentes opcionales (proyector de vision, borrador DSpark, LoRA) que no deben cargarse junto con los builds ya editados.
- No hay datos de parametros, contexto, idiomas ni benchmarks; cualquier decision de produccion requiere evaluacion propia.
- El proyecto tiene cero descargas y cero likes y fue creado y actualizado en la misma fecha, lo que indica que es una publicacion nueva y sin validacion comunitaria.
- Para los builds con tablas Engram Q2_K o Q3_K hay que usar `llama.cpp`; Maya DS4 solo soporta IQ4_NL en la version probada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghoncha/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Version anterior uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Atomic Engine (release): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API de AIMLAPI: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Checksums SHA-256: https://huggingface.co/ghoncha/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
