# BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mul1

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mul1 es una cuantizacion EXL3 de un modelo derivado de la familia DeepSeek-V4.1-Flash (arquitectura `deepseek_v41`), publicada por el usuario BobClawblaw sobre el modelo base MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored ("Abyss 1"). No es un modelo entrenado desde cero: es un artefacto de cuantizacion de precision mixta disenado para ejecutar un modelo MoE grande con una ventana de contexto de 1M tokens en Macs Apple Silicon de 256 GB mediante el motor TensorFold (`dsv41_metal`, Metal 4 NAX).

La cuantizacion aplica compresion agresiva a los expertos enrutados del MoE (384 expertos, top-6) a 2,5 bits por peso, mientras mantiene las proyecciones densas a 6,0 bpw y la cabeza LM a 8,0 bpw, con calibracion mediante hessianos completos en cascada sobre 256 muestras mixtas de prosa, codigo, matematicas y razonamiento. El resultado ocupa 175,3 GiB en disco y unos 197,5 GiB activos, con una perdida de perplejidad del +1,804 % frente a la referencia nativa FP8+FP4.

Su relevancia practica es que permite inferencia local con contexto de 1M tokens, vision, capas drafter especulativas (DSpark) y tool calling en hardware de escritorio de gama alta, algo inusual para un modelo de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`deepseek_v41`) con capas drafter MTP/DSpark y torre de vision nativa |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no se infiere tamano a partir de el) |
| Parametros activos | no disponible (MoE con 384 expertos enrutados, top-6) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 de precision mixta: 2,5 bpw en expertos MoE, 6,0 bpw en proyecciones densas, 8,0 bpw en `lm_head`; capas drafter en FP8/FP4 nativos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), con tablas Engram externas empaquetadas en `.bin` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de la familia DeepSeek-V4.1-Flash, con 384 expertos enrutados y top-6 activacion por token. Sobre esa base, la cuantizacion EXL3 preserva componentes nativos criticos: las capas drafter `mtp.0..2` en FP8/FP4 (mecanismo DSpark de decodificacion especulativa), la torre de vision y el mapa de tokens Engram (`engram-token-map.bin`). Las tablas Engram se comparten sin modificar con el modelo original y se referencian mediante la variable de entorno `TF_DSV41_ENGRAM_DIR`.

La calibracion emplea hessianos completos en cascada sobre 256 muestras mixtas de prosa, codigo, matematicas y razonamiento, con asignacion diferenciada de bits por tipo de tensor (`halves=5` para expertos, `halves=12` para densas, `halves=16` para la cabeza LM). No hay informacion disponible sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). El modelo base es una variante "uncensored" (abliterada), lo que implica que se han eliminado o reducido los mecanismos de rechazo del modelo original.

## Capacidades

- Generacion de texto, razonamiento y modo "thinking" (etiquetas think), con pruebas de cualificacion `logic-off` y `logic-thinking` superadas 10/10 y sin fugas de razonamiento.
- Generacion de codigo y ensamblador: la prueba `asm` supera 4/4 a 92,3 tok/s; el benchmark estandarizado reporta 110,5 tok/s en codigo y 147,6 tok/s en JSON.
- Vision: torre de vision nativa operativa, prueba `vision` superada 6/6 a 37,2 tok/s.
- Tool calling / function calling: prueba `tools` superada 1/1.
- Razonamiento agente multi-paso: prueba `agentic-hermes` superada con 4/4 modulos, 0 lecturas repetidas y 88,7 % de acierto de cache de prefijo.
- Contexto largo de hasta 1M tokens con cache CSA2 y 99,8 % de acierto de cache de prefijo en conversaciones multi-turno.
- Decodificacion especulativa mediante capas drafter DSpark, con aceleracion de 2,00x (90,2 tok/s frente a 45,0 tok/s sin drafter).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede cargar un codebase extenso y responder preguntas de arquitectura o generar parches sin fragmentar el contexto en trozos.
- Asistente de programacion local en Mac: integrado via `tensorfold-dsv41 serve` con tool calling, puede ejecutar tareas de edicion de codigo y generacion de tests en un flujo agente sobre Apple Silicon de 256 GB.
- Procesamiento de documentos largos con vision: la torre de vision combinada con contexto de 1M permite extraer informacion de lotes de imagenes y texto en una sola pasada, util para auditoria documental o extraccion estructurada a JSON.
- Agentes autonomos con memoria de prefijo: el 99,8 % de acierto de cache de prefijo y el modo agente (`agentic-hermes`) lo hacen adecuado para bucles multi-paso con reutilizacion intensiva del contexto inicial.
- Generacion de codigo en pipelines de CI: el soporte de tool calling y la salida JSON a 147,6 tok/s permiten integrarlo en tareas de revision automatica o generacion de configuraciones.
- Chat de contexto largo en local sin nube: para entornos con requisitos de privacidad, el despliegue completo en un Mac de 256 GB evita el envio de datos a servicios externos.
- Razonamiento matematico y logico por lotes: el modo thinking con 10/10 en pruebas de logica sirve para generacion de problemas resueltos o verificacion de derivaciones.

## Benchmarks y rendimiento

Datos de cualificacion publicados por el autor (Apple M5 Ultra, NAX v3, DSpark activado, contexto 1M):

| Metrica | Resultado |
|---|---|
| Perplejidad (ΔPPL vs FP8+FP4 nativo) | +1,804 % (7,414 vs 7,281) |
| KL divergencia | 0,0934 (codigo 0,0574) |
| Top-1 accuracy | 88,65 % (codigo 94,68 %) |
| Top-5 accuracy | 99,18 % |
| TTFT cold / warm | 240 ms / 57 ms |
| Prefill 4K / 8K / 16K / 32K | 1.656 / 1.935 / 2.078 / 2.135 tok/s |
| Decodificacion especulativa | 90,2 tok/s vs 45,0 tok/s (2,00x) |
| Throughput c=1 (prosa / codigo / JSON / code-thinking) | 70,0 / 110,5 / 147,6 / 78,6 tok/s |
| Throughput c=4 / c=8 | 117,1 / 178,7 tok/s |
| Pruebas de cualificacion | logic-off 10/10, logic-thinking 10/10, agentic-hermes PASS, vision 6/6, asm 4/4, chain 4/4, tools 1/1 |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: 175,3 GiB en disco; 197,5 GiB activos (167,3 GiB de pesos cableados + 5,4 GiB de repack NAX denso + 15,8 GiB de buffers de contexto 4x1M CSA2 + 8,0 GiB de drafter DSpark). Deja unos 58 GiB de margen en un Mac de 256 GB.
- GPU: disenado especificamente para Apple Silicon de 256 GB (verificado en Apple M5 Ultra con Metal 4 NAX). No hay datos de ejecucion en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPUs de consumo convencionales por el tamano de pesos; el objetivo es memoria unificada de Apple Silicon.
- Despliegue: motor TensorFold (`tensorfold-dsv41 serve`, backend `dsv41_metal`), con variables `TF_EXPERIMENTAL=deepseek`, `TF_DSV41_ENGRAM_DIR`, `TF_DSV41_ASSETS`, `TF_EXL3_FAST=1` y `TF_DSV41_CSA2_SGMM=1`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT warm de 57 ms (74 ms en multi-turno con cache), prefill de hasta 2.135 tok/s a 32K y decodificacion de hasta 178,7 tok/s con paralelismo 8.
- Existe una cuantizacion companera de 3,0 bpw para Macs de 512 GB con mayor fidelidad y throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw (este) | no disponible (MoE 384 expertos, top-6) | 1M | EXL3 2,5/6,0/8,0 bpw | MIT | Hugging Face, 186 descargas |
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw | no disponible | 1M | EXL3 3,0 bpw | MIT | Hugging Face (companera) |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored | no disponible | no disponible | FP8/FP4 nativo | no disponible | Hugging Face (modelo base) |

No hay datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es una variante "uncensored" (abliterada): no aplica los filtros de rechazo del modelo original, por lo que puede generar contenido que otros modelos bloquearian. Requiere politicas de moderacion propias en produccion.
- La cuantizacion a 2,5 bpw en expertos introduce una perdida medible de fidelidad: +1,804 % de perplejidad y 88,65 % de Top-1 frente al modelo nativo, con degradacion mas acusada en tareas fuera de codigo.
- Dependencia de un motor no estandar (TensorFold y su backend Metal 4 NAX, con una PR concreta): no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad a otros entornos.
- Requiere tablas Engram externas empaquetadas (`engram-l1-r0of1.bin`, `engram-l14-r0of1.bin`) y variables de entorno especificas; sin ellas el modelo no carga correctamente.
- El recuento de parametros del repo no esta verificado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el.
- Hardware objetivo muy especifico (Apple Silicon de 256 GB): no hay datos de rendimiento en GPU NVIDIA ni en configuraciones con menos memoria.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Licencia MIT declarada, pero el modelo base tiene licencia "no disponible" en la informacion proporcionada; conviene verificar los terminos del modelo original antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mul1
- Modelo base: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Cuantizacion companera de 3,0 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mul1
- Receta y scripts: https://recipes.c21r.com/recipe/dsv41-abliterated-exl3-m5-ultra/
- Repositorio GitHub: https://github.com/BobClawblaw/dsv41-abliterated-exl3-m5-ultra
- Mirror de TensorFold: https://recipes.c21r.com/BobClawblaw/TensorFold/
- PR de TensorFold para Metal 4 NAX: https://github.com/ashhart/TensorFold/pull/7717
