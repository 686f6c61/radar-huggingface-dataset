# johnlockejrr/unsloth-Qwen3.8-Flash-Next-HGN

## Resumen
Qwen3.8-Flash-Next (HGN v2) es una conversion comunitaria del modelo Qwen3.8-Flash-Next de Alibaba Qwen al formato de pesos HGN v2, empleado por el servidor halogen-flash-server para hardware AMD Strix Halo (gfx1151). El autor, johnlockejrr, parte del GGUF UD-IQ4_XS publicado por Unsloth y lo reencoda mediante la herramienta bf16-to-hgn, generando un checkpoint de aproximadamente 62,1 GiB que incluye la cabeza MTP de decodificacion especulativa.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (torre de vision incluida como sidecar opcional) y un motor de n-gramas de 51B parametros en FP8 que acelera la decodificacion. La relevancia de esta ficha es acotada: no se trata de un modelo nuevo, sino de un artefacto de despliegue para una pila de inferencia concreta (halogen), y no es cargable en transformers, vLLM ni llama.cpp.

El estado del artefacto es experimental: la conversion se completo y publico, pero la verificacion de hashes, la carga real en el servidor y los benchmarks de velocidad y calidad no se han registrado. El propio autor recomienda usar el checkpoint oficial de peonist-ai, convertido desde BF16, para ejecutar el modelo stock en halogen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen3.8-Flash-Next), pesos en formato HGN v2 |
| Parametros totales | no disponible (el modelo base no declara cifra en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HGN v2 clase 4-bit: I4R para expertos enrutados, HT4 trellis para matrices densas y LM head, Q6G64 para mezcladores hyper-connection, Q8G para el resto; tabla n-gram en FP8; torre de vision en BF16 |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | .hgn (model.hgn, sidecars .hgn para MTP, n-gram y vision); no compatible con safetensors, GGUF ni transformers |

## Arquitectura y entrenamiento
El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con cabeza MTP (multi-token prediction) para decodificacion especulativa, torre de vision y un motor de busqueda n-gramas de 51B parametros. Esta ficha no cubre el entrenamiento del modelo base: no se dispone de datos sobre numero de tokens, composicion del dataset ni fases de RLHF/DPO en la informacion proporcionada.

El proceso de conversion si esta documentado. Se partio del GGUF Unsloth Dynamic UD-IQ4_XS en cuatro shards, que se fusionaron con `llama-gguf-split --merge` (1.224 tensores). Dado que la receta UD-IQ4_XS mezcla tipos por tensor e incluye formatos no legibles por el conversor (IQ3_XXS y Q2_0), el script `fix_gguf_types.py` dequantiza esos tensores a F16 y conserva el resto sin cambios. La conversion se ejecuto con bf16-to-hgn, perfil v2, politica `bf16-hgn-v2-rtn-nf4-signed-rms-trellis-v1`, `--ht-beam 128`, semilla 0 y especificacion hgn-spec 1.1.0, sobre una RTX 3090 (sm_86); proceso 1.658 tensores de origen a 2.349 de salida en 37 minutos 48 segundos para 231,2G valores. La cabeza MTP (31 tensores `mtp.*`) y la torre de vision se tomaron del checkpoint stock de peonist-ai como sidecars nativos; el conversor reencodo tres tensores Q4C-P de la cabeza, con un error energetico estimado de 0,8–0,9 % respecto a la cabeza stock.

## Capacidades
- Generacion de texto en ingles y chino.
- Razonamiento y decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Aceleracion por tabla de busqueda n-gramas de 51B parametros (FP8), obligatoria junto a `model.hgn`.
- Procesamiento de imagenes si se monta el sidecar de vision (`qwen38-flash-next-vision.hgn`, BF16); sin el, el motor opera solo texto.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo base.

## Casos de uso
- Despliegue en estaciones AMD Strix Halo: el checkpoint esta pensado para montarse en el contenedor halogen-flash-server sobre gfx1151, aprovechando el formato HGN v2 y la tabla n-gram mapeada en memoria para servir generacion de texto en local.
- Evaluacion de la pila halogen: sirve como referencia para comparar el rendimiento del motor con un checkpoint convertido desde GGUF frente al checkpoint oficial de peonist-ai convertido desde BF16.
- Prototipado de asistentes bilingues ingles-chino en entornos sin GPU NVIDIA, usando el backend ROCm del servidor halogen.
- Pruebas de decodificacion especulativa: la cabeza MTP incluida permite medir la ganancia de throughput del motor con multi-token prediction en hardware de consumo.
- Experimentos multimodales ligeros: montando el sidecar de vision de 0,84 GiB se pueden probar tareas de descripcion de imagenes sin cargar un modelo visual independiente.
- Reproducibilidad de conversiones: el manifiesto, el script `fix_gguf_types.py` y los comandos documentados permiten replicar el pipeline GGUF a HGN para auditoria o para otros modelos con recetas de cuantizacion mixta.
- Validacion de integridad de pesos: util para equipos que quieran ejercitar las rutinas de verificacion (`bf16-to-hgn verify`) sobre un artefacto de 2.349 tensores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las pruebas de velocidad y calidad figuran como "not yet recorded", y que no se ha comparado la salida CUDA con el backend CPU byte a byte.

## Requisitos de hardware
- VRAM/residencia: aproximadamente 62 GiB residentes para `model.hgn`, mas la tabla n-gram de 47,7 GiB mapeada en memoria; el total del repositorio es de unos 111 GiB.
- Sidecar de vision opcional: 0,84 GiB adicionales en BF16.
- GPU objetivo: AMD Strix Halo con gfx1151 (memoria unificada), que es el unico backend declarado por el servidor halogen-flash-server.
- GPU de conversion: RTX 3090 (sm_86) con backends CUDA; el conversor documenta CUDA como cualificado en sm_89, no en sm_86.
- GPU de consumo: cabe en un sistema Strix Halo con memoria unificada suficiente; no es viable en GPUs discretas de 24 GB por el tamano del checkpoint y de la tabla n-gram.
- Opciones de despliegue: exclusivamente halogen-flash-server. No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles; no se han registrado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| johnlockejrr/unsloth-Qwen3.8-Flash-Next-HGN (esta ficha) | no disponible | no disponible | .hgn (HGN v2) | qwen-community-1.0 | Hugging Face, 319 descargas |
| peonist-ai/halogen-qwen3.8-flash-next | no disponible | no disponible | .hgn (HGN v2) | qwen-community-1.0 | Hugging Face; conversion desde BF16, recomendada por el autor |
| unsloth/Qwen3.8-Flash-Next-GGUF | no disponible | no disponible | GGUF UD-IQ4_XS | qwen-community-1.0 | Hugging Face; compatible con llama.cpp |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | safetensors (BF16) | qwen-community-1.0 | Hugging Face; modelo base oficial |

## Limitaciones y advertencias
- Artefacto no verificado: la comprobacion de hashes y layout (`bf16-to-hgn verify`), la carga en halogen-flash-server y los benchmarks figuran como no registrados.
- Precision degradada por doble cuantizacion: se parte de un GGUF ya cuantizado (con tensores de 2 y 3 bits) y se reencoda a 4 bits, acumulando error de redondeo; no equivale a una cuantizacion directa desde BF16.
- Error en la cabeza MTP: los tres tensores Q4C-P reencodados introducen un 0,8–0,9 % de energia de error respecto a la cabeza stock.
- Incompatibilidad total con el ecosistema estandar: los pesos .hgn no cargan en transformers, vLLM, llama.cpp ni el widget del Hub; el flag `inference: false` lo confirma.
- Dependencia obligatoria del sidecar n-gram: sin `qwen38-flash-next-ngram.hgn` junto a `model.hgn` el modelo no funciona.
- Cobertura idiomatica reducida: solo ingles y chino; no hay soporte declarado de castellano.
- Licencia Qwen Community License 1.0: impone condiciones especificas para uso comercial y exige acompanar las copias de los pesos con el archivo LICENSE; revisar antes de desplegar en produccion.
- Sesgos y alucinaciones: no hay informacion proporcionada sobre evaluaciones de sesgo o tasas de alucinacion para este artefacto ni para el modelo base.
- Soporte de tool calling y agentes no confirmado en la documentacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/unsloth-Qwen3.8-Flash-Next-HGN
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Checkpoint oficial HGN de peonist-ai: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next
- Servidor halogen-flash: https://github.com/peonist-ai/halogen-flash-server
- Conversor bf16-to-hgn: https://github.com/Quat3rnion/bf16-to-hgn
- Especificacion HGN: https://github.com/jtsylve/hgn-spec
