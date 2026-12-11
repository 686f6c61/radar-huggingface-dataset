# master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE

## Resumen

Qwen4-35B-A3B-Shared-Engram-PLE es un artefacto derivado del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario master-is-six. No se trata de un modelo autónomo ejecutable, sino de un shard de pesos externalizado que contiene únicamente la tabla de embeddings por capa (`per_layer_token_embd.weight`), un componente tipo "engram" o memoria N-gram de 20.480.458.752 parámetros que el backbone MoE de Qwen4-35B-A3B incorpora de forma nativa. El repositorio distribuye este componente por separado para permitir su reutilización entre distintos trunks "NoPLE" del mismo backbone.

El propósito del artefacto es ahorrar espacio en disco y facilitar el despliegue de variantes del modelo base sin duplicar una tabla de embeddings de más de 20.000 millones de parámetros en cada GGUF. Se ofrece en dos cuantizaciones (IQ4_NL de 10,73 GiB y Q8_0 de 20,27 GiB) y se carga mediante el flag `--ple` del runtime `llama.cpp` (loader `qwen4exp`), emparejándolo con un trunk compatible que haya sido exportado sin la tabla PLE.

La relevancia de este repositorio es operativa más que algorítmica: demuestra un patrón de empaquetado modular para modelos MoE con tablas de embeddings gigantes, pero impone un contrato de compatibilidad estricto (arquitectura, tokenizador, layout de tensores, formato de cuantización y ABI del loader) y no garantiza paridad de logits frente a los GGUFs combinados de un solo fichero. Es, por tanto, material para usuarios avanzados que ya operan `llama.cpp` con offload a CPU y desean gestionar varias variantes del mismo backbone compartiendo el shard PLE.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Shard de embeddings por capa (PLE, "engram" N-gram) para backbone `qwen4_moe` de 40 capas |
| Parámetros totales | 20.480.458.752 (solo el shard PLE); el backbone Qwen4-35B-A3B suma ~35B, total ~56B en safetensors |
| Parámetros activos | no disponible (el shard no es un MoE ejecutable; el backbone base es A3B) |
| Longitud de contexto | no disponible en este repositorio (el ejemplo de lanzamiento usa `-c 32768`) |
| Tipos de cuantización | IQ4_NL (10,73 GiB) y Q8_0 (20,27 GiB) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (shard `per_layer_token_embd.weight`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de forma independiente: es una extracción de pesos congelados del Qwen4-35B-A3B original. La tabla PLE (per-layer embeddings) actúa como una memoria de asociación N-gram de gran tamaño (20,48B parámetros) que se consulta por capa y se suma a las representaciones del backbone transformer MoE. El repositorio no documenta el proceso de entrenamiento de esta tabla, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos pertenecen a la model card del modelo base Qwen/Qwen4-35B-A3B, que no se incluye en la información disponible.

La innovación técnica relevante es el empaquetado: separar la tabla PLE del trunk permite compartir un único fichero entre múltiples variantes "NoPLE" (uncensored, RP, Web, Prompt-Omni) del mismo backbone, reduciendo el uso de disco. El runtime `llama.cpp` carga el shard mediante `--ple` y requiere offload explícito del tensor a CPU (`-ot per_layer_token_embd=CPU`). El autor advierte que el hash SHA-256 solo verifica integridad de bytes, no compatibilidad en tiempo de ejecución, y que la paridad exacta de logits entre GGUFs combinados y la combinación trunk + `--ple` no se ha registrado de forma independiente en todos los trunks.

## Capacidades

- El shard por sí solo no genera texto ni ejecuta inferencia; hereda las capacidades del backbone Qwen4-35B-A3B con el que se empareje.
- El pipeline declarado es `image-text-to-text`, lo que sugiere que los trunks compatibles soportan entrada de imagen además de texto.
- Soporte de tool calling y function calling: no documentado en este repositorio; depende del trunk.
- Razonamiento multi-paso y uso como agente: no documentado en este repositorio; depende del trunk.
- Capacidades multilingües limitadas a inglés y chino según la metadata del repositorio.
- Modo thinking: no disponible en la información proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` aparece en la metadata, pero no se detalla su alcance.

## Casos de uso

- Gestión de múltiples variantes del mismo backbone en un solo servidor: almacenar un único shard PLE (10,73 GiB en IQ4_NL) y emparejarlo con distintos trunks NoPLE (uncensored, RP, Web) evita duplicar la tabla de 20,48B parámetros en cada GGUF.
- Despliegue en hardware con RAM de host limitada: el shard IQ4_NL está pensado para equipos con 16-32 GB de RAM más SSD NVMe, usando offload del tensor PLE a CPU mediante `-ot per_layer_token_embd=CPU`.
- Experimentación con variantes de ajuste fino: investigadores que entrenan o adaptan trunks NoPLE pueden reutilizar el mismo shard PLE congelado, siempre que respeten los cinco invariantes de compatibilidad (arquitectura, tokenizador, layout, cuantización y ABI).
- Auditoría de integridad de artefactos: el repositorio incluye `SHA256SUMS.txt`, `PLE_PAIRING_MANIFEST.json` y `EVAL_AUDIT_MANIFEST.json`, útiles en pipelines de verificación de descargas y emparejamiento en entornos MLOps.
- Servicio local con `llama-server` para tareas image-text-to-text: el ejemplo de lanzamiento arranca un servidor en el puerto 8080 con contexto de 32.768 tokens, Flash Attention y KV cache en q8_0, adecuado para prototipos multimodales en estación de trabajo.
- Validación de paridad antes de producción: equipos que comparan salidas greedy (temp=0.0, seed=42) y logits top-1 entre GGUF combinado y la combinación trunk + `--ple` sobre al menos 10 prompts fijos, como paso previo a desplegar el patrón modular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la paridad de tokens greedy y de logits entre GGUFs combinados y la combinación trunk + `--ple` no se ha registrado de forma independiente en todos los trunks, y que los benchmarks de los repositorios compatibles "no se han registrado todavía".

## Requisitos de hardware

- VRAM/RAM para el shard: 10,73 GiB en IQ4_NL (requiere offload a CPU) y 20,27 GiB en Q8_0; el autor recomienda 16-32 GB+ de RAM de host para IQ4_NL y 32-64 GB+ para Q8_0.
- El shard debe residir en CPU (`-ot per_layer_token_embd=CPU`); la VRAM se reserva para el trunk NoPLE y la KV cache.
- GPU recomendadas: no especificadas en la información disponible; el tamaño del trunk (~35B MoE) condiciona la elección (por ejemplo, A100/H100 para mayor comodidad, o GPUs consumer con offload parcial).
- ¿Cabe en GPU consumer? El shard no cabe íntegro en VRAM de GPUs consumer típicas (12-24 GB); está diseñado para offload a RAM/SSD. El trunk NoPLE en IQ4_XS puede intentarse en GPUs de 24 GB con offload parcial, pero no hay datos confirmados.
- Opciones de despliegue: `llama.cpp` / `llama-server` con el loader `qwen4exp` y el flag `--ple`. El autor indica que LM Studio y Ollama no son adecuados para este shard y recomienda los repositorios de GGUF de un solo fichero para esos entornos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Shared-Engram-PLE (este) | 20,48B solo shard PLE; ~56B con backbone | no disponible | apache-2.0 | GGUF (shard) | No ejecutable de forma autónoma; requiere trunk NoPLE compatible |
| Qwen/Qwen4-35B-A3B (base) | ~56B totales (incluye PLE de 20,48B) | no disponible | apache-2.0 | safetensors | Modelo completo original; ejecutable de forma autónoma |
| GGUFs combinados de master-is-six (single-file) | ~56B totales | no disponible | apache-2.0 | GGUF | Alternativa recomendada para LM Studio/Ollama; no requieren `--ple` |
| Trunks NoPLE de master-is-six | ~35B backbone | no disponible | apache-2.0 | GGUF | Requieren este shard PLE para funcionar correctamente |

La comparación con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un trunk NoPLE compatible no puede ejecutar inferencia.
- Contrato de compatibilidad estricto: exige coincidencia en arquitectura (`qwen4_moe`, 40 capas, `ple_layer_ids` y `ple_embed_dim`), tokenizador (`tiktoken.model` con SHA-256 `0962a705...`, `vocab_size = 248320`), nombre y layout del tensor, formato de cuantización y ABI del loader `qwen4exp`.
- El hash SHA-256 verifica integridad de bytes, no compatibilidad en tiempo de ejecución; el autor desaconseja reutilizar shards PLE de terceros sin verificar los cinco invariantes.
- Compartir el fichero en disco no implica compartir RAM entre procesos ni permite hot-swap en caliente; como mucho, el page cache del sistema operativo puede compartir páginas `mmap` de solo lectura.
- Paridad de logits no verificada de forma independiente en todos los trunks; se recomienda validar localmente (temp=0.0, seed=42, top-1 logits, al menos 10 prompts) antes de producción.
- Q8_0 no es matemáticamente sin pérdidas, pese a ser de 8 bits.
- Idiomas limitados a inglés y chino según la metadata; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos: no documentados en este repositorio; dependen del backbone y del trunk emparejado.
- Licencia apache-2.0 permite uso comercial, pero las variantes "uncensored" de los trunks compatibles pueden no haber sido evaluadas para seguridad y conviene revisar sus propias licencias y advertencias.
- El repositorio tiene 0 likes y 564 descargas en el momento de la consulta; es un artefacto de nicho sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE
- Shard IQ4_NL: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE/resolve/main/Qwen4-35B-A3B-PLE-IQ4_NL.gguf
- Shard Q8_0: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE/resolve/main/Qwen4-35B-A3B-PLE-Q8_0.gguf
- Manifiesto de emparejamiento: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE/blob/main/PLE_PAIRING_MANIFEST.json
- Manifiesto de auditoría de evaluación: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE/blob/main/EVAL_AUDIT_MANIFEST.json
- Sumas SHA-256: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE/blob/main/SHA256SUMS.txt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Trunk compatible Jumping-Omni: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Trunk compatible Web: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Trunk compatible Prompt-Omni: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Trunk compatible RP: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
