# loom-draft/lmstudio-community-gemma-4-12B-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-12B-it-loom` es un paquete de inferencia para AMD Loom (formato `.loom` con programas generados y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `gemma-4-12B-it-Q4_K_M.gguf` de `lmstudio-community/gemma-4-12B-it-GGUF`, derivado a su vez del modelo Gemma 4 de 12B en version instruction-tuned de Google. Lo publica el usuario `loom-draft` y no es un modelo nuevo ni un fine-tuning propio: es una conversion de formato que traduce un GGUF a los programas `.loom` que ejecuta el runtime `loom-serve` sobre GPUs AMD (concretamente el APU Ryzen AI Max+ 395 "Strix Halo", arquitectura gfx1151).

El paquete se genero con `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system `4804a0259e`, sin LLM en el bucle de generacion. Su relevancia es de nicho: permite servir un modelo de 12B cuantizado en Q4_K_M mediante una API compatible con OpenAI (`/v1/chat/completions`) en hardware AMD Strix Halo, un terreno donde las alternativas habituales (llama.cpp, vLLM) tienen soporte mas maduro pero distinto rendimiento en APUs con memoria unificada.

El estado del paquete es de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo, y todas las puertas de correccion y las mediciones de rendimiento aparecen como "not yet re-measured". El repo tiene 0 descargas, 0 likes y 0.0 GB declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del checkpoint base Gemma 4 12B; la model card de este paquete no la describe) |
| Parametros totales | 12B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en el paquete; el modelo base es de Google) |
| Formato de pesos | GGUF de origen (`gemma-4-12B-it-Q4_K_M.gguf`), empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repo | 0.0 GB declarados |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Generador | loom-port `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3`, generador `7742274` |

## Arquitectura y entrenamiento

Este paquete no incluye informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo subyacente: la model card solo documenta el pipeline de conversion. El checkpoint de origen es `lmstudio-community/gemma-4-12B-it-GGUF` en su variante `Q4_K_M` (revision `40b870b`), que a su vez es una cuantizacion del modelo Gemma 4 12B instruction-tuned de Google. No se detallan numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

La innovacion tecnica de este paquete es el propio pipeline de portado: `loom-port` genera programas `.loom` especificos para el hardware a partir del GGUF sin modificar los pesos, y `loom-serve` los ejecuta sobre AMDGPU. La tarjeta documenta un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) disenadas para verificar que la salida coincide con la referencia de llama.cpp sobre el mismo GGUF, pero ninguna tiene medicion registrada en este paquete ("not yet re-measured"). El pipeline incluye opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" en la tarjeta; existe una puerta de verificacion (`agent`) pero sin medicion registrada.
- Razonamiento / modo thinking: estado "not determined"; el campo `reasoning effort` figura como "not applicable".
- Decodificacion especulativa: "not applicable" en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream las tiene.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined"; la puerta `sampling` existe pero no tiene medicion registrada.
- Capacidades multilingues: no disponibles en la informacion del paquete.

## Casos de uso

- Servir un modelo de 12B en un APU AMD Strix Halo: el paquete esta disenado especificamente para gfx1151 y permite levantar un endpoint compatible con OpenAI en un Ryzen AI Max+ 395 sin depender de CUDA, usando `loom-serve` o Lemonade.
- Prototipado local de asistentes conversacionales: con 40.960 tokens de contexto y 4.096 de salida, el modelo puede mantener conversaciones multi-turno largas en una maquina de escritorio, siempre que se acepte la limitacion de una sola peticion concurrente.
- Evaluacion comparativa de runtimes en AMD: las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) estan pensadas para contrastar la salida de Loom frente a llama.cpp sobre el mismo GGUF, lo que convierte al paquete en una pieza util para validar la fidelidad numerica de `loom-serve`.
- Integracion en pipelines de CI para verificar kernels generados: la puerta `kernel_tests` compara los kernels generados contra implementaciones de referencia, y el flujo `loom-fetch` + `loom-serve` se puede automatizar en un job de integracion continua sobre hardware AMD.
- Despliegue de bajo coste en un unico nodo: al ser un unico proceso con una peticion concurrente y un pool de memoria fijo (`--pool_backing=fixed`), encaja en escenarios de demo, laboratorio o uso personal donde no se requiere escalado horizontal.
- Banco de pruebas para portar GGUF a Loom: el paquete sirve como ejemplo reproducible del flujo `loom-port` (generador sin LLM en el bucle) y de la estructura de archivos esperada (`model.json`, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo "are not yet re-measured", y que ninguna de las puertas de correccion tiene ejecucion registrada en este paquete.

| Puerta | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a referencias | no medido |
| `golden` | Tokens greedy y top-5 log-probs frente a llama.cpp, prompts cortos y documentos de 1k-32k | no medido |
| `compare` | Salida greedy frente a llama.cpp token a token | no medido |
| `kl` | Distancia de las probabilidades Loom frente al calculo exacto en f32 del mismo GGUF | no medido |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | no medido |
| `consistency` | Peticiones concurrentes frente a las mismas aisladas | no medido |
| `spec` | Decodificacion especulativa activada frente a desactivada | no medido |
| `agent` | Bucle multi-turno de tool calling frente a llama.cpp | no medido |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | no medido |
| `sampling` | Comportamiento de temperature, top_k, seed y penalizaciones | no medido |
| `logits` | Lectura de logits en host (`llm.logits on`) frente a llama.cpp | no medido |
| `decision` | Respuestas de decision (choice, score, noul probabilities) frente a llama.cpp | no medido |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el modelo es de 12B en Q4_K_M y el paquete esta orientado a memoria unificada de APU, no a VRAM discreta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unico hardware mencionado en la model card.
- Cabe en GPU de consumo: no se documenta soporte para GPUs NVIDIA ni para GPUs AMD discretas; el unico backend descrito es AMDGPU sobre Strix Halo.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull loom-draft/lmstudio-community-gemma-4-12B-it-loom`, aunque la model card advierte de que las versiones publicadas no pueden servirlo todavia), o compilacion manual de `loom-serve` desde el commit de `loom-port` `40c6eb6cf9` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han vuelto a realizar.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones, consume CPU mientras la GPU trabaja) y `--pool_backing=fixed` (pool de memoria reservado por adelantado).

## Comparativa con modelos similares

| Aspecto | Este paquete (Gemma 4 12B Q4_K_M en Loom) | `lmstudio-community/gemma-4-12B-it-GGUF` | llama.cpp con el mismo GGUF |
|---|---|---|---|
| Modelo subyacente | Gemma 4 12B IT | Gemma 4 12B IT | Gemma 4 12B IT |
| Formato | Programas `.loom` + `weights.loom` | GGUF | GGUF |
| Cuantizacion | Q4_K_M | Q4_K_M (y otras variantes) | Q4_K_M |
| Contexto | 40.960 tokens | no disponible en la informacion | no disponible en la informacion |
| Hardware | AMD Strix Halo (gfx1151) | Multiplataforma | Multiplataforma (CPU, CUDA, Metal, ROCm, etc.) |
| API | OpenAI-style `/v1/chat/completions` | Segun el runtime | Servidor OpenAI-style |
| Concurrencia | 1 peticion | no disponible | Configurable |
| Estado de verificacion | Puertas sin medicion registrada | Checkpoint de referencia | Referencia usada por las puertas |
| Licencia | MIT (paquete) | no disponible en la informacion | MIT (llama.cpp) |
| Madurez | Borrador, versiones publicadas no lo sirven | Publicado | Publicado |

## Limitaciones y advertencias

- Estado de borrador: la model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Correccion sin verificar: ninguna de las doce puertas de correccion tiene medicion registrada en este paquete ("not yet re-measured"), por lo que no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento sin medir: no hay datos de latencia ni throughput en Strix Halo.
- Concurrencia de 1 peticion: no es adecuado para cargas con multiples usuarios simultaneos.
- Sin vision ni audio: aunque el modelo upstream los soporta, Loom no los implementa en este paquete.
- Tool calling y modo thinking sin determinar: la tarjeta marca ambos como "not determined"; no se debe asumir su funcionamiento en produccion.
- Licencia: el paquete declara MIT, pero el modelo base es de Google y su licencia y terminos de uso no se detallan en la informacion proporcionada; conviene verificar los terminos del modelo upstream antes de un uso comercial.
- Idiomas: no disponibles en la informacion del paquete.
- Hardware restringido: el unico dispositivo soportado documentado es AMD Strix Halo (gfx1151); no hay soporte descrito para NVIDIA, Apple Silicon ni CPU.
- Repositorio sin traccion: 0 descargas, 0 likes y 0.0 GB declarados, lo que sugiere un artefacto experimental sin validacion comunitaria.
- La busqueda web no devolvio resultados relevantes sobre este modelo: los enlaces encontrados corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, sin relacion con el runtime AMD.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-12B-it-loom
- Modelo base en Hugging Face: https://huggingface.co/lmstudio-community/gemma-4-12B-it-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
