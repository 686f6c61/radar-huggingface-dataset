# blauerberg/GLM-5.3-Flash-Uncensored-IQ2_XXS-GGUF

## Resumen

GLM-5.3-Flash-Uncensored-IQ2_XXS-GGUF es una cuantizacion GGUF de 2 bits del modelo GLM-5.3-Flash en su variante abliterada (sin alineacion de seguridad), publicada por el usuario blauerberg. Se trata de una recuantizacion del archivo `Q8_0` de `orcarouter/GLM-5.3-Flash-Uncensored-GGUF` que replica tensor a tensor el esquema `UD-IQ2_XXS` de Unsloth, empleando la matriz de importancia (imatrix) de Unsloth calculada sobre el modelo original. El objetivo declarado es que el modelo quepa completamente en memoria en una unica NVIDIA DGX Spark (128 GB de memoria unificada) manteniendo vision y contexto largo.

El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE), con arquitectura `glm5-next`, 320.759.404.382 parametros totales y capacidad multimodal de tipo image-text-to-text. Incluye una capa MTP (multi-token prediction, `blk.45`) que llama.cpp puede aprovechar para decodificacion especulativa. El repositorio ocupa 103,0 GB e incluye pesos GGUF divididos en tres shards, un proyector multimodal (mmproj) en BF16 y los scripts de cuantizacion.

La relevancia de esta ficha radica en que documenta una receta concreta para ejecutar un MoE multimodal de gran tamano en hardware de memoria unificada, con mediciones de calidad frente al `UD-IQ2_XXS` original. Es importante senalar que el modelo ha perdido la mayor parte de su alineacion de seguridad y que los datos de evaluacion son limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm5-next`), multimodal image-text-to-text, con capa MTP (`blk.45`) |
| Parametros totales | 320.759.404.382 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona "long context" sin cifra) |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados gate/up; capa 11 en IQ2_S), IQ3_XXS (expertos down; capas 11, 12 y 44 en IQ4_XS), Q2_K/Q3_K (expertos de la capa MTP), Q5_K/Q6_K/Q8_0 (atencion y expertos compartidos), Q4_K (embedding y cabeza de salida), F32 (norms, router, KDA decay). Media de 2,54 bits por peso |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (3 shards, 97.117,84 MiB en total) + mmproj BF16 (1.164.010.176 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE) bajo el identificador `glm5-next`, con soporte de vision mediante un proyector multimodal separado (`mmproj`, tipo `glm5v`). El archivo conserva la capa MTP (`blk.45`), que llama.cpp utiliza para decodificacion especulativa cuando se arranca con `--spec-type draft-mtp`; sin esa opcion, la capa no se carga y se emiten avisos de "unused tensor". La cuantizacion sigue el esquema tensor a tensor de `UD-IQ2_XXS` de Unsloth, con la imatrix `imatrix_unsloth.gguf_file` calculada sobre el modelo original (no abliterado), que cubre todos los tensores cuantizados a tipos IQ; los 18 tensores sin entrada en la imatrix son la capa MTP, el embedding y la cabeza de salida, todos ellos K-quants.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La abliteracion (eliminacion de rechazos) proviene de orcarouter y se hereda sin cambios; no se documenta el metodo exacto empleado. Los metadatos de arquitectura de los archivos de orcarouter (`glm5next`) se reescribieron a los nombres que lee la rama mainline de llama.cpp (`glm5-next`, proyector `glm5v`, `clip.vision.swiglu_clamp`, limites de pixeles `clip.vision.image_min_pixels`/`image_max_pixels` de 16 × 784 y 8000 × 784 tomados del `processor_config.json` oficial), sin tocar los datos de los tensores. La plantilla de chat incrustada es la de `UD-IQ2_XXS` de Unsloth y por defecto usa el maximo esfuerzo de razonamiento; `llama-server` pasa el `reasoning_effort` de la peticion a la plantilla, y los valores `high` o `low` acortan el razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`: `high`, `low` o maximo por defecto).
- Capacidad multimodal de vision: entrada de imagen y texto (pipeline `image-text-to-text`), con proyector `mmproj` BF16 y limites de pixeles definidos en metadatos.
- Decodificacion especulativa mediante la capa MTP integrada (`--spec-type draft-mtp` en llama.cpp).
- Soporte de contexto largo (segun la model card, sin cifra concreta).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Modelo abliterado: responde a peticiones que el GLM-5.3-Flash original rechaza.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en una DGX Spark: el modelo esta dimensionado para residir completo en los aproximadamente 127,4 GB disponibles de memoria unificada de una DGX Spark, con vision y contexto largo, gracias a sus 97.117,84 MiB de pesos a 2,54 bits por peso.
- Analisis de documentos tecnicos con imagenes: al combinar el pipeline image-text-to-text con el proyector BF16, puede procesar capturas, diagramas o paginas escaneadas junto con texto en ingles o chino.
- Generacion de codigo asistida con baja latencia: la capa MTP permite decodificacion especulativa; en la prueba del autor con un prompt corto de codigo (221 tokens de salida, temperatura 0) se aceptaron 157 de 189 tokens redactados (83 %).
- Prototipado de asistentes conversacionales sin filtros de contenido: util en entornos de investigacion donde se necesita estudiar el comportamiento de un modelo sin alineacion de seguridad, siempre con una capa de moderacion propia si se expone a usuarios.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye los scripts de cuantizacion y las mediciones frente a `UD-IQ2_XXS`, lo que permite reproducir y comparar recetas de cuantizacion de 2 bits en MoE.
- Despliegue con llama.cpp en servidor: `llama-server` con `--jinja -ngl 999 --spec-type draft-mtp` ofrece una API compatible con endpoints y plantilla de chat con control de esfuerzo de razonamiento.
- Experimentos de investigacion sobre abliteracion y cuantizacion extrema: permite medir el impacto conjunto de la eliminacion de rechazos y la recuantizacion desde `Q8_0` a IQ2_XXS (divergencia KL de 0,039–0,055 por segmento de 64 posiciones y acuerdo top-1 del 89–97 % frente al archivo de Unsloth).

## Benchmarks y rendimiento

El autor publica mediciones de calidad de prediccion mediante teacher forcing en llama.cpp (commit `918fe468d`, `n_batch` 512, KV en F16) sobre 65.536 tokens de documentos tecnicos en japones y codigo fuente en Rust:

| Modelo | NLL medio | Perplejidad |
|---|---:|---:|
| Unsloth `UD-IQ2_XXS` (original) | 1,270040 | 3,561 |
| Este archivo (abliterado) | 1,273114 | 3,572 |

El NLL medio es un 0,24 % superior. Frente al archivo de Unsloth en 320 posiciones muestreadas, la divergencia KL media por segmento de 64 posiciones es de 0,039–0,055 y el acuerdo top-1 del 89–97 %. El autor advierte de que la diferencia incluye tanto la abliteracion como la recuantizacion desde `Q8_0`, y que no se midieron por separado. Tampoco se comparo ninguno de los dos archivos con precision completa ni con el `Q8_0` de orcarouter, por lo que estas cifras no son comparables con la tabla de orcarouter (que reporta para su `Q2_K` un +44,9 % de perplejidad y un 75,5 % de acuerdo top-1 frente a su `Q8_0`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 97.117,84 MiB de pesos (unos 97,1 GiB) mas el mmproj BF16 (1.164.010.176 bytes, unos 1,1 GiB); el autor estima que el `Q2_K` de orcarouter necesitaria unos 128,0 GB con buffers de trabajo antes de la cache KV, por encima de los aproximadamente 127,4 GB disponibles en una DGX Spark, motivo por el que esta recuantizacion es unos 15 GB mas pequena.
- GPU recomendadas: NVIDIA DGX Spark (128 GB de memoria unificada), objetivo declarado del autor. No se documentan pruebas en A100, H100 ni otras GPU.
- GPU de consumo: no disponible; el tamano de pesos (mas de 97 GiB) impide que quepa en GPU de consumo individuales.
- Opciones de despliegue: llama.cpp en rama mainline (probado en el commit `918fe468d`) con `llama-server` y `llama-mtmd-cli`; los archivos incluyen metadatos reescritos para que la rama mainline los lea.
- Latencia y throughput: no se publican cifras absolutas. Con MTP activado, en un prompt corto de codigo (221 tokens de salida, temperatura 0) se aceptaron 157 de 189 tokens redactados (83 %). Vision y MTP se probaron por separado, no de forma conjunta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (blauerberg) | 320.759.404.382 | no disponible | IQ2_XXS (2,54 bits/peso, 97.117,84 MiB) | MIT | Hugging Face, GGUF |
| `orcarouter/GLM-5.3-Flash-Uncensored-GGUF` (`Q8_0`) | 320.759.404.382 | no disponible | Q8_0 (modelo base de esta recuantizacion) | MIT | Hugging Face, GGUF |
| `unsloth/GLM-5.3-Flash-GGUF` (`UD-IQ2_XXS`) | 320.759.404.382 | no disponible | UD-IQ2_XXS (modelo original, no abliterado) | MIT | Hugging Face, GGUF |
| `orcarouter` `Q2_K` | 320.759.404.382 | no disponible | Q2_K (116,86 GB) | MIT | Hugging Face, GGUF |

Las tres variantes comparten parametros y licencia; difieren en el esquema de cuantizacion y en si el modelo esta abliterado. El archivo de este repositorio es el unico de la comparativa con metadatos reescritos para la rama mainline de llama.cpp y con la capa MTP aprovechable para decodificacion especulativa. No se dispone de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- El modelo ha perdido la mayor parte de su alineacion de seguridad y cumplira peticiones que el GLM-5.3-Flash original rechaza; el autor advierte de que no debe exponerse a usuarios finales sin una capa de moderacion propia y no acepta responsabilidad por uso indebido.
- La abliteracion proviene de orcarouter y se hereda sin cambios; conviene leer su disclaimer antes de usar el modelo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la cuantizacion a 2 bits y la abliteracion pueden incrementarlo.
- La evaluacion de calidad se limita a perplejidad y divergencia KL sobre documentos tecnicos en japones y codigo Rust, con 65.536 tokens; no hay benchmarks estandar ni evaluacion multilingue amplia.
- La diferencia de calidad frente al `UD-IQ2_XXS` original mezcla los efectos de la abliteracion y de la recuantizacion desde `Q8_0`, que no se midieron por separado.
- Idiomas soportados limitados a ingles y chino; el chino no aparece evaluado en las mediciones publicadas.
- Vision y decodificacion especulativa con MTP se probaron por separado, no de forma conjunta.
- Sin `--spec-type draft-mtp`, llama.cpp no carga la capa MTP y emite avisos de "unused tensor".
- El modelo requiere hardware con al menos unos 98 GiB de memoria para pesos y proyector; no cabe en GPU de consumo.
- Licencia MIT, sin restricciones documentadas para uso comercial, pero el uso responsable del modelo abliterado queda bajo criterio del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blauerberg/GLM-5.3-Flash-Uncensored-IQ2_XXS-GGUF
- Modelo base (recuantizado): https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-GGUF
- Modelo original de Unsloth (referencia de cuantizacion): https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
