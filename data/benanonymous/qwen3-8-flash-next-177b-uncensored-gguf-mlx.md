# benANONYMOUS/Qwen3.8-Flash-Next-177B-Uncensored-GGUF.MLX

## Resumen

Qwen 3.8 Flash Next 177B Uncensored es un build comunitario derivado del modelo base Qwen/Qwen3.8-Flash-Next, distribuido por el usuario benANONYMOUS en Hugging Face en formatos GGUF y MLX. Se trata de una variante "abliterated" o "uncensored", es decir, con las capas de rechazo parcialmente neutralizadas mediante tecnicas de abliteration, orientada a usos donde los filtros estandar del modelo base resultan restrictivos. El checkpoint completo contiene 176.943.899.520 parametros segun los metadatos del Hub.

El modelo emplea una arquitectura MoE (mixture of experts) heredada de la familia Qwen 3.8, con capacidades multimodales de tipo image-text-to-text, soporte de razonamiento con "etiquetas think" y post-entrenamiento orientado a un modo de pensamiento eficiente en tokens. La distribucion incluye cuantizaciones agresivas (IQ1_M, IQ3_M, IQ3_XXS, Q3_K_XL, Q5_K_XL y BF16) pensadas para ejecutar un modelo de 177B en hardware de consumo o en configuraciones con VRAM limitada mediante streaming de expertos.

Su relevancia actual radica en que permite ejecutar un MoE de gran tamano en equipos modestos gracias a cuantizaciones de 3,23 a 3,84 bits por peso, con soporte de llama.cpp y MLX, y con un formato adicional propio llamado Strata que separa el trunk del modelo de una tabla de embeddings n-gram (PLE) y de las cabezas de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen 3.8 Flash Next); multimodal image-text-to-text |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (la configuracion debe consultarse en los ficheros del checkpoint; el autor indica un max-context de 16.384 tokens en el ejemplo de Strata) |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ3_M, IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16; MLX: IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mixture of experts heredado del modelo base Qwen/Qwen3.8-Flash-Next, con capacidad multimodal (pipeline image-text-to-text) y un bloque de proyeccion de vision en BF16 (mmproj). El build incorpora una tabla PLE (n-gram) tratada como tensor diferenciado en el formato Strata, con `ple_conv1d` en F16 y una capa con `ple_key` en IQ3_S. La model card indica que este GGUF no incluye bloque NextN/MTP, por lo que no se pueden construir packs de drafting MTP en modo servidor; la decodificacion especulativa disponible es la de tipo suffix drafting (`--spec 2`).

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Los tags del modelo indican post-training, reasoning, efficient-thinking y token-efficient, y la variante se describe como "abliterated" y "uncensored", lo que implica una modificacion post-entrenamiento de las capas de rechazo respecto al modelo base. El autor indica que las cuantizaciones IQ1_M e IQ3_M se generaron con llama.cpp a partir del fichero BF16 usando su propia imatrix, con excepciones forzadas por la forma de los tensores: los expertos down y el down del experto compartido en IQ4_NL, la tabla PLE en Q4_0, los routers y normas 1-D en F32.

## Capacidades

- Generacion de texto conversacional y razonamiento con etiquetas think.
- Modo de pensamiento eficiente en tokens (efficient-thinking, token-efficient).
- Comprension de imagen y texto (pipeline image-text-to-text).
- Capacidades de codigo y matematicas segun los tags de la familia Qwen 3.8 (no verificadas con benchmarks en esta ficha).
- Comportamiento "uncensored": rechazo reducido frente a solicitudes del modelo base.
- Compatibilidad con endpoints en el Hub (tag endpoints_compatible).
- Formatos de ejecucion: llama.cpp (GGUF), MLX, y el formato propio Strata con cache de expertos, KV int8 y spec drafting.
- Soporte de cuantizaciones muy bajas (IQ1_M de 3,23 bpw) que permiten ejecucion en equipos con VRAM limitada.

## Casos de uso

- Investigacion sobre desalineacion de filtros: el modelo permite estudiar los efectos de la abliteration sobre el comportamiento de un MoE grande de 177B en comparacion con el modelo base Qwen3.8-Flash-Next.
- Ejecucion local en hardware de consumo: con la cuantizacion IQ1_M (71,4 GB) es posible cargar el modelo en equipos con 121 GiB de RAM y GPU de 16 GB mediante streaming de expertos desde disco, como demuestra el benchmark del autor en un AMD Ryzen 9 5950X con Radeon RX 6800 XT.
- Agentes de vision-lenguaje en produccion: al soportar image-text-to-text y un block de proyeccion de vision en BF16, permite analisis de imagenes con instrucciones de texto en entornos donde los filtros estandar son demasiado restrictivos.
- Analisis de contenido sensible (seguridad, contenidos para adultos, redaccion creativa sin recortes): el modo uncensored evita rechazos automaticos en dominios donde el modelo base puede negarse a responder.
- Experimentacion con el formato Strata: investigacion sobre compresion de MoE con tabla PLE separada, cache de expertos automatica, KV int8 y spec drafting (suffix drafting) en llama.cpp.
- Fine-tuning y destilacion sobre un MoE grande: el checkpoint BF16 en safetensors permite partir de una base de 176.943.899.520 parametros para adaptaciones especificas.
- Benchmarking de inferencia en streaming de expertos desde almacenamiento: el ejemplo del autor mide prefill y decode sobre un mirror ZFS con HDD, lo que resulta util para validar configuraciones de despliegue de bajo coste.

## Benchmarks y rendimiento

La model card solo publica medidas de rendimiento de inferencia medidas el 2026-12-22 en un AMD Ryzen 9 5950X (16c/32t), 121 GiB de RAM, AMD Radeon RX 6800 XT 16 GB (gfx1030, ROCm/HIP), Ubuntu 26.04.1 LTS (kernel 7.0.0-43), con el modelo en un mirror ZFS sobre 2 HDD Seagate de 16 TB y sistema en NVMe Samsung 970 EVO Plus 1 TB. El workload fue de 836 tokens de prompt, 128 tokens generados, greedy, KV int8 y modo generate con `--spec 2`. La model card indica que el working set de expertos (40-50 GB) excede los 16 GB de VRAM, por lo que la decodificacion esta limitada por el streaming de expertos desde el mirror de HDD. Los valores numericos concretos de prefill y decode se truncan en el material proporcionado.

| Benchmark | Resultado | Configuracion |
|---|---|---|
| Prefill y decode (en tokens/s) | no disponible (datos truncados en la informacion proporcionada) | Ryzen 9 5950X, 121 GiB RAM, RX 6800 XT 16 GB, KV int8, `--spec 2`, prompt 836 tokens, 128 tokens generados |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el working set de expertos se situa en 40-50 GB segun la model card; los tamaños de fichero son 71,4 GB (IQ1_M, 3,23 bpw) y 85,0 GB (IQ3_M, 3,84 bpw), mas una tabla PLE/Engram de 54,4 GB en formato Q8_0 para Strata.
- GPU recomendadas: el autor ha probado AMD Radeon RX 6800 XT 16 GB (gfx1030, ROCm/HIP) en modo streaming de expertos; para encajar los expertos en VRAM se necesitaria aproximadamente 48 GB o mas (o multi-GPU o RAM del sistema), por lo que GPU tipo A100 80 GB, H100 o configuraciones de 2 x 24 GB serian las opciones para inferencia sin streaming.
- Consumer GPU: no cabe en una GPU de consumo de 16 GB sin streaming de expertos desde RAM o disco; con la cuantizacion IQ1_M y CPU con mas de 100 GB de RAM es viable, como demuestra el benchmark del autor.
- Opciones de despliegue: llama.cpp (GGUF), MLX (en Apple Silicon), y el runtime Strata con `--expert-cache auto`, KV int8, `--ple-io mmap` y suffix drafting. vLLM, TGI y Ollama no estan confirmados para este checkpoint en la informacion proporcionada.
- Latencia y throughput: depende fuertemente del estado de la page cache y del almacenamiento; el autor reporta rangos observados en lugar de un valor unico y advierte que "numbers move substantially with page-cache state".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen 3.8 Flash Next 177B Uncensored (este build) | 176.943.899.520 | no disponible | benchmark de inferencia en streaming desde HDD (sin datos de calidad) | qwen-community-1.0 | Hugging Face, GGUF y MLX |
| Qwen/Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes abliterated/uncensored de la familia Qwen 3.8 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas; las filas anteriores recogen unicamente los datos citados.

## Limitaciones y advertencias

- La variante "uncensored" reduce los filtros de rechazo, lo que aumenta el riesgo de generar contenido sensible, inseguro o legalmente problematico; no es apta para despliegues publicos sin moderacion adicional.
- El riesgo de alucinacion es el propio de un MoE de 177B cuantizado a 3,23 bpw en IQ1_M; la cuantizacion ultra baja introduce degradacion adicional en calidad.
- El modelo base Qwen 3.8 puede tener sesgos heredados no evaluados en esta ficha.
- Los idiomas soportados no estan indicados; no hay garantia de calidad multilingue para idiomas distintos de los evaluados por el modelo base.
- La licencia qwen-community-1.0 impone restricciones de uso comercial que deben revisarse antes de produccion; la model card no detalla los terminos.
- Sin bloque NextN/MTP en este GGUF: no se puede usar draft MTP en servidor, solo suffix drafting (`--spec 2`).
- El rendimiento de inferencia depende del almacenamiento y de la page cache; con HDD el decode es muy lento por el streaming de expertos.
- El autor advierte que el nombre y la designacion de 177B reflejan la identidad declarada del build y que la arquitectura exacta, el numero de parametros activos y la longitud de contexto deben consultarse en los ficheros de configuracion del checkpoint.
- No se han verificado los comandos de lanzamiento ni las versiones de runtime recomendadas; la model card indica explicitamente que no incluye un comando fijo.

## Enlaces

- Hugging Face: https://huggingface.co/benANONYMOUS/Qwen3.8-Flash-Next-177B-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Discord de la comunidad: https://discord.gg/nW6XkHmd3W
- YouTube del autor: https://www.youtube.com/@frozennorthproductions
