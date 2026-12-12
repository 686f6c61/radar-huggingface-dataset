# augen6/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16 es un artefacto de cuantizacion publicado por el usuario augen6 (repo `augen6`, con referencias cruzadas a `shinmegamiboson` en la model card) sobre el modelo base Qwen/Qwen4-35B-A3B. No es un modelo generativo completo: es la tabla de embeddings n-gram de Layer-1 del modelo base, extraida en precision BF16 sin comprimir, con 160.003.584 filas de 128 dimensiones, lo que suma 20,48 mil millones de parametros y 40,96 GB. Se distribuye en 8 shards binarios contiguos de 5,12 GB cada uno, con diferencia absoluta maxima de 0,0 respecto al checkpoint original.

El objetivo del repositorio es actuar como tabla compartida en disco (zero-GPU-RAM) para el runtime LookAtMyQuant (version >= 0.6.2), que soporta Apple Silicon mediante MLX y NVIDIA mediante CUDA. En lugar de duplicar esos 41 GB en cada checkpoint derivado, los checkpoints `-FullTable` referencian este repositorio y el runtime lee por token solo las filas n-gram activas (unos 2 KB) mediante `os.pread` paralelo desde SSD, sin consumir memoria adicional de GPU ni memoria unificada.

Es relevante para quien quiera ejecutar variantes cuantizadas de Qwen4-35B-A3B con el runtime LookAtMyQuant manteniendo la tabla n-gram exacta del modelo original, pero no sirve por si solo para generar texto: requiere un checkpoint compacto asociado y la libreria `lookatmyquant`. La model card no documenta la licencia, el contexto ni los idiomas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings n-gram (Layer-1) del modelo base Qwen4-35B-A3B; el modelo base es MoE segun los tags |
| Parametros totales | 20,48 B en esta tabla (160.003.584 filas x 128 dimensiones); el total del modelo base no esta disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin comprimir (tabla completa); el runtime admite checkpoints compactos con `--full-table` |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | 8 shards binarios raw `bfloat16` (`ple_ngram_shard_00.bin` a `ple_ngram_shard_07.bin`) mas `ple_ngram_meta.json`; no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: extrae y publica la tabla de embeddings n-gram de Layer-1 del checkpoint Qwen/Qwen4-35B-A3B en formato binario plano. Cada shard contiene 20.000.448 filas de 256 bytes (128 dimensiones en bfloat16), es decir, 5.120.114.688 bytes por shard y 40.960.917.504 bytes en total. El autor afirma que la tabla es bit-exacta respecto a los 128 safetensors `ngram_embedding.shard_*.weight` del modelo original, con diferencia absoluta maxima de 0,0.

El diseno tecnico se apoya en un acceso indexado en tiempo constante: la fila `r` se resuelve al shard `r // rows_per_shard` y al offset `(r % rows_per_shard) * 256`, sin necesidad de fichero de indice. El runtime LookAtMyQuant lee solo las filas activas por token mediante `os.pread` paralelo desde SSD, lo que permite compartir una unica copia de 41 GB entre multiples checkpoints. No se documentan datos de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones de decodificacion del modelo base.

## Capacidades

- Generacion de texto: solo a traves de un checkpoint LookAtMyQuant compatible que referencie esta tabla; el repositorio por si solo no genera texto.
- Razonamiento y matematicas: la model card incluye un ejemplo de prompt aritmetico ("What is 17 times 23? Show the steps."), pero no se documentan resultados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a `en` segun los metadatos.
- Capacidades especiales: tabla n-gram compartida en disco con acceso por fila y sin consumo de VRAM adicional; soporte de Apple Silicon (MLX) y NVIDIA (CUDA).

## Casos de uso

- Ejecucion de checkpoints cuantizados de Qwen4-35B-A3B con LookAtMyQuant: permite lanzar variantes como `-LookAtMyQuant-14.0GB` o `-14.0GB-FullTable` referenciando esta tabla compartida, sin duplicar 41 GB por repositorio.
- Despliegue multi-modelo en un mismo host: varios checkpoints compactos pueden compartir una unica copia de la tabla n-gram en SSD, reduciendo el almacenamiento agregado de forma significativa.
- Inferencia en Apple Silicon con memoria unificada limitada: el runtime MLX lee las filas activas desde disco, de modo que la tabla no ocupa memoria unificada y el checkpoint compacto cabe en equipos con menos RAM.
- Inferencia en GPU NVIDIA con VRAM ajustada: el runtime CUDA mantiene la tabla fuera de la VRAM y solo transfiere las filas activas por token, lo que facilita ejecutar el modelo en tarjetas de gama alta consumer.
- Validacion y auditoria de cuantizaciones: al ser bit-exacta frente al checkpoint original, sirve como referencia para verificar que las variantes cuantizadas no degradan la tabla de embeddings.
- Investigacion sobre embeddings n-gram: permite analizar o reutilizar la tabla Layer-1 de Qwen4-35B-A3B de forma aislada, sin cargar el resto del modelo.
- Pipelines de evaluacion reproducibles: el acceso indexado en tiempo constante y la ausencia de indice facilitan montar la tabla en sistemas de ficheros compartidos para experimentos repetibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 40,96 GB para la tabla completa, distribuidos en 8 shards de 5,12 GB; se recomienda SSD por el acceso aleatorio mediante `os.pread`.
- VRAM adicional para la tabla: 0 MB segun el autor, tanto en GPU como en memoria unificada.
- VRAM total: depende del checkpoint compacto asociado (por ejemplo, el checkpoint de 14,0 GB citado en la model card); no se detalla el desglose.
- GPU recomendadas: no disponible de forma explicita; el runtime soporta Apple Silicon (MLX) y NVIDIA CUDA.
- Cabe en GPU consumer: no disponible; depende del checkpoint compacto y de la cuantizacion elegida.
- Opciones de despliegue: runtime LookAtMyQuant (`lookatmyquant >= 0.6.2`), con APIs `runtime_mlx` y `runtime_cuda`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| augen6/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16 | 20,48 B (solo tabla n-gram) | no disponible | no disponible | Shards binarios bf16 | Tabla compartida en disco, requiere runtime LookAtMyQuant |
| Qwen/Qwen4-35B-A3B (modelo base) | no disponible | no disponible | no disponible | safetensors | Checkpoint completo del que se extrae la tabla |
| shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB | no disponible | no disponible | no disponible | LookAtMyQuant | Checkpoint compacto que puede usar esta tabla con `--full-table` |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un checkpoint LookAtMyQuant compatible y la libreria `lookatmyquant >= 0.6.2` no produce texto.
- Licencia no declarada: no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Idiomas: los metadatos solo declaran `en`; el comportamiento en castellano no esta documentado.
- Dependencia de SSD: el rendimiento depende de la latencia de acceso aleatorio del almacenamiento; un HDD puede degradar gravemente el throughput.
- Sesgos y alucinaciones: no documentados en la informacion disponible; son los heredados del modelo base.
- Contexto: no se especifica la longitud de contexto soportada.
- Ecosistema reducido: solo hay soporte para MLX y CUDA a traves de LookAtMyQuant; no hay integracion con vLLM, llama.cpp, Ollama ni TGI.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-12), por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
- Checkpoint compacto citado: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Checkpoint FullTable citado: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable
