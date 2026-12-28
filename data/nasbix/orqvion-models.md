# nasbix/orqvion-models

## Resumen

`nasbix/orqvion-models` es un repositorio que agrupa distintos paquetes de modelos (formato propietario `.orqpack`) pensados para ejecutarse dentro de la aplicacion Orqvion AI. Lo publica el usuario `nasbix` y lo desarrolla Nasbix Technologies, con diseno atribuido a Muhammad Faheem Bantva. No es un unico modelo, sino una coleccion de cuatro packs: dos versiones de chat, un modelo de codigo y un modelo de generacion de imagenes, cada uno con su hash SHA-256 para verificacion en la descarga.

Los paquetes se derivan de modelos base conocidos: Qwen3.5-0.8B (chat 2.0.0, sin ajuste fino, repack INT8 solo texto), Qwen3-0.6B (chat 1.0.0, ajuste fino en roman urdu, tool calling y matematicas), Qwen2.5-Coder-0.5B-Instruct (codigo, ajuste fino) y Stable Diffusion 1.5 con Hyper-SD (imagenes). El interes practico esta en que ofrece pesos cuantizados en INT8 empaquetados para un runtime especifico, lo que facilita el despliegue en entornos con recursos limitados, aunque la ausencia de especificaciones detalladas y de benchmarks limita la evaluacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (pack derivado de Qwen3.5-0.8B, Qwen3-0.6B, Qwen2.5-Coder-0.5B-Instruct) y Stable Diffusion 1.5 + Hyper-SD para el pack de imagen |
| Parametros totales | 0.8B (chat 2.0.0), 0.6B (chat 1.0.0), 0.5B (codigo); no disponible para imagen |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (packs de texto empaquetados en formato `.orqpack`) |
| Idiomas soportados | no disponible (el pack de chat 1.0.0 menciona roman urdu) |
| Licencia | `other` (licencia propia `ORQVION-MODEL-LICENCE.md` combinada con las licencias base: Apache-2.0 para Qwen y OpenRAIL-M / OpenRAIL++-M para el pack de imagen) |
| Formato de pesos | `.orqpack` (formato propietario del runtime Orqvion), con ficheros auxiliares `config`, `tokenizer`, `licence`, `provenance` |

Tamanos y hashes de los paquetes:

| Modelo | Ruta | Tamano (bytes) | SHA-256 |
|---|---|---:|---|
| Orqvion Chat 2.0.0 | `orqvion-chat/2.0.0/orqvion-chat-2.0.0.orqpack` | 756.502.406 | `1a31f8d91218b91bacbd5d7eca5541b8bd6149cf2d28fc821babdbf728463543` |
| Orqvion Chat 1.0.0 | `orqvion-chat/1.0.0/orqvion-chat-1.0.0.orqpack` | 598.253.034 | `e319c2faf7fed75d10285098130d77822531fbd4cf61d61b0b38662222ac9d5c` |
| Orqvion Code 1.0.0 | `orqvion-code/1.0.0/orqvion-code-1.0.0.orqpack` | 496.092.018 | `faa86cbb86ec29f62898d7cace674d4e46e369e423187135fe9db341f3b48d65` |
| Orqvion Image 1.0.0 | `orqvion-image/1.0.0/orqvion-image-1.0.0.orqpack` | 573.701.049 | `c6542b768712fcba91d0b6d6eebc9ad90d7529121e865589af72f926d2ff77c6` |

## Arquitectura y entrenamiento

Los packs de texto se basan en arquitecturas Transformer de Qwen con menos de mil millones de parametros. Orqvion Chat 2.0.0 parte de Qwen3.5-0.8B fijado en la revision `2fc06364715b967f1860aea9cf38778875588b17` y se empaqueta en INT8 sin ajuste fino; se excluyen explicitamente los tensores de vision y MTP del modelo base, de modo que el resultado es solo texto. Orqvion Chat 1.0.0 se ajusta a partir de Qwen3-0.6B con un fine-tune orientado a roman urdu, tool calling y matematicas. Orqvion Code 1.0.0 parte de Qwen2.5-Coder-0.5B-Instruct con ajuste fino especifico para codigo. En los tres casos los cambios documentados son el ajuste fino (cuando aplica) y el reempaquetado INT8.

El pack de imagen combina Stable Diffusion 1.5 con Hyper-SD, tambien reempaquetado para el runtime Orqvion. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones como decodificacion especulativa. El resto de los pesos se distribuye dentro de ficheros `.orqpack` verificados por SHA-256 e instalados por la propia aplicacion en la carpeta correspondiente.

## Capacidades

- Generacion de texto conversacional mediante los packs de chat (Qwen3.5-0.8B y Qwen3-0.6B).
- Tool calling y function calling en Orqvion Chat 1.0.0 segun la model card.
- Razonamiento matematico basico en Chat 1.0.0 (incluido en el fine-tune).
- Generacion de codigo en Orqvion Code 1.0.0 (derivado de Qwen2.5-Coder).
- Manejo de roman urdu en Chat 1.0.0, ademas del idioma base del modelo Qwen (no documentado en la card).
- Generacion de imagenes en Orqvion Image 1.0.0 (Stable Diffusion 1.5 + Hyper-SD).
- Verificacion de integridad mediante SHA-256 en la descarga e instalacion automatica dentro de la aplicacion Orqvion.
- Sin informacion sobre soporte multimodal, modo thinking, audio, agentes multi-paso ni contextos largos.

## Casos de uso

- Chat local dentro de la aplicacion Orqvion: los packs se instalan con un clic y permiten conversacion de texto en una app de escritorio sin depender de la nube, gracias al formato INT8 y tamanos que complican poco.
- Asistente para roman urdu: Orqvion Chat 1.0.0 incluye fine-tune especifico para roman urdu, adecuado para atencion al usuario en comunidades que usan esa variante escrita.
- Automatizacion de tareas de codigo: Orqvion Code 1.0.0, derivado de Qwen2.5-Coder, sirve para autocompletado, generacion de fragmentos y asistencia dentro del IDE del usuario del runtime.
- Generacion de imagenes ilustrativas en el propio runtime: Orqvion Image 1.0.0 permite producir imagenes con Stable Diffusion 1.5 + Hyper-SD sin salir de la aplicacion, siempre respetando las restricciones OpenRAIL.
- Integracion con herramientas mediante tool calling: los modelos de chat pueden invocar funciones del runtime Orqvion para operaciones estructuradas, siempre que el runtime exponga esas herramientas.
- Despliegue en equipos modestos: por el tamano (0.5B-0.8B en INT8) y el formato empaquetado, son opciones viables para portatiles y equipos sin GPU dedicada que ejecutan la aplicacion Orqvion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluacion de calidad de generacion de imagen. Tampoco hay medidas de latencia o throughput por ecosistema de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano (0.5B-0.8B en INT8), es razonable esperar del orden de 1 GB o menos, pero no se indica oficialmente.
- GPU recomendadas: no disponible. El pack de imagen (Stable Diffusion 1.5) suele necesitar al menos 4-6 GB de VRAM, aunque no se documenta un minimo.
- Caben en GPU consumer: si, previsiblemente en cualquier GPU con 4-8 GB por los tamanos indicados; no hay requisitos publicados.
- Opciones de despliegue: solo el runtime Orqvion AI, que instala y verifica los `.orqpack`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Orqvion Chat 2.0.0 (Qwen3.5-0.8B repack) | 0.8B | no disponible | other + Apache-2.0 base | solo runtime Orqvion (`.orqpack`) |
| Qwen3.5-0.8B | 0.8B | no disponible | Apache-2.0 | Hugging Face, safetensors/GGUF |
| Qwen3-0.6B | 0.6B | no disponible | Apache-2.0 | Hugging Face, safetensors/GGUF |
| Qwen2.5-Coder-0.5B-Instruct | 0.5B | no disponible | Apache-2.0 | Hugging Face, safetensors/GGUF |

La diferencia principal es el formato y el ecosistema: los modelos base se distribuyen en formatos abiertos (safetensors, GGUF) y ejecutan en vLLM, llama.cpp u Ollama, mientras que los packs Orqvion solo pueden ejecutarse en el runtime propietario de Nasbix Technologies.

## Limitaciones y advertencias

- Sesgos: no hay documentacion sobre sesgos; hereda los del modelo base sin evaluacion adicional.
- Alucinaciones: sin benchmarks ni miltiples evaluaciones independientes, el riesgo no se puede cuantificar; los tamanos pequenos (0.5B-0.8B) suelen ser propensos a errores factuales.
- Contexto e idiomas: la longitud de contexto y la cobertura linguistica no estan publicadas. Orqvion Chat 2.0.0 es solo texto (sin tensores de vision ni MTP).
- Licencia: la licencia combinada es `other`; el pack de imagen pasa las restricciones OpenRAIL-M y OpenRAIL++-M a todos los usuarios. Hay que revisar `ORQVION-MODEL-LICENCE.md`, `LICENSE`, `LICENSE-OpenRAIL-M.txt` y `LICENSE-Hyper-SD.md` antes de usar comercialmente.
- Portabilidad: los `.orqpack` solo funcionan en la aplicacion Orqvion; no son intercambiables con runtimes estandar como llama.cpp o vLLM.
- Trazabilidad: el repo tiene 0 descargas y 1 like en el momento de la consulta; hay que comprobar los hashes SHA-256 antes de instalar.
- Producion: no hay datos de latencia, estabilidad, tests ni soporte a versiones; el uso en produccion deberia precederse de evaluacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nasbix/orqvion-models
- Ficheros de licencia y procedencia: `orqvion-chat/2.0.0/PROVENANCE.md`, `orqvion-chat/2.0.0/LICENSE`, `ORQVION-MODEL-LICENCE.md`, `orqvion-image/1.0.0/LICENSE-OpenRAIL-M.txt`, `orqvion-image/1.0.0/LICENSE-Hyper-SD.md`
- Modelos base citados: Qwen/Qwen3.5-0.8B, Qwen/Qwen3-0.6B, Qwen/Qwen2.5-Coder-0.5B-Instruct, Stable Diffusion 1.5, Hyper-SD
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
