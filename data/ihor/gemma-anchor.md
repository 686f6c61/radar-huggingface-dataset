# Ihor/gemma-anchor

## Resumen

Gemma-anchor es una variante del modelo google/gemma-4-26B-A4B-it en la que se repiten cuatro capas centrales del decodificador (las capas 13, 14, 15 y 16 de 30) aplicando la tecnica de "looped transformers sin entrenamiento" descrita en el articulo arXiv:2605.23872, con la variante de actualizacion "anchored". La idea es que el modelo ejecute dos veces esas cuatro capas durante el forward pass, sin modificar ni anadir ningun peso: los tensores son identicos bit a bit al modelo base. El autor es el usuario de Hugging Face Ihor, y el checkpoint se apoya en la arquitectura MoE de Gemma 4, con 25.805.936.206 parametros totales y un diseno de expertos con 4 activos.

El modelo resuelve un problema concreto: mejorar la capacidad de razonamiento del modelo base sin coste de entrenamiento ni de memoria adicional, a cambio de un incremento de computo de aproximadamente el 13 por ciento (cuatro pasadas de capa extra sobre 30, mas cuatro llamadas de atencion para el stash de KV). Al mantener intactos los pesos, conserva las capacidades del modelo original (texto, imagen, conversacion, tool calling) y anade profundidad efectiva en el tramo central del decodificador.

Es relevante ahora porque demuestra que tecnicas de iteracion de capas y metodos de Runge-Kutta anclados pueden aplicarse a modelos MoE de produccion con un simple cambio en el forward pass, configurable mediante el campo `loop_config` del `config.json`, y con `num_loops: 1` como interruptor para recuperar el modelo original. La ficha se basa unicamente en la model card y los metadatos publicados; no hay resultados de benchmarks ni datos de rendimiento medidos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE (Gemma 4) con iteracion de capas (looped transformer); clase `Gemma4LoopedForConditionalGeneration` |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (segun el sufijo A4B del modelo base; no se detalla en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 51,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors, con codigo de modelado personalizado (`modeling_gemma4_looped.py`) y `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Gemma 4 con 30 capas de decodificador, atencion completa con `k_eq_v`, sliding window, torre de vision y expertos MoE en paralelo a una MLP densa. Sobre esa arquitectura, gemma-anchor aplica el modo de iteracion por capas `L13^K ∘ L14^K ∘ L15^K ∘ L16^K` con K = 2: cada una de las cuatro capas centrales se evalua dos veces antes de pasar a la siguiente. El enrutamiento de expertos se fija ("pinned") a la primera iteracion para evitar oscilaciones de routing.

La innovacion tecnica es la actualizacion "anchored" de tipo Runge-Kutta de K etapas (algoritmo 3, ecuacion 16 del paper). Cada capa pre-norm `L(x) = x + R(x)` se interpreta como un paso de Euler con h = 1; en lugar de aplicarla dos veces de forma ingenua (lo que sobrepasa a t = 2), se subdivide el intervalo con h = 1/K y se ancla el resultado a la pasada original: `a = L(x0)`, `z = x0 + (a - x0)/2`, `w = z + (L(z) - z)/2`, y `out = 0,5·a + 0,5·w`, equivalente a `x0 + 0,75·R(x0) + 0,25·R(z)`. La cache KV sigue el apendice C del paper: las iteraciones atienden a la KV canonica del pasado mas su propia KV del token actual y no dejan residuo; una pasada de stash escribe una unica entrada KV canonica por capa iterada, calculada desde la entrada del bucle (`cache_strategy: "first"`, opcion por defecto y preferida por el paper para cadenas de razonamiento largas) o desde la salida (`"last"`). El tamano de la cache KV es identico al del modelo base.

No hay entrenamiento ni fine-tuning: los pesos son los originales bit a bit y solo cambia el forward pass. La configuracion es ajustable en `config.json → text_config.loop_config` con los campos `layers`, `num_loops`, `anchor_beta`, `mode`, `cache_strategy` y `pin_routing`. La verificacion de correccion se realizo sobre un Gemma 4 MoE diminuto con pesos aleatorios y sobre google/gemma-4-E2B-it con las capas 11-14 iteradas; el checkpoint de 26B no se ejecuto por no caber en la GPU de prueba de 24 GB, aunque los nombres de tensores coinciden uno a uno.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Gemma 4.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision en el modelo base.
- Razonamiento reforzado por la profundidad efectiva adicional de las cuatro capas centrales iteradas.
- Tool calling y function calling: no se detalla en la model card, pero se hereda del modelo base instruct.
- Modo de razonamiento con cadenas largas (long CoT): la `cache_strategy: "first"` esta pensada explicitamente para este caso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Audio y video: el checkpoint no incluye torre de audio; en transformers funcionan si el modelo base los soporta, pero en vLLM solo se sirven texto e imagenes.

## Casos de uso

- Razonamiento de varios pasos en produccion: el bucle anclado aporta profundidad efectiva en las capas centrales con solo un 13 por ciento mas de computo de decodificador, lo que lo hace adecuado para tareas de analisis encadenado sin reentrenar el modelo.
- Atencion al cliente automatizada: al conservar la ventana de contexto y la cache KV del modelo base, puede gestionar conversaciones multi-turno largas con el mismo coste de memoria que el original.
- Asistentes con imagenes: el pipeline image-text-to-text permite responder preguntas sobre capturas, documentos escaneados o fotografias dentro de un flujo conversacional.
- Sustitucion directa del modelo base en pipelines existentes: al ser pesos identicos y mantener la misma API de transformers y vLLM (`vllm serve` con `--trust-remote-code`), se puede desplegar como reemplazo A/B para medir la mejora del bucle en tareas concretas.
- Investigacion sobre looped transformers: sirve como banco de pruebas reproducible para estudiar el efecto de K, de `anchor_beta` y de la estrategia de cache en un MoE real de 26B sin coste de entrenamiento.
- Despliegue en vLLM con paged attention y CUDA graphs: el backend de transformers de vLLM mantiene batching continuo, kernels fusionados de MoE y `torch.compile`, lo que facilita servir el modelo con throughput de produccion.
- Generacion de codigo asistida: hereda las capacidades de codigo del modelo base instruct y puede integrarse en pipelines de CI/CD mediante tool calling, aunque no hay benchmarks publicados que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta comprobaciones de correccion sobre modelos diminutos y sobre gemma-4-E2B-it, no metricas de calidad (MMLU, HumanEval, GSM8K u otras). Tampoco se aportan cifras de latencia o throughput medidas para el checkpoint de 26B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 51,6 GB en safetensors, por lo que en bfloat16 se necesita aproximadamente esa cantidad mas overhead de activaciones y cache KV. El propio autor indica que el checkpoint de 26B no cupo en una GPU de prueba de 24 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo en bf16 requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en bf16 segun la experiencia del autor; no se documentan opciones de cuantizacion para reducir el requisito.
- Despliegue: vLLM (backend de transformers, con paged attention, MoE fusionado, batching continuo, `torch.compile` y CUDA graphs de decode) y transformers con `AutoModelForImageTextToText` y `trust_remote_code`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato de coste es el 13 por ciento adicional de computo de decodificador y cuatro llamadas de atencion extra para el stash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ihor/gemma-anchor | 25,8B totales (4B activos) | no disponible | Gemma 4 MoE con 4 capas iteradas, sin entrenamiento | apache-2.0 | Hugging Face, transformers y vLLM |
| google/gemma-4-26B-A4B-it | 25,8B totales (4B activos) | no disponible | Gemma 4 MoE original | licencia Gemma 4 | Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | Gemma 4 MoE de menor tamano, usado para verificar el bucle | licencia Gemma 4 | Hugging Face |

La comparativa se limita a los modelos citados en la informacion disponible; no se aportan datos de rendimiento comparado ni de otros modelos de la misma categoria.

## Limitaciones y advertencias

- El checkpoint de 26B no se ejecuto durante la verificacion por falta de memoria en la GPU de prueba; la correccion se comprobo en modelos menores con la misma arquitectura.
- No hay benchmarks publicados: se desconoce si el bucle anclado mejora, iguala o degrada la calidad respecto al modelo base en tareas reales.
- El modelo base es un MoE con enrutamiento fijado en la primera iteracion; cambios en la distribucion de tokens podrian alterar el comportamiento del bucle.
- En vLLM hay tres problemas conocidos del backend de transformers que el repo parchea: activacion MoE incorrecta (el backend usa `silu` en lugar de `gelu_pytorch_tanh`), CUDA graphs de prefill que producen salida basura (se cambia a `FULL_DECODE_ONLY`) y fallo de `vllm serve` por modalidades anunciadas. Estos parches dependen del comportamiento de vLLM 0.34 y podrian romperse en versiones futuras.
- En vLLM solo se sirven texto e imagenes; video y audio no estan disponibles por esa via.
- La licencia del modelo base es la licencia de Gemma 4, con posibles restricciones de uso comercial que no se detallan en la model card; el campo `license` del repo indica apache-2.0, pero conviene revisar el enlace a la licencia de Gemma 4 antes de un uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Idiomas soportados: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ihor/gemma-anchor
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper de referencia: https://arxiv.org/abs/2605.23872
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de referencia citado en la model card: https://huggingface.co/U-LM/gemma-4-26B-A4B-it-looped
