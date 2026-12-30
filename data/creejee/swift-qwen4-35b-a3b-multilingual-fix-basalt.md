# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt es un paquete de pesos cuantizados en formato Basalt, orientado a hardware NVIDIA Blackwell (`sm_120`, es decir, RTX 50), de un modelo MoE multimodal de 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario CreeJee a partir de una fusion de tres lineas de trabajo de la comunidad sobre el modelo base `ukisai/Swift-Qwen4-35B-A3B`: la correccion de "language leak" de Baguvics (`scale=1.0`), la correccion multilingue v3.2 de LPFchan (`rank=37`, `scale=0.80`) y la propia variante Swift-Basalt de UkisAI, con reduccion del 54,2% de tokens de razonamiento segun la model card.

El modelo resuelve fundamentalmente dos problemas: la generacion excesiva de tokens de pensamiento (reasoning verbosity) y la contaminacion de idioma en la salida (el conocido "language leak" en modelos multilingues). Se distribuye en cinco variantes cuantizadas con tamaños de 29,08 GiB a 57,63 GiB, pensadas para escalones de VRAM desde 12-16 GB hasta 48 GB o mas, e incluye vision (`image-text-to-text`), prediccion multi-token (MTP) y un drafter `DFlash2` incrustado para decodificacion especulativa.

Es relevante porque ofrece un formato empaquetado y verificado (con comprobaciones de similitud coseno por seccion) que permite ejecutar un MoE multimodal de este tamano en GPUs de consumo Blackwell, con licencia Apache 2.0 y un repo de 204,4 GB que agrupa todos los paquetes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal; tags `moe`, `vision`, `mtp`, `qwen4` |
| Parametros totales | 35.000 millones (segun denominacion del modelo) |
| Parametros activos | 3.000 millones (3B, sufijo A3B) |
| Longitud de contexto | 65.536 tokens referenciados en los ejemplos de arranque (`--max-context 65536`); no confirmado como limite maximo en la informacion disponible |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3,25 bpw), GSQ-RCO IQ3_S (3,50 bpw), NVFP4, NVFP4-Q8PLE, MXFP8 (8 bits nativo Blackwell); PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | No disponible (tag `korean` presente; el resto no se detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), libreria `basalt`; graderia GGUF referenciada de forma indirecta en otros repos del mismo autor |

## Arquitectura y entrenamiento

La base es un transformer MoE multimodal de Qwen4 con 35B totales y 3B activos, al que se anaden componentes de prediccion multi-token (MTP) y un draft model `DFlash2` para decodificacion especulativa. El pipeline declarado es `image-text-to-text`, de modo que el modelo acepta imagenes y texto como entrada y produce texto. Los pesos combinan trunk denso en BF16 en algunas secciones con expertos cuantizados, mas una cabeza cuantizada (`head_i8`) y matrices PLE (embeddings position-lazy/large, segun la nomenclatura del autor) almacenadas aparte en IQ4_NL o Q8_0.

El entrenamiento y la fusion se describen asi en la model card: merge en una sola pasada en FP32 desde BF16 puro de cuatro fuentes (`ukisai/Swift-Qwen4-35B-A3B`, `ukisai/Swift-Qwen4-35B-A3B-Basalt`, el LoRA `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` con `scale=1.0` y el LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 con `rank=37` y `scale=0.80`). La cuantizacion NVFP4 fue calibrada con GPTQ. No se informa del numero de tokens de entrenamiento ni de la composicion del dataset original, ni de etapas de RLHF/DPO. La innovacion tecnica declarada es la combinacion de la reduccion de tokens de razonamiento de Swift (54,2% de mediana), la correccion de fuga de idioma, la cuantizacion nativa Blackwell (NVFP4/MXFP8) y el empaquetado Basalt con verificacion por secciones (`cos` minimo 0,999943 en los packs GSQ-RCO, 0,999965-0,999985 en bloques MXFP8).

## Capacidades

- Generacion de texto y razonamiento con modo pensamiento (la model card reduce un 54,2% la mediana de tokens de pensamiento frente a la base).
- Comprension multimodal de imagen y texto (pipeline `image-text-to-text`).
- Generacion de codigo y trabajo de desarrollo, segun la orientacion de la track "General, Coding & Agent".
- Soporte de agentes y razonamiento multi-paso mediante MTP y drafter `DFlash2` para decodificacion especulativa.
- Capacidades multilingues mejoradas explicitamente con el LoRA Multilingual-Fix v3.2 y el fix de fuga de idioma; con coreano como idioma enfatizado en las etiquetas.
- Cuantizacion y despliegue optimizados para NVIDIA Blackwell (`sm_120`) con KV cache en int8 y offload de PLE a RAM.

## Casos de uso

- Atencion al cliente multilingue: el arreglo de fuga de idioma permite mantener respuestas en el idioma del usuario en conversaciones multi-turno, y la ventana de 65.536 tokens da cabida a historiales largos sin truncar.
- Razonamiento con presupuesto controlado: los modos de pensamiento recortados (54,2% de mediana) lo hacen adecuado para pipelines donde el coste por token de razonamiento es critico, como clasificacion de tickets o enrutado de consultas.
- Asistentes de codigo integrados en IDE: con 3B parametros activos la latencia por token es baja, y el formato Basalt permite residir en una GPU de 16 GB, por lo que es viable en estaciones de trabajo individuales.
- Analisis de documentos con imagenes: el pipeline `image-text-to-text` admite tareas de extraccion de informacion de capturas, formularios o graficos dentro de un flujo de RAG multimodal.
- Agentes con decodificacion especulativa: el drafter `DFlash2` y el componente MTP sirven para reducir la latencia en bucles de llamada a herramientas donde cada turno exige generar poco texto pero con many-step reasoning.
- Despliegue en clusters de consumo Blackwell: el paquete MXFP8 con Q8_0 en PLE esta pensado para RTX PRO 6000 o configuraciones multi-GPU de 48 GB o mas, util para servir a varios usuarios concurrentes.
- Prototipado de investigacion en cuantizacion: los cinco niveles permiten estudiar el compromiso calidad/VRAM de un mismo modelo entre 3,25 bpw y 8 bits nativos sin cambiar de familia.

## Benchmarks y rendimiento

La model card muestra una imagen de resultados (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) y datos de verificacion de cuantizacion, pero no tablas numericas de MMLU, HumanEval ni GSM8K extraibles del texto proporcionado. Los unicos datos cuantitativos son de fidelidad de cuantizacion:

| Pack | Secciones verificadas | Metrica de fidelidad | VRAM objetivo |
|---|---|---|---|
| GSQ-RCO-IQ3_XXS | 18/18 PASS | Q8_0 trunk/head `min_cos = 0,999943` | 12-16 GB |
| GSQ-RCO-IQ3_S | 18/18 PASS | Q8_0 trunk/head `min_cos = 0,999943` | 16-24 GB |
| NVFP4 | 20/20 PASS | 130 `dense_i8` + 60 BF16 + `head_i8` (`cos` medio 0,998548) | 24-32 GB |
| NVFP4-Q8PLE | 20/20 PASS | Igual que NVFP4 | 24-32 GB + 64 GB RAM |
| MXFP8 | 19/19 PASS | `blk.*` T1 `cos` 0,999965-0,999985; `output.weight` `cos` 0,999004 | 48 GB+ VRAM |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: de 12-16 GB (GSQ-RCO IQ3_XXS, 29,08 GiB en disco) a 48 GB o mas (MXFP8, 57,63 GiB); los packs NVFP4 requieren 24-32 GB y NVFP4-Q8PLE anade 64 GB de RAM para el PLE en host.
- GPU recomendadas: RTX 5070, 5070 Ti y 5080 (12-16 GB), RTX 5090 (24-32 GB con 64 GB de RAM), RTX PRO 6000 / Blackwell de 96 GB y configuraciones multi-GPU para MXFP8.
- Cabe en GPU de consumo: si, en toda la familia RTX 50 si se elige el pack correspondiente al escalon de VRAM.
- Opciones de despliegue: servidor `basalt` (`bin/basalt serve`), con flags `--kv int8`, `--ple-io ram`, `--drafter dflash` o `--drafter mtp --spec 4`, `--checkpoint-pool-mib 512` y `--max-context 65536`. No se indica soporte de vLLM, llama.cpp ni TGI (los GGUF se publican en repos separados del mismo autor).
- Latencia y throughput: no disponible. La decodificacion especulativa con `DFlash2` y MTP esta orientada a mejorar throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Observaciones |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt | 35B totales / 3B activos | 65.536 tokens (referencia de uso) | 5 packs Basalt (IQ3 a MXFP8) | Apache 2.0 | Fusion comunitaria; solo runner Basalt/nvidia Blackwell |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B totales / 3B activos | No disponible | Depende del repo | No disponible | Base del merge, sin correccion multilingue |
| `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` | LoRA (no es modelo completo) | No disponible | LoRA BF16 | No disponible | Solo arregla fuga de idioma |
| `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` | LoRA v3.2, rank 37 | No disponible | LoRA BF16 | No disponible | Mejora multilingue, requiere aplicarse sobre la base |

## Limitaciones y advertencias

- Informacion de idiomas y de contexto maximo incompleta: la ficha original no detalla los idiomas soportados ni confirma si 65.536 tokens es el limite nativo o solo el valor de ejemplo.
- Dependencia de hardware: los packs Basalt estan pensados para `sm_120` (Blackwell); no se documenta su ejecucion en generaciones anteriores.
- Los cinco packs no son equivalentes en calidad: IQ3_XXS (3,25 bpw) degrada los expertos mas que MXFP8; en produccion conviene validar la tarea concreta.
- La verificacion por coseno mide fidelidad frente al modelo original, no rendimiento real en tareas; no sustituye a una evaluacion propia.
- Riesgo de alucinacion no cuantificado: no hay datos de benchmarks en la informacion disponible.
- Requisitos de RAM: NVFP4-Q8PLE exige 64 GB de RAM adicionales al offload de PLE.
- Repo muy grande (204,4 GB): descargar solo el archivo `.basalt` necesario con `hf download` por patron.
- Licencia Apache 2.0 heredada declarada en el repo, pero las fuentes del merge (LoRA y modelos base de terceros) no documentan su propia licencia en esta informacion, por lo que conviene revisar los repos de origen antes de un uso comercial.
- El formato Basalt y su runner son una implementacion de terceros poco extendida; el ecosistema de herramientas compatible con `.basalt` es limitado frente a GGUF o safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Runner Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Basalt base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Hub unificado Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Heretic GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Heretic-Cyber GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
