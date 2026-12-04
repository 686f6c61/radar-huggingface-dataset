# cguldogan/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una conversion al formato MLX del modelo Qwen4-35B-A3B desarrollado por Qwen (Alibaba). Se trata de una cuantizacion de 8 bits en punto flotante afino (affine) con tamano de grupo 64, realizada por el usuario cguldogan mediante la libreria mlx-vlm, que aporta soporte para la arquitectura MoE de Qwen4 a traves del PR Neywa-Labs/mlx-vlm#2897. El modelo acepta tanto texto como imagenes como entrada (pipeline image-text-to-text), por lo que combina capacidades de vision y lenguaje.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35B parametros nominales en la nomenclatura del autor, aunque el recuento real de pesos en safetensors asciende a 55.964.637.075 parametros (unos 56B). La cuantizacion reduce el peso en disco a unos 60 GB, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada de 96 GB o mas. Esta pensado para desarrolladores que quieran probar el modelo en Mac sin depender de GPUs NVIDIA ni de infraestructura en la nube.

La relevancia de esta ficha radica en que es una de las primeras conversiones MLX publicas de Qwen4 con soporte de vision y de arquitectura MoE, lo que facilita la experimentacion local en el ecosistema Apple. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y el modelo activa por defecto un modo de razonamiento (thinking) que puede desactivarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE), segun el tag qwen4_moe; incluye codificador de vision |
| Parametros totales | 55.964.637.075 (recuento real en safetensors; el nombre comercial indica 35B-A3B) |
| Parametros activos | No disponible (el sufijo A3B sugiere 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine con group size 64 (8,56 bits por peso de media) en capas lineales del modelo de lenguaje, stacks de expertos, router MoE, embeddings, lm_head y tabla PLE de n-gramas; el codificador de vision, las normas y tensores pequenos permanecen en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), tal como indica el tag `qwen4_moe`. La conversion MLX preserva la estructura MoE, incluyendo el router y los stacks de expertos, que son cuantizados a 8 bits junto con el resto de capas lineales del modelo de lenguaje, los embeddings y el `lm_head`. El codificador de vision se mantiene en bf16, lo que sugiere que el modelo base integra un modulo de vision para tareas image-text-to-text.

Un elemento destacable es la presencia de una tabla PLE (probablemente "positional language embedding" o similar) de n-gramas de aproximadamente 22 GB, de la que solo se leen unas pocas filas por token. mlx-vlm ofrece una opcion experimental (`ple_storage`) que lee esa tabla desde disco mediante mmap en lugar de mantenerla en memoria. La conversion descarta la cabeza MTP (multi-token prediction), que es un artefacto separado de decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: el modelo piensa por defecto con `reasoning_effort="high"` y puede desactivarse con `enable_thinking=False` en la plantilla de chat.
- Comprension de imagenes: acepta entradas de imagen y texto y genera descripciones, respuestas sobre el contenido visual, etc.
- Razonamiento matematico basico: en la prueba de humo resuelve correctamente "17*23 = 391" y responde a preguntas de conocimiento general.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el modo thinking sugiere capacidad de razonamiento extendido.
- Capacidades multilingues: no disponible.
- Capacidad especial: modo thinking activable/desactivable; soporte de vision integrado.

## Casos de uso

- Asistente local en Mac para desarrollo: el modelo puede ejecutarse en un Apple Silicon con 96 GB o mas de memoria unificada, lo que permite tener un asistente de codigo y texto sin conexion a la nube. Es adecuado por su licencia Apache 2.0 y su integracion con mlx-vlm.
- Descripcion y analisis de imagenes en local: con el codificador de vision en bf16, se puede usar para generar descripciones de fotografias, diagramas o capturas de pantalla. En la prueba de humo describe correctamente un dibujo de lineas con circulos.
- Prototipado de pipelines multimodales: util para investigadores que quieran validar tecnicas de razonamiento visual antes de pasar a produccion en GPU, ya que reproduce el comportamiento del modelo base en un entorno Apple.
- Educacion y demostraciones: el modo thinking permite mostrar el razonamiento paso a paso en entornos docentes, con la posibilidad de desactivarlo para respuestas directas.
- Evaluacion de cuantizacion: sirve como referencia para medir la perdida de calidad de una cuantizacion 8-bit affine frente al modelo base en tareas de vision y lenguaje.
- Desarrollo de aplicaciones de escritorio en macOS: al integrarse con mlx-vlm y no requerir `trust_remote_code`, se puede embeber en apps nativas de Mac para tareas de resumen de documentos con imagenes.
- Investigacion sobre MoE en hardware de consumo: permite estudiar el comportamiento de un MoE de ~56B parametros con solo 60 GB en disco y lectura selectiva de la tabla PLE desde disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una prueba de humo (smoke test) con dos prompts:

| Prompt | Resultado | Velocidad |
|---|---|---|
| "What is the capital of Australia? Then compute 17*23." | Canberra; 17 × 23 = 391 | 37,6 tok/s |
| Imagen mathv-1327.jpg + "Describe this image in two sentences." | Descripcion correcta del dibujo de lineas con circulos | 34,9 tok/s |

La prueba se ejecuto en un Mac Apple M-series con 64 GB de RAM, decodificacion greedy, con la tabla PLE leida desde disco (mmap) y un pico de memoria de 39,6 GB.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan unos 60 GB en disco; se recomienda un Mac con 96 GB o mas de memoria unificada. Con la opcion `ple_storage` (lectura de la tabla PLE desde disco) se puede ejecutar en 64 GB, con un pico de 39,6 GB en la prueba realizada.
- GPU recomendadas: Apple Silicon M-series (M1 Max/Ultra, M2 Ultra, M3 Max/Ultra, M4 Max) con memoria unificada suficiente. No es compatible de forma nativa con GPUs NVIDIA en este formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple con 64 GB o mas (con `ple_storage`) o 96 GB o mas (sin el). No cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: mlx-vlm (instalacion desde `main` de Neywa-Labs, ya que la version PyPI 0.8.2 no incluye soporte Qwen4), con CLI `mlx_vlm.generate` o API Python `load`/`generate`.
- Latencia y throughput: aproximadamente 34,9-37,6 tok/s en un Mac con 64 GB durante la prueba de humo. No hay datos para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-8bit (este) | ~56B reales (MoE) | No disponible | Apache 2.0 | MLX safetensors 8-bit | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | ~56B reales (MoE) | No disponible | Apache 2.0 | safetensors bf16 | Hugging Face |
| Otras conversiones MLX de Qwen4 | No disponible | No disponible | No disponible | MLX | No disponible |

No se dispone de informacion sobre benchmarks comparativos ni sobre otras alternativas MLX del mismo modelo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 8-bit affine con group size 64 puede introducir perdida de calidad frente al modelo base en tareas complejas de razonamiento o vision; no se han publicado evaluaciones comparativas.
- La cabeza MTP no esta incluida, por lo que no se puede usar decodificacion especulativa con este artefacto.
- El modelo requiere instalar mlx-vlm desde `main` (no hay version PyPI con soporte Qwen4), lo que implica un riesgo de inestabilidad por cambios en el repositorio.
- La tabla PLE de ~22 GB obliga a usar `ple_storage` en equipos de 64 GB, lo que puede aumentar la latencia por lectura desde disco.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales.
- El modelo esta pensado para Apple Silicon; no es directamente portable a GPUs NVIDIA sin reconvertir los pesos.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria de su calidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/cguldogan/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- PR de soporte Qwen4-MoE: https://github.com/Neywa-Labs/mlx-vlm/pull/2897
- Imagen de ejemplo de la prueba de humo: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.5/demo/CI_Demo/mathv-1327.jpg
