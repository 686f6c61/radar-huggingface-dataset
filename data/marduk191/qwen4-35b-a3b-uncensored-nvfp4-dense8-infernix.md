# marduk191/Qwen4-35B-A3B-Uncensored-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Dense8-Infernix es un paquete de servicio (serving package) listo para ejecutar el modelo afinado sin censura OpenUncensored/Qwen4-35B-A3B-Uncensored, derivado a su vez del modelo base Qwen/Qwen4-35B-A3B. El autor del repositorio, marduk191, no entrena el modelo: empaqueta un checkpoint ya cuantizado a NVFP4 por stien95 con NVIDIA Model Optimizer y lo convierte al formato de artefacto propietario del motor Infernix, pensado para servir en una unica GPU Blackwell de 32 GB.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token (denominacion A3B), con torre de vision, cabeza MTP y un drafter especulativo DFlash2 incorporado. El paquete anade ademas una tabla n-gram PLE en FP8-E4M3 que el artefacto necesita de forma obligatoria, y cabezas de pantalla (screen heads) de 2 bits. La licencia es Apache 2.0, heredada de toda la cadena upstream.

Su relevancia es practica: demuestra un flujo de cuantizacion NVFP4 W4A4 para expertos enrutados con escalas de bloque FP8-E4M3 y decodificacion especulativa, empaquetado para inferencia de un solo GPU con contexto efectivo de unos 496.000 tokens y velocidades de decodificacion de 350-554 tok/s. Es un artefacto muy especializado: solo funciona con el motor Infernix compilado desde `main`, no con vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower, MTP y drafter especulativo DFlash2 |
| Parametros totales | 35B (aproximado, segun denominacion del modelo base) |
| Parametros activos | 3B (aproximado, segun denominacion A3B) |
| Longitud de contexto | 496.512 tokens medidos en RTX 5090 con KV int8 (auto) |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados (grupo 16, escalas FP8-E4M3); proyecciones densas en Q8 (W8A16); atencion, router, shared experts, embedding, LM head y MTP en BF16; tabla n-gram PLE en FP8-E4M3 |
| Idiomas soportados | Ingles (segun model card y tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto propietario `.infernix` (24.018.005.248 B) + volumen n-gram `.infernix.ngram` (20.480.462.848 B) + manifiesto `.conversion.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE con 35B parametros totales y 3B activos, segun la nomenclatura del repositorio. El paquete incluye componentes de texto, vision, MTP (multi-token prediction) y DFlash2, ademas de una cabeza de propuesta y cabezas de pantalla de 2 bits. La atencion, las hyper-connections, el router, los shared experts, el embedding, el LM head y el MTP permanecen en BF16; solo los expertos enrutados se cuantizan a NVFP4 y las proyecciones densas a Q8.

El entrenamiento original no se describe en la informacion disponible: no hay datos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el pipeline de cuantizacion: stien95 aplico NVIDIA Model Optimizer 0.48.0 para producir el checkpoint NVFP4, y marduk191 lo convirtio con la receta `qwen4_35b_a3b_nvfp4_dense8` del motor Infernix, incorporando el drafter DFlash2 de RadixArk. La innovacion tecnica destacable es la decodificacion especulativa DFlash2 con aceptacion de borrador del 42-67%, combinada con una tabla n-gram PLE en FP8 que el artefacto enlaza de forma obligatoria.

## Capacidades

- Generacion de texto con canal de razonamiento (thinking channel) intacto segun la verificacion del autor.
- Vision: acepta imagenes y video; se verifico identificacion de forma y color en una imagen de entrada.
- Tool calling / function calling: devuelve `tool_calls` con argumentos bien formados y `finish_reason: tool_calls`.
- API compatible con OpenAI: `/v1/chat/completions`, `/v1/responses` (devuelve `output_text`) y `/v1/models`.
- Respuestas largas: se completaron 30.771 tokens de salida con `finish_reason: stop` sin truncamiento.
- Comportamiento sin censura: responde a prompts graficos sin suavizado ni evasivas, segun la verificacion del autor.
- Decodificacion especulativa DFlash2 con `--draft-tokens auto` y `--lm-head-draft`.
- Capacidades multilingues: limitadas al ingles segun la model card; no hay datos de otros idiomas.

## Casos de uso

- Servicio local de un solo GPU para prototipado: el paquete esta disenado para una RTX 5090 de 32 GB con 20,76 GiB de pesos residentes y unos 5,2 GiB para KV int8, lo que permite levantar un endpoint OpenAI-compatible en `127.0.0.1:8090` sin infraestructura multinodo.
- Procesamiento de documentos largos: con contexto de hasta 496.512 tokens y prefill de 7,7-10,4k tok/s, es adecuado para resumir o consultar corpus extensos en una sola pasada.
- Asistentes con vision: al aceptar imagenes y video, sirve para tareas de descripcion, inspeccion visual o extraccion de informacion de capturas y fotogramas.
- Agentes con tool calling: la devolucion de `tool_calls` bien formados y `finish_reason: tool_calls` permite integrarlo en bucles de agente que invocan APIs externas.
- Generacion de contenido sin filtros editoriales: el comportamiento sin censura verificado lo hace util para investigacion sobre sesgos, red teaming o escritura creativa sin restricciones de moderacion.
- Evaluacion de cuantizacion NVFP4: sirve como banco de pruebas para medir el impacto de W4A4 en expertos frente a BF16 en tareas de razonamiento y vision.
- Inferencia de baja latencia: con 350-554 tok/s en decodificacion y TTFT de 41-252 ms con cache de prefijo caliente, es apto para chat interactivo de un solo usuario o concurrencia baja (`--max-concurrency 2`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta mediciones de servicio en una RTX 5090:

| Metrica | Resultado |
|---|---|
| Contexto medido | 496.512 tokens |
| Pesos residentes en VRAM | 20,76 GiB |
| KV int8 disponible | 5,2 GiB |
| Decodificacion | 350-554 tok/s |
| Aceptacion del drafter DFlash2 | 42-67% |
| Time to first token (cache caliente) | 41-252 ms |
| Time to first token (prefijo frio de 146k tokens) | 11 s |
| Prefill | 7,7-10,4k tok/s |
| Salida larga verificada | 30.771 tokens con `finish_reason: stop` |

## Requisitos de hardware

- VRAM: 20,76 GiB para pesos mas unos 5,2 GiB para KV int8 en una tarjeta de 32 GB; el contexto se dimensiona automaticamente con `--max-context auto`.
- GPU: tarjeta Blackwell de 32 GB (clase RTX 5090). El motor exige `sm_120a` y CUDA 13.4 o superior (13.2 compila mal `sm_120a`).
- RAM de host: unos 12 GiB libres para la cache de prefijo y la tabla n-gram descargada.
- No cabe en GPUs consumer de 24 GB o menos por el tamano de pesos y KV.
- Despliegue: exclusivamente mediante `infernix-serve` compilado desde `main` con Visual Studio 2022, CMake 3.28+ y Ninja. Las builds publicadas no incluyen el layout `ExpertGeometry<2048, 512>` ni las convoluciones DFlash2 de hidden 2048, por lo que el servidor las rechaza al arrancar.
- No compatible con vLLM, llama.cpp, Ollama ni TGI: el formato `.infernix` es propietario.
- Concurrencia recomendada: `--max-concurrency 2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B-Uncensored NVFP4 Dense8) | 35B totales / 3B activos | 496.512 tokens medidos | NVFP4 W4A4 + Q8 denso | Apache 2.0 | Infernix (build desde `main`) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | BF16 (presumiblemente) | Apache 2.0 | Cualquiera compatible con transformers |
| stien95/Qwen4-35B-A3B-Uncensored-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | no disponible |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Ecosistema estandar |

No hay datos de rendimiento comparativo entre estas variantes en la informacion disponible; la unica diferencia documentada es el formato y el motor de servicio.

## Limitaciones y advertencias

- Dependencia total del motor Infernix compilado desde `main`: las builds publicadas no sirven y el artefacto se rechaza al arrancar. Esto implica compilar desde fuente con CUDA 13.4+, VS 2022, CMake 3.28+ y Ninja.
- El artefacto y el volumen n-gram son inseparables: el artefacto registra un enlace a la tabla n-gram y ambos deben descargarse y verificarse con `SHA256SUMS.txt`.
- Solo ingles segun la model card; no hay evidencia de calidad en castellano ni en otros idiomas.
- Modelo sin censura: responde a prompts graficos sin suavizado, lo que plantea riesgos de contenido danino, sesgos y uso indebido en produccion. Requiere moderacion externa si se expone a usuarios.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad ni de tasas de error en la informacion disponible.
- El contexto de 496.512 tokens depende de la VRAM libre tras cargar los pesos; en tarjetas con menos memoria el contexto efectivo se reduce drasticamente.
- `--default-max-tokens` debe configurarse explicitamente (por ejemplo, 32.768); sin ello el motor corta las respuestas a 8.192 tokens.
- La cuantizacion NVFP4 W4A4 en expertos puede degradar tareas de razonamiento fino; no se aportan mediciones de esa perdida frente a BF16.
- La licencia Apache 2.0 se hereda de la cadena upstream, pero conviene revisar los terminos del modelo base Qwen4 y del afinado sin censura antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria independiente de las verificaciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/marduk191/Qwen4-35B-A3B-Uncensored-NVFP4-Dense8-Infernix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Afinado sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Checkpoint NVFP4 de origen: https://huggingface.co/stien95/Qwen4-35B-A3B-Uncensored-NVFP4
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Infernix: https://github.com/Wallawalla47/Infernix
