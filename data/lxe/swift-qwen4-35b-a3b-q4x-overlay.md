# lxe/Swift-Qwen4-35B-A3B-q4x-overlay

## Resumen

`lxe/Swift-Qwen4-35B-A3B-q4x-overlay` es un overlay de atencion de 1,36 GB extraido del fine-tune `ukisai/Swift-Qwen4-35B-A3B`, pensado para el motor de inferencia `lxe/q4x`. No es un modelo completo: contiene unicamente las 130 proyecciones densas de atencion que difieren respecto al modelo base `Qwen/Qwen4-35B-A3B` (30 capas GDN y 10 capas QSA), cuantizadas en `Q8_0`. El resto de tensores del fine-tune (expertos MoE enrutados, expertos compartidos, routers, embeddings, tabla N-gram de 41 GB y `lm_head`) son 100% identicos bit a bit al modelo base, segun la propia model card.

Su relevancia practica es que permite alternar entre Qwen4 base y Swift por peticion con 0 ms de recarga, sin duplicar el checkpoint completo. Combinado con `qwen4-best-v2.q4x` y, opcionalmente, `swift-qwen4-best-v2.q4x` para paridad exacta de expertos, el autor reporta mejoras de precision y una reduccion del 34% en tiempo de ejecucion frente a la variante de 8 expertos en un conjunto de 7 tareas de codigo, sistema operativo, navegador, finanzas y terminal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay de atencion sobre Qwen4-35B-A3B (MoE con capas GDN y QSA) |
| Parametros totales | No disponible (el overlay contiene 130 matrices de atencion; el modelo base es de 35B) |
| Parametros activos | No disponible (la model card menciona top-8 y top-16 calibrado, sin cifra de parametros activos) |
| Longitud de contexto | Hasta 524288 tokens en la configuracion de ejemplo (`--ctx 524288`) |
| Tipos de cuantizacion | `Q8_0` para las 130 matrices de atencion; el checkpoint base usa `q4x`, `int8` KV y `int4-q8d` en MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.q4x` (formato propietario del motor `lxe/q4x`) |

## Arquitectura y entrenamiento

El overlay no introduce una arquitectura nueva: es un conjunto de pesos de atencion extraidos por comparacion tensor a tensor entre `ukisai/Swift-Qwen4-35B-A3B` y `Qwen/Qwen4-35B-A3B`. De las 1.005 tensores comparados, 130 proyecciones densas de atencion cambiaron tras el fine-tune; el resto permanecio identico. Esas 130 matrices corresponden a 30 capas GDN (Gated Delta Network) y 10 capas QSA (Qwen Sparse Attention), lo que confirma una arquitectura hibrida con atencion lineal/selectiva y capas MoE.

El fine-tune Swift se distribuye como overlay porque el autor del motor `q4x` disena un sistema de rutas composables: el modelo base `qwen4-best-v2.q4x` se carga una vez y los overlays se activan por peticion. La model card no documenta el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO. Como innovacion operativa, el sistema permite combinar rutas (`swift+styletune`, `swift+openuncensored`) y usar decodificacion especulativa via MTP (`--spec mtp --burst-edit`) con KV en `int8`.

## Capacidades

- Generacion de texto y razonamiento en modo `xhigh` (T=1.0, top_p=0.95, top_k=20).
- Programacion y tareas de terminal, sistema de archivos y sistema operativo (segun las 6 tareas de codigo/OS/FS del gauntlet).
- Tareas de navegador, finanzas y terminal (el gauntlet cubre 7 tareas independientes).
- Enrutamiento MoE calibrado top-16 con normalizacion top-8 preservada (`token_alpha`), sin reentrenamiento.
- Composicion de overlays por peticion y cambio entre base y Swift con 0 ms de recarga.
- Decodificacion especulativa con MTP y KV en `int8`.
- Soporte de torre de vision en la configuracion de ejemplo (`--vision-tower`), aunque no se detalla si el overlay afecta a la vision.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en terminal: el modelo puede ejecutar tareas de edicion, compilacion y depuracion en un PTY; la model card reporta exito en la tarea Buckyball (PTY) con 94,8 s y cero bucles.
- Atencion al cliente automatizada: con contexto de hasta 524288 tokens y KV en `int8`, puede mantener conversaciones multi-turno largas sin recargar el checkpoint.
- Enrutado de modelos por peticion: un mismo servidor `q4x serve` puede servir Qwen4 base y Swift alternando el overlay, util para comparar calidad en produccion sin duplicar VRAM.
- Pipelines de CI/CD con razonamiento controlado: el modo `xhigh` con top-16 calibrado reduce tiempo de pared (30,6 s de media frente a 46,4 s con 8 expertos) y evita bucles de sobre-razonamiento.
- Analisis financiero y tareas de navegador: el gauntlet incluye tareas de finanzas y navegador, por lo que el overlay esta calibrado para ese tipo de flujos.
- Personalizacion de estilo o desbloqueo: al ser overlay composable, se puede combinar con `styletune` u `openuncensored` sin reentrenar el modelo base.
- Despliegue con vision: la configuracion de ejemplo carga `qwen4-vision.q4x`, lo que permite tareas multimodal si el resto de rutas estan activas.

## Benchmarks y rendimiento

Datos del gauntlet de 88 ensayos con Pi Agent (`q4x serve`, top-16 calibrado + `xhigh`):

| Setup | Effort | 7 tareas | 6 tareas codigo/OS/FS | Bucles / timeouts | Tiempo medio | Tokens medios | Buckyball (PTY) |
|---|---|---:|---:|---:|---:|---:|---|
| Swift + 16 cal (por defecto) | xhigh | 12/14 (85,7%) | 11/12 (91,7%) | 0 | 30,6 s | 5.690 | Pass (94,8 s) |
| Swift + 8 | xhigh | 12/14 (85,7%) | 11/12 (91,7%) | 0 | 46,4 s | 9.261 | Fail (pantalla en blanco) |
| Vanilla + 16 cal | xhigh | 11/14 (78,6%) | 10/12 (83,3%) | 1 (bucle de 24,5K) | 41,7 s | 8.052 | — |
| Vanilla + 8 | high | 11/14 (78,6%) | 11/12 (91,7%) | 1 (timeout de 180 s) | 37,3 s | 6.894 | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El overlay ocupa 1,36 GB en disco y se carga junto al checkpoint base `qwen4-best-v2.q4x`; la VRAM total depende del checkpoint base, no del overlay.
- La configuracion de ejemplo usa `--topology expert-split --gpu0-expert-frac 0.42`, pensada para repartir expertos entre al menos dos GPU.
- GPU recomendadas: no disponibles de forma explicita; el reparto por fraccion de expertos sugiere GPU de datacenter (A100/H100) o consumer de gama alta con suficiente VRAM para el modelo de 35B en `q4x`.
- Cabe en consumer GPU: no disponible; depende del checkpoint base y de la cuantizacion `q4x`.
- Opciones de despliegue: `q4x serve` (motor propio), con `--spec mtp`, `--kv-mode int8` y `--ctx 524288`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo de pared medio de 30,6 s y 5.690 tokens medios por tarea en el gauntlet con Swift + 16 calibrado + `xhigh`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento gauntlet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-q4x-overlay | Overlay de 130 matrices sobre 35B MoE | Hasta 524288 | 12/14 (85,7%), 30,6 s medios | Apache 2.0 | HF (overlay) + motor `q4x` |
| Swift-Qwen4-35B-A3B-q4x (checkpoint completo) | 35B MoE (top-8/top-16) | Hasta 524288 | 12/14 (85,7%), 46,4 s con 8 expertos | Apache 2.0 | HF |
| Qwen4-35B-A3B base (Vanilla + 16 cal) | 35B MoE | Hasta 524288 | 11/14 (78,6%), 41,7 s | Apache 2.0 | HF |
| Qwen4-35B-A3B base (Vanilla + 8, high) | 35B MoE | Hasta 524288 | 11/14 (78,6%), 37,3 s | Apache 2.0 | HF |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el checkpoint base `qwen4-best-v2.q4x` y el motor `lxe/q4x`; no funciona con vLLM, llama.cpp ni transformers estandar.
- El overlay solo contiene atencion; para paridad exacta de expertos con Swift hay que anadir `--expert-weights-from swift-qwen4-best-v2.q4x`.
- Los benchmarks presentados son del autor y de un gauntlet propio de 7 tareas, no de suites estandar; no son directamente comparables con MMLU o HumanEval.
- No se documentan sesgos, idiomas soportados ni datos de entrenamiento del fine-tune Swift.
- Licencia Apache 2.0 permite uso comercial, pero el formato `.q4x` y el motor son de un tercero (`lxe`); conviene revisar la licencia del motor antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- El contexto de 524288 tokens depende de la configuracion del motor y del KV en `int8`; no se garantiza en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/lxe/Swift-Qwen4-35B-A3B-q4x-overlay
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Checkpoint base q4x: https://huggingface.co/lxe/Qwen4-35B-A3B-q4x
- Checkpoint Swift q4x: https://huggingface.co/lxe/Swift-Qwen4-35B-A3B-q4x
- Motor de inferencia: https://github.com/lxe/q4x
- Documentacion del gauntlet Pi: https://github.com/lxe/q4x/blob/main/docs/PI.md
