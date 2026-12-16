# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt es un merge de modelos derivado de la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, publicado por el usuario CreeJee. El modelo combina la base ukisai/Swift-Qwen4-35B-A3B con la variante OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (abliterated, con rechazos eliminados), la correccion de fuga multilingue de Baguvics y la correccion multilingue v3.2 de LPFchan, todo fusionado en una sola pasada en FP32 desde BF16.

Se distribuye exclusivamente en formato Basalt, un formato de pesos empaquetado y cuantizado orientado a GPU NVIDIA Blackwell (sm_120), en cinco niveles de cuantizacion que van desde IQ3_XXS (29,09 GiB) hasta MXFP8 (57,65 GiB). El pipeline declarado es image-text-to-text, por lo que incluye vision (mmproj) ademas de generacion de texto, y soporta decodificacion especulativa con DFlash2 y MTP (1207). Su relevancia actual radica en que ofrece una variante sin rechazos de un modelo MoE de 35B con vision y contexto largo, optimizada para hardware Blackwell de consumo y profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision (mmproj), MTP y DFlash2 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 65.536 tokens (segun ejemplo de despliegue; no se especifica el maximo nativo) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3,25 bpw), GSQ-RCO IQ3_S (3,50 bpw), NVFP4, NVFP4-Q8PLE, MXFP8; PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | No disponible (incluye correccion multilingue y tag korean) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (formato propietario empaquetado); no se distribuyen safetensors ni GGUF en este repo |
| Tamano del repositorio | 204,4 GB |
| Hardware objetivo | NVIDIA Blackwell sm_120 (RTX 50xx, RTX PRO 6000, etc.) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste de inferencia cercano a un modelo denso de 3B pese a la capacidad de un 35B. Incluye un modulo de vision (mmproj) para entrada image-text-to-text, un cabezal de prediccion multi-token (MTP 1207) y un drafter DFlash2 para decodificacion especulativa. La arquitectura de capas y el numero exacto de expertos enrutados no se detallan en la informacion disponible, aunque se menciona que la fusion Heretic afecta a 44 tensores de proyeccion en las capas 18 a 39 sin tocar ninguno de los 40 expertos enrutados.

El entrenamiento original corresponde a la familia Qwen4-35B-A3B, de la que no se proporcionan datos de tokens ni composicion del dataset. Sobre esa base se aplican tres modificaciones: la ortogonalizacion de rechazos Heretic v3 (OS-Software), que reduce o elimina los rechazos de seguridad integrados; la correccion langleak-fix de Baguvics (scale=1.0); y la correccion multilingue v3.2 de LPFchan (rank=37, scale=0.80 sobre lm_head). Todas las fusiones se realizan en una sola pasada en FP32 desde BF16 puro. No se indica si hubo RLHF o DPO adicional en estos derivados.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto largo (hasta 65.536 tokens en el ejemplo de despliegue).
- Capacidad de vision: entrada image-text-to-text mediante el modulo mmproj incluido en cada pack.
- Decodificacion especulativa integrada con DFlash2 y MTP (1207), orientada a reducir latencia.
- Correccion multilingue aplicada sobre el modelo base, con soporte declarado para coreano (tag korean) y mejoras generales de fuga multilingue.
- Comportamiento sin rechazos (uncensored/abliterated): los rechazos de seguridad integrados estan sustancialmente reducidos o eliminados.
- Compatibilidad con cuantizacion de precision reducida en Blackwell: NVFP4, MXFP8 y GSQ-RCO.
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Escritura creativa sin restricciones: el modelo permite generar narrativa, dialogos y contenido editorial sin los rechazos integrados del modelo base, adecuado para proyectos donde el filtrado automatico interfiere con el estilo o el genero.
- Evaluacion de alineacion y seguridad: investigadores pueden usar esta variante abliterated como sujeto de estudio para medir hasta que punto la ortogonalizacion de rechazos degrada o preserva capacidades, comparandola con el modelo base con rechazos.
- Procesamiento de documentos con imagenes: gracias al modulo de vision y al pipeline image-text-to-text, puede extraer texto y describir contenido de capturas, formularios o diagramas en flujos locales.
- Asistencia multilingue en coreano y otros idiomas: las correcciones langleak-fix y Multilingual-Fix v3.2 buscan reducir fugas de idioma, util en traduccion y atencion al cliente en idiomas distintos del ingles.
- Experimentacion local en GPU Blackwell de consumo: los packs IQ3_XXS e IQ3_S caben en 12-16 GB de VRAM (RTX 5070, 5070 Ti, 5080), lo que permite probar un MoE de 35B en hardware de gama media.
- Despliegue en estaciones de trabajo con 24-32 GB de VRAM: el pack NVFP4 con PLE en IQ4_NL y offload a RAM del PLE permite servir el modelo en RTX 5090 o GPUs profesionales con 32 GB.
- Servicio de inferencia de baja latencia: la decodificacion especulativa con DFlash2 y MTP reduce el coste por token, adecuada para aplicaciones interactivas donde la latencia importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de graficas (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) pero no se proporcionan cifras numericas en el texto.

## Requisitos de hardware

- VRAM estimada segun pack (datos de la model card):
  - GSQ-RCO IQ3_XXS: 12-16 GB de VRAM (PLE en IQ4_NL, 10,73 GiB).
  - GSQ-RCO IQ3_S: 16-24 GB de VRAM (PLE en IQ4_NL, 10,73 GiB).
  - NVFP4: 24-32 GB de VRAM (PLE en IQ4_NL, 10,73 GiB).
  - NVFP4-Q8PLE: 24-32 GB de VRAM + 64 GB de RAM (PLE en Q8_0, 20,27 GiB en host).
  - MXFP8: 48 GB o mas de VRAM, multi-GPU u offload a host (PLE en Q8_0, 20,27 GiB).
- GPU recomendadas: RTX 5070, 5070 Ti y 5080 para los packs IQ3; RTX 5090 para NVFP4 y NVFP4-Q8PLE; RTX PRO 6000 o Blackwell de 96 GB para MXFP8.
- Cabe en GPU de consumo: si, en RTX 50xx con los packs IQ3_XXS e IQ3_S (12-16 GB) y en RTX 5090 con NVFP4 (24-32 GB).
- Opciones de despliegue: el runtime Basalt (`bin/basalt serve`), con flags como `--kv int8`, `--ple-io ram`, `--drafter dflash` o `--drafter mtp`, `--spec 4` y `--checkpoint-pool-mib 512`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: no disponibles; la model card solo indica que la decodificacion especulativa con DFlash2 y MTP esta integrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt | 35B totales / 3B activos | Hasta 65.536 (ejemplo) | Si (mmproj) | Apache 2.0 | Basalt (5 packs) | Sin rechazos, correcciones multilingue, solo Blackwell sm_120 |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B / 3B | No disponible | No disponible | No disponible | No disponible | Modelo base sin modificaciones Heretic ni multilingue |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | No disponible | No disponible | No disponible | No disponible | Variante abliterated usada como fuente del merge |
| Qwen4-35B-A3B (familia original) | 35B / 3B | No disponible | No disponible | No disponible | No disponible | Modelo original con rechazos de seguridad integrados |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los rechazos de seguridad integrados estan sustancialmente reducidos o eliminados (Heretic v3); el modelo puede generar contenido que el modelo base rechazaria. El autor lo declara estrictamente para investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimar la fiabilidad factual tras las fusiones.
- La ortogonalizacion de rechazos y las fusiones de LoRA pueden degradar capacidades respecto al modelo base; no se aportan metricas que lo confirmen o descarten.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de una variante sin rechazos conlleva responsabilidad plena del usuario sobre las salidas.
- El formato Basalt y el runtime asociado solo estan documentados para NVIDIA Blackwell sm_120; no se indica soporte en GPUs anteriores, Apple Silicon (existen otros repos de la matriz para MLX) ni CPUs.
- La longitud de contexto maxima nativa no se especifica; el ejemplo de despliegue usa `--max-context 65536`.
- Los idiomas soportados no estan listados; solo se menciona coreano y correcciones multilingues genericas.
- El repositorio ocupa 204,4 GB, lo que exige planificar el almacenamiento antes de descargar los cinco packs.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion sin verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt
- Modelo base ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Variante Basalt base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante MLX oQ3e-mtp (matriz del autor): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante MLX 4bit (matriz del autor): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante MLX oQ6e-mtp (matriz del autor): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante MLX oQ8e-mtp (matriz del autor): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
