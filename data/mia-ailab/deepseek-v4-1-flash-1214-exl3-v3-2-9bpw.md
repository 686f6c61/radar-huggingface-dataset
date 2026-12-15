# Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw

## Resumen
DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw es una cuantizacion EXL3 de 2,9 bits por peso (bpw) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por Mia-AiLab. El modelo original es un transformer MoE de DeepSeek con atencion MLA dispersa, torre de vision y tablas Engram externas en FP8; esta version reduce los pesos del nucleo a unos 199 GiB repartidos en 41 shards, con un promedio real de 2,92 bpw, pensada para ejecutarse en 2x NVIDIA DGX Spark con 256 GB de memoria unificada.

La cuantizacion emplea ExLlamaV3 (v1.7.1) con codebook `mul1` y calibracion coherente de 4K (`cal_v3.1`) sobre 283 secuencias y 452.299 tokens validos, cubriendo chat, modo thinking, tool calling DSML, trayectorias SWE y contexto largo. Es relevante porque permite servir un MoE multimodal de ~106.000 millones de parametros totales en hardware de escritorio de gama alta con pérdida de fidelidad muy baja frente a los pesos originales: KL global de 0,01014 nats y 97,13 % de acuerdo top-1.

La licencia es MIT y los idiomas declarados son ingles y chino. El repo ocupa 212,9 GB e incluye la torre de vision sin cuantizar en BF16, mientras que las tablas Engram (shards 47 y 48 del modelo base) deben mantenerse externas en SSD y mapearse con `mmap`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA dispersa, torre de vision y tablas Engram externas (familia deepseek_v41) |
| Parametros totales | 106.379.293.010 (~106,4 B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion de fidelidad cubre hasta 4.096 tokens; el modelo base declara atencion dispersa de contexto largo) |
| Tipos de cuantizacion | EXL3 `mul1` a 2,9 bpw promedio (expertos MoE 2,5-3,0 bpw; MLA y expertos compartidos 5,0 bpw; indexers y `lm_head` 6,0 bpw; drafter MTP 4,0 bpw; torre de vision BF16 sin cuantizar; Engram en FP8 externo) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal de DeepSeek con atencion MLA (multi-head latent attention) y mecanismos de atencion dispersa para contexto largo. Incluye una torre de vision de 32 bloques mas aligner, un drafter MTP DSpark de 3 capas para decodificacion especulativa y tablas Engram en las capas 1 y 14 que el modelo original almacena en FP8. Esta version cuantizada mantiene la torre de vision en BF16 sin tocar y aplica EXL3 con codebook `mul1` al resto.

La receta de bits es heterogenea: los expertos MoE enrutados de las capas 0-17, 26-39 y 32 usan 3,0 bpw; las 8 capas centrales (18-25) bajan a 2,5 bpw; la atencion MLA densa y los expertos compartidos suben a 5,0 bpw; los indexers dispersos sensibles (`indexer.wq_b`) y `lm_head` a 6,0 bpw; y el drafter MTP a 4,0 bpw. La calibracion `cal_v3.1` se hizo sobre 283 secuencias de 4.096 tokens con 452.299 tokens validos, sin empaquetado entre conversaciones, incluyendo 148 bloques de tool calling DSML, 173 tramos de razonamiento con etiquetas think y 70 secuencias largas de mas de 2.048 tokens. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento con modo thinking (la calibracion cubre esfuerzos 50 y 100).
- Generacion y edicion de codigo, con trayectorias SWE y `repo_prompts` en el conjunto de calibracion.
- Matematicas, con dominio especifico evaluado en la tabla de fidelidad.
- Tool calling y function calling, incluyendo llamadas paralelas y abstencion de herramientas.
- Razonamiento agente multi-paso con cadenas de herramientas.
- Modalidad imagen-texto a texto mediante la torre de vision BF16 incluida.
- Decodificacion especulativa mediante el drafter MTP DSpark de 3 capas.
- Compatibilidad con ExLlamaV3 estandar y kernels INT8 o FP16.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta varios miles de tokens y tool calling para consultar sistemas internos, con fidelidad medida del 95,58 % top-1 en chat multi-turno frente al original.
- Generacion de codigo en produccion: soporta tool calling y edicion de codigo con 97,89 % de acuerdo top-1 en code generation y 98,59 % en code editing, adecuado para integrarse en pipelines de CI/CD y asistentes de repositorio.
- Agentes de codigo autonomos: las trayectorias SWE y el razonamiento multi-paso permiten tareas de resolucion de issues con uso de herramientas; la fidelidad en agentic coding es del 98,61 % top-1.
- Asistente multimodal de documentos: la torre de vision en BF16 sin cuantizar permite describir imagenes, capturas o diagramas combinados con texto en ingles y chino.
- Automatizacion de flujos con herramientas paralelas: el 99,01 % de acuerdo top-1 en parallel tool calls lo hace apto para orquestadores que disparan varias llamadas simultaneas.
- Razonamiento matematico asistido: 98,24 % top-1 en el dominio de matematicas, util para tutoria o verificacion de calculos en produccion.
- Despliegue en estacion de trabajo de gama alta: con 199 GiB de pesos en RAM y tablas Engram en SSD, encaja en 2x DGX Spark para prototipado local sin nube.

## Benchmarks y rendimiento
La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K), sino una evaluacion de fidelidad de la cuantizacion frente a los pesos originales FP8/MXFP4 sobre 123 conversaciones retenidas de 4K (268.575 tokens totales, 128.774 tokens puntuados):

| Metrica | EXL3 2,9 bpw INT8 | EXL3 2,9 bpw FP16 |
|---|---:|---:|
| KL global vs original (nats) | 0,01014 | 0,00985 |
| Acuerdo top-1 global | 97,13 % | 97,14 % |
| PPL cuantizada (original 2,3318) | 2,3252 (-0,28 %) | 2,3265 (-0,23 %) |
| KL en posiciones 2049-4096 | 0,00636 | 0,00614 |
| Tamano de pesos en RAM | 199 GiB (41 shards, 2,92 bpw) | 199 GiB |

Desglose por dominio (INT8 / FP16, KL y top-1): code generation 0,00369 / 0,00354 y 97,89 % / 97,91 %; matematicas 0,00392 / 0,00383 y 98,24 % / 98,23 %; parallel tool calls 0,00774 / 0,00769 y 99,01 % / 99,01 %; single tool calls 0,00820 / 0,00656 y 98,73 % / 98,77 %; agentic coding 0,01270 / 0,01357 y 98,61 % / 98,61 %; general chat 0,01313 / 0,01282 y 96,03 % / 96,11 %; tool abstention 0,01363 / 0,01287 y 95,99 % / 96,03 %; multi-step tools 0,01495 / 0,01494 y 95,12 % / 95,20 %; code editing 0,01532 / 0,01642 y 98,59 % / 98,63 %; short chat 0,01667 / 0,01614 y 96,50 % / 96,38 %; multi-turn chat 0,02083 / 0,01989 y 95,58 % / 95,51 %.

Por rango de posicion (INT8 / FP16, KL y top-1): 1-512 0,01950 / 0,01900 y 96,26 % / 96,30 %; 513-2048 0,01052 / 0,01026 y 97,29 % / 97,28 %; 2049-4096 0,00636 / 0,00614 y 97,23 % / 97,27 %.

## Requisitos de hardware
- VRAM/memoria unificada: ~199 GiB para los pesos del nucleo en RAM (41 shards) mas las tablas Engram FP8 externas (~189 GiB) mapeadas desde SSD; el repo completo ocupa 212,9 GB.
- GPU recomendadas: 2x NVIDIA DGX Spark (256 GB de memoria unificada), configuracion para la que se diseno explicitamente.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en tarjetas consumer de 48-96 GB; requiere un entorno con al menos ~200 GiB de memoria unificada o VRAM.
- Despliegue: ExLlamaV3 (v1.7.1 o superior), con soporte de kernels INT8 por defecto y FP16 opcional; requiere configurar `EXL3_ENGRAM_DIR` o `engram_table_dir` (o symlinks) apuntando a los shards 47 y 48 del modelo base, y `EXL3_SKIP_ENGRAM_COPY=1` al construir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original FP8/MXFP4) | ~106,4 B | no disponible | MIT | Referencia de calidad; requiere ~2x memoria respecto a esta cuantizacion |
| DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw (este) | ~106,4 B | no disponible | MIT | 199 GiB en RAM, 2,92 bpw, 97,13 % top-1 frente al original |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | MIT | No se listan en la informacion proporcionada |

## Limitaciones y advertencias
- La cuantizacion introduce una deriva pequena pero medible: KL global de 0,01014 nats y PPL -0,28 % frente al original; en dominios como multi-turn chat y tool abstention el top-1 baja al 95,5-96 %.
- Requiere mantener externas las tablas Engram (shards 47 y 48 del modelo base, ~189 GiB en FP8) en SSD con `mmap`; sin ellas el modelo no funciona.
- Solo declara soporte para ingles y chino; el rendimiento en castellano no esta evaluado.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni entrenamiento del modelo base en la informacion disponible.
- La licencia MIT del repo de cuantizacion cubre los pesos derivados, pero conviene verificar los terminos del modelo base antes de uso comercial.
- El hardware objetivo es muy especifico (2x DGX Spark); no es desplegable en GPUs consumer convencionales.
- El modo thinking y el tool calling DSML dependen de que el runtime respete el formato nativo de `encoding/encoding.py`; un formato incorrecto degrada la calidad.

## Enlaces
- Hugging Face: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
