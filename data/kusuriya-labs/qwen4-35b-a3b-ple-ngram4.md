# kusuriya-labs/Qwen4-35B-A3B-PLE-Ngram4

## Resumen

Qwen4-35B-A3B-PLE-Ngram4 es un artefacto de cuantizacion publicado por kusuriya-labs que contiene exclusivamente las tablas de embedding PLE (Per-Layer Embedding) de tipo N-gram del modelo Qwen/Qwen4-35B-A3B, cuantizadas a 4 bits mediante cuantizacion Lloyd-Max con escalas FP16 por fila. No es un modelo autonomo: se trata de un complemento que debe colocarse en el directorio de un modelo base ya cuantizado (como kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw) para poder ejecutarse con el runtime shelf.

El artefacto cubre una unica capa (layer 1, `ple_layer_ids: [2]`) con 16 cabezas (8 de 2-gram y 8 de 3-gram), 160.003.086 filas totales de dimension 128 y un total de 10.560.208.668 bytes (aproximadamente 9,83 GiB) repartidos en 16 shards safetensors. Su relevancia radica en que reduce el peso de las tablas de embedding N-gram del modelo base, que de otro modo dominarian el consumo de memoria y almacenamiento en despliegues cuantizados.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su model card anuncia que sera consolidado en el repositorio kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8 (revision `ple-ngram4`) y eliminado despues del 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tablas de embedding PLE N-gram (no es un modelo completo; artefacto de cuantizacion) |
| Parametros totales | 160.003.086 filas x 128 dimensiones (16 cabezas, 1 capa); no disponible en parametros de modelo completo |
| Parametros activos | no disponible (no es MoE por si mismo; el modelo base Qwen4-35B-A3B es MoE segun su nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit Lloyd-Max con escala FP16 por fila (codec `lloyd-row-f16`); formato `ngram-q` version 1, perfil `ngram4` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards `table_0000.safetensors` a `table_0015.safetensors`) + `ngram_manifest.json` + `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El artefacto no entrena ningun modelo: es el resultado de cuantizar las tablas PLE (Per-Layer Embedding) de tipo N-gram del modelo Qwen/Qwen4-35B-A3B (revision original `849378c`). Las tablas originales en BF16 se transforman a un formato propio denominado `ngram-q` version 1, con perfil `ngram4`, que empaqueta cada fila de 128 dimensiones en 64 bytes (4 bits por valor) mas 2 bytes de escala FP16 por fila. La cuantizacion emplea codecs Lloyd-Max por fila, lo que permite reconstruir aproximaciones de los embeddings con un error relativo L2 medio de 0,0911 (minimo 0,0905, maximo 0,0915) medido sobre 1.024 filas muestreadas por cabeza.

La estructura concreta es una capa (`ple_layer_ids: [2]`) con 16 cabezas: 8 cabezas de 2-gram y 8 cabezas de 3-gram, cada una con `dim = 128`. El total de filas es 160.003.086 y el peso en disco de los 16 shards asciende a 10.560.208.668 bytes (unos 9,83 GiB). El runtime compatible es shelf (version con soporte Ngram4 PLE), que expone una herramienta de verificacion fail-closed (`ngram_quantize.py verify` / `shelf_ngram_verify_bundle`) que ha pasado en las 16 tablas.

## Capacidades

- No es un modelo de inferencia autonomo: no genera texto, codigo ni realiza razonamiento por si mismo.
- Proporciona las tablas de embedding N-gram cuantizadas necesarias para que el modelo base Qwen4-35B-A3B (en su variante cuantizada) funcione correctamente bajo el runtime shelf.
- Soporta verificacion criptografica de integridad mediante `SHA256SUMS.txt` y verificacion estructural C++ fail-closed.
- Compatible con el formato `ngram-q` version 1 y el codec `lloyd-row-f16`.
- No dispone de tool calling, agentes, capacidades multilingues declaradas ni modos especiales (thinking, vision, audio), ya que esas capacidades residen en el modelo base, no en este artefacto.

## Casos de uso

- Despliegue de Qwen4-35B-A3B cuantizado en produccion: el artefacto se coloca en el directorio del modelo base (por ejemplo `kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw`) para que shelf cargue las tablas PLE N-gram en 4 bits y reduzca el peso total del despliegue en aproximadamente 9,83 GiB frente a las tablas BF16 originales.
- Inferencia en servidores con VRAM limitada: al reducir las tablas PLE a 4 bits, se libera memoria para aumentar el contexto o el tamano de lote en GPUs de gama alta (A100, H100) o en configuraciones multi-GPU.
- Pipelines de evaluacion reproducibles: el manifiesto `ngram_manifest.json` junto con `SHA256SUMS.txt` permite verificar que las tablas cargadas coinciden exactamente con las publicadas, algo util en entornos de CI/CD que validan artefactos antes de servir el modelo.
- Investigacion sobre cuantizacion de embeddings N-gram: el formato `ngram-q` y el codec `lloyd-row-f16` sirven como referencia para estudiar el impacto de la cuantizacion a 4 bits en tablas de embedding de gran cardinalidad (160 millones de filas).
- Optimizacion de almacenamiento en clusters de inferencia: al residir en 16 shards safetensors de 10,6 GB totales, el artefacto se puede distribuir por nodos y cargar bajo demanda con shelf.
- Validacion de integridad en entornos regulados: la verificacion fail-closed C++ (`shelf_ngram_verify_bundle`) y la comprobacion SHA-256 permiten auditar que las tablas desplegadas no han sido alteradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion: error relativo L2 medio de 0,0911 (min 0,0905, max 0,0915) sobre 1.024 filas muestreadas por cabeza, y resultado PASS en la verificacion C++ fail-closed de las 16 tablas. El rendimiento E2E (calidad y velocidad de inferencia) debe consultarse en la documentacion del modelo base cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el artefacto ocupa aproximadamente 9,83 GiB en disco y debe sumarse al peso del modelo base cuantizado con el que se combine.
- GPU recomendadas: no disponible en la informacion proporcionada; depende del modelo base Qwen4-35B-A3B cuantizado.
- Cabe en consumer GPU: no disponible; el requisito depende del modelo base y de la cuantizacion total del despliegue.
- Opciones de despliegue: runtime shelf (con soporte Ngram4 PLE). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Almacenamiento: se recomienda explicitamente NVMe SSD u otro almacenamiento de alta velocidad, no HDD, debido al patron de lecturas aleatorias intensivo durante la inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kusuriya-labs/Qwen4-35B-A3B-PLE-Ngram4 | Artefacto de tablas PLE N-gram cuantizadas a 4 bits | 160.003.086 filas x 128 dim, ~9,83 GiB | no disponible | Apache 2.0 | Hugging Face (repo con 0 descargas, migracion anunciada) |
| kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw | Modelo base cuantizado (4 bpw) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8 | Repositorio unificado con revision `ple-ngram4` | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base original | MoE (35B totales, 3B activos segun nomenclatura) | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas; la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- El artefacto no puede ejecutarse de forma autonoma; requiere un modelo base cuantizado compatible (por ejemplo kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw) y el runtime shelf.
- La cuantizacion a 4 bits introduce un error relativo L2 de aproximadamente 0,0911 en las tablas PLE, lo que puede afectar ligeramente la calidad de las representaciones N-gram respecto a las tablas BF16 originales.
- El repositorio sera consolidado en kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8 (revision `ple-ngram4`) y eliminado despues del 31 de diciembre de 2026; las descargas nuevas deben realizarse desde el repositorio unificado.
- Se recomienda almacenamiento NVMe SSD; el uso sobre HDD degrada el rendimiento por lecturas aleatorias.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el fichero LICENSE incluido y las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- No se declaran idiomas soportados ni sesgos conocidos en la informacion disponible.
- No hay datos publicados de benchmarks E2E, latencia ni throughput para este artefacto; deben validarse en el despliegue concreto.
- El repositorio presenta 0 descargas y 0 likes, por lo que no existe evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-PLE-Ngram4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio unificado (revision `ple-ngram4`): https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8/tree/ple-ngram4
- Modelo base cuantizado recomendado: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- Especificacion del formato de cuantizacion N-gram: https://github.com/kusuriya-labs/shelf/blob/main/docs/developer/ngram_quantization.md
