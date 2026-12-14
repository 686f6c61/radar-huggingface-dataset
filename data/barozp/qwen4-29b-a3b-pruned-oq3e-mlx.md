# barozp/Qwen4-29B-A3B-Pruned-oQ3e-MLX

## Resumen

Qwen4-29B-A3B-Pruned-oQ3e-MLX es una compilación cuantizada y podada del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario barozp. Se trata de una versión en formato MLX de 3 bits (denominada oQ3e) en la que se han eliminado expertos enrutados de la arquitectura MoE, reduciéndolos de 256 a 205 por capa, con el objetivo de que el modelo quepa y funcione en un Mac Apple Silicon con 24 GB de memoria unificada. El resultado es un backbone de 13,85 GB frente a los 16,66 GB del modelo fuente sin podar.

La relevancia de esta ficha radica en que demuestra una técnica práctica de compresión agresiva (poda de expertos más cuantización de 3 bits) para llevar un modelo MoE de gran tamaño a hardware de consumo. El autor documenta con rigor las métricas de degradación (KLD de 0,1505 frente a 0,0709 del fuente) y el rendimiento en MMLU-Pro (74,13, un 93,45% del original), lo que permite evaluar el compromiso calidad-tamaño con datos concretos.

El modelo conserva la pipeline image-text-to-text del original, lo que sugiere capacidades multimodales, y mantiene la licencia Apache 2.0. Está pensado específicamente para el runtime oMLX con la función SSD N-gram Offload, que permite mapear desde SSD una tabla de n-gramas de 12,8 GB, dejando solo el backbone residente en memoria (unos 15,5 GB estimados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), poda de expertos enrutados de 256 a 205 por capa |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; el nombre indica 29B pero no se confirma) |
| Parametros activos | No disponible (el nombre indica A3B, ~3B activos, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (oQ3e / oMLX); tensores no-expertos en mezcla de 5, 6 y 8 bits; tabla n-grama en 4 bits grupo 32 |
| Idiomas soportados | No disponibles oficialmente; el autor prueba ingles, turco y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); hermanos en GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados por capa y un total de 35B parametros (aproximadamente 3B activos por token, segun la nomenclatura A3B). Esta compilacion no reentrena ni recuantiza: parte de mlx-community/Qwen4-35B-A3B-oQ3e-mtp y aplica una poda de expertos, cortando de 256 a 205 expertos enrutados por capa. De los 3.184 tensores del repositorio, 400 (expertos y router) se han rebanado a lo largo del eje de expertos y 2.784 se copian sin cambios, siendo byte-identicos al fuente.

La innovacion tecnica principal es la combinacion de poda de expertos con cuantizacion de 3 bits y el uso de la cabeza MTP (multi-token prediction) para decodificacion especulativa en oMLX Lightning MTP, que segun el autor aporta un factor de velocidad de 1,12 a 1,28x a profundidad fija 1 con salida greedy identica. Ademas, el runtime oMLX emplea SSD N-gram Offload (qwen4_ple_ssd_offload) para mapear desde disco una tabla de n-gramas de 12,8 GB, reduciendo la memoria residente a unos 15,5 GB. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles, turco y codigo, segun las pruebas del autor en Mac.
- Capacidades multimodales (pipeline image-text-to-text heredado del modelo base).
- Razonamiento y conocimiento general medido en MMLU-Pro (74,13 sobre 3.000 items).
- Decodificacion especulativa mediante cabeza MTP para acelerar la generacion.
- Compatibilidad con el ecosistema MLX y el runtime oMLX.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues adicionales no documentadas.

## Casos de uso

- Inferencia local en Mac de 24 GB: el modelo esta disenado para ejecutarse en un Apple Silicon con 24 GB de memoria unificada usando oMLX 0.8.5 o superior, lo que permite tener un MoE de gran tamano en hardware de consumo sin GPU dedicada.
- Prototipado de aplicaciones multimodales: al heredar la pipeline image-text-to-text, sirve para experimentar con tareas de imagen y texto en local antes de desplegar en infraestructura mayor.
- Evaluacion de tecnicas de compresion: util como referencia practica para investigadores que estudien el impacto de la poda de expertos y la cuantizacion de 3 bits en la calidad del modelo.
- Generacion de codigo en local: el autor verifica la generacion de codigo en ingles, adecuado para asistentes de programacion en entornos sin conexion.
- Desarrollo de asistentes multilingues ligeros: con soporte verificado de ingles y turco, puede emplearse en aplicaciones de atencion al cliente o traduccion en local.
- Pruebas de decodificacion especulativa: la cabeza MTP integrada permite experimentar con aceleracion de inferencia en el runtime oMLX.
- Escenarios con presupuesto de memoria ajustado: cuando no es posible mantener el modelo sin podar (16,66 GB de backbone), esta version de 13,85 GB ofrece un compromiso documentado.

## Benchmarks y rendimiento

| Modelo | Backbone | KLD vs Q8_0 (menor mejor) | Top-1 agreement | MMLU-Pro (3.000 items) |
|---|---:|---:|---:|---:|
| ggml-org Q8_0 sin podar (referencia) | - | 0 | 100% | - |
| oQ3e sin podar, 256 expertos (fuente) | 16,66 GB | 0,0709 | 88,51% | no medido |
| Este repositorio (205 expertos, oQ3e) | 13,85 GB | 0,1505 | 84,66% | 74,13 |
| GGUF IQ2_XS 33B (llama.cpp) | 11,87 GB | 0,1179 | - | 75,70 |
| GGUF IQ2_XXS 31B (llama.cpp) | 10,41 GB | 0,1547 | - | 74,30 |
| Unsloth UD-IQ1_M GGUF (llama.cpp) | 10,83 GB | 0,1490 | - | 75,70 |
| AtomicChat AD-IQ2_XS GGUF (llama.cpp) | 12,71 GB | 0,1565 | - | 74,83 (no emparejado) |

El MMLU-Pro de este repositorio (74,13) equivale al 93,45% del modelo original (79,33), con intervalo del 95% [91,66, 95,24] y 5 respuestas invalidas. Las mediciones se realizaron en Colab CUDA descomprimiendo los pesos MLX a un esqueleto GGUF, no en Mac ni a traves de MLX. En una prueba en Mac con 100 items de MMLU-Pro, el modelo obtuvo 76/100 frente a 77/100 del harness de prueba, con coincidencia en la respuesta extraida en 86/100. El autor advierte que los tensores no-expertos del harness estan en Q8_0, mientras que el oQ3e real usa mezcla de 5, 6 y 8 bits, por lo que el error real difiere ligeramente.

## Requisitos de hardware

- Memoria residente estimada: unos 15,5 GB segun oMLX (frente a 28,93 GB del modelo completo).
- Backbone: 13,85 GB; tabla de n-gramas de 12,8 GB mapeada desde SSD.
- Hardware probado: Apple M5 Pro con 24 GB de memoria unificada.
- Runtime: oMLX 0.8.5 o superior con SSD N-gram Offload.
- No esta disenado para GPU NVIDIA ni CUDA; requiere el ecosistema MLX de Apple Silicon.
- Formatos hermanos en GGUF para llama.cpp disponibles en otros repositorios del mismo autor (205, 218 y 230 expertos).
- Latencia y throughput: factor de 1,12 a 1,28x con MTP a profundidad fija 1; no se detallan mas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (MLX, 205 expertos) | ~29B (no verificado) | no disponible | 74,13 | Apache 2.0 | MLX, 27,95 GB |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp (fuente) | 35B-A3B | no disponible | no medido | Apache 2.0 | MLX, mayor tamano |
| barozp/Qwen4-33B-A3B-Pruned-GGUF | ~33B | no disponible | 75,70 | Apache 2.0 | GGUF, 11,87 GB |
| barozp/Qwen4-31B-A3B-Pruned-GGUF | ~31B | no disponible | 74,30 | Apache 2.0 | GGUF, 10,41 GB |
| Unsloth UD-IQ1_M GGUF | 35B-A3B | no disponible | 75,70 | Apache 2.0 | GGUF, 10,83 GB |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos frente a modelos de otras familias.

## Limitaciones y advertencias

- La poda de expertos degrada la calidad: el KLD sube de 0,0709 a 0,1505 y el Top-1 agreement baja de 88,51% a 84,66%.
- El autor reconoce que no es la opcion mas cercana al original en su rango de tamano; el oQ3e sin podar es claramente mejor si hay memoria suficiente.
- Las mediciones de calidad se hicieron en Colab CUDA con un esqueleto GGUF, no en Mac ni a traves de MLX, por lo que el error real difiere.
- Dependencia estricta del runtime oMLX 0.8.5 o superior y de Apple Silicon; no funciona en CUDA.
- La tabla de n-gramas requiere mapeo desde SSD, lo que implica requisitos de almacenamiento y puede afectar la latencia.
- Idiomas oficialmente soportados no documentados; solo se verifica ingles, turco y codigo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos no documentados en la informacion disponible.
- El recuento de parametros del Hub no esta verificado; el nombre (29B-A3B) no debe tomarse como dato confirmado.
- Licencia Apache 2.0 permite uso comercial, pero al ser una modificacion de un modelo de terceros conviene verificar las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-oQ3e-MLX
- Modelo fuente MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version GGUF con los mismos 205 expertos: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Version GGUF con 218 expertos: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Version GGUF con 230 expertos: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Runtime oMLX: https://github.com/jundot/omlx
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUF de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
