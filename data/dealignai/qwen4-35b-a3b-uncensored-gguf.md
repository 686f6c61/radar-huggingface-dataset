# dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF

## Resumen

Qwen4-35B-A3B-UNCENSORED-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario dealignai. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 55.518.065.792 parametros totales (segun los safetensors del repositorio) y aproximadamente 3B parametros activos por token, segun indica la model card. La variante de dealignai elimina los filtros de seguridad del modelo original y ofrece pesos calibrados con ImMatrix para cuatro niveles de cuantizacion (Q8_0, Q6_K, Q4_K_M e IQ2_XXS).

El interes de esta publicacion reside en su enfoque de ingenieria de cuantizacion: incluye un proyector vision-video en BF16 sin perdida (mmproj), cabezas de borrador MTP calibradas para decodificacion especulativa nativa, tablas Engram intercambiables en tiempo de ejecucion y una ventana de contexto nativa de 1M tokens con un coste de KV de 20 KiB por token. Todo ello empaquetado para llama.cpp, con soporte de vision, video, tool calling y modo de razonamiento configurable.

Es relevante para desarrolladores que necesitan desplegar un modelo multimodal grande en hardware de consumo o en una sola GPU, gracias a la carga perezosa (lazy mmap) de la tabla Engram de 20B parametros, que permite ejecutar IQ2_XXS en una GPU de 16 GB. La licencia es propia (dealignai-community-v0.3), no estandar, lo que exige revision legal antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM e hibridos (tags: qwen4-moe, ssm, engram, mtp) |
| Parametros totales | 55.518.065.792 (safetensors); la model card cita 56.8B incluyendo Engram |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 1.048.576 tokens (1M), coste KV de 20 KiB/token |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ2_XXS; Engram en BF16, Q8_0, Q5_1, IQ4_NL; MTP en BF16, Q8_0, Q4_K_M |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (licencia propia, no estandar) |
| Formato de pesos | GGUF (llama.cpp); checkpoint NVFP4 disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 3B parametros activos sobre un total de 55.5B. Los tags del repositorio indican la presencia de componentes SSM (state space model) junto a atencion clasica, asi como un mecanismo Engram (`per_layer_token_embd`) de 20B parametros que actua como tabla de embedding por capa y que puede mapearse de forma perezosa desde disco. Tambien incorpora cabezas MTP (multi-token prediction) para decodificacion especulativa nativa.

La publicacion de dealignai no entrena el modelo desde cero, sino que cuantiza y calibra el checkpoint BF16 original. La calibracion ImMatrix usa 1.048.576 tokens exactos distribuidos en 512 chunks de 2048, cubriendo 30 lenguajes de programacion, llamadas de herramientas en terminal y agentes, y los cuatro niveles de esfuerzo de razonamiento de Qwen4 (`off`, `low`, `high`, `xhigh`) con trazas think generadas por el propio modelo sin censura. Los tensores criticos (`hc_*`, `ssm_beta_alpha`, `ple_conv1d`, `ple_key`, `ple_value`, `indexer.*`) se mantienen en BF16 para preservar fidelidad. No se dispone de informacion sobre el dataset de preentrenamiento original, el numero total de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 1M tokens.
- Razonamiento configurable en cuatro niveles de esfuerzo (`off`, `low`, `high`, `xhigh`) mediante etiquetas think.
- Tool calling y function calling, con calibracion especifica para llamadas de herramientas en terminal y flujos agenticos.
- Razonamiento multi-paso y uso como agente autonomo.
- Vision: procesamiento de imagen a texto mediante proyector mmproj BF16 (861 MB), con OCR de imagen unica verificado en vivo.
- Video: procesamiento multi-frame (4 frames) verificado en vivo mediante el mismo proyector.
- Generacion de codigo en multiples lenguajes (la calibracion cubre 30 lenguajes de programacion).
- Capacidades multilingues en ingles, chino, japones, coreano, aleman, frances y espanol.
- Decodificacion especulativa nativa mediante cabezas MTP con tasas de aceptacion del 45,8% al 53,6% segun cuantizacion.
- Modo sin censura: el autor indica que se han eliminado los filtros de seguridad del modelo base.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener historiales de conversacion muy largos o inyectar bases de conocimiento completas sin truncamiento, y el modo de razonamiento `low` reduce latencia en respuestas simples.
- Generacion de codigo en produccion: la calibracion ImMatrix sobre 30 lenguajes y la verificacion en vivo de generacion de shaders GLSL y Three.js en un solo intento lo hacen adecuado para pipelines de generacion de codigo con tool calling integrado en CI/CD.
- Agentes autonomos de terminal: la calibracion especifica en llamadas de herramientas de terminal y su soporte de multi-step reasoning permiten construir agentes que ejecutan comandos, interpretan salida y corrigen errores de forma iterativa.
- Analisis de documentos con OCR: el proyector de vision BF16 permite extraer texto de imagenes y capturas de pantalla, util para digitalizacion de facturas, formularios o documentacion escaneada.
- Analisis de video de vigilancia o contenido: el soporte de 4 frames por inferencia permite resumir clips cortos o detectar eventos en secuencias de imagenes sin pipeline externo.
- Despliegue en hardware de consumo: con IQ2_XXS y carga perezosa de Engram, el modelo cabe en una GPU de 16 GB, lo que habilita prototipado local de un modelo multimodal de 55B parametros en estaciones de trabajo modestas.
- Traduccion y generacion multilingue: los siete idiomas soportados cubren los principales mercados de Asia Oriental y Europa Occidental, adecuado para localizacion de contenido tecnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente proporciona metricas de fidelidad de cuantizacion y de aceptacion de decodificacion especulativa:

| Metrica | Q8_0 | Q6_K | Q4_K_M | IQ2_XXS |
|---|---:|---:|---:|---:|
| KL medio vs BF16 sin censura | 0,0117 | 0,0145 | 0,0349 | 0,1868 |
| Coincidencia top-1 | 95,59% | 95,39% | 93,04% | 85,88% |
| Aceptacion MTP en vivo | 51,6% | 53,6% | 45,8% | 47,8% |
| Tamano de fichero | 56 GiB | 48 GiB | 35 GiB | 21 GiB |
| RAM/VRAM activa (lazy) | ~37 GB | ~29,5 GB | ~22,5 GB | ~12 GB |

El autor tambien reporta 924 tok/s con RadixArk DFlash2 y SGLang NEXTN en el checkpoint NVFP4 para Blackwell, aunque no se especifica el hardware exacto ni la configuracion de batch.

## Requisitos de hardware

- VRAM estimada para inferencia (con `--lazy-mode on` y mmap de Engram): IQ2_XXS ~12 GB, Q4_K_M ~22,5 GB, Q6_K ~29,5 GB, Q8_0 ~37 GB, incluyendo ~2 GB de margen para KV y computo a 32K-64K de contexto.
- GPU recomendadas segun cuantizacion: IQ2_XXS en GPU de 16 GB (RTX 4060 Ti 16GB, RTX 4080, Mac de 16 GB unificados); Q4_K_M en GPU de 24 GB (RTX 4090, RTX 3090) o Mac de 32 GB; Q6_K en GPU de 32 GB o Mac de 48 GB; Q8_0 en GPU de 48 GB (A6000, A100 40GB con margen ajustado) o Mac de 64 GB.
- Cabe en GPU de consumo: si, desde una RTX 4060 Ti 16GB con IQ2_XXS hasta una RTX 4090 con Q4_K_M.
- Opciones de despliegue: llama.cpp (libreria principal), Ollama (formato GGUF compatible), y servidores compatibles con endpoints. Para el checkpoint NVFP4 se mencionan SGLang con NEXTN y RadixArk DFlash2.
- Latencia y throughput: no se publican cifras de throughput para las cuantizaciones GGUF; solo el dato de 924 tok/s en NVFP4 con hardware Blackwell no especificado. La decodificacion especulativa MTP aporta aceleracion con tasas de aceptacion del 45,8%-53,6%.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen4-35B-A3B en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales conocidas de alternativas MoE de tamano similar. Los datos de las alternativas son orientativos y deben verificarse en sus repositorios oficiales.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B (este, cuantizado) | 55,5B / ~3B | 1M | dealignai-community-v0.3 | GGUF, NVFP4 |
| Qwen3-30B-A3B (generacion previa) | ~30B / ~3B | 128K-256K segun variante | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7B / 12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7B / 2,4B | 32K-128K | licencia propia | safetensors |

La ventaja principal de esta variante frente a las alternativas es la ventana de 1M tokens combinada con vision, video y tool calling en un unico paquete GGUF. La desventaja es la licencia no estandar y la ausencia de benchmarks publicados que permitan comparar calidad.

## Limitaciones y advertencias

- Licencia dealignai-community-v0.3: no es una licencia de codigo abierto reconocida; requiere revision legal antes de uso comercial y el autor solicita atribucion y enlace al repositorio en cualquier uso, cuantizacion o derivado.
- Modelo sin censura: se han eliminado los filtros del modelo base, por lo que puede generar contenido inapropiado, ofensivo o peligroso sin restricciones. No es adecuado para aplicaciones orientadas al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como todo modelo generativo, puede producir informacion falsa con apariencia de veracidad, especialmente en el modo de razonamiento `off`.
- La cuantizacion IQ2_XXS presenta un KL medio de 0,1868 y una coincidencia top-1 del 85,88%, lo que implica degradacion notable de calidad respecto a BF16; no es recomendable para tareas que requieran precision alta.
- La ventana de 1M tokens tiene un coste de 20 KiB por token de KV cache, lo que supone aproximadamente 20 GB de KV a maxima longitud; en la practica el contexto efectivo esta limitado por la VRAM disponible.
- El rendimiento multilingue fuera de los siete idiomas declarados no esta garantizado.
- La carga perezosa de Engram desde SSD introduce latencia dependiente del almacenamiento; un SSD lento degradara el throughput.
- No hay benchmarks estandar publicados, por lo que la calidad real frente al modelo base o a alternativas no esta cuantificada de forma independiente.
- El repositorio ocupa 269,4 GB; la descarga completa requiere espacio en disco considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 para Blackwell: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF/blob/main/LICENSE
- Perfil del autor en Hugging Face: https://huggingface.co/dealignai
- Perfil del autor en X: https://x.com/dealignai
- Video comparativo de las 4 cuantizaciones: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF/resolve/main/showcase/snowglobe_4quant_comparison.mp4
