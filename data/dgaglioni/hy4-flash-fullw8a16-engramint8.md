# dgaglioni/Hy4-Flash-FullW8A16-EngramINT8

## Resumen

Hy4-Flash-FullW8A16-EngramINT8 es una cuantización de precisión mixta del modelo multimodal Tencent Hy4-flash, publicada por el usuario dgaglioni. Se trata de un transformer MoE (mixture of experts) con 220.000 millones de parámetros totales, 11.300 millones activos en el tronco de texto y 430 millones adicionales en la torre de visión, con una ventana de contexto nativa de 1 millón de tokens y un borrador especulativo DFly2 de 5 capas integrado.

La variante cuantiza a W8A16 las 434 matrices lineales no enrutadas del tronco (proyecciones de atención, MLP denso de la capa 0, expertos compartidos, proyecciones latentes del MoE, proyecciones lineales de Engram y el borrador DFly2), reduciendo su tamaño de 11,53 GB en BF16 a 5,86 GB con un error relativo L2 medio del 0,661 %. Además, las tablas de embeddings Engram se almacenan en INT8 por fila simétrica. El resultado es un repositorio de 226,6 GB (211,04 GiB) frente a los 294,32 GB de la versión con Engram en BF16.

Su relevancia radica en que permite ejecutar un modelo de 220B en configuraciones de 2 a 6 GPUs de 24 GB (48-144 GB de VRAM) mediante el motor QEngine, liberando unos 5,9 GB de VRAM no destinada a expertos y permitiendo 273 de 512 expertos residentes por capa en un rig de 4× RTX 3090. La contrapartida es que requiere un motor específico: ni vLLM, ni SGLang, ni Transformers cargan estos tensores sin adaptaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión) con atención DSA/SWA, capas Engram y borrador especulativo DFly2 de 5 capas |
| Parametros totales | 220B (según model card del autor) |
| Parametros activos | 11,3B en texto + 0,43B en visión |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | W8A16 grupo-128 simétrico (compressed-tensors pack-quantized) en tronco y expertos; INT8 por fila simétrico en tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (etiqueta `other`) |
| Formato de pesos | safetensors (148 shards, 226,6 GB) |

## Arquitectura y entrenamiento

El modelo base Tencent Hy4-flash es un transformer MoE con 41 capas de expertos enrutados, cada una con 512 expertos (gate, up y down), más un MLP denso en la capa 0 y expertos compartidos. La atención combina 12 capas DSA (atención dispersa) y 30 capas SWA (atención de ventana deslizante), e incorpora un módulo Indexer y proyecciones iHC. Cuatro capas Engram (1, 11, 21 y 31) contienen tablas de embeddings multi-cabeza que suman 63.500 millones de parámetros. El borrador especulativo DFly2 de 5 capas permite decodificación especulativa nativa.

Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo: no se dispone de datos sobre el corpus de preentrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La innovación técnica de esta variante es la cuantización combinada: los expertos enrutados y las 434 matrices lineales no enrutadas usan W8A16 con escala BF16 y grupo de 128, mientras que las tablas Engram usan INT8 por fila. El checkpoint incluye además un prior de enrutamiento equilibrado por dominio (`expert_prior.bin`) que reduce la RAM de expertos fijados en host de 140,54 GiB a 112,94 GiB en un rig de 4× RTX 3090.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`): acepta imágenes y texto como entrada.
- Modo de razonamiento explícito (thinking mode) activable, con etiquetas think en la salida; el autor reporta mejor calidad con thinking activado.
- Razonamiento multi-paso y flujos agénticos, evaluados en el pack `hermesagent-20` y `cli-40` de club-3090.
- Tool calling y function calling, evaluados en el pack `toolcall-15`.
- Seguimiento de instrucciones y salida estructurada, evaluados en `instructfollow-15` y `structoutput-15`.
- Extracción de datos y razonamiento matemático, evaluados en `dataextract-15` y `reasonmath-15`.
- Contexto largo de hasta 1M tokens nativos, con prefill verificado más allá de 600K tokens mediante `HY4_KV_BIG_STAGE=1`.
- Decodificación especulativa integrada mediante el borrador DFly2 de 5 capas.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens, y el modo thinking permite razonar sobre políticas y datos del cliente antes de responder.
- Generación de código en producción: soporta tool calling y salida estructurada, por lo que puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests o resolución de bugs (evaluado en el pack `bugfind-15`).
- Agentes autónomos de línea de comandos: los packs `hermesagent-20` y `cli-40` evalúan precisamente tareas agénticas multi-paso y uso de shell, adecuadas para automatización de operaciones.
- Análisis de documentos e imágenes: al ser un modelo image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinados con texto largo.
- Extracción estructurada de datos: el pack `dataextract-15` y la salida estructurada permiten convertir texto no estructurado en JSON u otros formatos para ingesta en bases de datos.
- Asistente de razonamiento matemático y técnico: el pack `reasonmath-15` y el modo thinking lo hacen adecuado para tutoría o verificación de cálculos en documentación técnica.
- Despliegue en infraestructura modesta de investigación: con 2-6 GPUs de 24 GB (48-144 GB de VRAM) y QEngine, un laboratorio puede servir un modelo de 220B sin clúster de datacenter.

## Benchmarks y rendimiento

Resultados reportados por el autor con `club-3090` (v0.12.0) en un rig de 4× RTX 3090 a 290 W, comparando esta variante con la versión de tronco en BF16:

| Metrica | Hy4-Flash-W8A16-EngramINT8 (tronco BF16) | FullW8A16-EngramINT8 (esta ficha) |
|---|---|---|
| Calidad 8-Pack, thinking ON (p@1) | 128-129/150 (85-86 %) | 129/150 (86 %) |
| Calidad 8-Pack, thinking ON (p@3) | 134/150 | 134/150 (89 %) |
| Calidad 8-Pack, thinking OFF (p@1) | 124/150 (83 %) | 116/150 (77 %) |
| Calidad 8-Pack, thinking OFF (p@3) | 132/150 (88 %) | 125/150 (83 %) |
| Suite 319 tareas, thinking ON | 263/319 (82,4 %) | no disponible |
| Narrative (bench.sh) | 69,9 | 67,0 (baseline v1.7.4) |
| Code (bench.sh) | 77,9 | 91,6 (baseline v1.7.4) |
| Decodificación 10K | 52,2 tok/s | 47,8 tok/s |
| Prefill 90K / decodificación 90K | 991,4 / 52,2 tok/s | 987,8 / 44,3 tok/s |

Nota del autor: el resultado inferior en thinking OFF puede mitigarse con la variable de entorno `HY4_QABS_W8=0`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el autor indica que el checkpoint está diseñado para rigs de 2 a 6 GPUs de 24 GB (48-144 GB de VRAM). En 4× RTX 3090 (96 GB) caben 273 de 512 expertos por capa en VRAM (53,3 %).
- RAM de host: 112,94 GiB de expertos fijados en host con `expert_prior.bin` en el rig de 4× RTX 3090; sin fijar, 140,54 GiB.
- GPU recomendadas: RTX 3090 (validada por el autor); no hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU de 24 GB; no cabe en una sola GPU de consumo.
- Despliegue: exclusivamente QEngine (rama `hy4-flash`, basada en QEngine v2.4.0). Stock vLLM, SGLang y Transformers no cargan los tensores I8 de Engram ni las capas W8A16 mixtas sin adaptaciones.
- Latencia y throughput: en 4× RTX 3090, prefill de 90K a 987,8 tok/s y decodificación de 90K a 44,3 tok/s (baseline v1.7.4); arranque de 103-112 s, más unos 19 s con `--engram-ram 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-FullW8A16-EngramINT8 (esta ficha) | 220B totales / 11,3B activos | 1M | tencent-hy-license | QEngine únicamente; 226,6 GB |
| Hy4-Flash-W8A16-EngramINT8 (dgaglioni) | 220B totales / 11,3B activos | 1M | tencent-hy-license | QEngine; 232,28 GB, tronco BF16 |
| tencent/Hy4-flash (base) | 220B totales / 11,3B activos | 1M | tencent-hy-license | Pesos BF16; formatos estándar |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base: no se dispone de datos sobre modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad de motor restringida: requiere QEngine (rama `hy4-flash`); vLLM, SGLang y Transformers no lo cargan de serie, lo que limita su portabilidad a producción.
- Pérdida de fidelidad en modo no-thinking: la calidad baja de 83 % a 77 % en p@1 respecto a la variante con tronco BF16; el autor sugiere `HY4_QABS_W8=0` como mitigación.
- Licencia `tencent-hy-license`: es una licencia propia con condiciones que deben revisarse antes de cualquier uso comercial; no es una licencia open source estándar.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación del modelo base ni de esta cuantización.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas.
- Tamaño de despliegue elevado: 226,6 GB en disco y más de 112 GiB de RAM de host en el rig de referencia, lo que exige infraestructura considerable.
- La cuantización W8A16 introduce un error de reconstrucción L2 medio del 0,661 % en las matrices del tronco, con impacto medible en tareas de razonamiento sin modo thinking.
- Los benchmarks reportados provienen de un único rig (4× RTX 3090) y de un conjunto de pruebas propio del autor (`club-3090`), no de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/dgaglioni/Hy4-Flash-FullW8A16-EngramINT8
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Variante con tronco BF16: https://huggingface.co/dgaglioni/Hy4-Flash-W8A16-EngramINT8
- Port de QEngine para Hy4-flash: https://github.com/dgaglioni/QEngine/tree/hy4-flash
- QEngine upstream: https://github.com/bpx03/QEngine
- PRs de QEngine: https://github.com/bpx03/QEngine/pull/65, https://github.com/bpx03/QEngine/pull/66, https://github.com/bpx03/QEngine/pull/67
- Suite de benchmarks club-3090: https://github.com/noonghunna/club-3090
