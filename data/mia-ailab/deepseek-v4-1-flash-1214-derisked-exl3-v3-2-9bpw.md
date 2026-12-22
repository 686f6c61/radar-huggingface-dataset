# Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw es una cuantizacion EXL3 (`mul1`, 2,9 bits por peso de media) del modelo multimodal DeepSeek-V4.1-Flash-1214-DERISKED-FP8, publicada por Mia-AiLab. El modelo base procede de Blackfrost-Research y deriva a su vez de la familia DeepSeek-V4.1-Flash de DeepSeek. Se trata de un transformer MoE con atencion MLA dispersa, torre de vision y tablas Engram externas, preparado para inferencia con ExLlamaV3.

La cuantizacion reduce los pesos principales a unos 199 GiB (41 shards, 2,92 bpw de media), lo que permite ejecutar un modelo de 106.379.293.010 parametros en 2x NVIDIA DGX Spark con 256 GB de memoria unificada, manteniendo las tablas Engram en FP8 sin cuantizar sobre SSD externo mediante `mmap`. Segun la evaluacion del autor sobre 123 conversaciones de 4K, la fidelidad respecto a los pesos originales es alta: KL global de 0,01042 nats y 97,12 % de acuerdo top-1.

Es relevante porque demuestra que un MoE multimodal de gran tamano puede servirse en hardware de escritorio de gama alta con perdida de calidad medible y pequena, usando una receta de bits por componente diferenciada (expertos en 2,5-3,0 bpw, atencion en 5,0 bpw, torre de vision en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA y atencion dispersa (identificador `deepseek_v41`); incluye torre de vision y drafter MTP DSpark |
| Parametros totales | 106.379.293.010 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion del autor usa `max_len=4096`) |
| Tipos de cuantizacion | EXL3 `mul1` a 2,9 bpw de media (expertos 2,5-3,0 bpw; atencion y expertos compartidos 5,0 bpw; indexadores y `lm_head` 6,0 bpw; drafter 4,0 bpw; torre de vision en BF16 sin cuantizar) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (formato EXL3, libreria `exllamav3`) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts con atencion multi-head latent (MLA) y mecanismos de atencion dispersa, segun los identificadores `deepseek_v41` y la receta de cuantizacion. La receta distingue 32 capas de expertos enrutados cuantizadas a 3,0 bpw (capas 0-17 y 26-39) y 8 capas centrales (18-25) a 2,5 bpw, mientras que la atencion densa MLA, los expertos compartidos y los indexadores dispersos sensibles se mantienen a 5,0-6,0 bpw. El drafter MTP DSpark de 3 capas se cuantiza a 4,0 bpw y la torre de vision de 32 bloques queda en BF16.

La cuantizacion se genero con ExLlamaV3 v1.7.1, codebook `mul1` y calibracion coherente `cal_v3.1` de 4K. Las tablas Engram (embeddings FP8 sin cuantizar, unos 189 GiB) se mantienen externas en los shards 47 y 48 del modelo base y se cargan por `mmap` desde SSD. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Generacion y edicion de codigo, con evaluacion especifica del autor en dominios de generacion y edicion de codigo.
- Matematicas, con un dominio de evaluacion dedicado y perplejidad cuantizada de 1,8761.
- Capacidades multimodales de imagen a texto (`image-text-to-text`) mediante torre de vision de 32 bloques en BF16.
- Soporte de tool calling, incluyendo llamadas simples, paralelas, abstencion de herramientas y cadenas multi-paso.
- Razonamiento agente y multi-step, con dominios de evaluacion de agentic coding y multi-step tools.
- Conversacion multi-turno.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles y chino; la evaluacion del autor en multi-turn chat muestra 95,61 % de acuerdo top-1 con los pesos originales, lo que indica que la cuantizacion no degrada de forma apreciable el dialogo.
- Agentes de codigo en produccion: soporta tool calling paralelo y cadenas multi-paso; con 99,01 % de acuerdo top-1 en llamadas paralelas, es adecuado para pipelines que invocan varias herramientas por turno.
- Asistentes de edicion de codigo: el dominio de code editing obtiene 99,00 % de acuerdo top-1 en INT8 y 2,703 tokens evaluados, util para tareas de refactorizacion asistida sobre repositorios.
- Automatizacion con herramientas y abstencion: el dominio de tool abstention (18.475 tokens evaluados, 96,12 % top-1 en FP16) permite construir agentes que deciden correctamente cuando no deben invocar una herramienta.
- Analisis de imagenes con texto: al ser un modelo image-text-to-text con torre de vision sin cuantizar, sirve para descripcion de imagenes, extraccion de informacion de capturas o documentos y preguntas visuales.
- Razonamiento matematico asistido: el dominio de matematicas muestra 98,30 % de acuerdo top-1 y perplejidad de 1,8761, adecuado para tutoria o resolucion de problemas paso a paso.
- Despliegue local de gran modelo: con 199 GiB de pesos principales en 2x DGX Spark, es viable ejecutar un MoE de 106.000 millones de parametros en infraestructura propia sin GPU de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica una evaluacion de fidelidad de la cuantizacion frente a los pesos FP8 originales sobre 123 conversaciones de 4K (268.575 tokens totales, 128.774 tokens puntuados):

| Metrica | EXL3 2,9 bpw (INT8) | EXL3 2,9 bpw (FP16) |
|---|---:|---:|
| KL global vs origen (nats) | 0,01042 | 0,01007 |
| Acuerdo top-1 global | 97,12 % | 97,17 % |
| Perplejidad cuantizada (origen 2,3278) | 2,3160 (-0,51 %) | 2,3172 (-0,46 %) |
| KL contexto largo (pos 2049-4096) | 0,00609 | 0,00582 |
| Top-1 contexto largo | 97,23 % | 97,29 % |

Por dominio (KL FP16 / top-1 FP16): generacion de codigo 0,00353 / 97,99 %; matematicas 0,00371 / 98,30 %; llamadas paralelas 0,00712 / 99,00 %; llamadas simples 0,00714 / 98,59 %; abstencion 0,01382 / 96,12 %; chat general 0,01387 / 96,27 %; chat corto 0,01457 / 96,17 %; agentic coding 0,01466 / 98,43 %; multi-step tools 0,01619 / 95,09 %; edicion de codigo 0,01310 / 98,67 %; multi-turn chat 0,01979 / 95,61 %.

Comparacion de la serie: la variante 2,5 bpw (172 GiB, para 2x RTX PRO 6000) obtiene KL 0,01488 y 96,37 % top-1, frente a 0,01042 y 97,12 % de esta variante de 2,9 bpw.

## Requisitos de hardware

- VRAM/memoria estimada: 199 GiB para los pesos principales en RAM (41 shards, 2,92 bpw de media), mas unos 189 GiB de tablas Engram FP8 externas cargadas por `mmap` desde SSD.
- Hardware objetivo declarado: 2x NVIDIA DGX Spark (256 GB de memoria unificada) con tablas Engram respaldadas por SSD externo.
- Alternativa de menor huella: la variante 2,5 bpw (172 GiB) esta pensada para 2x RTX PRO 6000.
- No cabe en GPU de consumo individual (RTX 4090, etc.) por el tamano de 199 GiB.
- Opciones de despliegue: ExLlamaV3 (`exllamav3`, libreria declarada), con variables de entorno `EXL3_SKIP_ENGRAM_COPY`, `EXL3_ENGRAM_DIR` o `engram_table_dir` para apuntar a los shards 47 y 48 del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw (este) | 106.379.293.010 | no disponible | KL 0,01042 vs origen; 97,12 % top-1 | MIT | Hugging Face, 3.883 descargas, 38 likes |
| DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.5bpw | no disponible | no disponible | KL 0,01488; 96,37 % top-1 | no disponible | Hugging Face (Mia-AiLab) |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 (origen) | no disponible | no disponible | referencia de la evaluacion (PPL 2,3278) | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 2,9 bpw introduce una deriva medible: KL global de 0,01042 nats y 97,12 % de acuerdo top-1, con peor fidelidad en multi-turn chat (95,61 %) y multi-step tools (95,09 %).
- Requiere tablas Engram externas (shards 47 y 48 del modelo base, unos 189 GiB en FP8) accesibles por `mmap` desde SSD; sin ellas el modelo no funciona correctamente.
- El modelo solo declara soporte para ingles y chino; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto del modelo no se especifica; la evaluacion del autor se limita a 4.096 tokens.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo conversacional y de tool calling, conviene validar las llamadas a herramientas en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia MIT se declara en el repositorio de la cuantizacion; deben verificarse las condiciones del modelo base y del modelo original de DeepSeek antes de uso comercial.
- El repositorio ocupa 212,9 GB y esta pensado para hardware de 256 GB de memoria unificada, lo que limita su despliegue a infraestructura especifica.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw
- Modelo base FP8: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante 2,5 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.5bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
