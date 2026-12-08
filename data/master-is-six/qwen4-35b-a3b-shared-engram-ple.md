# master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE

## Resumen

Qwen4-35B-A3B-Shared-Engram-PLE es un repositorio de pesos GGUF publicado por el usuario master-is-six que contiene exclusivamente la tabla de embeddings dispersos por capa (per_layer_token_embd) del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. El autor denomina a esta tabla "Engram" o "PLE" (per-layer embeddings) y la distribuye de forma separada para que pueda reutilizarse entre distintos trunks GGUF derivados del mismo modelo base.

La relevancia de este repositorio es puramente practica para el despliegue: en lugar de incluir la tabla de embeddings de 20.480 millones de parametros en cada cuantizacion del modelo completo, se ofrece como un shard independiente que llama.cpp puede cargar mediante el flag --ple. Esto permite descargar una sola vez los 10,73 GiB (IQ4_NL) o 20,27 GiB (Q8_0) de la tabla y reutilizarlos con multiples variantes del trunk, ahorrando entre 10 y 20 GiB por modelo en configuraciones con varios modelos derivados del mismo base.

No se trata de un modelo entrenado de forma independiente, sino de un artefacto de empaquetado de pesos: la tabla se mantiene congelada y bit-identica (verificada por SHA-256) respecto al modelo original de Qwen, por lo que no incorpora ninguna capacidad nueva. Su utilidad depende de que el usuario disponga de un trunk compatible que declare la relacion base_model con Qwen/Qwen4-35B-A3B y que haya sido exportado sin la tabla PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tabla de embeddings dispersos por capa (per_layer_token_embd) |
| Parametros totales | 20.480.458.752 (solo la tabla PLE incluida en este repo); el modelo base completo declara 35B-A3B |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa -c 32768) |
| Tipos de cuantizacion | IQ4_NL (10,73 GiB) y Q8_0 (20,27 GiB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El artefacto distribuido aqui no es un modelo entrenado de forma autonoma, sino un shard de pesos extraido del modelo base Qwen/Qwen4-35B-A3B. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) que declara 35.000 millones de parametros totales y 3.000 millones activos por token. La tabla per_layer_token_embd representa 20.480 millones de parametros y es la componente de mayor tamano del modelo; segun la model card, permanece 100% congelada y bit-identica (verificada por SHA-256) respecto al modelo original de Qwen y respecto al resto de la linea post-entrenada del autor.

La innovacion tecnica del repositorio es el empaquetado: separar la tabla PLE del resto de pesos permite que llama.cpp la cargue mediante el flag --ple (o --shard) como un shard externo, de modo que un mismo fichero sirva para multiples trunks que compartan la misma tabla. No hay informacion sobre el dataset de entrenamiento, el numero de tokens procesados ni sobre procesos de RLHF o DPO en la informacion proporcionada; esos datos corresponderian al modelo base Qwen4-35B-A3B, no a este repositorio.

## Capacidades

- Generacion de texto: heredada del modelo base Qwen4-35B-A3B a traves del trunk con el que se combine; este repositorio por si solo no genera texto.
- Razonamiento y codigo: capacidades del modelo base, no verificables en este artefacto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el modelo base declara ingles y chino; no se documentan otros idiomas.
- Capacidad especial: carga como shard externo (--ple) en llama.cpp, reutilizable entre distintos trunks sin duplicar los 10-20 GiB de la tabla.
- Compatibilidad: los pesos estan pensados para combinarse con trunks *-NoPLE-*.gguf del mismo autor (Jumping-Omni, Web-Qwen4) o con cualquier PLE de Qwen4-35B-A3B compatible.

## Casos de uso

- Despliegue multi-modelo en una sola maquina: descargar una unica vez el shard PLE IQ4_NL (10,73 GiB) y reutilizarlo con varios trunks NoPLE (Jumping-Omni, Web-Qwen4) mediante --ple, ahorrando entre 10 y 20 GiB de almacenamiento por cada modelo adicional.
- Inferencia en GPU de 8-16 GB con 32 GB de RAM: la model card documenta un ejemplo con un portatil de 8 GB de VRAM y 32 GB de RAM que mantiene la tabla Engram en RAM o en NVMe SSD y los expertos MoE en RAM, usando -ot per_layer_token_embd=CPU y -ot 'ffn_.*_exps=CPU'.
- Servidor de desarrollo con llama-server: lanzar el servidor con --ple apuntando al shard compartido y -ngl 99 para descargar las capas densas a GPU, manteniendo la tabla en CPU; util para prototipado rapido de aplicaciones sobre el modelo base.
- Evaluacion comparativa de variantes post-entrenadas: al compartir la misma tabla congelada, distintos trunks pueden evaluarse sobre una base de embeddings identica, lo que aisla el efecto del post-entrenamiento en las comparaciones.
- Entornos con almacenamiento limitado: en maquinas con SSD pequenas o cuotas de disco ajustadas, separar la tabla permite mantener un solo ejemplar de los pesos de embeddings y rotar los trunks segun la tarea.
- Reutilizacion de shards ya descargados: si el usuario ya dispone de un shard PLE de Qwen4-35B-A3B procedente de otra fuente, la model card indica que puede reutilizarse directamente via --ple sin volver a descargar el de este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el shard PLE ocupa 10,73 GiB (IQ4_NL) o 20,27 GiB (Q8_0) y puede mantenerse en RAM o en SSD en lugar de en VRAM.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona escenarios con GPU de 8 GB y de 16 GB de VRAM.
- Cabe en GPU consumer: si, segun la model card, en configuraciones de 8-16 GB de VRAM combinadas con 32 GB de RAM, manteniendo la tabla PLE y los expertos MoE en CPU/RAM.
- Opciones de despliegue: llama.cpp (llama-server) con los flags --ple, -ngl, -ot, -fa, -ctk/-ctv y -c; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento: repo de 33,3 GB; el shard IQ4_NL es la opcion de carga mas rapida segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Shared-Engram-PLE (este repo) | 20,48B en la tabla PLE (base 35B-A3B) | no disponible | Apache 2.0 | GGUF | Solo tabla PLE, reutilizable via --ple |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos | no disponible | Apache 2.0 | safetensors (relacion quantized) | Modelo completo original de Qwen |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B-A3B | no disponible | Apache 2.0 | GGUF | Trunk NoPLE compatible (17,87-19,96 GiB) |
| Web-Qwen4-35B-A3B-Uncensored-GGUF | 35B-A3B | no disponible | Apache 2.0 | GGUF | Trunk NoPLE compatible (17,67-19,96 GiB) |

## Limitaciones y advertencias

- Este repositorio no es un modelo funcional por si solo: contiene unicamente la tabla de embeddings y requiere un trunk compatible para generar texto.
- La tabla se declara congelada y bit-identica al modelo base, por lo que no incorpora ninguna mejora de capacidades ni de alineacion.
- Idiomas documentados limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; dependen del trunk y del modelo base con el que se combine.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los trunks derivados antes de un despliegue en produccion.
- El flag --ple y los ejemplos de lanzamiento dependen de una version de llama.cpp que soporte shards PLE; versiones anteriores pueden no reconocer el flag.
- El autor advierte de una diferencia de ~67 KB en las cabeceras GGUF respecto a otra copia (Strata) por metadatos estandar de llama.cpp; los datos de los tensores son identicos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Trunk compatible Jumping-Omni: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Trunk compatible Web-Qwen4: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Trunk anunciado (en exportacion): https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Checksums SHA-256: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE/blob/main/SHA256SUMS.txt
- Descarga directa IQ4_NL: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE/resolve/main/Qwen4-35B-A3B-PLE-IQ4_NL.gguf
- Descarga directa Q8_0: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE/resolve/main/Qwen4-35B-A3B-PLE-Q8_0.gguf
