# dgaglioni/Hy4-Flash-FullW8A16-EngramINT8

## Resumen

Hy4-Flash-FullW8A16-EngramINT8 es una cuantizacion de precisión mixta del modelo multimodal Tencent Hy4-flash (220.252.651.774 parámetros totales, 11.300 millones activos en texto y 430 millones en visión, según la model card), desarrollada por el usuario dgaglioni. El checkpoint combina una cuantizacion W8A16 del tronco completo con tablas de embedding Engram en INT8, reduciendo el peso en disco de 294,32 GB (BF16 con Engram) a 226,60 GB, es decir, un ahorro de 67,72 GB. Está pensado para ejecutarse en configuraciones de 2 a 6 GPUs de 24 GB (entre 48 y 144 GB de VRAM) mediante el motor QEngine.

El modelo base es un transformer MoE multimodal con arquitectura híbrida de atención (12 capas DSA y 30 capas SWA), 41 capas de expertos enrutados con 512 expertos por capa, contexto nativo de 1 millón de tokens y un borrador especulativo DFly2 integrado de 5 capas. La cuantizacion afecta a 434 matrices lineales no enrutadas (proyecciones de atención, MLP denso de la capa 0, expertos compartidos, proyecciones latentes del MoE, proyecciones lineales de Engram y el borrador DFly2), pasando de 11,53 GB en BF16 a 5,86 GB en W8A16 con un error relativo L2 medio de reconstruccion del 0,661 %.

Su relevancia actual reside en que permite desplegar un modelo de 220B parámetros multimodales en hardware de consumo (4× RTX 3090, 96 GB de VRAM), con un rendimiento medido en el banco club-3090 que supera al de la variante con tronco en BF16: 67,0 en narrativa, 91,6 en código, 47,8 tok/s en decodificacion a 10K y 988 tok/s en prefill a 90K. El principal caveat es que requiere el motor QEngine (rama hy4-flash), ya que vLLM, SGLang y Transformers no cargan los formatos I8 de Engram ni las capas mixtas W8A16 del tronco y DFly2 de forma nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención híbrida (12 DSA + 30 SWA), 41 capas de expertos enrutados (512 expertos/capa), Engram multi-head embeddings y borrador especulativo DFly2 de 5 capas |
| Parametros totales | 220.252.651.774 |
| Parametros activos | 11.300 millones en texto + 430 millones en visión (según model card) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | W8A16 (grupo simétrico de 128, `pack-quantized` de compressed-tensors) para expertos MoE enrutados, tronco no enrutado y DFly2; INT8 por fila simétrico para tablas Engram; BF16/F32 para tensores sensibles (`q_b_proj`, `kv_b_proj`, `mlp.gate`, Indexer, iHC, norms) y para embeddings de tokens y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors (148 shards; I32 empaquetado + BF16 weight_scale + I64 weight_shape en compressed-tensors; I8 + BF16 weight_scale en Engram) |

## Arquitectura y entrenamiento

El modelo base Tencent Hy4-flash emplea una arquitectura transformer con mezcla de expertos (MoE) y atención híbrida: 12 capas de atención DSA (probablemente Deep Sparse Attention) y 30 capas de atención SWA (Sliding Window Attention), con 41 capas de expertos enrutados que contienen 512 expertos cada una y operaciones `gate`/`up`/`down`. Incorpora además tablas de embedding Engram multi-head en las capas 1, 11, 21 y 31, un MLP denso en la capa 0, expertos compartidos, proyecciones latentes del MoE, un módulo Indexer, iHC y un borrador especulativo DFly2 de 5 capas con `hidden_correction` que habilita decodificacion especulativa nativa.

La cuantizacion de este checkpoint, realizada por dgaglioni, aplica W8A16 con grupo simétrico de 128 a las 434 matrices lineales no enrutadas y a los expertos MoE enrutados (150,90 GB), e INT8 por fila simétrico a las tablas Engram (64,68 GB, frente a 126,72 GB en BF16). Los tensores sensibles se mantienen en BF16/F32, y los embeddings de tokens y `lm_head` permanecen sin cuantizar en BF16 (1,48 GB). El checkpoint incluye además un prior de enrutamiento equilibrado por dominio (`expert_prior.bin`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millón de tokens.
- Razonamiento con modo thinking (la model card distingue ejecucion con thinking ON en nivel `high` y thinking OFF).
- Comprension de imagen y texto (pipeline `image-text-to-text`), con 430 millones de parámetros dedicados a visión.
- Generacion de codigo: el banco club-3090 reporta 91,6 en la prueba de código.
- Razonamiento matemático y extraccion de datos estructurados (pruebas `reasonmath-15` y `dataextract-15` del pack club-3090).
- Tool calling y function calling (prueba `toolcall-15`).
- Seguimiento de instrucciones y salida estructurada (pruebas `instructfollow-15` y `structoutput-15`).
- Capacidades agénticas multi-paso (prueba `hermesagent-20` y `cli-40`).
- Decodificacion especulativa integrada mediante el borrador DFly2 de 5 capas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de un modelo de 220B en estaciones de trabajo con 4× RTX 3090 (96 GB): la cuantizacion W8A16 permite mantener 273 de 512 expertos por capa en VRAM (53,3 %) y reduce la RAM de host fijada a 112,94 GiB, haciendo viable la inferencia local de un modelo de esta escala.
- Atencion al cliente automatizada con contexto largo: el contexto nativo de 1 millón de tokens permite gestionar historiales de conversacion extensos y documentacion de producto sin truncamiento.
- Generacion de codigo en produccion: el rendimiento medido de 91,6 en la prueba de código y el soporte de tool calling lo hacen adecuado para pipelines de CI/CD y asistentes de programacion integrados.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas y documentos escaneados junto con texto en tareas de extraccion y resumen.
- Agentes autonomos multi-paso: las pruebas `hermesagent-20` y `cli-40` del pack club-3090 evaluan flujos agénticos y de linea de comandos, adecuados para automatizacion de tareas con llamadas a herramientas.
- Extraccion de datos estructurados: la prueba `dataextract-15` respalda su uso en conversion de texto libre a JSON u otros formatos estructurados en pipelines ETL.
- Razonamiento matemático asistido: con thinking ON alcanza 129/150 en precision@1 en el 8-Pack de club-3090, util para tutoria o verificacion de calculos.
- Inferencia de alto throughput en servidores: 988 tok/s de prefill a 90K y 47,8 tok/s de decodificacion a 10K en 4× RTX 3090 lo hacen apto para servicios con concurrencia moderada.

## Benchmarks y rendimiento

Resultados medidos con club-3090 (v0.12.0, commit d2b5cce1, 2026-11-21) y benchlocal-cli v0.11.0 en 4× RTX 3090 a 290 W:

| Prueba | Este checkpoint (FullW8A16) | Variante BF16 Trunk |
|---|---|---|
| Narrativa (throughput) | 67,0 | 63,1 |
| Codigo (throughput) | 91,6 | 86,8 |
| Decodificacion 10K (tok/s) | 47,8 | 31,5 |
| Prefill 90K (tok/s) | 988 | 759 |
| Calidad 8-Pack, thinking ON, p@1 | 129/150 (86 %) | 129/150 (86 %) |
| Calidad 8-Pack, thinking ON, p@3 | 134/150 (89 %) | 134/150 (89 %) |
| Calidad 8-Pack, thinking OFF, p@1 | 116/150 (77 %) | 124/150 (83 %) |
| Calidad 8-Pack, thinking OFF, p@3 | 125/150 (83 %) | 132/150 (88 %) |

Pack de pruebas: toolcall-15 v1.0.1, instructfollow-15 v2.0.0, structoutput-15 v2.1.0, dataextract-15 v1.2.0, reasonmath-15 v1.1.0, bugfind-15 v1.0.1, hermesagent-20 v1.0.0, cli-40 v1.0.2. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 48 y 144 GB según la model card, orientado a configuraciones de 2 a 6 GPUs de 24 GB.
- Configuracion de referencia: 4× RTX 3090 (96 GB de VRAM), con 273 de 512 expertos por capa residentes en GPU y 112,94 GiB de RAM de host fijada para los expertos restantes.
- Tambien puede ejecutarse en 2× 24 GB (48 GB) o 6× 24 GB (144 GB), aunque el rendimiento y el numero de expertos residentes variaran.
- No cabe en una unica GPU de consumo; requiere multiples GPUs o descarga de expertos a RAM de host.
- Opciones de despliegue: exclusivamente QEngine, mediante el port Tensor-Parallel de la rama `hy4-flash` (github.com/dgaglioni/QEngine/tree/hy4-flash) o la pila de PRs upstream (#65, #66, #67) en github.com/bpx03/QEngine. vLLM, SGLang y Transformers no cargan este checkpoint de forma nativa.
- Latencia y throughput medidos en 4× RTX 3090: 988 tok/s de prefill a 90K, 47,8 tok/s de decodificacion a 10K, arranque de aproximadamente 103-112 s.
- El flag `-e HY4_QABS_W8=0` puede activarse para mejorar la fidelidad en modo thinking OFF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-FullW8A16-EngramINT8 (este) | 220B totales / 11,3B activos | 1M | tencent-hy-license | QEngine (rama hy4-flash) | W8A16 + Engram INT8; 226,60 GB en disco |
| Hy4-Flash-W8A16-EngramINT8 | 220B totales / 11,3B activos | 1M | tencent-hy-license | QEngine (rama hy4-flash) | Tronco en BF16; 232,28 GB en disco; mejor calidad en thinking OFF (124/150 p@1) |
| tencent/Hy4-flash (base) | 220B totales / 11,3B activos | 1M | tencent-hy-license | No especificado | Modelo original sin cuantizar |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo QEngine (rama hy4-flash) carga este checkpoint; vLLM, SGLang y Transformers fallan con los formatos I8 de Engram y las capas mixtas W8A16.
- Perdida de calidad en modo thinking OFF: 116/150 p@1 frente a 124/150 de la variante con tronco en BF16; puede mitigarse con el flag `HY4_QABS_W8=0`.
- Error de reconstruccion de la cuantizacion: 0,661 % de error relativo L2 medio en las matrices W8A16 del tronco.
- Requiere RAM de host significativa: 112,94 GiB fijados para expertos no residentes en la configuracion de 4× RTX 3090.
- Licencia tencent-hy-license: es necesario revisar los terminos en el enlace de licencia antes de uso comercial; no es una licencia open source estandar.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue fuera de los idiomas evaluados.
- Riesgo de alucinacion inherente a modelos generativos de esta escala; no se han publicado evaluaciones especificas de sesgo en la informacion disponible.
- Modelo con 23 descargas y 0 likes: ecosistema reducido, lo que implica menor soporte comunitario y menor validacion independiente.
- El checkpoint depende del modelo base tencent/Hy4-flash y de sus limitaciones subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgaglioni/Hy4-Flash-FullW8A16-EngramINT8
- Variante con tronco en BF16: https://huggingface.co/dgaglioni/Hy4-Flash-W8A16-EngramINT8
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- QEngine, rama hy4-flash: https://github.com/dgaglioni/QEngine/tree/hy4-flash
- QEngine upstream: https://github.com/bpx03/QEngine
- PR upstream #65: https://github.com/bpx03/QEngine/pull/65
- PR upstream #66: https://github.com/bpx03/QEngine/pull/66
- PR upstream #67: https://github.com/bpx03/QEngine/pull/67
- Banco de pruebas club-3090: https://github.com/noonghunna/club-3090
