# florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt

## Resumen

Muse-Glimmer-1.5-30B-STQ-Basalt es una coleccion de cuantizaciones de tipo STQ (`PAIR1`) del modelo denso multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario florian862-art. El objetivo es ejecutar el modelo completo de 30B parametros en una sola GPU de 16 GB o 12 GB de VRAM, manteniendo fidelidad cercana a BF16 y un decodificado mas rapido que el checkpoint NVFP4 de referencia.

La cuantizacion se realiza directamente desde los pesos BF16 oficiales del modelo base con codificacion trellis estructurada sobre bloques rotados con Hadamard y asignacion adaptativa de bits por capa. Se ofrecen cuatro niveles: 3.50bpw-Attn4.00 (11.93 GiB de texto), 3.00bpw-Attn3.50 (10.47 GiB), 2.50bpw-Attn3.00 (9.00 GiB) y 2.00bpw-Attn2.50 (7.54 GiB), todos con embeddings, cabezal, encoder de vision ViT-G/14 y drafter especulativo DFlash-2 preservados del modelo original.

Es relevante porque permite desplegar un modelo multimodal de 30B en hardware de consumo (RTX 4090, 3090 o GPUs de 12 GB) sin recurrir a APIs externas, con licencia Apache 2.0 y soporte nativo en el motor Basalt desde la version v0.11.0. El repositorio acumula 351.063 descargas y 124 likes desde su creacion el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas, atencion + MLP SwiGLU), con encoder de vision ViT-G/14 y drafter especulativo DFlash-2 |
| Parametros totales | 30B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita; la documentacion menciona recomendar <=512K con `--kv-resident auto` en configuraciones con VRAM/RAM ajustada |
| Tipos de cuantizacion | STQ `PAIR1` en cuatro niveles: 3.50bpw-Attn4.00, 3.00bpw-Attn3.50, 2.50bpw-Attn3.00 y 2.00bpw-Attn2.50; embeddings y head en NVFP4, normas en BF16 |
| Idiomas soportados | Ingles, aleman y multilenguaje |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nativo de Basalt (libreria `basalt`, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros con 52 capas, cada una con proyecciones de atencion y MLP SwiGLU (260 proyecciones en total). Incluye un encoder de vision ViT-G/14 de 1.61 GiB para entrada image-text-to-text, embeddings y cabezal de salida en NVFP4 (1.41 GiB), normas centradas en BF16 y un drafter especulativo DFlash-2 de 1.74 GiB para decodificacion especulativa. El modelo es denso, no MoE.

Esta variante no reentrena el modelo: cuantiza los pesos BF16 oficiales de meta-models/Muse-Glimmer-1.5-30B mediante un pipeline de calibracion STQ propio. STQ `PAIR1` aplica codificacion trellis estructurada sobre bloques de pesos rotados con transformada de Hadamard, con asignacion adaptativa de bits por capa (tasas distintas para atencion y MLP, por ejemplo 3.50bpw en general y 4.00bpw en atencion). No se aportan datos sobre el dataset de entrenamiento, tokens vistos ni si hubo RLHF o DPO en el modelo base. El autor afirma que la cuantizacion reduce el KLD respecto a BF16 en un 28.2% frente al checkpoint NVFP4 de referencia, con un 94.27% de Top-1 en 6 de 6 dominios evaluados.

## Capacidades

- Generacion de texto y razonamiento en ingles y aleman, con soporte multilenguaje.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder ViT-G/14 incluido, activado con la opcion `--vision`.
- Decodificacion especulativa con el drafter DFlash-2 (`--spec 16`), que acelera la generacion frente al modo sin especulacion (`--spec 0`).
- Ejecucion en una sola GPU de 16 GB o 12 GB segun el nivel de cuantizacion elegido.
- Despliegue nativo en el motor Basalt (version v0.11.0 o superior), con soporte para Linux y Windows.
- Opcion de KV cache hibrida en VRAM/RAM (`--kv-resident auto`) en Linux para contextos largos.
- No se documentan capacidades de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso

- Despliegue local de un modelo multimodal de 30B en una unica GPU de 16 GB: el nivel 3.00bpw-Attn3.50 (10.47 GiB de texto) permite cargar el modelo completo con vision y drafter en una RTX 4090 o similar sin offloading agresivo.
- Analisis de imagenes en estaciones de trabajo con GPU de 12 GB: los niveles 2.50bpw y 2.00bpw reducen el peso textual a 9.00 GiB y 7.54 GiB, dejando margen para el encoder de vision y la KV cache.
- Generacion de texto en aleman e ingles en entornos sin conexion: la licencia Apache 2.0 y el formato local permiten integrar el modelo en aplicaciones internas sin depender de APIs.
- Servicio de chat con decodificacion acelerada: activando `--spec 16` con el drafter DFlash-2 se obtiene entre un 3% y un 43% mas de velocidad frente al checkpoint NVFP4 en configuraciones de 2x16 GB, segun el autor.
- Procesamiento de documentos con imagenes a gran contexto: la opcion `--kv-resident auto` en Linux permite extender la KV cache a RAM para contextos profundos (hasta 512K recomendado en configuraciones ajustadas).
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden reproducir las metricas de KLD y Top-1 frente a BF16 y NVFP4 usando los cuatro niveles publicados.
- Prototipado de pipelines de vision-lenguaje en Windows: el alivio automatico de unos 722 MiB de VRAM (offload de `token_embd` a RAM) facilita la carga en GPUs con memoria justa sin flags adicionales.

## Benchmarks y rendimiento

| Metrica | 3.50bpw-Attn4.00 vs NVFP4 | 3.00bpw-Attn3.50 vs NVFP4 |
|---|---|---|
| KLD respecto a BF16 | -28.2% | No disponible |
| Top-1 | 94.27% (6/6 dominios) | No disponible |
| VRAM texto | 11.93 GiB (-2.66 GiB) | 10.47 GiB |
| Velocidad decode `--spec 0` | No disponible | +18% |
| Velocidad decode `--spec 16` | No disponible | +3% a +43% (2x16 GB Split) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11.93 GiB de texto en 3.50bpw-Attn4.00; 10.47 GiB en 3.00bpw-Attn3.50; 9.00 GiB en 2.50bpw-Attn3.00; 7.54 GiB en 2.00bpw-Attn2.50. A esto se suman 1.41 GiB de embeddings/head, 1.61 GiB del encoder de vision (solo con `--vision`) y 1.74 GiB del drafter DFlash-2 (solo con `--spec 16`).
- GPUs recomendadas: RTX 4090 (24 GB) para los niveles altos con vision y especulacion; GPUs de 16 GB (RTX 4080, A4000) para el nivel 3.00bpw; GPUs de 12 GB (RTX 3060 12 GB, 4070) para los niveles 2.50bpw y 2.00bpw.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y modelos de 16 GB y 12 GB segun el nivel elegido.
- Opciones de despliegue: motor Basalt v0.11.0 o superior (binarios oficiales) o compilacion de la rama main; tambien soporta modo multi-GPU con `--gpu-mode peer`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es nativo de Basalt.
- Latencia y throughput: no se publican cifras absolutas; solo mejoras relativas del 18% en `--spec 0` y del 3% al 43% en `--spec 16` frente al checkpoint NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-STQ-Basalt (3.50bpw) | 30B densos | No disponible | KLD -28.2%, Top-1 94.27% | Apache 2.0 | Basalt v0.11.0+ |
| Muse-Glimmer-1.5-30B NVFP4 (meta-models) | 30B densos | No disponible | Referencia | Apache 2.0 | Basalt |
| Muse-Glimmer-1.5-30B BF16 (meta-models) | 30B densos | No disponible | Referencia original | Apache 2.0 | Basalt |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion STQ introduce perdida de fidelidad respecto a BF16; aunque el autor reporta un KLD inferior al de NVFP4, no se publican evaluaciones de tareas especificas (razonamiento, matematicas, codigo).
- El formato de pesos es exclusivo de Basalt; no es directamente compatible con vLLM, llama.cpp, Ollama, TGI ni safetensors.
- Requiere Basalt v0.11.0 o superior; la opcion `--kv-resident auto` solo esta disponible en Linux y puede ralentizar el decodificado en contextos profundos por el volcado a RAM.
- El alivio automatico de VRAM (offload de `token_embd`) puede degradar ligeramente la latencia en configuraciones muy ajustadas.
- El soporte de idiomas declarado se limita a ingles, aleman y multilenguaje sin evaluacion detallada; no se garantiza calidad en castellano u otros idiomas.
- Los datos de benchmarks y de rendimiento proceden del propio autor y no se acompanan de evaluaciones independientes.
- La licencia Apache 2.0 del modelo base se mantiene, pero el usuario debe verificar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Perfil del autor: https://huggingface.co/florian862-art
- Motor Basalt v0.11.0: https://github.com/jesdga95/basalt/releases/tag/v0.11.0
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Pull requests del autor en Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Pull request #3637: https://github.com/jesdga95/basalt/pull/3637
- Pull request #4461: https://github.com/jesdga95/basalt/pull/4461
- Pull request #1793: https://github.com/jesdga95/basalt/pull/1793
- Pull request #1887: https://github.com/jesdga95/basalt/pull/1887
- Pull request #2215: https://github.com/jesdga95/basalt/pull/2215
- Pull request #2422: https://github.com/jesdga95/basalt/pull/2422
- Licencia: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
