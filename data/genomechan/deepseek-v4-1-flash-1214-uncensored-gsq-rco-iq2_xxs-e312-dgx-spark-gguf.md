# genomechan/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-E312-DGX-Spark-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-E312-DGX-Spark-GGUF es una build GGUF podada del modelo multimodal DeepSeek-V4.1-Flash-1214 en su variante sin censura de AtomicChat, publicada por el usuario genomechan. Se trata de una cuantizacion IQ2_XXS con asignacion GSQ-RCO por capas, a la que se han eliminado 72 expertos "consensus-cold" por capa de MoE (de 384 a 312 expertos) sin recuantizar los pesos restantes. El objetivo es que el backbone quepa en una unica NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) con CUDA 13.0 (`sm_121a`).

La poda reduce el backbone de 128,89 GiB a aproximadamente 105,77 GiB, liberando espacio para una tabla Engram externa Q8_0 de 208,9 GB servida por `mmap` desde NVMe SSD, un drafter DSpark de decodificacion especulativa (7,43 GiB) y el proyector de vision `mmproj` en BF16 (0,91 GiB). Es relevante porque demuestra una via practica para ejecutar un MoE multimodal de gran tamano en hardware de escritorio con memoria unificada, manteniendo la fidelidad byte a byte de los tensores conservados.

El repositorio esta sujeto a acceso manual (`gated: manual`) y declara licencia MIT, aunque el modelo base pertenece a deepseek-ai y la variante uncensored a AtomicChat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con capas MoE y atencion; detalles completos de la arquitectura base no disponibles |
| Parametros totales | No disponible (el backbone cuantizado ocupa ~105,77 GiB en 6 shards) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens en la configuracion de ejemplo (`-c 65536`); maximo nativo no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ1_M (asignacion GSQ-RCO por capas); Engram externo en Q8_0; DSpark en Q8_0; mmproj en BF16 |
| Idiomas soportados | No disponibles (el mapa de seleccion de expertos menciona proteccion del japones) |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards para el backbone; ficheros GGUF separados para Engram, DSpark y mmproj) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer con mezcla de expertos (MoE) y capacidad multimodal (image-text-to-text). La build contiene 40 capas MoE con 384 expertos enrutados por capa (15.360 en total); tras la poda se conservan 312 expertos por capa (12.480) y se eliminan 72 expertos "consensus-cold" por capa (2.880). La seleccion combina un criterio de consenso entre corpus con una lista de proteccion vision-lenguaje (`keep_hybrid_cyber_vl_312.json`) que preserva japones, codigo, tool calling paralelo y Computer Use (1214 DSML), analisis defensivo de seguridad y sistemas, y enrutado vision-lenguaje.

La poda se realiza por cortes alineados a superbloques de 256 elementos sobre la asignacion GSQ-RCO por capas de AtomicChat, sin recuantizar. Se verifican por SHA-256 los 74.880 slices de expertos conservados en 240 tensores y los 802 tensores no-expertos (incluidos los 120 tensores de Shared Expert). El modelo incorpora un mecanismo Engram (tabla `per_layer_token_embd.weight`) que aqui se externaliza y se sirve bajo demanda desde NVMe mediante `--ple` y `mmap`, y admite decodificacion especulativa DSpark. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto (`image-text-to-text`) mediante el proyector `mmproj` en BF16.
- Razonamiento y generacion de codigo, con preservacion explicita de expertos orientados a programacion.
- Tool calling y function calling paralelo (formato 1214 DSML), con soporte de Computer Use.
- Razonamiento multi-paso y uso como agente, segun la seleccion de expertos orientada a Computer Use y tool calling.
- Capacidades multilingues, con proteccion especifica del japones en el mapa de expertos.
- Analisis defensivo de seguridad y sistemas, gracias a la seleccion hibrida cyber/VL.
- Modo sin censura (variante Uncensored de AtomicChat ya fusionada en los pesos).
- Decodificacion especulativa opcional con DSpark (hasta 3 tokens de borrador, `--spec-draft-n-max 3`).
- Contexto extendido de hasta 65.536 tokens en la configuracion de ejemplo.

## Casos de uso

- Inferencia local en DGX Spark: despliegue de un MoE multimodal de gran tamano en una unica maquina de 128 GB de memoria unificada, usando el backbone podado en GPU/RAM y el Engram Q8_0 por `mmap` desde NVMe, lo que permite ejecutar el modelo sin un cluster.
- Asistentes de codigo con tool calling: integracion en `llama-server` con `--jinja` para exponer una API compatible con herramientas, aprovechando la preservacion de expertos de programacion y el tool calling paralelo 1214 DSML en pipelines de desarrollo.
- Automatizacion de Computer Use: agentes que interpretan capturas de pantalla (via `mmproj`) y ejecutan acciones multi-paso, gracias a la proteccion VL y a los expertos de Computer Use conservados.
- Evaluacion defensiva de seguridad: analisis de sistemas y trafico con el modelo en modo uncensored, orientado a pruebas de seguridad defensiva, tal como declara el prompt de acceso restringido.
- Procesamiento de documentos e imagenes en japones: tareas de image-text-to-text con contexto largo (65.536 tokens) y proteccion del idioma japones en el mapa de expertos.
- Servidor de inferencia con contexto largo y multiples peticiones: uso de `llama-server` con KV cache cuantizada (`-ctk q8_0 -ctv q8_0`), atencion flash (`-fa on`) y decodificacion especulativa DSpark para reducir latencia en generacion autoregresiva.
- Investigacion sobre poda de expertos: banco de pruebas reproducible para estudiar el impacto de eliminar expertos consensus-cold en un MoE multimodal con verificacion SHA-256 de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: backbone podado ~105,77 GiB; Engram externo Q8_0 208,9 GB en NVMe SSD (no residente en RAM); DSpark Q8_0 7,43 GiB; mmproj BF16 0,91 GiB. Total en memoria unificada en torno a 114 GiB con DSpark y vision, mas KV cache.
- GPU recomendada: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) con CUDA 13.0 y arquitectura `sm_121a`.
- GPU de consumo: no cabe en GPUs de consumo (24 GB o similares); requiere memoria unificada de ~128 GB o configuraciones multi-GPU de gran capacidad.
- Despliegue: `llama.cpp` b12233 o superior con `llama-server`; flags clave `--ple`, `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`, `-ngl 99 -fit off`, `-fa on`, `-ctk q8_0 -ctv q8_0 -c 65536 -np 1`, `--jinja`.
- Latencia y throughput: no disponibles. La decodificacion especulativa DSpark con hasta 3 tokens de borrador puede reducir la latencia de generacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-E312 (este) | No disponible (backbone ~105,77 GiB) | 65.536 en config. de ejemplo | GGUF (6 shards) | MIT | Gated manual en HF |
| AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | No disponible (backbone ~128,89 GiB) | No disponible | GGUF | No disponible | HF publico |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | No disponible | No disponible | GGUF (incluye Engram Q8_0 y DSpark) | No disponible | HF publico |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | No disponible | HF |

## Limitaciones y advertencias

- Requiere Engram externo obligatorio: los 6 shards excluyen `per_layer_token_embd.weight`; sin `--ple` con la tabla Q8_0 externa el modelo no funciona.
- No reaplicar la LoRA Uncensored: la edicion de AtomicChat ya esta fusionada en los pesos base; aplicarla de nuevo degrada la salida.
- La poda elimina 72 expertos por capa, lo que puede degradar capacidades no cubiertas por el mapa de proteccion (idiomas distintos del japones, dominios no representados en la seleccion).
- Variante sin censura: mayor riesgo de generar contenido sensible o inapropiado; el acceso esta restringido manualmente con declaracion de uso responsable.
- Riesgo de alucinacion no cuantificado; no se han publicado benchmarks.
- La cuantizacion IQ2_XXS/IQ1_M es agresiva y puede reducir precision frente a cuantizaciones mayores.
- Dependencia de una version concreta de `llama.cpp` (b12233 o superior) y de CUDA 13.0 (`sm_121a`) para el rendimiento esperado.
- Idiomas soportados no declarados oficialmente; el japones esta protegido en la seleccion de expertos, pero no hay lista completa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/genomechan/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-E312-DGX-Spark-GGUF
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante Uncensored GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Repositorio Unsloth con Engram Q8_0 y DSpark: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
