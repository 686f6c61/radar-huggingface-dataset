# lxe/Qwen4-35B-A3B-q4x

## Resumen

Qwen4-35B-A3B-q4x es una cuantizacion pre-calculada del modelo Qwen/Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario lxe. Se trata de checkpoints EXL3 Trellis de 5,20 bits por peso (bpw) empaquetados en el formato propietario `.q4x`, disenados para ejecutarse con el motor `lxe/q4x` escrito en Rust sobre CUDA. El objetivo es claro: permitir que un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos se ejecute en configuraciones de escritorio economicas, en concreto dos RTX 3090, con una ventana de contexto de hasta 524.288 tokens.

La relevancia de esta ficha reside en que demuestra una via practica para servir modelos MoE grandes en hardware de consumo mediante cuantizacion agresiva con regularizacion Hessiana, decodificacion especulativa (MTP y DFlash-2) y un reparto de expertos entre dos GPU. El checkpoint principal ocupa 24,51 GB y, segun el autor, obtiene una divergencia KL de 0,0189 frente al modelo original, superando a una cuantizacion de 30,5 GB de la misma familia.

El repositorio incluye ademas utilidades auxiliares: un borrador especulativo MTP, un borrador DFlash-2, la torre de vision en BF16, una tabla N-gram cuantizada y varios overlays que permiten aplicar fine-tunes sobre el checkpoint base sin recargar el modelo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, con Multi-Token Prediction (MTP) y torre de vision multimodal |
| Parametros totales | 35.000 millones (según el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (según el nombre del modelo base) |
| Longitud de contexto | 524.288 tokens (configurable con `--ctx 524288`) |
| Tipos de cuantizacion | EXL3 Trellis 5,20 bpw (checkpoint principal); INT4+Q8 para el borrador MTP; INT4 para DFlash-2; Q8_0 para la tabla PLE; BF16 para la torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.q4x` (formato propietario del motor `lxe/q4x`, no GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El checkpoint q4x no reentrena el modelo: aplica una cuantizacion EXL3 Trellis de 5,20 bpw con regularizacion Hessiana (`α=256, σ=0.5`) y empaqueta los pesos en el formato `.q4x` del motor `lxe/q4x`. Segun el autor, esta receta alcanza una divergencia KL de 0,0189 respecto al modelo original, mejor que una cuantizacion de 30,5 GB de la misma familia (`UD-Q6_K_XL`).

El runtime anade varias innovaciones tecnicas: reparto de expertos entre dos GPU (`--topology expert-split --gpu0-expert-frac 0.42`), enrutamiento MoE calibrado top-16 por defecto (configurable a top-8 con `--moe-top-k 8`), decodificacion especulativa mediante un borrador MTP de 1207 pasos y un borrador ligero DFlash-2, cache KV en int8 y grafos CUDA. Tambien soporta overlays de atencion, LM head y writer que permiten cambiar fine-tunes por peticion sin recargar el modelo (0 ms de recarga). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B totales / 3A activos.
- Capacidad multimodal de vision mediante la torre `qwen4-vision.q4x` en BF16, cargada con `--vision-tower`.
- Decodificacion especulativa con dos borradores: MTP multi-paso (`--spec mtp`) y DFlash-2 (`--dflash2`).
- Enrutamiento MoE calibrado top-16 (por defecto) o top-8 estandar (`--moe-top-k 8`).
- Ventana de contexto de hasta 524.288 tokens con cache KV en int8.
- Soporte de overlays para aplicar fine-tunes (Swift, StyleTune, uncensored, openuncensored, orcarouter) por peticion sin recargar pesos.
- Orientado a agentes: el autor reporta 12/14 en una prueba de agentes Pi de 88 ensayos con el checkpoint Swift calibrado a top-16.
- No se dispone de informacion sobre soporte de tool calling, function calling ni capacidades multilingues especificas.

## Casos de uso

- Agentes autonomos de larga duracion: con 524.288 tokens de contexto y decodificacion especulativa MTP, el modelo puede mantener trazas de agente multi-paso y llamadas a herramientas sin truncar el historial, lo que encaja con el checkpoint Swift recomendado para agentes.
- Asistente de codigo en escritorio: el checkpoint de 24,51 GB cabe en dos RTX 3090 y permite servir un MoE de 35B con calidad cercana al original (KL 0,0189), adecuado para autocompletado y refactorizacion local sin depender de la nube.
- Analisis de documentos largos: la ventana de 524K tokens permite procesar libros, expedientes o repositorios completos en una sola pasada, con cache KV int8 para reducir el consumo de VRAM.
- Atencion al cliente multi-turno: el modelo puede gestionar conversaciones extensas con contexto persistente y, mediante overlays como StyleTune o Swift, adaptar el tono por peticion sin recargar el modelo.
- Procesamiento multimodal: la torre de vision BF16 (0,89 GB) permite tareas de descripcion de imagenes, extraccion de informacion de capturas o analisis de diagramas tecnicos en el mismo runtime.
- Evaluacion de fine-tunes sin coste de recarga: los overlays de atencion, LM head y writer permiten comparar variantes (Swift, uncensored, orcarouter) por peticion con 0 ms de recarga, util en pipelines de evaluacion A/B.
- Despliegue en estaciones de trabajo con 64 GB de RAM: la tabla PLE en Q8_0 (22,78 GB) y los bundles amalgam (48,73 GB) permiten ejecutar el modelo en maquinas con 64 GB de RAM sin GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente metricas internas:

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL vs. modelo original | 0,0189 | Checkpoint `qwen4-best-v2.q4x` (5,20 bpw) |
| Comparacion con `UD-Q6_K_XL` (30,5 GB) | Mejor KL | Segun el autor |
| Prueba de agentes Pi (88 ensayos) | 12/14 | Checkpoint Swift calibrado a top-16, `xhigh` |

## Requisitos de hardware

- VRAM estimada: el checkpoint principal ocupa 24,51 GB; sumando el borrador MTP (0,49 GB), la torre de vision (0,89 GB) y la tabla PLE Q8_0 (22,78 GB en RAM del host), el reparto entre dos RTX 3090 (24 GB cada una) es viable con `--gpu0-expert-frac 0.42`.
- GPU recomendadas: dos RTX 3090 (configuracion objetivo del autor, CUDA arch 86); el bundle amalgam de 67,93 GB requiere 128 GB+ de RAM del host.
- Cabe en GPU de consumo: si, en dos RTX 3090; no cabe en una unica GPU de 24 GB con el checkpoint completo.
- Opciones de despliegue: motor `lxe/q4x` (Rust + CUDA), servidor HTTP en el puerto 8090 con `q4x serve`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.q4x` es propietario.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-q4x (esta ficha) | 35B totales / 3B activos | 524.288 | `.q4x` / `lxe/q4x` | Apache 2.0 | Hugging Face, repo de 190,6 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors / transformers | Apache 2.0 | Hugging Face |
| `UD-Q6_K_XL` (mencionado por el autor) | 35B totales / 3B activos | no disponible | GGUF / llama.cpp | Apache 2.0 (heredada) | Hugging Face |
| Checkpoint Swift-Qwen4-35B-A3B-q4x | 35B totales / 3B activos | 524.288 | `.q4x` / `lxe/q4x` | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a modelos de otras familias.

## Limitaciones y advertencias

- El formato `.q4x` es propietario del motor `lxe/q4x`; no es compatible con llama.cpp, vLLM, Ollama ni TGI, lo que limita la portabilidad.
- La cuantizacion a 5,20 bpw introduce perdida de calidad medible (KL 0,0189); no es equivalente al modelo original en tareas sensibles.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Los overlays `uncensored`, `openuncensored` y `orcarouter` eliminan o atenuan los filtros de seguridad del modelo base; su uso en produccion requiere revision legal y de politica de contenido.
- El checkpoint principal no cabe en una unica GPU de 24 GB; el despliegue requiere dos GPU o el bundle amalgam con 128 GB+ de RAM.
- El repo ocupa 190,6 GB en total; la descarga selectiva de ficheros es obligatoria.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.
- No se especifica soporte de tool calling ni function calling; la idoneidad para agentes se apoya solo en la prueba interna Pi del autor.

## Enlaces

- Hugging Face: https://huggingface.co/lxe/Qwen4-35B-A3B-q4x
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor q4x: https://github.com/lxe/q4x
- Guia Pi y enrutamiento top-16: https://github.com/lxe/q4x/blob/main/docs/PI.md
- Estudio de cuantizacion y Pareto: ./QUANTIZATION.md (relativo al repo)
- Arquitectura del motor: https://github.com/lxe/q4x/blob/main/docs/ARCHITECTURE.md
- Overlay Swift: https://huggingface.co/lxe/Swift-Qwen4-35B-A3B-q4x-overlay
- Overlay StyleTune: https://huggingface.co/lxe/Qwen4-35B-A3B-StyleTune-q4x-overlay
- Overlay Uncensored: https://huggingface.co/lxe/Qwen4-35B-A3B-AtomicChat-Uncensored-q4x-overlay
- Overlay OpenUncensored: https://huggingface.co/lxe/Qwen4-35B-A3B-OpenUncensored-q4x-overlay
- Overlay OrcaRouter: https://huggingface.co/lxe/Qwen4-35B-A3B-OrcaRouter-Abliterated-q4x-overlay
- Checkpoint Swift completo: https://huggingface.co/lxe/Swift-Qwen4-35B-A3B-q4x
- Upstream Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Upstream StyleTune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Upstream Uncensored: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Upstream OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Upstream OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
