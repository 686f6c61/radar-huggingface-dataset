# BattleGhost/Qwen4-35B-A3B-Uncensored-Smart-16GB-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Smart-16GB-GGUF es una cuantizacion GGUF de precision mixta del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado del Qwen/Qwen4-35B-A3B. La publica el usuario BattleGhost y esta disenada especificamente para caber en GPUs consumer de 16 GB de VRAM manteniendo una ventana de contexto de 32K tokens. El modelo base es un transformer MoE con atencion hibrida (DeltaNet/SSM), 35.04B parametros en el trunk y 256 expertos por capa, todos preservados intactos.

El problema que resuelve es el de ejecutar un MoE de 35B en hardware de gama media sin recurrir a cuantizaciones agresivas de 1 bit o sub-IQ2_S que degradan la calidad. Para ello emplea asignacion de bits Lagrangiana con `--target-size`, una importance matrix de 381K tokens con cobertura del 100% de expertos, y una particion nativa en dos shards que mantiene la tabla Per-Layer Token Embedding (PLE / Engram) de 10.73 GiB mapeada de forma perezosa en memoria host, con 0 MiB de VRAM.

La relevancia actual radica en que demuestra que un MoE de 35B con vision, contexto de 32K y decodificacion especulativa MTP puede desplegarse en una RTX 5080 de 16 GB con aproximadamente 1.9 GiB de VRAM libre, algo que las cuantizaciones convencionales de 12 GB no logran sin sacrificar capas de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida DeltaNet/SSM, 40 capas MoE, 256 expertos por capa, hyper-connections y PLE (Engram) |
| Parametros totales | 55.518.065.792 (55.5B); trunk cuantizado: 35.04B |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (verificado en la configuracion de 16 GB) |
| Tipos de cuantizacion | GGUF de precision mixta: IQ4_XS, IQ4_NL, IQ3_S, IQ3_XXS, IQ2_S, Q8_0, Q6_K, Q5_K, BF16, F32 (3.2160 BPW en el trunk) |
| Idiomas soportados | en, zh, ru, uk, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards nativos + MTP + mmproj) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas de mezcla de expertos y 256 expertos por capa, combinada con proyecciones DeltaNet/SSM y hyper-connections. Esta cuantizacion preserva los 256 expertos intactos sin poda. La atencion mantiene K y V en Q8_0, Q y O en Q6_K, y las puertas QKV en Q5_K; las proyecciones DeltaNet/SSM van en BF16/Q6_K, los expertos compartidos y las proyecciones PLE key/value en Q8_0, y todas las normas y routers en F32. Los tensores `ffn_down_exps` de las 40 capas se mantienen a 3-4 bits (2 en IQ4_XS, 37 en IQ3_S, 1 en IQ3_XXS), mientras que `ffn_gate_exps` y `ffn_up_exps` quedan en IQ2_S/IQ3_XXS.

La cuantizacion se realizo en una sola pasada directa desde los safetensors BF16 originales (revision `0b86787a3396095bc19ab2746ac58040ee53cc01`) con `llama.cpp b13023`, usando una importance matrix de 381K tokens de `unsloth/Qwen4-35B-A3B-GGUF` con cobertura del 100% de expertos. Se incluyen recetas reproducibles (`recipes/core_pins.txt` y `recipes/pins_Smart-16GB-MaxQ.txt` con las 557 asignaciones explicitas de tensores). El modelo incorpora un cabezal MTP (Multi-Token Prediction) opcional para decodificacion especulativa, con una tasa de aceptacion de borradores del 65.2% y longitud media de 2.94 tokens, lo que se traduce en aproximadamente 1.5x de aceleracion. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 32K tokens.
- Razonamiento y respuesta a instrucciones en el modelo base Qwen4.
- Capacidades multimodales de imagen a texto, verificadas con `llama-mtmd-cli` mediante el proyector `mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf`.
- Soporte multilingue en ingles, chino, ruso, ucraniano y otros idiomas.
- Modelo "uncensored"/abliterated: el modelo base ha sido modificado para reducir rechazos.
- Decodificacion especulativa MTP opcional con dos variantes de cuantizacion (Q4_K_M y Q8_0).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Capacidad de ejecucion con todos los pesos en GPU (`-ngl 99`, 41/41 capas) manteniendo tablas de embedding en CPU.

## Casos de uso

- Despliegue en estacion de trabajo con GPU de 16 GB: el modelo cabe con 32K de contexto y deja aproximadamente 1.9 GiB de VRAM libre, lo que permite ejecutar asistentes conversacionales locales sin depender de la nube.
- Analisis de documentos largos: con 32K tokens de contexto se pueden procesar informes, contratos o articulos completos en una sola pasada, manteniendo coherencia multi-turno.
- Procesamiento de imagenes y texto combinados: el proyector BF16 permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados integradas en un pipeline llama.cpp.
- Investigacion sobre modelos sin censura: util para estudiar el comportamiento de modelos abliterated en tareas de red teaming, evaluacion de sesgos y analisis de seguridad, dado su caracter uncensored.
- Generacion de codigo asistida en local: el modelo base Qwen4 tiene capacidades de codigo; con MTP activado se reduce la latencia en bucles de autocompletado o generacion iterativa.
- Traduccion y atencion multilingue: con soporte para en, zh, ru, uk y otros idiomas, adecuado para pipelines de traduccion tecnica o atencion al cliente en esos mercados.
- Prototipado de agentes con decodificacion especulativa: el cabezal MTP Q4_K_M permite acelerar aproximadamente 1.5x la generacion en tareas de razonamiento multi-paso donde la latencia importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente metricas de VRAM y de la decodificacion especulativa:

| Metrica | Valor |
|---|---|
| VRAM total a ctx=4096, KV F16 | 13.726 MiB (13.40 GiB) |
| VRAM total a ctx=32768, KV q8_0, FA on | 14.060 MiB (13.73 GiB) |
| VRAM total a ctx=32768, KV F16, FA on | 14.434 MiB (14.10 GiB) |
| VRAM total a ctx=32768, KV q8_0, MTP Q4_K_M | 14.846 MiB (14.50 GiB) |
| VRAM total a ctx=32768, KV q8_0, MTP Q8_0 | 15.282 MiB (14.92 GiB) |
| Aceptacion de borradores MTP | 65.2% (longitud media 2.94) |
| Aceleracion MTP | ~1.5x |
| BPW del trunk | 3.2160 |

## Requisitos de hardware

- VRAM estimada: 13.73 GiB a 32K de contexto con KV q8_0 y Flash Attention; 14.10 GiB con KV F16; hasta 14.92 GiB con MTP Q8_0.
- GPU verificada: NVIDIA RTX 5080 16 GB (15.977 MiB usables) con backend Vulkan de llama.cpp b13023.
- Cabe en GPUs consumer de 16 GB (RTX 5080, RTX 4080, RTX 4090 16 GB no existe; RTX 4060 Ti 16 GB, RTX 3080 Ti 16 GB, etc.) siempre que se respete el presupuesto de VRAM medido.
- La tabla PLE (10.73 GiB) y `token_embd` (398 MiB) se mapean en memoria host, por lo que se recomienda al menos 16 GB de RAM del sistema adicionales.
- Opciones de despliegue: llama.cpp (b13023 o superior), `llama-mtmd-cli` para vision; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles mas alla del factor de aceleracion MTP (~1.5x).
- Para cargar el modelo hay que pasar solo el shard `00001-of-00002.gguf`; el segundo se carga automaticamente por metadatos de split.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM 16 GB | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Smart-16GB (este) | 55.5B totales / 35.04B trunk | 32K | GGUF mixta 3.2160 BPW | Si, 13.73-14.92 GiB | Apache 2.0 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 55.5B totales | no disponible | safetensors BF16 | No (requiere ~110 GB) | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (original) | 55.5B totales | no disponible | safetensors BF16 | No | Apache 2.0 |

No se dispone de datos de benchmarks para comparar el rendimiento relativo frente a otras cuantizaciones del mismo modelo ni frente a modelos de tamano similar.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: el modelo base ha sido modificado para reducir rechazos, lo que aumenta el riesgo de generar contenido inapropiado, ofensivo o danino; no es apto para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion de 2-3 bits en algunos tensores de expertos (`ffn_gate_exps` en IQ2_S).
- La cuantizacion mixta puede degradar ligeramente la calidad frente al BF16 original, especialmente en tareas de razonamiento complejo o codigo.
- El contexto maximo verificado es de 32K tokens; no se garantiza mas alla de esa longitud.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede implicar obligaciones adicionales segun la jurisdiccion y el caso de uso.
- Requiere llama.cpp b13023 o superior; versiones anteriores pueden no soportar los metadatos de split o el cabezal MTP.
- El rendimiento medido es en una unica GPU (RTX 5080, Vulkan); no se dispone de datos para CUDA, ROCm ni otras GPUs.
- No se han publicado benchmarks de calidad, por lo que no se puede cuantificar la perdida de rendimiento respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/BattleGhost/Qwen4-35B-A3B-Uncensored-Smart-16GB-GGUF
- Modelo base cuantizado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Importance matrix de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
