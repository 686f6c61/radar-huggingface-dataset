# MrKingLollipop/NemoChonk-Flash-Coder-280B-A24B-MLX-oQh2

## Resumen

NemoChonk-Flash-Coder-280B-A24B-MLX-oQh2 es un port nativo para Apple Silicon (MLX) del modelo `mistralai/NemoChonk-Flash`, publicado por el usuario MrKingLollipop. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 282,6 mil millones de parametros totales y 24,1 mil millones activos por token, disenado especificamente para tareas de codigo y flujos agenticos. Su ventana de contexto alcanza 1 millon de tokens.

La relevancia de esta ficha radica en que el port esta optimizado para ejecutarse en Macs con memoria unificada (64 GB y 128 GB) mediante cuantizacion agresiva de los expertos enrutados a 2 bits con rotacion Walsh-Hadamard (`oQh2`), reduciendo el checkpoint a 73,7 GiB. Ademas, incorpora un runner autocontenido en Python puro con offloading de expertos a NVMe, lo que permite ejecutar modelos de esta escala en hardware de consumo Apple sin swap.

El modelo hereda la arquitectura Mistral 5 con atencion lineal `Gated DeltaProduct`, atencion dispersa `SparseMQA` con indexador `DSA` top-2048, cabecera de decodificacion especulativa `MTP` de profundidad 3 y 336 expertos enrutados por capa (top-10), con los expertos no relacionados con codigo eliminados del tronco principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal `Gated DeltaProduct` (3-Householder) + `SparseMQA` NoPE con indexador `DSA` top-2048, `WideResidual` de 3 flujos y cabecera `MTP` de profundidad 3 |
| Parametros totales | ~282,6B (modelo base); checkpoint MLX ~73,7 GiB tras cuantizacion |
| Parametros activos | ~24,1B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Expertos enrutados en 2 bits (`oQh2`, bloque 256 Walsh-Hadamard + escalas Lloyd-Max); tronco compartido en 4 bits MLX (`group_size=64`); routers, gates, normas e indexador en FP32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | MLX (safetensors cuantizados, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo deriva de `mistralai/NemoChonk-Flash` y conserva su diseno Mixture-of-Experts con 336 expertos enrutados por capa y top-10 activos, junto con una arquitectura de atencion hibrida: aproximadamente el 75% de las capas usan `Gated DeltaProduct` (atencion lineal con estado recurrente O(1)) y el resto emplea `SparseMQA` con `n_kv_heads=1`, `head_dim=256` y un indexador `DSA` que selecciona los top-2048 tokens mas relevantes. Esta combinacion reduce drasticamente el coste del KV cache: 106.000 tokens de contexto ocupan aproximadamente 0,25 GiB. Se anaden tres flujos de residual (`WideResidual`) y una cabecera de decodificacion especulativa `MTP` de profundidad 3 con 512 expertos completos en `mtp.layers.0`.

El port MLX aplica dos optimizaciones principales sobre el modelo base: (1) cuantizacion de los expertos enrutados a 2 bits mediante rotacion Walsh-Hadamard por bloques de 256 y escalas de fila Lloyd-Max, reduciendo las 36 capas MoE principales en mas del 50% hasta 73,7 GiB totales; y (2) un recorte de expertos guiado por perfilado del router sobre trayectorias de codigo en TypeScript, Python, Swift y Rust, reteniendo 336 de los 512 expertos del tronco (mas del 96,4% de la masa de enrutamiento de codigo por capa) y manteniendo los 512 expertos completos en el drafter MTP. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de razonamiento configurable via `reasoning_effort` (`low`, `high`, `max`).
- Generacion de codigo en multiples lenguajes, con enfasis declarado en TypeScript, Python, Swift y Rust.
- Soporte para flujos agenticos y razonamiento multi-paso (etiquetado como `agentic`).
- Decodificacion especulativa integrada de profundidad 3 (`MTP`) para acelerar la generacion.
- Contexto largo de hasta 1M de tokens con KV cache reducido.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Vision, audio: no disponible.

## Casos de uso

- Asistente de programacion en IDE sobre Apple Silicon: el modelo puede generar y revisar codigo en TypeScript, Python, Swift y Rust con contexto de repositorio completo (hasta 1M de tokens) gracias a su KV cache de ~0,25 GiB para 106K tokens, lo que permite mantener el proyecto entero en memoria en un Mac de 128 GB.
- Refactorizacion de repositorios grandes: con 1M de tokens de contexto, se pueden pasar ficheros completos de un monorepo y pedir cambios coherentes entre modulos sin trocear el contexto.
- Agentes de codigo multi-paso: el modelo esta entrenado y perfilado para trayectorias agenticas, por lo que es adecuado para bucles de edicion-verificacion con herramientas externas en pipelines de CI/CD o entornos de desarrollo automatizado.
- Generacion de tests y documentacion tecnica: la combinacion de razonamiento configurable y contexto largo permite producir suites de pruebas y documentacion a partir de codigo fuente extenso.
- Ejecucion local en portatiles Apple de 64 GB o 128 GB: el runner incluido con offloading a NVMe permite ejecutar el modelo completo en memoria unificada sin swap, habilitando escenarios de desarrollo offline o con requisitos de privacidad.
- Prototipado de algoritmos y matematica aplicada: el modo de razonamiento `high`/`max` y la ventana de 1M tokens son utiles para derivar algoritmos (por ejemplo, Tarjan, caches LRU thread-safe) y validar implementaciones en varios lenguajes.
- Investigacion en decodificacion especulativa: la cabecera `MTP` de profundidad 3 con 512 expertos permite experimentar con tecnicas de aceptacion de borradores en inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son mediciones del autor sobre un modelo hermano (Nano 95B) en un M5 Max de 128 GB: ~72-81 tok/s en contexto corto y ~70,5 tok/s con 106K tokens usando `depth=3` MTP. No se ofrecen cifras para este checkpoint de 280B.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint completo ocupa 73,7 GiB; el autor indica que el modelo "422B Flash" (referencia al ecosistema) corre en ~47-75 GiB de memoria unificada con offloading a NVMe.
- GPU recomendadas: Apple Silicon con 64 GB o 128 GB de memoria unificada (M-series Max/Ultra). No es compatible con GPUs NVIDIA/AMD en su formato MLX nativo.
- Cabe en GPU de consumo: si, en Macs con 64 GB o 128 GB de memoria unificada; no en GPUs de consumo convencionales de 24 GB.
- Opciones de despliegue: `nemochonk_mlx_runner.py` (runner incluido, MLX puro sin extensiones C++), `mlx-lm` (API compatible), y `oMLX` de forma nativa.
- Offloading: el runner incluye un `SlotCache` de expertos con `os.preadv` zero-copy sobre NVMe, 24 hilos, eviccion por frecuencia decaida y `read_ahead` asincrono para chunked-prefill.
- Latencia y throughput: no disponible para este checkpoint concreto; el autor reporta ~70,5 tok/s a 106K tokens para el modelo Nano 95B en M5 Max 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-Coder-280B-A24B-MLX-oQh2 | ~282,6B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight | Hugging Face (MLX) |
| mistralai/NemoChonk-Flash (base) | ~282,6B / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Nano 95B (variante mencionada por el autor) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta cuantizado a 2 bits en los expertos enrutados, lo que puede degradar la calidad frente al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El recorte de expertos (336 de 512 en el tronco) esta perfilado para codigo en TypeScript, Python, Swift y Rust; el rendimiento en otras tareas o lenguajes puede verse afectado de forma no medida.
- No se especifican idiomas soportados; el comportamiento multilingue es incierto.
- La licencia Mistral 5 Ecosystem Open-Weight impone condiciones de uso comercial que deben revisarse en `LICENSE.md` antes de desplegar en produccion.
- El modelo solo se distribuye en formato MLX; no es directamente ejecutable en GPUs NVIDIA/AMD sin reconversion.
- Riesgo de alucinacion y sesgos: no disponible (no se documentan en la informacion proporcionada).
- El offloading a NVMe introduce dependencia del rendimiento del almacenamiento SSD y puede degradar la latencia frente a ejecucion 100% en RAM.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-Coder-280B-A24B-MLX-oQh2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash
- Licencia: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-Coder-280B-A24B-MLX-oQh2/blob/main/LICENSE.md
- Runner incluido: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-Coder-280B-A24B-MLX-oQh2/blob/main/nemochonk_mlx_runner.py
