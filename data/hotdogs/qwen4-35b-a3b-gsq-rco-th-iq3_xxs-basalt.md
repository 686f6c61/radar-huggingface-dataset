# hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ3_XXS-Basalt

## Resumen

`hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ3_XXS-Basalt` es un paquete de un solo fichero en formato Basalt que empaqueta la cuantizacion IQ3_XXS del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, desarrollado originalmente por Qwen (Alibaba) bajo licencia Apache 2.0. El paquete deriva de la cadena de cuantizacion `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` y del parche tailandes Wisp de `centillex`, que corrige fugas de escritura tailandesa y bucles repetitivos mediante la re-cuantizacion de un unico tensor (`output.weight`).

El resultado es un unico fichero de 37,47 GiB que integra pesos, tokenizador, plantilla de chat, metadatos GGUF, un borrador MTP para decodificacion especulativa y el proyector de vision, lo que simplifica el despliegue en entornos con memoria limitada. Es relevante porque permite ejecutar un modelo MoE de 35B con capacidades multimodales y multilingues (th, en, zh) en hardware de consumo o en una sola GPU profesional, a costa de una cuantizacion agresiva de 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas QSA, hiper-conexiones y capa MTP para decodificacion especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (expertos enrutados), Q8_0 (tabla n-gram compartida y proyecciones re-cuantizadas), Q6_K (`output.weight`), BF16/F32 (tensores densos), int8 (codigos de hiper-conexion) |
| Idiomas soportados | tailandes (th), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt`, 37,47 GiB / 40.233.661.422 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El paquete Basalt conserva la estructura original e incorpora secciones diferenciadas: tensores densos (1,701 GiB, routers, normalizaciones y convoluciones), expertos enrutados (11,277 GiB, 120 tensores procedentes de IQ3_XXS), tensores cuantizados GGUF (22,978 GiB, incluida la tabla n-gram Q8_0 compartida y `output.weight` en Q6_K), codigos int8 de hiper-conexion (0,351 GiB), capa borradora MTP (0,275 GiB) y proyector de vision (0,851 GiB en BF16).

El proceso de conversion se realizo solo con CPU sobre Linux x86-64 (Python 3.14.4) con el conversor `jesdga95/basalt` en el commit `8d3b9c4b`. Los tensores `attn_k.weight` y `attn_v.weight` de las capas QSA, almacenados en BF16 en la fuente, se re-cuantizaron a Q8_0 (20 tensores) para que el cargador denso nativo los sirva en forma cuantizada; el resto de tensores, incluido el `output.weight` parcheado por Wisp, se copiaron sin modificaciones. El borrador MTP procede de los tensores `mtp.*` del checkpoint oficial (`Qwen/Qwen4-35B-A3B`, 31 tensores, ~1,6 GB) y se obtiene con `mtp_fetch.py`; el `blk.40` presente en la fuente GGUF se descarta por diseno. El parche Wisp v3.7 (Exact-Size, GOLD + Anti-Loop) modifica unicamente 1 de los 911 tensores del modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en tailandes, ingles y chino.
- Razonamiento y matematicas, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo y soporte de tool calling / function calling (capacidades del modelo base Qwen4).
- Capacidad multimodal de vision mediante el proyector `mmproj` BF16 incluido en el paquete.
- Decodificacion especulativa mediante la capa MTP embebida (`--drafter mtp`), que acelera la generacion sin necesidad de un borrador externo `dflash2`.
- Mitigacion de fugas de escritura tailandesa y de bucles repetitivos gracias al parche Wisp.
- Tabla n-gram Q8_0 compartida para mejorar la coherencia en la generacion.
- No se documenta modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Atencion al cliente en tailandes e ingles: el modelo puede mantener conversaciones multi-turno en ambos idiomas con un unico fichero de 37,47 GiB, lo que simplifica el despliegue en centros de datos con GPU de 48 GB o superiores.
- Generacion de codigo en produccion: al heredar las capacidades de tool calling del modelo base Qwen4, puede integrarse en pipelines de CI/CD para sugerencias de codigo, revisiones automatizadas y agentes que invocan herramientas.
- Procesamiento de documentos con imagenes: el proyector de vision BF16 permite extraer texto de capturas, formularios o documentos escaneados en tailandes, ingles y chino, util en digitalizacion de archivos administrativos.
- Traduccion y localizacion th-en-zh: el soporte trilingue y el parche anti-fuga tailandesa lo hacen adecuado para tareas de traduccion donde otros modelos mezclan alfabetos o entran en bucles.
- Asistentes de codigo en IDE con VRAM limitada: la cuantizacion IQ3_XXS reduce los expertos a ~11,3 GiB, permitiendo ejecutar el modelo en una RTX 4090 de 24 GB con offload parcial o en una GPU profesional de 48 GB.
- Agentes multi-paso: la decodificacion especulativa con MTP acelera la generacion de secuencias largas, util en agentes que realizan cadenas de llamadas a herramientas.
- Investigacion en cuantizacion: el paquete documenta la cadena completa de conversion (GSQ-RCO, Wisp, re-cuantizacion Q8_0) y sirve como referencia reproducible para estudiar el impacto de IQ3_XXS en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero completo ocupa 37,47 GiB; se recomienda al menos 40-48 GB de VRAM para cargar todas las secciones (pesos, proyector de vision y MTP) sin offload.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX A6000 48 GB para ejecucion completa en GPU.
- GPU de consumo: no cabe completo en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) sin offload a RAM o descarga parcial de secciones; con offload de expertos y vision es viable en 24 GB.
- Opciones de despliegue: el paquete usa el motor Basalt (`jesdga95/basalt`), con soporte de `--drafter mtp` para decodificacion especulativa. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa con MTP deberia reducir la latencia por token frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ3_XXS-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | Basalt (un fichero, 37,47 GiB) | Parche Wisp th, vision y MTP incluidos |
| centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF multi-shard | Fuente directa; sin empaquetado Basalt |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Cuantizacion GSQ-RCO sin parche th |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Checkpoint oficial en precision completa |

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS de los expertos enrutados introduce perdida de precision que puede degradar tareas de razonamiento y matematicas frente al checkpoint oficial.
- El parche Wisp modifica un unico tensor (`output.weight`); no corrige sesgos ni alucinaciones del modelo base.
- Riesgo de alucinacion presente, como en cualquier modelo de lenguaje de su escala; no se documentan evaluaciones de fidelidad.
- Soporte limitado a tres idiomas (th, en, zh); el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende de la cadena de cuantizacion de terceros (ISTA-DASLab, centillex) cuyas condiciones deben verificarse.
- El fichero unico de 37,47 GiB exige al menos 40 GB de VRAM para carga completa; en GPUs de consumo requiere offload y aceptar mayor latencia.
- La compatibilidad con motores distintos de Basalt no esta documentada; migrar a vLLM o llama.cpp puede requerir conversion adicional.
- El borrador `blk.40` de la fuente GGUF se descarta; solo se usa el MTP del checkpoint oficial, lo que puede cambiar el comportamiento de decodificacion especulativa respecto a la fuente.
- La longitud de contexto no se especifica en la informacion disponible, por lo que no puede garantizarse el soporte de ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ3_XXS-Basalt
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Parche tailandes Wisp: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Proyector de vision: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Conversor Basalt: https://github.com/jesdga95/basalt
- Documentacion del modelo en Basalt: https://github.com/jesdga95/basalt/blob/8d3b9c4b4e9568e893c62cefa98c6697f46b9e3a/docs/models/qwen4-35b-a3b.md
- Documentacion del fichero de modelo: https://github.com/jesdga95/basalt/blob/8d3b9c4b4e9568e893c62cefa98c6697f46b9e3a/docs/model-file/qwen4-35b-a3b.md
- Proyecto Wisp: https://centillex-labs.github.io/wisp/
- Builds para RTX 3060: https://github.com/ildargiv/basalt-3060-12gb
