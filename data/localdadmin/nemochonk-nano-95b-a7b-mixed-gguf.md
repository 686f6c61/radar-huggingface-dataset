# localdadmin/NemoChonk-Nano-95B-A7B-MIXED-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-MIXED-GGUF es un repositorio de cuantizacion en formato GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) de aproximadamente 95.000 millones de parametros totales con unos 7.000 millones activos por token (configuracion A7B). El autor del repositorio, localdadmin, publica una version cuantizada en Q8_0 con expertos enrutados en MXFP4, junto con una cabeza de borrador MTP para decodificacion especulativa y un proyector multimodal.

La relevancia de esta ficha radica en que el repositorio documenta de forma explicita las anulaciones por tensor empleadas con `llama-quantize` para preservar en `f32` o `f16` capas criticas (matrices de mezcla de Hyper-Connections, pesos `ssm_alpha`/`ssm_beta`, proyecciones del indexador de atencion) mientras se comprime el resto del modelo. El resultado es un paquete de unos 59,8 GB en total, pensado para ejecucion con llama.cpp y con soporte de decodificacion especulativa.

El modelo subyacente combina componentes de atencion con componentes SSM (state space model) y un indexador de atencion, lo que apunta a una arquitectura hibrida con decodificacion especulativa mediante MTP (multi-token prediction). La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion + SSM + indexador de atencion), segun los prefijos de tensor del proceso de cuantizacion |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7B (denominacion A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 con expertos enrutados MXFP4; MTP en Q8_0 con `output.weight` en q6_K y `token_embd.weight` en q4_K |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es un MoE de 95B parametros totales con unos 7B activos. Los nombres de tensor que aparecen en los comandos de cuantizacion revelan componentes especificos: matrices de mezcla de Hyper-Connections (`hc_.*_mix.weight`), pesos de compuerta y decaimiento de SSM (`ssm_alpha.weight`, `ssm_beta.weight`), y un indexador de atencion (`indexer.attn_*`, `indexer.proj.weight`). Esta combinacion sugiere una arquitectura hibrida que alterna capas de atencion con capas de espacio de estados, mas un mecanismo de indexacion para la seleccion de contexto.

El repositorio no incluye datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, no disponible en la informacion proporcionada. La innovacion tecnica documentada aqui es el esquema de cuantizacion por tensor: se mantienen en `f32` las matrices de mezcla de Hyper-Connections y la proyeccion del indexador, en `f16` los pesos SSM y las proyecciones de atencion del indexador, y se cuantizan a `q8_0` la cabeza de salida y los embeddings (de 1536 MiB a 816 MiB cada uno). Los expertos enrutados se mantienen en MXFP4. El archivo principal ocupa 50.913,96 MiB (4,4867 bits por peso) frente a 55.318,34 MiB (4,8748 bpw) del F16-MXFP4 de origen.

Ademas se publica una cabeza de borrador MTP (`NemoChonk-mtp-mixed.gguf`, 2,8 GiB) para decodificacion especulativa con `draft-mtp`, y un proyector multimodal (`NemoChonk-mmproj.gguf`, 3,2 GiB) emparejado con el modelo base.

## Capacidades
- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y generacion de codigo: no documentado de forma explicita en la model card, pero esperable en un modelo de 95B con 7B activos.
- Decodificacion especulativa mediante cabeza MTP (`draft-mtp`), que acelera la generacion al proponer varios tokens por paso.
- Capacidad multimodal potencial gracias al proyector `NemoChonk-mmproj.gguf` incluido en el repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso
- Inferencia local de un MoE de 95B en estaciones de trabajo con GPU de 48-80 GB: el archivo principal de 50 GiB en Q8_0/MXFP4 permite cargar el modelo completo en una A100 80GB, H100 80GB o dos RTX 4090 de 24 GB, manteniendo calidad cercana a F16 en las capas sensibles gracias a las anulaciones por tensor.
- Servicio de chat conversacional con llama.cpp: el modelo esta etiquetado como `conversational` y `endpoints_compatible`, por lo que puede exponerse como endpoint compatible con la API de OpenAI usando el servidor de llama.cpp.
- Aceleracion de generacion con decodificacion especulativa: cargando `NemoChonk-mtp-mixed.gguf` como borrador con `draft-mtp`, se reduce la latencia por token en tareas de generacion larga, aprovechando que el borrador ocupa solo 2,8 GiB adicionales.
- Flujos multimodales: si se empareja con `NemoChonk-mmproj.gguf`, el modelo puede procesar imagenes junto con texto en tareas de descripcion o respuesta visual, aunque la model card no detalla el alcance multimodal.
- Evaluacion comparativa de cuantizaciones: el repositorio documenta los comandos exactos de `llama-quantize` y los checksums SHA256, lo que permite reproducir la cuantizacion y comparar la calidad de Q8_0/MXFP4 frente a F16-MXFP4 en tareas de codigo o razonamiento.
- Despliegue en entornos con memoria limitada: al reducir el archivo principal de 55,3 GiB a 50,9 GiB y comprimir embeddings y cabeza de salida, se facilita la carga en GPUs de 48 GB (A6000, L40S) con overhead minimo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 51 GiB para el archivo principal Q8_0/MXFP4, mas overhead de contexto KV; con la cabeza MTP (2,8 GiB) y el proyector multimodal (3,2 GiB) el total ronda los 57 GiB si se usan todos los componentes.
- GPU recomendadas: A100 80GB, H100 80GB, H200, o configuraciones multi-GPU como 2x RTX 4090 (48 GB combinados, justo al limite) o 2x A6000.
- Cabe en consumer GPU: no en una sola RTX 4090 de 24 GB; si en configuraciones de dos o mas RTX 4090 con reparto de capas, o en una RTX 6000 Ada de 48 GB con margen reducido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), llama-cpp-python; no se indica compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible. La decodificacion especulativa con MTP deberia reducir la latencia por token, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-MIXED-GGUF | 95B totales / ~7B activos | no disponible | MIT | GGUF | Cuantizacion Q8_0/MXFP4 con MTP y mmproj |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | no disponible | no disponible | no disponible | Modelo base del que deriva esta cuantizacion |
| Otros MoE de ~100B con ~7B activos | ~100B / ~7B | variable | variable | variable | No se dispone de datos concretos en la informacion proporcionada |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el propio modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; dependen del modelo base y de sus datos de entrenamiento, no documentados aqui.
- Riesgo de alucinacion: no cuantificado; al ser una cuantizacion Q8_0/MXFP4, la degradacion respecto a F16 deberia ser baja en las capas preservadas, pero no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: licencia MIT declarada en el repositorio; el uso comercial esta permitido segun esa licencia, pero conviene verificar la licencia del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, que no se detalla aqui.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en produccion. La cuantizacion depende de una version concreta de llama.cpp; los tensores MXFP4 requieren soporte de `MXFP4_MOE` en el runtime. Los checksums SHA256 permiten verificar la integridad de los archivos.
- El proyector multimodal y la cabeza MTP son componentes opcionales; su uso conjunto incrementa el consumo de memoria en unos 6 GiB adicionales.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/localdadmin/NemoChonk-Nano-95B-A7B-MIXED-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- llama.cpp (herramienta de cuantizacion): https://github.com/ggml-org/llama.cpp
