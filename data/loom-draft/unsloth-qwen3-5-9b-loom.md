# loom-draft/unsloth-Qwen3.5-9B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-9B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3.5-9B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.5-9B-GGUF`, sin modificacion alguna de los pesos. Lo publica el autor `loom-draft` y su proposito no es entrenar un modelo nuevo, sino empaquetar un Qwen3.5-9B cuantizado en Q4_K_XL para ejecutarlo sobre el runtime Loom de ROCm (`hrx-system`), orientado a GPUs AMD (en concreto Strix Halo, gfx1151).

El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una sola peticion concurrente. Es relevante ahora porque demuestra la generacion automatica de kernels y programas de inferencia para hardware AMD mediante la herramienta `loom-port`, aunque se trata de un borrador: la model card advierte explicitamente de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y de que las mediciones de rendimiento y las pruebas de correccion aun no se han repetido.

La ficha tiene poco respaldo empirico: el repositorio ocupa 0,0 GB, no hay resultados de benchmarks, las puertas de correccion aparecen como "not yet re-measured" y varias capacidades figuran como "not determined". Todo lo que sigue se limita a lo que declara la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B; no se detalla en la model card) |
| Parametros totales | 9B (segun el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen); el paquete Loom usa `weights.loom` generado desde ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en el modelo base; `weights.loom` y programas `program/*.loom` en este paquete |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (gfx1151) sobre ROCm `hrx-system` |
| Generador | `loom-port` commit `c78994a957`, contra `hrx-system` `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen3.5-9B, del que esta ficha no aporta detalles de entrenamiento: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El paquete de `loom-draft` no entrena ni modifica los pesos: toma el GGUF `Qwen3.5-9B-UD-Q4_K_XL.gguf` del repositorio de Unsloth y genera, mediante `loom-port`, un conjunto de programas `.loom` y un fichero `weights.loom` que el runtime Loom ejecuta sobre GPU AMD.

La innovacion tecnica del paquete es el propio pipeline de generacion: `loom-port` produce kernels y programas de inferencia a partir del checkpoint sin intervencion de un LLM en el bucle ("the generator alone, no LLM in the loop"). El runtime se invoca con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, a costa de consumo de CPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La model card indica que las mediciones de rendimiento se hicieron con esa configuracion. No se documentan tecnicas como decodificacion especulativa (marcada como "not applicable") ni atencion lineal.

## Capacidades

- Generacion de texto conversacional a traves de una API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos de decenas de miles de tokens.
- Capacidad de razonamiento o modo thinking: no determinada ("not determined").
- Tool calling / function calling: no determinado; existe una puerta de correccion `agent` para bucles multi-turno de tool calling, pero aun no se ha repetido.
- Entrada de imagen: no soportada en Loom, aunque el modelo base si la tiene segun la model card.
- Entrada o salida de audio: no aplicable.
- Sampling (temperature, top_k, seed, penalizaciones): no determinado; hay una puerta `sampling` definida pero sin ejecucion registrada.
- Idiomas: no disponibles.
- Concurrencia: una sola peticion simultanea, con una puerta `consistency` que verificaria que las respuestas concurrentes coinciden con las aisladas, todavia sin repetir.

## Casos de uso

- Evaluacion de la cadena de herramientas Loom sobre AMD: el paquete sirve para probar `loom-port`, `loom-fetch` y `loom-serve` en una GPU Strix Halo con un modelo real de 9B en Q4_K_XL, antes de que exista una release estable de `hrx-loom`.
- Prototipado de asistentes conversacionales locales: con 40.960 tokens de contexto y una API compatible con OpenAI, se puede levantar un servidor en `127.0.0.1:8080` y conectar clientes que ya hablan el protocolo de OpenAI sin adaptadores.
- Analisis de documentos largos en local: el contexto de 40.960 tokens permite pasar articulos, informes o ficheros de codigo extensos en una sola peticion, con un limite de 4.096 tokens de respuesta que conviene tener en cuenta al planificar resumenes.
- Pruebas de regresion frente a llama.cpp: la model card define puertas `golden` y `compare` contra la referencia de llama.cpp sobre el mismo GGUF, de modo que el paquete sirve para validar que los kernels generados reproducen tokens y log-probs del runtime de referencia.
- Benchmarking de kernels en gfx1151: las puertas `kernel_tests`, `kl` y `logits` estan pensadas para medir la fidelidad numerica de los kernels generados frente a una ejecucion f32 del mismo GGUF.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/unsloth-Qwen3.5-9B-loom` esta documentado, aunque la propia tarjeta advierte de que las versiones publicadas de Lemonade aun no pueden servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una seccion "Performance vs llama.cpp" para Strix Halo (gfx1151) en la que indica literalmente que los resultados de este paquete "are not yet re-measured". Todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 9B en Q4_K_XL suele situarse en torno a 5-6 GB de pesos, pero la model card no publica cifra de VRAM ni de memoria del pool.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU.
- GPU consumer: no se indica compatibilidad con RTX 4090 ni con GPUs NVIDIA; el runtime invocado es `amdgpu://` sobre ROCm `hrx-system`.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade con `lemonade pull`. La tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas y que hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete; el GGUF de origen puede usarse con llama.cpp, que de hecho actua como referencia de correccion.
- Latencia y throughput: no disponibles; las mediciones para Strix Halo no se han repetido.
- Configuracion de ejecucion recomendada por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva fija del pool).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.5-9B-loom` | 9B (heredado) | 40.960 tokens | Loom (`.loom`, `weights.loom`) | MIT | Publicado; runtime en borrador |
| `unsloth/Qwen3.5-9B-GGUF` (modelo base) | 9B | no disponible en esta ficha | GGUF | MIT (segun el paquete derivado) | Publicado |
| Otros empaquetados de Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, porque la informacion proporcionada no incluye datos de alternativas de la misma categoria. La diferencia practica entre ambos es el runtime: el GGUF de Unsloth se ejecuta con llama.cpp, mientras que este paquete genera programas Loom para ROCm y AMD.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `c78994a957` con backports de runtime; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las doce puertas de correccion figuran como "not yet re-measured"; la model card senala que una puerta sin ejecucion registrada no aporta evidencia.
- Sin mediciones de rendimiento: la comparativa frente a llama.cpp en Strix Halo no se ha repetido.
- Capacidades sin determinar: tool calling, razonamiento/thinking y sampling aparecen como "not determined".
- Sin vision: Loom no soporta entrada de imagen, aunque el modelo base si la tiene.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas con varios usuarios concurrentes.
- Limite de 4.096 tokens de salida por peticion, que puede truncar respuestas largas o generaciones de codigo extensas.
- Idiomas no disponibles: no se puede confirmar el soporte multilingue del paquete.
- Sesgos y riesgo de alucinacion: no se documentan en la informacion proporcionada; al ser un modelo de 9B cuantizado en Q4_K_XL, la cuantizacion puede introducir degradacion adicional respecto al checkpoint original.
- Licencia MIT, sin restricciones de uso comercial declaradas en la model card; conviene verificar la licencia del modelo base y de los ficheros de origen.
- Repositorio de 0,0 GB y 36 descargas, sin likes: el paquete es reciente (creado el 2026-12-15) y no tiene adopcion contrastada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-9B-loom
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
