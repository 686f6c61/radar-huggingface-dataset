# 74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-YAQA es una cuantizacion comunitaria del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (checkpoint del 14 de diciembre de 2026) realizada por el usuario 74k1. Se trata de un empaquetado en formato EXL3 (ExLlamaV3) con una tasa efectiva de 2,86 bits por peso (bpw) para el cuerpo del modelo, disenado especificamente para ejecucion tensor-parallel TP=2 sobre dos nodos NVIDIA DGX Spark (GB10, arquitectura sm_121, 128 GiB de RAM unificada cada uno) mediante el motor TensorFold Zig.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales de imagen-texto a texto, segun los metadatos del repositorio. Los pesos completos declarados en el Hub suman 104.090.635.986 parametros, y el pack cuantizado ocupa 193,98 GiB en disco (96,99 GiB por nodo en TP=2), distribuidos en 43 shards numerados mas un archivo `native-extra.safetensors`. La cuantizacion emplea una combinacion de Smart-YAQA (curvatura empirica del lado de salida, `H_out`) y EAQ (calibracion de expertos por afinidad de router), con asignacion de bitrate por capas segun trazas de Fisher.

Su relevancia radica en que permite ejecutar un MoE de gran tamano y con vision en hardware de borde de NVIDIA (DGX Spark), algo que los formatos estandar y los motores sin parchear no soportan para tasas `K2={5,6}` irregulares. No obstante, el pack depende de un runtime muy especifico y de tablas Engram externas que no se incluyen en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal, segun tags `mixture-of-experts` y pipeline `image-text-to-text`; arquitectura interna exacta no disponible |
| Parametros totales | 104.090.635.986 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 hibrido a 2,86 bpw efectivos; asignacion K2 variable: 3,0 bpw (27 capas), 2,5 bpw (13 capas), 4,0 bpw (MTP/DSpark), 5,0 bpw (proyecciones densas), 6,0 bpw (L0, head, MTP denso), 8,0 bpw (indexer `wk` CSA2); 0 capas a 2,0 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 trellises), 43 shards + `native-extra.safetensors`; libreria `exllamav3` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas indexadas (L0..L39), proyecciones densas, expertos enrutados y modulos auxiliares identificados en la model card: `CSA2` (indexer de atencion dispersa con `wk`), `Engram` (tablas de capas 1 y 14), `compressor` (`wkv`, `wgate`), `indexer.wq_b`, `shared_experts`, y modulos MTP/DSpark (`mtp.0..2`). Tambien conserva un proyector de vision y aligner (263 tensores en BF16) y `gate.bias_vl` (43/43 en F32), lo que confirma el soporte de entrada imagen-texto.

La cuantizacion no modifica el comportamiento del modelo base ("No behavioral or refusal modifications"). El proceso se divide en dos etapas ejecutadas en 4x y 8x NVIDIA B200: la etapa 1 recolecta curvatura `H_out` (160 filas, 327.680 tokens, sobremuestreo 64x de matrices 5120x5120) sobre un conjunto de calibracion de 250x2048 tokens (512.000 tokens, semilla 1214) compuesto por conversaciones de `tools` (154.040 tokens, 110 conversaciones), `reasoning` (129.668 tokens, 25 conversaciones), `code` (128.096 tokens, 254 conversaciones) y `general` (102.510 tokens, 167 conversaciones). La etapa 2 aplica Smart-YAQA (minimizacion de `tr(H_out (W-Q) H_in (W-Q)^T)` con `H_out = E[g g^T]` bajo objetivos KL-muestreados de la propia distribucion predictiva del modelo base) combinado con EAQ para calibracion de expertos por afinidad de router. Las capas 15 y 24..35 (las 13 de menor sensibilidad segun traza de Fisher) se asignan a 2,5 bpw con `H_out` bilateral selectivo en `w2`; el resto de expertos enrutados usa `hout_diag` por experto (46.080 matrices). El pack contiene 192.499 tensores y 47.900 trellises EXL3, con codebooks y escalas en `mul1` y `suh`/`svh` al 100% en FP16.

## Capacidades

- Generacion de texto conversacional multimodal (pipeline `image-text-to-text`): acepta imagenes y texto como entrada.
- Razonamiento y generacion de codigo, evidenciados por la composicion del conjunto de calibracion (`reasoning`, `code`, `tools`).
- Soporte de tool calling y function calling, segun la presencia de conversaciones de tipo `tools` en la calibracion.
- Capacidades de agente y razonamiento multi-paso, inferidas del uso de conversaciones `tools` y `reasoning`.
- Capacidades multilingues: no disponible (el repositorio no declara idiomas).
- Modulos MTP/DSpark (`mtp.0..2`) que sugieren decodificacion especulativa o prediccion multi-token, aunque su funcion exacta no esta documentada en la informacion disponible.
- Tablas Engram (capas 1 y 14) para memoria/recuperacion, segun la nomenclatura del pack, sin detalles funcionales disponibles.

## Casos de uso

- Inferencia multimodal en hardware de borde: despliegue de un MoE de 104.000 millones de parametros con vision sobre dos DGX Spark (GB10) en TP=2, aprovechando que el pack esta verificado contra los contratos binarios de TensorFold Zig y cabe en 96,99 GiB por nodo.
- Asistentes conversacionales con tool calling: el modelo conserva el comportamiento base sin modificaciones de rechazo y fue calibrado con 110 conversaciones de herramientas, lo que lo hace adecuado para agentes que invocan funciones en entornos controlados.
- Generacion de codigo asistida: la calibracion incluye 254 conversaciones de codigo (128.096 tokens), por lo que la cuantizacion preserva mejor las proyecciones implicadas en tareas de programacion.
- Razonamiento multi-paso en entornos de investigacion: el conjunto de calibracion incluye 25 conversaciones de razonamiento (129.668 tokens), orientadas a tareas de cadena de pensamiento.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio documenta de forma reproducible la asignacion de bitrate por capa y las trazas de Fisher, lo que permite estudiar el impacto de Smart-YAQA y EAQ frente a EXL3 estandar.
- Procesamiento de documentos con imagenes: al incluir proyector de vision y aligner en BF16, el modelo puede utilizarse en pipelines de extraccion de informacion de capturas, formularios o diagramas en entornos con recursos limitados.
- Servicio de inferencia de baja latencia en cluster pequeno: con TP=2 sobre ConnectX-7 RoCEv2 (MTU 9000), el pack esta pensado para despliegues que no pueden costear GPU de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 193,98 GiB de peso total en disco; 96,99 GiB por nodo en TP=2. El modelo base en FP8/MXFP4 ocupa 510 GB, por lo que la cuantizacion reduce el footprint aproximadamente un 62%.
- Hardware objetivo declarado: 2x NVIDIA DGX Spark (GB10, `sm_121`, 128 GiB de RAM unificada cada uno) conectados mediante ConnectX-7 RoCEv2 con MTU 9000.
- No cabe en GPU de consumo: el pack exige dos nodos con 128 GiB de memoria unificada cada uno; no se documenta soporte para RTX 4090, A100 ni H100.
- Motor de despliegue: TensorFold Zig (`fa8853a0` o superior, repositorio `jayleaton/deepseek-v41-tensorfold-spark`). La model card indica explicitamente que vLLM estandar y los loaders sin parchear no ejecutan los kernels MoE EXL3 con `K2={5,6}` irregulares.
- Dependencia externa obligatoria: las tablas Engram en FP8 (190 GiB, capas 1 y 14) no se incluyen en el repositorio; deben descargarse de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `8108c1f477ea07125394e8be834696f6f9b13cfe`), archivos `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 104.090.635.986 | no disponible | FP8/MXFP4 (510 GB) | MIT (segun este repo) | Hugging Face, revision `8108c1f4` |
| DeepSeek-V4.1-Flash-1214-EXL3-YAQA (este) | 104.090.635.986 | no disponible | EXL3 2,86 bpw (193,98 GiB) | MIT | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1214-EXL3-YAQA-hessians | no aplica (artefacto auxiliar) | no disponible | Hessians (8,04 GiB) | MIT | Hugging Face |
| ABLIT REPO (`wo_b` graft) | no aplica (artefacto auxiliar) | no disponible | 650,67 MiB, 104 tensores L10..35 | MIT | Hugging Face |

No se dispone de datos de modelos comparables de terceros (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia critica de runtime: solo funciona con TensorFold Zig (`fa8853a0` o superior); vLLM estandar y otros loaders no ejecutan los kernels necesarios. Esto limita gravemente la portabilidad.
- Dependencia de artefactos externos: las tablas Engram (190 GiB en FP8) no estan en el repositorio y deben descargarse por separado del modelo base; sin ellas el modelo no es funcional.
- Requisito de hardware muy especifico: dos DGX Spark con ConnectX-7 RoCEv2 y copias byte-identicas del pack en ambos nodos; no hay soporte documentado para otras configuraciones.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser una cuantizacion agresiva a 2,86 bpw con 13 capas a 2,5 bpw, es esperable cierta degradacion respecto al modelo base, aunque no se aportan mediciones.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento multilingue sin evaluacion previa.
- Sin datos de benchmarks ni de evaluaciones de seguridad: el pack no incluye modificaciones de comportamiento ni de rechazo, por lo que hereda los sesgos y riesgos del modelo base, no documentados aqui.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validacion independiente.
- Licencia MIT declarada en el repositorio, pero la licencia del modelo base no se detalla en la informacion proporcionada; conviene verificar las condiciones del modelo original antes de uso comercial.
- Fecha de creacion futura (2026-12-14) en los metadatos: inconsistencia temporal que conviene contrastar con la fuente original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision `8108c1f477ea07125394e8be834696f6f9b13cfe`)
- Repositorio de hessians: 74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA-hessians (referenciado en la model card, sin URL directa)
- Motor TensorFold Zig: `jayleaton/deepseek-v41-tensorfold-spark` (referenciado en la model card, sin URL directa)
- Archivos Engram obligatorios: `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` en el repositorio del modelo base
