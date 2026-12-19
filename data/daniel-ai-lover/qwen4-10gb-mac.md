# Daniel-AI-Lover/qwen4-10gb-mac

## Resumen

`qwen4-10gb-mac` es un runtime en Python, publicado por Daniel-AI-Lover, que permite ejecutar el modelo `mlx-community/Qwen4-35B-A3B-4bit-text` (un MoE de 35B parametros totales y 3B activos, en cuantizacion de 4 bits) en aproximadamente 10 GiB de RAM unificada en Macs con Apple Silicon. El repositorio no contiene pesos: solo incluye codigo de ejecucion y una lista de expertos "calientes" de 18 KB (`calibration/qwen4_35b_a3b_k120_hot_ids.json`), de modo que los pesos oficiales Apache-2.0 se descargan por separado desde Hugging Face.

El problema que resuelve es el consumo de memoria: el checkpoint completo ocupa 31,26 GB en disco (29,11 GiB) y su ejecucion convencional con mmap-PLE requiere 18,39 GiB de RAM activa. Este runner mantiene residentes en Metal el nucleo del modelo (1,51 GiB) y 128 de los 256 expertos MoE por capa (8,44 GiB), y refresca los expertos restantes desde los shards safetensors mediante `os.pread` con `F_NOCACHE` en paralelo, ademas de leer la tabla PLE de n-gramas de 11,52 GB directamente desde SSD.

Es relevante porque demuestra que es posible reducir la memoria activa de 29,11 GiB a 9,95 GiB sin destruir la calidad del modelo de forma permanente, a costa de depender de macOS, de un commit concreto de `mlx-lm` (PR #2140) y de un rendimiento de decodificacion sensible al almacenamiento. El servidor expone una API compatible con OpenAI con streaming y tool calling en XML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, con tabla PLE de n-gramas en la capa 1; runtime MLX para Apple Silicon |
| Parametros totales | 35B (modelo base `Qwen/Qwen4-35B-A3B`) |
| Parametros activos | 3B (sufijo A3B) |
| Longitud de contexto | no disponible (se mencionan prompts de 18k tokens en pruebas con OpenCode) |
| Tipos de cuantizacion | 4 bits (checkpoint `Qwen4-35B-A3B-4bit-text`); el autor descarta 2-bit y 3bit_g128 por perdida severa de calidad |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y calibracion del repo; pesos upstream tambien Apache-2.0) |
| Formato de pesos | safetensors (shards del checkpoint upstream, no incluidos en el repo); runtime en Python con libreria `mlx` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura MoE de 35B parametros totales y 3B activos, distribuido en 256 expertos por capa, mas una tabla PLE (n-gramas) de 11,52 GB en la capa 1. El checkpoint utilizado es la conversion a 4 bits de `mlx-community/Qwen4-35B-A3B-4bit-text`, derivada de `Qwen/Qwen4-35B-A3B`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del repositorio no esta en el modelo sino en el runtime: mantiene en memoria 128 de 256 expertos por capa y refresca los expertos calientes cada 16 tokens de decodificacion mediante `ThreadPoolExecutor(16)` con `min_refresh_hits=2` y `max_swaps_per_layer=2`, aplicando reenrutamiento enmascarado con `k_keep=6`. La tabla PLE se lee desde SSD con 16 cabezas en paralelo a 1.152 B/token. El autor documenta que reducir estaticamente los pesos empeora la calidad: sustituir la tabla PLE por un vector medio de 4 KB duplica la perplejidad en ingles (10,03 a 22,63) y baja GSM8K de 470/500 (94,0%) a 440/500 (88,0%); podar de forma permanente de 256 a 128 expertos deja GSM8K en 15-16/25 (60-64%); y la cuantizacion RTN de 2 bits o 3bit_g128 lleva GSM8K a 0-32%.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B, con modo de pensamiento controlable (`enable_thinking=False` en las pruebas).
- Tool calling en formato XML a traves del servidor local compatible con OpenAI.
- Streaming de respuestas en la API local (`http://127.0.0.1:8080/v1`).
- Integracion con clientes de agentes como OpenCode mediante proveedor OpenAI-compatible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles; el checkpoint utilizado es la variante `-text`.
- Razonamiento matematico evaluado con GSM8K (22/25, 88,0%, en muestra pequena con `k_keep=6`).

## Casos de uso

- Asistente de codigo local en Mac: el servidor expone una API OpenAI-compatible en `127.0.0.1:8080/v1` que se conecta a OpenCode u otros clientes, permitiendo autocompletado y edicion de codigo sin salir del equipo y con unos 10 GiB de RAM.
- Agentes multi-paso con tool calling: el soporte de function calling en XML permite orquestar llamadas a herramientas desde un cliente compatible con OpenAI, con prompts largos de hasta 18k tokens verificados en prefill.
- Prototipado de aplicaciones de IA en portatiles Apple Silicon: desarrolladores que no disponen de GPU dedicada pueden probar un MoE de 35B en un Mac de 36 GiB de RAM unificada sin depender de la nube.
- Evaluacion de tecnicas de gestion de memoria en MoE: el repositorio sirve como banco de pruebas para investigar refresco dinamico de expertos, reenrutamiento enmascarado y lectura directa desde SSD con `F_NOCACHE`.
- Procesamiento por lotes offline de prompts largos: el prefill alcanza 466-469 tok/s en M3 Max, adecuado para tareas de resumen o clasificacion donde la latencia de decodificacion (29-44 tok/s) es menos critica.
- Servidor local para pruebas de integracion: el endpoint `/health` y la API compatible con OpenAI permiten montar un entorno de pruebas reproducible en CI local o en un Mac de desarrollo.
- Experimentacion con cuantizacion y poda: el autor documenta comparativas de PPL y GSM8K para distintas estrategias de reduccion, util como referencia para quien disena pipelines de compresion.

## Benchmarks y rendimiento

Datos verificados por el autor en Apple M3 Max con 36 GiB de RAM unificada:

| Configuracion | RAM activa / pico | Decodificacion corta | Prefill 18k tokens (OpenCode) | GSM8K (`enable_thinking=False`) |
|---|---|---|---|---|
| Baseline (mmap-PLE, 256 expertos en RAM) | 18,39 GiB | 34,12 tok/s | no disponible | 23/25 (92,0%) · 470/500 (94,0%) |
| Este runner (`M=16_h2_s2_pread16_plepread16`, `k_keep=6`) | 9,95 GiB / 10,11-10,16 GiB | 40,02 tok/s | 466-469 tok/s (29-44 tok/s decodificacion) | 22/25 (88,0%) (muestra pequena N=25) |

Advertencia del propio autor: el resultado de 22/25 en GSM8K es una comprobacion con N=25 sobre `k_keep=6`, no un benchmark de N=500. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: aproximadamente 10 GiB activos (9,95 GiB) y pico de 10,11-10,16 GiB en prompts cortos; 10,45-10,85 GiB en prompts de 18k tokens.
- Almacenamiento: 31,26 GB (29,11 GiB) para el checkpoint completo, que debe permanecer en disco.
- Plataforma: exclusivamente macOS en Apple Silicon (requiere `os.pread`, `fcntl.F_NOCACHE` y MLX Metal).
- GPU recomendadas: Apple M3 Max con 36 GiB de RAM unificada es la configuracion verificada; no hay datos para otros chips.
- GPU consumer NVIDIA (RTX 4090, etc.): no soportadas por este runtime.
- Despliegue: servidor Python local en `http://127.0.0.1:8080/v1` con endpoint `/health`; requiere `mlx-lm` en el commit `7b35ab57159442082a64f0a8282ea61b4940cd17` (PR #2140), porque `mlx-lm 0.32.2` de PyPI no incluye `qwen4_moe`. No se usa `trust_remote_code`.
- Latencia y throughput: 40,02 tok/s en decodificacion corta; 466-469 tok/s en prefill de 18k tokens; 29-44 tok/s en decodificacion tras ese prefill.

## Comparativa con modelos similares

| Modelo / runtime | Parametros | RAM activa | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen4-10gb-mac` (este repo) | 35B totales / 3B activos | 9,95 GiB | no disponible | Apache-2.0 | Hugging Face + GitHub |
| `mlx-community/Qwen4-35B-A3B-4bit-text` (baseline mmap-PLE) | 35B totales / 3B activos | 18,39 GiB | no disponible | Apache-2.0 | Hugging Face |
| Version podada estaticamente a 128 expertos | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | no disponible |
| Version con tabla PLE sustituida por vector medio | 35B totales / 3B activos | 18,39 GiB | no disponible | Apache-2.0 | no disponible |

Las dos ultimas filas son variantes descritas por el autor en sus pruebas controladas, no checkpoints publicados. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en macOS con Apple Silicon; no hay soporte para Linux, Windows ni GPU NVIDIA o AMD.
- Requiere fijar un commit concreto de `mlx-lm` (PR #2140); versiones estables de PyPI no cargan la arquitectura `qwen4_moe`.
- El rendimiento depende del almacenamiento SSD: el refresco de expertos y la lectura de la tabla PLE se hacen desde disco en cada ciclo.
- La calidad puede degradarse respecto al baseline: GSM8K pasa de 92,0% a 88,0% en la muestra pequena evaluada con `k_keep=6`, y la decodificacion tras prefill largo cae a 29-44 tok/s.
- El resultado de GSM8K con N=25 no es estadisticamente concluyente; el autor no publica un benchmark de N=500 para esta configuracion.
- El repositorio no incluye pesos: es necesario descargar 29,1 GiB adicionales y mantenerlos en disco.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 en codigo y pesos upstream; no se identifican restricciones adicionales para uso comercial, pero conviene verificar la licencia del modelo base `Qwen/Qwen4-35B-A3B`.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Daniel-AI-Lover/qwen4-10gb-mac
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Repositorio de codigo: https://github.com/virusxd521/qwen4-10gb-mac
- Repositorio de investigacion sobre inversion de gates: https://github.com/virusxd521/gate-inversion-paper
- PR de `mlx-lm` con soporte `qwen4_moe`: #2140 (commit `7b35ab57159442082a64f0a8282ea61b4940cd17`)
