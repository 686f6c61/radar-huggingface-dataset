# BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mcg

## Resumen
DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mcg es una cuantizacion EXL3 de terceros del modelo base MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored ("Abyss 1"), publicada por BobClawblaw. No es un modelo original: es un artefacto de cuantizacion con codebook `mcg` orientado a Apple Silicon de 512 GB (M3 Ultra / M5 Ultra) mediante el runtime TensorFold `dsv41_metal` (NAX v6, Metal 4 NAX).

La cuantizacion aplica 3.0 bpw a los expertos MoE enrutados (384 expertos, top-6), 6.0 bpw a las proyecciones densas y 8.0 bpw al LM head, calibrada con Hessians completos en cascada sobre 256 muestras mixtas de prosa, codigo, matematicas y razonamiento. El artefacto ocupa 197 GiB en disco y esta disenado para sostener una ventana de contexto de 1M tokens (1.048.576) con decodificacion especulativa DSpark.

Su relevancia es practica: permite ejecutar un modelo de la familia DeepSeek V4.1 en hardware Apple Silicon de gran memoria con una perdida de calidad medida de +0,537% de perplejidad frente al modelo nativo FP8+FP4, y con rendimiento de decodificacion declarado de hasta 265,6 tok/s agregados en paralelo 8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados (384 expertos, top-6), proyecciones densas, torre de vision nativa y capas draft DSpark (`mtp.0..2`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M), soportada por el runtime TensorFold `dsv41_metal` |
| Tipos de cuantizacion | EXL3 con codebook `mcg`: 3.0 bpw en expertos MoE (`halves=6`, `mcg_6`), 6.0 bpw en proyecciones densas (`halves=12`, `mcg_12`), 8.0 bpw en `lm_head` (`halves=16`, `mul1_16`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 222,2 GB; huella en disco de 197 GiB) |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer de mezcla de expertos de la familia DeepSeek V4.1, con 384 expertos enrutados y top-6 por token, ademas de expertos compartidos en las proyecciones densas, una torre de vision nativa y capas draft DSpark (`mtp.0..2`) en FP8/FP4 que habilitan decodificacion especulativa. El artefacto conserva componentes nativos como `engram-token-map.bin` y comparte las tablas Engram empaquetadas del modelo original (`model-00047/00048-of-00048.safetensors`, empaquetadas en `engram-l1-r0of1.bin` y `engram-l14-r0of1.bin` via el packer de TensorFold, referenciadas por `TF_DSV41_ENGRAM_DIR`).

El proceso de cuantizacion emplea Hessians completos en cascada sobre 256 muestras mixtas de prosa, codigo, matematicas y razonamiento. El codebook `mcg` habilita kernels Metal 4 NAX para MoE enrutado (`mcg_6`) con cero sobrecoste ALU, orientados a maximizar el throughput de prefill y decode. La evaluacion de calidad declarada por el autor frente al modelo nativo FP8+FP4 sobre 65.472 tokens y vocabulario completo (129.280) reporta ΔPPL de +0,537% (7,309 frente a 7,270), KL de 0,0637 (0,0425 en codigo), Top-1 del 91,03% (95,74% en codigo) y Top-5 del 99,50%. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades
- Generacion de texto en prosa abierta, ensayo tecnico, codigo, JSON y razonamiento con modo thinking (etiquetas think).
- Soporte de tool calling y function calling, validado en el arnes `recipe-harness` (`tools`: PASS 1/1).
- Capacidades agenticas multi-paso, validadas con `agentic-hermes` (4/4 modulos, 0 relecturas repetidas, 88,7% de acierto en cache de prefijo caliente).
- Vision: torre de vision nativa preservada, validada con 6/6 en el arnes (`vision`: PASS 6/6).
- Generacion de codigo y ensamblador (`asm`: PASS 4/4; `chain`: PASS 4/4).
- Contexto largo de hasta 1M tokens con cache de prefijo y cache de prompt configurable.
- Decodificacion especulativa mediante capas draft DSpark (`mtp.0..2`).
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente de codigo en local sobre Apple Silicon de 512 GB: el modelo mantiene 133,2 tok/s en generacion de codigo a `c=1` y 94,8 tok/s en modo thinking, suficiente para autocompletado y generacion de funciones en un flujo de desarrollo interactivo.
- Agentes autonomos con tool calling: la validacion `agentic-hermes` (4/4 modulos, 88,7% de cache de prefijo caliente, 14,2 s) demuestra que el modelo encadena llamadas a herramientas sin relecturas redundantes, adecuado para agentes de investigacion o automatizacion de tareas.
- Analisis de documentos largos de hasta 1M tokens: el prefill sostenido de 2.930 tok/s a 32K y 2.638 tok/s a 54,7K permite ingerir repositorios completos o contratos extensos en una sola pasada, con decodificacion de 141,5 tok/s a 54,7K de contexto.
- Generacion estructurada de JSON: 174,1 tok/s a `c=1` en salida JSON, util para extraccion de datos, pipelines ETL y generacion de respuestas de API con esquema fijo.
- Servicio multi-usuario en estacion de trabajo: con `--parallel 8` el runtime reporta 265,6 tok/s agregados (33,2 tok/s por stream), adecuado para un equipo pequeno compartiendo un M5 Ultra.
- Procesamiento de imagenes y documentos escaneados: la torre de vision nativa preservada (PASS 6/6, 43,5 tok/s) permite describir, resumir o extraer informacion de capturas y paginas escaneadas.
- Razonamiento tecnico con modo thinking: `logic-thinking` PASS 10/10 con 45-60 tok/s y 0 fugas de etiquetas think, apto para tareas de analisis que requieren cadena de razonamiento explicita.

## Benchmarks y rendimiento
Datos declarados por el autor sobre Apple M5 Ultra de 512 GB con NAX v6, DSpark activado y contexto de 1M:

| Metrica | Resultado |
|---|---|
| ΔPPL frente a FP8+FP4 nativo | +0,537% (7,309 vs 7,270) |
| KL divergencia | 0,0637 (codigo: 0,0425) |
| Top-1 / Top-5 | 91,03% / 99,50% (codigo Top-1: 95,74%) |
| TTFT `hello` | 52 ms (5 ms en caliente con 6/6 cacheado; 131 ms en thinking) |
| Prefill 4K / 8K / 16K / 32K | 2.228 / 2.648 / 2.853 / 2.930 tok/s |
| Prefill frio 13,7K / 54,7K | 2.531 / 2.638 tok/s |
| Decode `c=1` prosa narrativa | 72-74 tok/s |
| Decode `c=1` ensayo tecnico | 81,0 tok/s |
| Decode `c=1` codigo / JSON / code-thinking | 133,2 / 174,1 / 94,8 tok/s |
| Decode `c=4` agregado | 247,5 tok/s (61,9 por stream, 2,09x frente a FP8+FP4 nativo) |
| Decode `c=8` agregado | 265,6 tok/s (33,2 por stream, +53,8% frente a FP8) |
| Latencia de verificacion (rows 1/4/16/32) | 19,7 / 25,4 / 43,0 / 54,6 ms |
| Cache de prefijo en turnos | 99,8% de acierto (TTFT caliente de 78 ms) |

Resultados de cualificacion `recipe-harness --plan quick`: `logic-off` PASS 10/10 (41-70 tok/s), `logic-thinking` PASS 10/10 (45-60 tok/s, 0 fugas), `agentic-hermes` PASS (4/4), `vision` PASS 6/6 (43,5 tok/s), `asm` PASS 4/4 (107,6 tok/s), `chain` PASS 4/4, `story` PASS, `tools` PASS 1/1, `sampling` PASS 9/9.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada objetivo: 512 GB en Apple Silicon (M3 Ultra o M5 Ultra). Huella declarada de 199,0 GiB de pesos cableados mas 5,4 GiB de repack NAX denso, buffers de KV/prompt-cache y 8,0 GiB del drafter DSpark, con mas de 280 GiB de margen en un Mac de 512 GB.
- Existe una cuantizacion companera de 2,5 bpw `mcg` para Macs Apple Silicon de 256 GB.
- No cabe en GPU consumer (RTX 4090, 24 GB) ni en GPUs de centro de datos convencionales (A100 80 GB, H100 80 GB) sin sharding multi-nodo; el artefacto esta disenado especificamente para memoria unificada de Apple Silicon.
- Despliegue: runtime TensorFold `dsv41-metal-serve` (`tensorfold-dsv41 serve`) con variables de entorno `TF_EXPERIMENTAL=deepseek`, `TF_DSV41_ENGRAM_DIR`, `TF_DSV41_ASSETS`, `TF_EXL3_FAST=1`, `TF_DSV41_CSA2_SGMM=1`, `TF_DSV41_DRAFT_PLAIN_STREAMS=9` y `TF_DSV41_CALIB=measure`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato EXL3 `mcg`; el autor solo documenta TensorFold Metal.
- Latencia y throughput estimados: los datos de la seccion de benchmarks (TTFT de 52 ms, decode de 72-174 tok/s a `c=1`, 265,6 tok/s agregados a `c=8`, prefill de hasta 2.930 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mcg (este) | no disponible | 1.048.576 | EXL3 `mcg` 3,0/6,0/8,0 bpw | MIT | Hugging Face, 103 descargas |
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mcg | no disponible | 1.048.576 (segun runtime) | EXL3 `mcg` 2,5 bpw | MIT (segun repo) | Hugging Face, orientado a 256 GB |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored (base) | no disponible | no disponible | FP8+FP4 nativo | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Es una cuantizacion de terceros: la calidad depende del proceso de calibracion del autor y no del equipo original del modelo base. La perdida medida es de +0,537% de perplejidad, con Top-1 del 91,03% frente al nativo.
- El modelo base esta etiquetado como "uncensored"; no se documenta el proceso de alineacion ni las salvaguardas, lo que implica riesgo de generar contenido no filtrado y de sesgos no auditados.
- La licencia MIT se declara en el repo, pero no se documentan restricciones del modelo base; conviene verificar la licencia del modelo original antes de uso comercial.
- Dependencia fuerte de un runtime especifico (TensorFold `dsv41_metal`, NAX v6, Metal 4 NAX) y de Apple Silicon de 512 GB; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Requiere tablas Engram externas empaquetadas (`engram-l1-r0of1.bin`, `engram-l14-r0of1.bin`) y variables de entorno especificas; sin ellas el modelo no carga.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- El contexto de 1M tokens depende de la configuracion del runtime (`--context 1048576`) y de buffers de cache de prompt (32 GiB configurados en el ejemplo); reducirlo afecta a la memoria disponible.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Cuantizacion companera 2,5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mcg
- Repositorio de receta y scripts: https://github.com/BobClawblaw/dsv41-abliterated-exl3-m5-ultra
- Mirror de la receta: https://recipes.c21r.com/recipe/dsv41-abliterated-exl3-m5-ultra/
- Mirror general: https://recipes.c21r.com/
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
