# eelgaev/Qwen4-35B-A3B-MTP-1207-NVFP4

## Resumen

Qwen4-35B-A3B-MTP-1207-NVFP4 es una versión cuantizada de la cabeza de predicción multi-token (MTP, *multi-token prediction*) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario eelgaev. No es un modelo completo, sino únicamente el módulo MTP que se emplea como *draft model* en decodificación especulativa: el modelo objetivo (trunk) sigue siendo el Qwen4-35B-A3B completo, y esta cabeza propone tokens candidatos que el modelo principal verifica.

La aportación concreta de este repositorio es que los 256 expertos enrutados de la cabeza MTP están cuantizados en NVFP4 (4 bits en pesos, 16 bits en activaciones, formato ModelOpt), mientras que el resto de tensores —atención, experto compartido, router, mixers de hiperconexión, `fc_embedding`/`fc_hidden` y normalizaciones— permanecen en BF16 tal como los distribuye Qwen. El resultado es un checkpoint de 0,56 GB frente a los 1,72 GB de la versión BF16 equivalente, con una reducción de memoria de aproximadamente 1,1 GB y una velocidad prácticamente idéntica.

Es relevante porque Qwen actualizó los pesos de la cabeza MTP el 7 de diciembre de 2026 y la versión anterior colapsaba tras unos tres tokens de borrador; la nueva mantiene la aceptación mucho más lejos. Este repo permite incorporar la cabeza actualizada a checkpoints del modelo que ya se tengan descargados, sin volver a bajar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (multi-token prediction) de un transformer MoE; 256 expertos enrutados en la cabeza |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card (el ejemplo de despliegue usa `--ctx-size 131072`, 128K, para el modelo objetivo) |
| Tipos de cuantizacion | NVFP4 (W4A16) en los 256 expertos enrutados; BF16 en el resto de tensores |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout NVIDIA ModelOpt NVFP4: `.weight` U8 con dos códigos E2M1 por byte, `.weight_scale` F8_E4M3 cada 16 elementos, `.weight_scale_2` F32 por tensor) |

## Arquitectura y entrenamiento

El repositorio contiene únicamente la cabeza MTP de Qwen4-35B-A3B, correspondiente al commit de Qwen "Update MTP weights (1207)" del 7 de diciembre de 2026. La cabeza está formada por una capa (`mtp.layers.0`) con 256 expertos enrutados que Qwen distribuye fusionados en `mlp.experts.gate_up_proj` / `down_proj`; aquí se han separado en `mtp.layers.0.mlp.experts.{0..255}.{gate,up,down}_proj`. El resto de componentes —atención q/k/v/o y el indexer, el experto compartido y su gate, el router, los mixers de hiperconexión, `fc_embedding`/`fc_hidden` y las normalizaciones— se conservan en BF16 byte a byte.

La cuantización se realizó con la herramienta `legion st mtp-nvfp4` (Legion PR #526) sobre los ficheros del repo BF16 `eelgaev/Qwen4-35B-A3B-MTP-1207` (`model.safetensors`, sha256 `bd766cde5271c89ee08cee9a9b16545ccbb0dbee91bbef37283e90db41ec4e57`). El proceso es determinista: la misma entrada produce los mismos bytes. Se aplica la receta estándar NVFP4 sin datos de calibración ni búsqueda tipo GPTQ/AWQ: `weight_scale_2 = amax / (6 * 448)` por proyección de experto (gate y up comparten escala para poder ejecutarse como una sola matmul; down tiene la suya), escala E4M3 por cada 16 elementos y código E2M1 por elemento, ambos con redondeo al par más cercano y saturación. Las activaciones no se calibran, por lo que no existe `input_scale`; `config.json` declara los expertos como `W4A16_NVFP4`.

No se dispone de información sobre los datos de entrenamiento de la cabeza MTP original (número de tokens, composición del dataset, si hubo RLHF o DPO). La innovación técnica destacable es el propio esquema MTP como draft model para decodificación especulativa, con verificación de cada token propuesto por el modelo objetivo.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa: la cabeza MTP propone varios tokens por paso que el modelo objetivo verifica.
- Aceptación profunda con la cabeza actualizada (1207): según el autor, la cabeza anterior "colapsa" tras unos tres tokens de borrador, mientras que esta mantiene aceptación mucho más lejos.
- Compatibilidad con decodificación especulativa de ancho fijo (`--spec-fixed --spec-k 3 --spec-p-min 0`), que produce texto de salida idéntico byte a byte al de la cabeza BF16.
- Soporte de vocabulario de borrador configurable (`--spec-draft-vocab-list builtin`, `--spec-draft-vocab-conv on`) y de cadenas de borrador con parada (`--spec-chain-stop on`).
- No es un modelo de chat ni de generación autónoma: no tiene capacidades propias de razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá de las que herede el modelo objetivo con el que se empareje.
- No se mencionan modos de pensamiento ni etiquetas think en la información disponible.

## Casos de uso

- Aceleración de inferencia de Qwen4-35B-A3B en un DGX Spark: la cabeza se usa como `--spec-draft` junto al modelo objetivo para aumentar los tokens por segundo en decodificación, con una memoria total cargada de 26,01 GiB (Q5_K_M) o 22,71 GiB (NVFP4) frente a 27,09 GiB y 23,79 GiB con la cabeza BF16.
- Actualización de checkpoints existentes sin redistribuir el modelo completo: si ya se tiene un Qwen4-35B-A3B (por ejemplo, `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` Q5_K_M o `RadixArk/Qwen4-35B-A3B-NVFP4`) con la primera cabeza MTP, este repo aporta la cabeza actualizada (1207) en 0,56 GB en lugar de descargar de nuevo el modelo.
- Despliegue en entornos con memoria unificada limitada (GB10 de 128 GB): la reducción de ~1,1 GB de pesos permite mantener el mismo rendimiento con más margen para caché KV o mayor contexto (el ejemplo de CLI usa 131072 tokens).
- Servidores multi-usuario con Legion: el benchmark del autor muestra 143,5 tok/s (4 usuarios) y 266,1 tok/s (16 usuarios) en Q5_K_M con esta cabeza, frente a 140,2 y 259,3 con la BF16, y 139,6 / 313,4 frente a 142,8 / 304,1 en NVFP4.
- Pipelines de generación estructurada y JSON: la cabeza mantiene la aceptación en prompts de tipo "count / JSON" (190,5 / 129,6 tok/s en Q5_K_M), adecuada para extracción de datos estructurados con decodificación especulativa.
- Verificación determinista de salida: en casos donde se exige reproducibilidad byte a byte, la combinación de ancho de borrador fijo y verificación por el modelo objetivo garantiza texto idéntico al de la cabeza BF16 a igual velocidad.

## Benchmarks y rendimiento

Datos medidos por el autor con Legion en un NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), decodificación en tok/s, 1 usuario salvo indicación, mediana de dos servidores por fila, misma sesión, temperatura 0, 256 tokens por prompt y 384 por chat:

| Modelo objetivo | Cabeza MTP | count / JSON | LRU / IPv4 | cache / story | 3 chats | 4 / 16 usuarios | Pesos cargados |
|--|--|--|--|--|--|--|--:|
| Q5_K_M GGUF | BF16 | 187,4 / 133,4 | 101,2 / 129,3 | 82,5 / 66,1 | 83,2 / 108,7 / 92,2 | 140,2 / 259,3 | 27,09 GiB |
| Q5_K_M GGUF | NVFP4 (este) | 190,5 / 129,6 | 100,3 / 128,9 | 83,6 / 71,1 | 81,7 / 109,6 / 87,3 | 143,5 / 266,1 | 26,01 GiB |
| RadixArk NVFP4 | BF16 | 200,4 / 114,1 | 101,5 / 116,1 | 71,1 / 51,7 | 71,3 / 102,7 / 79,3 | 142,8 / 304,1 | 23,79 GiB |
| RadixArk NVFP4 | NVFP4 (este) | 198,9 / 111,8 | 94,3 / 111,2 | 68,7 / 52,2 | 69,6 / 107,3 / 81,2 | 139,6 / 313,4 | 22,71 GiB |

Resumen de las nueve pruebas de un usuario: 1,000x (Q5_K_M) y 0,986x (NVFP4) respecto a la velocidad de la cabeza BF16. El prefill no cambia (8K: 3.149 vs 3.137 tok/s en Q5_K_M; 4.124 vs 4.126 en NVFP4). La aceptación por posición de borrador queda a pocos puntos de la BF16. Como referencia, la primera cabeza del modelo objetivo con los mismos flags obtiene count 94,7 / JSON 80,4 sobre RadixArk NVFP4.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para la cabeza: 0,56 GB en NVFP4 (frente a 1,72 GB en BF16); la reducción total de pesos cargados en el servidor es de ~1,08 GB (Q5_K_M: 27,09 → 26,01 GiB; NVFP4: 23,79 → 22,71 GiB).
- Hardware medido: un NVIDIA DGX Spark (GB10, 128 GB de memoria unificada).
- GPU recomendadas: no disponible en la información proporcionada; el motor Legion se invoca con `--device cuda`.
- Cabe en GPU de consumo: no disponible; no se han publicado mediciones en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: Legion (`legion serve --spec mtp --spec-draft <este repo>`), con soporte de directorio safetensors como borrador desde Legion PR #520. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 198,9–190,5 tok/s en count/JSON de un usuario según objetivo; prefill 8K de ~3.137–4.126 tok/s; 139,6–143,5 tok/s con 4 usuarios y 266,1–313,4 tok/s con 16 usuarios.
- Advertencia de motor: los motores que exigen `input_scale` para capas MoE NVFP4 pueden no cargar esta cabeza; en ese caso debe usarse el repo BF16.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Cuantización | Licencia | Rendimiento (count / JSON, RadixArk NVFP4) |
|--|--|--|--|--|--|
| eelgaev/Qwen4-35B-A3B-MTP-1207-NVFP4 (este) | Cabeza MTP | 0,56 GB | NVFP4 en expertos, BF16 en el resto | Apache 2.0 | 198,9 / 111,8 tok/s |
| eelgaev/Qwen4-35B-A3B-MTP-1207 | Cabeza MTP | 1,72 GB | BF16 | Apache 2.0 | 200,4 / 114,1 tok/s |
| Cabeza MTP original de Qwen4-35B-A3B (anterior a 1207) | Cabeza MTP | No disponible | BF16 (según checkpoints del trunk) | Apache 2.0 | 94,7 / 80,4 tok/s |

La diferencia clave frente a la BF16 es la memoria (0,56 GB frente a 1,72 GB) con velocidad equivalente (0,986x–1,000x). Frente a la cabeza original, la actualización 1207 prácticamente duplica el throughput en los mismos prompts.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como borrador emparejado a un modelo objetivo Qwen4-35B-A3B; no genera texto por sí solo en un pipeline estándar.
- Los motores que requieren `input_scale` en capas MoE NVFP4 pueden no cargar esta cabeza; usar la versión BF16 en ese caso.
- Las activaciones no están calibradas, por lo que no hay `input_scale`; la cuantización es de pesos únicamente (W4A16).
- La cuantización no usa datos de calibración ni búsqueda tipo GPTQ/AWQ, lo que puede afectar a la calidad en dominios alejados de la distribución de los pesos originales.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) ni comparativas con otras cabezas MTP; los únicos datos son de rendimiento en Legion.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- Los benchmarks proceden de un único entorno (DGX Spark, GB10) y un único motor (Legion); no hay mediciones en otras GPU ni en otros motores.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen4-35B-A3B.
- Idiomas soportados no disponibles; las capacidades multilingües dependerán del modelo objetivo.
- No se han documentado sesgos específicos de esta cabeza MTP.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eelgaev/Qwen4-35B-A3B-MTP-1207-NVFP4
- Repo BF16 equivalente: https://huggingface.co/eelgaev/Qwen4-35B-A3B-MTP-1207
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Legion: https://github.com/eelgaev/Legion
- Legion PR #520 (soporte de directorio safetensors como borrador): https://github.com/eelgaev/Legion/pull/520
- Legion PR #526 (conversor `legion st mtp-nvfp4`): https://github.com/eelgaev/Legion/pull/526
- Modelo objetivo Q5_K_M: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo objetivo NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
