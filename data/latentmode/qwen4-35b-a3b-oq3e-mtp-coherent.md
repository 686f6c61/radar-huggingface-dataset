# latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent

## Resumen

Qwen4-35B-A3B-oQ3e-mtp-coherent es una cuantizacion de 3 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente latentmode en Hugging Face. Se trata de un build para MLX (el framework de Apple para silicio propio) generado con la herramienta oMLX a partir de los pesos oficiales en BF16. El modelo base es un Mixture of Experts (MoE) con arquitectura hibrida que combina capas de atencion lineal Gated DeltaNet con capas de atencion QSA, orientado a tareas multimodales de imagen-texto.

La particularidad de este build frente al publicado por mlx-community es un ajuste del parametro `hard_cap_bpw` de 3.8 a 3.95, lo que fuerza que todas las proyecciones del tronco queden en 8 bits de forma uniforme. Esto permite activar el kernel de verificacion fusionado de Qwen4 en oMLX, que de otro modo cae a un camino generico cuando las capas mezclan precisiones. El coste es de 0.43 GiB adicionales respecto al build publico de oQ3e.

El modelo ocupa 31.3 GB en disco (29.2 GiB) repartidos en 7 shards de SafeTensors, con 17.24 GiB de pesos residentes y 11.92 GiB de tabla n-gram PLE que puede descargarse a SSD. Esta pensado para ejecutarse en equipos Apple Silicon con memoria unificada, y la model card documenta mediciones concretas en un M4 Pro de 48 GB, incluyendo contexto de hasta 235.801 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet (linear_attn) + 10 capas QSA attention |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | 35B-A3B segun el nombre del modelo base (dato no desglosado en la informacion disponible) |
| Longitud de contexto | Hasta 235.801 tokens verificados en la model card (sin limite nominal declarado) |
| Tipos de cuantizacion | 3 bits para expertos enrutados (afin, grupo 64); tronco completo en 8 bits (group_size=64) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (7 shards), libreria MLX |
| Bits por peso | 3.907 bpw (backbone de lenguaje), 4.409 bpw (checkpoint completo) |
| Tamano en disco | 31.3 GB / 29.2 GiB (17.24 GiB pesos residentes + 11.92 GiB tabla PLE) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida poco convencional: 30 de sus 40 capas usan Gated DeltaNet (atencion lineal con estado recurrente constante), mientras que las 10 restantes usan QSA attention con 2 cabezas KV. Esta combinacion mantiene bajo el crecimiento del KV-cache en contexto largo, lo que la model card cuantifica: pasar de 49.2K a 118.2K tokens solo anade 2.5 GB de memoria wired. El modelo es un MoE con expertos enrutados cuantizados a 3 bits, mientras que el tronco (proyecciones de atencion, hyper-connections, lm_head) se mantiene en 8 bits.

Este repositorio concreto no entrena el modelo: es una cuantizacion post-entrenamiento generada con oMLX en el commit `7ddbe4b` a partir de los pesos BF16 oficiales. La innovacion tecnica del build es la coherencia de precisiones: al fijar `hard_cap_bpw=3.95` con `target_bpw=3.90`, las cuatro proyecciones de entrada de Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`) de cada capa comparten formato de 8 bits, eliminando las 23 de 30 capas GDN con formatos mixtos del build publico. Tambien quedan uniformes los 247 tensores de hyper-connection y los 31 de atencion. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (thinking) activable y desactivable.
- Generacion de codigo: la model card reporta 157/164 (95.7%) en HumanEval con thinking activado.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con archivos de tokenizer y processor propios de Qwen4.
- Seguimiento de instrucciones en contexto muy largo: needle-in-a-haystack exacto a 12.5K, 49.262, 118.166 y 235.801 tokens.
- Decodificacion especulativa mediante el drafter DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2), cuantizado a 4 bits grupo 64, bloque 4, con verificacion adaptativa.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: el modelo mantiene needle exacto a 235.801 tokens, por lo que puede procesar contratos, expedientes o bases de codigo completas en una sola pasada sobre un Mac con 48 GB de memoria unificada.
- Asistencia de programacion en el escritorio: con 102.4 tok/s en decodificacion de codigo corto y 95.7% en HumanEval con thinking, es viable como copiloto local en un M4 Pro sin depender de la nube.
- Procesamiento multimodal de capturas y documentos escaneados: el pipeline image-text-to-text permite extraer y razonar sobre contenido de imagenes dentro de flujos de digitalizacion.
- Replay de contexto cacheado: con 235.796 tokens cacheados, el TTFT baja a 1.24 s, lo que habilita sesiones de analisis repetido sobre el mismo corpus sin recalcular el prefill.
- Investigacion sobre cuantizacion MLX: sirve como referencia reproducible para estudiar el efecto de la coherencia de precisiones en kernels fusionados, comparando directamente con mlx-community/Qwen4-35B-A3B-oQ3e-mtp.
- Despliegue en estaciones de trabajo Apple Silicon con requisitos de privacidad: al ejecutarse integramente en local con licencia Apache 2.0, encaja en entornos donde los datos no pueden salir del equipo.
- Prototipado de pipelines RAG de contexto largo: la combinacion de bajo crecimiento de KV-cache y offload de la tabla PLE a SSD permite iterar sobre recuperacion aumentada con ventanas de mas de 100K tokens.

## Benchmarks y rendimiento

Mediciones de la model card en Apple M4 Pro (20 nucleos GPU, 48 GB, ~273 GB/s, macOS 27.0), oMLX commit `7ddbe4b`, con drafter DFlash2, temperature=0:

| Carga / contexto | Prefill | TTFT | Decodificacion | DFlash2 tok/cycle | Memoria wired | Needle |
|---|---:|---:|---:|---:|---|---|
| Codigo corto (5 × 1024, greedy) | 386.1 tok/s | — | 102.4 tok/s | 3.18 | 18.0–18.7 GB | — |
| Codigo con thinking (HumanEval 164) | — | — | 117.8 tok/s (95.7%) | — | 18.0–18.7 GB | — |
| Prosa corta (5 × 1024, greedy) | 278.4 tok/s | — | 70.6 tok/s | 1.94 | 18.0–18.7 GB | — |
| 12.5K contexto | 765.1 tok/s | — | 65.1 tok/s | 1.91 | — | 5/5 exacto |
| 49.262 tokens | 727.4 tok/s | 67.7 s | 63.6 tok/s | 2.12 | 24.3 GB | Exacto |
| 118.166 tokens | 740.1 tok/s | 159.7 s | 57.4 tok/s | 1.98 | 26.8 GB | Exacto |
| 235.801 tokens (frio) | 643.0 tok/s | 366.7 s | 49.8 tok/s | 2.02 | 31.5 GB | Exacto |
| 235.801 tokens (replay cacheado) | — | 1.24 s | 55.2 tok/s | 2.13 | 26.6 GB | Exacto |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria: 18.0–18.7 GB de RAM activa al cargar con offload de la tabla PLE a SSD; 26.8 GB wired a 118K de contexto y 31.5 GB a 235.8K.
- El build es 3.4–3.6 GB mas ligero en RAM que mlx-community/Qwen4-35B-A3B-oQ4e-mtp (21.7–22.1 GB).
- Hardware verificado: Apple M4 Pro de 20 nucleos GPU y 48 GB de memoria unificada. No hay datos de otros chips Apple Silicon en la informacion disponible.
- No esta pensado para GPU NVIDIA: la libreria es MLX y los pesos estan en formato safetensors para Apple Silicon.
- Despliegue: oMLX (commit `7ddbe4b`), con `qwen4_ple_ssd_offload: true`, `memory_guard_custom_ceiling_gb: 36.0` e `iogpu.wired_limit_mb=0` (tope wired de 37.4 GB de macOS).
- Requiere el drafter DFlash2 cuantizado a 4 bits; sin el, las cifras de velocidad no aplican segun el autor.
- Throughput de referencia: 102.4 tok/s en codigo corto, 49.8 tok/s a 235.8K tokens; prefill de 643–765 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tronco | Capas GDN mixtas | RAM al cargar | Licencia |
|---|---|---|---|---|---|---|
| latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent | ~56,8B totales | 3-bit expertos / 8-bit tronco | 8-bit uniforme | 0/30 | 18.0–18.7 GB | apache-2.0 |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | ~56,8B totales | 3-bit expertos / tronco mixto | 5/6/8-bit | 23/30 | no disponible | apache-2.0 (segun repo base) |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | ~56,8B totales | 4-bit | no disponible | no disponible | 21.7–22.1 GB | apache-2.0 (segun repo base) |

La ventaja de este build frente al oQ3e publico es la coherencia de precisiones que activa el kernel de verificacion fusionado, a cambio de 0.43 GiB mas de disco. Frente al oQ4e es entre 3.4 y 3.6 GB mas ligero en RAM, con decodificacion ligeramente inferior a 49.262 tokens (63.6 vs 68.2 tok/s, dato no confirmado por el autor).

## Limitaciones y advertencias

- Build de comunidad independiente: no esta afiliado ni respaldado por Qwen, mlx-community ni los autores de oMLX.
- Requiere `trust_remote_code`: incluye cuatro archivos Python de tokenizer y processor de Qwen4 que deben inspeccionarse antes de habilitarlo.
- Las cifras de rendimiento dependen fuertemente de la version de oMLX y del drafter DFlash2; sin el drafter no son aplicables.
- A 235.801 tokens en frio se alcanzo el limite de prefill de 32.4 GB en torno a los 203K, con liberacion y throttling de la ANE.
- El limite de contexto practico esta condicionado por la memoria unificada del equipo: 48 GB permite llegar a 235.8K, pero con 31.5 GB wired.
- Cuantizacion de 3 bits en los expertos: cabe esperar cierta perdida de calidad frente al BF16 original, no cuantificada en la informacion disponible.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.
- Uso comercial permitido por la licencia Apache 2.0, pero sin soporte ni garantias del autor del build.

## Enlaces

- Hugging Face: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de referencia oQ3e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Build oQ4e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Herramienta oMLX: https://github.com/jundot/omlx
