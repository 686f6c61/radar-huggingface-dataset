# clef417/DeepSeek-V4.1-Flash-1214-UD-IQ1_S-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ1_S-Basalt es un empaquetado comunitario en un unico archivo `.basalt` del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario clef417. Se trata de una cuantizacion dinamica UD-IQ1_S realizada con herramientas de Unsloth a partir de los GGUF del modelo base, convertida posteriormente al formato Basalt v0.10.0. El pack integra en un solo fichero el modelo de texto, las tablas Engram, el proyector de vision en BF16, un drafter DSpark en Q8_0, el tokenizador y los metadatos.

El modelo base es un MoE multimodal de DeepSeek AI con soporte de imagen y texto (`image-text-to-text`), disenado para cargas de razonamiento y generacion de codigo con ventanas de contexto muy extensas. Segun la validacion del autor, la inferencia llega a funcionar con `max-context 524288` (512K tokens) y vision dinamica. El pack ocupa 242.550.688.281 bytes (225,893 GiB) distribuidos en 14 secciones.

Es relevante porque demuestra la viabilidad de ejecutar un MoE multimodal de gran escala en cuantizacion de 1 bit efectivo sobre hardware de consumo de gama alta (dos GPUs de la serie RTX 50), con un coste de calidad cuantificado mediante una puerta KLD frente a la version BF16. No obstante, el propio autor advierte de que es una conversion de la comunidad y no un lanzamiento oficial de DeepSeek AI ni de Unsloth AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tablas Engram y proyector de vision; tipo transformer no confirmado en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo enruta top-k = 6 expertos, segun la documentacion de los flags de enrutado) |
| Longitud de contexto | 524288 tokens validados en servicio (`max-context 524288`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | UD-IQ1_S (cuantizacion dinamica de Unsloth) para el modelo de texto; BF16 para el proyector de vision (mmproj); Q8_0 para el drafter DSpark |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (pack unico de 242.550.688.281 bytes, 14 secciones); origen GGUF en 5 shards, `mmproj-BF16.gguf` y `dspark-...-Q8_0.gguf` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia DeepSeek-V4.1-Flash, con una arquitectura MoE en la que los expertos enrutados operan con top-k = 6 (dato derivado de que el flag `--route-tail-skip` acepta valores de R entre 1 y 5). El pack anade dos componentes propios de esta version: las tablas **Engram**, empaquetadas como seccion independiente, y un **drafter DSpark** en Q8_0 que actua como mecanismo de decodificacion especulativa integrada en el propio fichero (no requiere descarga aparte). La parte multimodal se resuelve con un proyector de vision `mmproj` en BF16 y un pipeline `image-text-to-text`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron etapas de RLHF o DPO al modelo base; esa informacion no esta disponible en el material proporcionado. La conversion fue realizada con `tools/convert/convert.py` de Basalt v0.10.0 usando los flags `--gguf`, `--mmproj`, `--dspark` y `--out`, con una duracion de 543,6 segundos. La verificacion posterior con `tools/convert/verify_pack.py` (575 s) comprobo 1043 tensores frente a los GGUF de origen con 0 diferencias y coincidencia de SHA-256 en todas las secciones. Las secciones del pack son: `tokenizer/*`, `dense`, `dense.index`, `experts`, `experts.layout`, `gguf`, `engram`, `vision/mmproj`, `dspark/gguf` y `meta`.

## Capacidades

- Generacion de texto y razonamiento conversacional en turnos multiples con ventanas de hasta 524.288 tokens.
- Comprension de imagenes junto con texto (`image-text-to-text`) mediante el proyector de vision BF16, con modo `vision dynamic`.
- Razonamiento multi-paso y codigo, heredados del modelo base DeepSeek-V4.1-Flash (no se aportan benchmarks verificables en la informacion disponible).
- Decodificacion especulativa nativa mediante el drafter DSpark incluido en Q8_0.
- Enrutado de expertos configurable: el modo sin perdidas usa el top-k completo y existe un modo con perdidas (`--route-prior 0.1 --route-tail-skip 3`) que reduce expertos enrutados a cambio de velocidad.
- Soporte multilingue: no disponible.
- Tool calling / function calling y soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- **Analisis de documentos extensos con imagenes**: el modelo acepta entrada de imagen y texto y se ha validado con `max-context 524288`. Un uso realista es extraer informacion estructurada de informes escaneados de cientos de paginas junto con su contexto textual asociado, en una unica ventana sin troceado.
- **Revision de codigo sobre repositorios completos**: la ventana de 512K permite cargar multiples ficheros de un proyecto y razonar sobre dependencias cruzadas; el cuantizado UD-IQ1_S reduce el requisito de memoria a un nivel alcanzable con dos GPUs consumer.
- **Puesta en marcha de un servidor local con `basalt serve`**: el despliegue en modo peer entre dos GPUs (RTX 5080 + RTX 5060 Ti en la validacion del autor) sirve para prototipos que necesitan un MoE de gran escala sin acceso a cluser cloud.
- **Aplicaciones de OCR y accesibilidad combinadas con resumen**: al combinar vision y generacion de texto en el mismo pack, un flujo de captura de pantalla -> descripcion -> resumen se resuelve con una sola carga de modelo.
- **Muestreo comparativo de cuantizacion**: los flags de enrutado permiten intercambiar calidad por tok/s en la misma instalacion, util para ajustar el compromiso en funcion del presupuesto de latencia en produccion.
- **Validacion de integridad de pesos en pipelines de ML**: el repositorio incluye `SHA256SUMS` y el procedimiento de `verify_pack.py`, replicable para auditar artefactos antes de desplegarlos en un entorno interno.
- **Laboratorio de investigacion sobre atencion de contexto largo**: la configuracion validada de 524.288 tokens sirve de banco de pruebas para experimentos que requieren contexto muy extendido con presupuesto de memoria doméstico.

## Benchmarks y rendimiento

El autor no ha ejecutado benchmarks de razonamiento ni la ejecucion KLD de 100 fragmentos. Los unicos datos medidos son la puerta KLD de 20 fragmentos de WikiText-2 (5100 filas, `ctx 8192`, base PPL 2,27165) y las velocidades de decodificacion en dos GPUs:

| Metrica | Modo sin perdidas | Modo `route-prior 0.1` + `route-tail-skip 3` |
|---|---|---|
| KLD medio | 0,498643 | 0,542945 |
| Acuerdo top-1 | 80,90 % | 79,71 % |
| Perplejidad (WikiText-2, 8192) | 3,2038 | 3,3197 |

| Prueba | Resultado |
|---|---|
| Decodificacion (`basalt-bench -t conv,prose --seed 1`, ctx 524288, 4 repeticiones, 2 pasadas de orden) | ~38,9 tok/s conversacion; ~45,7 tok/s prosa (`route-prior 0.1` + `route-tail-skip 3`) |
| Carga de servicio | Correcta con `max-context 524288`, `vision dynamic` y DSpark activo |
| Verificacion de integridad | 14 secciones, 1043 tensores, 0 diferencias, SHA-256 coincidente en todas las secciones |
| Conversion | 543,6 s (Basalt v0.10.0); verificacion 575 s (Basalt v0.12.0) |
| Tiempo hasta el primer token, MMLU, HumanEval, GSM8K | no disponible |

## Requisitos de hardware

- **Memoria**: el pack pesa 242.550.688.281 bytes (225,893 GiB) en cuantizacion UD-IQ1_S, por lo que su ejecucion completa exige ~226 GiB de almacenamiento local rapido y, en inferencia, una capacidad de VRAM agregada cercana a ese tamano mas el estado de contexto. No se publican cifras de VRAM medida; no disponible.
- **GPU validadas por el autor**: NVIDIA RTX 5080 + RTX 5060 Ti en modo peer (`--gpu 0,1 --gpu-mode peer`). No se confirma la ejecucion en una sola GPU.
- **GPU recomendadas**: por tamano, no es viable en tarjetas consumer individuales; serian necesarios multi-GPU de gama alta (A100 80 GB, H100 80 GB) o configuraciones con memoria unificada. Esta recomendacion es una estimacion basada en el tamano del pack, no un dato publicado.
- **Almacenamiento**: el autor advierte de que la velocidad de decodificacion depende fuertemente de donde este el pack; recomienda disco NVMe local. En su medicion el pack estaba en un montaje NTFS sobre NVMe.
- **Opciones de despliegue**: `basalt serve` (Basalt v0.10.0 para produccion del pack, v0.12.0 para verificacion). vLLM, llama.cpp, Ollama y TGI no estan documentados como compatibles con este formato en la informacion disponible.
- **Throughput estimado**: ~38,9 tok/s en conversacion y ~45,7 tok/s en prosa con las dos GPUs citadas y los flags de enrutado con perdidas. Latencia por token no disponible.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UD-IQ1_S-Basalt (este pack) | `.basalt` unico; texto UD-IQ1_S, vision BF16, drafter Q8_0 | 242.550.688.281 bytes | 524288 validados | MIT | Conversion comunitaria de clef417; verifica integridad frente a GGUF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | pesos originales (revision `1589ebaad349c28fa53ee02584ff0b48c1728522`) | no disponible | no disponible | MIT | Modelo base oficial; tamano y contexto no disponibles en la informacion |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF (UD-IQ1_S) | GGUF en 5 shards + `mmproj-BF16.gguf` + `dspark-...-Q8_0.gguf` | no disponible | no disponible | MIT | Fuente de la conversion; requiere gestionar varios ficheros |

No se dispone de datos de pares de la competencia con la misma arquitectura (MoE multimodal con Engram y DSpark) en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- **Conversión comunitaria**: el autor indica explicitamente que no es un lanzamiento oficial de DeepSeek AI ni de Unsloth AI; conviene auditar el artefacto contra `SHA256SUMS` antes de usarlo en produccion.
- **Cuantizacion agresiva**: UD-IQ1_S es una cuantizacion de ~1 bit efectivo. La puerta KLD medida sobre 20 fragmentos de WikiText-2 (KLD 0,498643 sin perdidas; 0,542945 con enrutado con perdidas) degrada la perplejidad de 2,27165 (base BF16) a 3,2038 / 3,3197, lo que implica una perdida apreciable de fidelidad de distribucion.
- **Sin benchmarks de razonamiento**: no se han publicado resultados de MMLU, HumanEval ni GSM8K para este pack; no puede afirmarse su rendimiento en tareas de codigo o matematicas.
- **Flags con perdidas**: `--route-prior` y `--route-tail-skip` intercambian velocidad por KLD de forma cuantificada; deben omitirse si se exige enrutado sin perdidas. `--route-tail-skip` solo acepta R entre 1 y 5 porque el top-k enrutado es 6.
- **Dependencia de version**: el pack se produjo con Basalt v0.10.0 y se verifico con v0.12.0; es necesario un build de Basalt con soporte para packs de DeepSeek-V4.1.
- **Rendimiento ligado al almacenamiento**: con el pack en un montaje NTFS sobre NVMe las cifras son las publicadas; en discos mas lentos el throughput puede degradarse sustancialmente.
- **Sesgos y multilingue**: no hay informacion sobre sesgos, cobertura idiomatica ni calidad de alucinacion de este pack; los idiomas soportados figuran como no disponibles.
- **Licencia MIT**: permite uso comercial sin restricciones adicionales, conservando el aviso de copyright y la licencia original en `LICENSE`.
- **Alcance de la validacion**: el KLD se limito a 20 fragmentos y 5100 filas con `ctx 8192`; un comportamiento a 524.288 tokens no esta cuantificado en calidad.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/clef417/DeepSeek-V4.1-Flash-1214-UD-IQ1_S-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision `1589ebaad349c28fa53ee02584ff0b48c1728522`)
- Cuantizacion GGUF de origen (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Licencia en el repositorio: ./LICENSE
- Sumas de verificacion: ./SHA256SUMS
- Paper, blog o demo adicionales: no disponible
