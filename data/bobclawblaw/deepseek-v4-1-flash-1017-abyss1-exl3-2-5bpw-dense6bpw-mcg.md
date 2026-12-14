# BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mcg es una cuantizacion EXL3 de la variante "uncensored" Abyss 1 del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario BobClawblaw. El modelo base procede de MoonMath-ai y la cuantizacion esta disenada especificamente para ejecutarse en Apple Silicon de 256 GB (M3 Ultra / M5 Ultra) mediante el runtime TensorFold, con soporte de contexto de 1.048.576 tokens.

Se trata de una cuantizacion mixta: los expertos enrutados del MoE se comprimen a 2,5 bits por peso con codebook `mcg`, las proyecciones densas a 6,0 bpw y el LM head a 8,0 bpw, conservando los componentes nativos (torre de vision, capas draft DSpark y tablas Engram externas). El resultado ocupa 166 GiB en disco y unos 196,5 GiB en memoria activa, lo que permite ejecutar un modelo de gran tamano con contexto de un millon de tokens en un Mac de 256 GB.

Su relevancia es practica: demuestra que es posible servir un modelo MoE de gran escala con contexto de 1M en hardware de consumo profesional de Apple, con una degradacion de perplejidad de solo +1,719 % frente al modelo nativo en FP8/FP4 y con throughput agregado de hasta 288,3 tok/s a concurrencia 8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con expertos enrutados, expertos compartidos, torre de vision, capas draft DSpark (MTP 0..2) y Engram |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible (MoE con 384 expertos, top-6 segun la model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 mixta: expertos MoE 2,5 bpw (`halves=5`, `mcg_5`), proyecciones densas 6,0 bpw (`halves=12`, `mcg_12`), LM head 8,0 bpw (`halves=16`, `mul1_16`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), con tablas Engram empaquetadas en binarios externos |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored, que a su vez deriva de la familia DeepSeek-V4.1-Flash. La arquitectura es un transformer con mezcla de expertos: 384 expertos enrutados con top-6, expertos compartidos y proyecciones de atencion densas. Incluye una torre de vision nativa, capas draft DSpark (MTP 0..2) para decodificacion especulativa y un mecanismo Engram con tablas externas empaquetadas (`engram-l1-r0of1.bin` y `engram-l14-r0of1.bin`).

La cuantizacion emplea calibracion con Hessianos en cascada sobre 256 muestras mixtas de prosa, codigo, matematicas y razonamiento. El codebook `mcg` habilita kernels Metal 4 NAX de sobrecarga ALU cero para el MoE enrutado, lo que segun el autor hace que 2,5 bpw `mcg` sea mas rapido que 3,0 bpw en latencia de decodificacion y prefill. Se conservan los componentes nativos FP8/FP4 de las capas draft y la torre de vision. No se detallan en la informacion disponible los datos de preentrenamiento, el numero de tokens ni las fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (etiquetas think) verificado en las pruebas del autor.
- Generacion de codigo, incluyendo lenguaje ensamblador (prueba `asm` superada a 113,7 tok/s).
- Razonamiento logico y encadenado (pruebas `logic-off`, `logic-thinking` y `chain` superadas).
- Vision: torre de vision nativa conservada, prueba `vision` superada a 57,0 tok/s.
- Tool calling / function calling (prueba `tools` superada).
- Capacidades agenticas multi-paso (prueba `agentic-hermes` superada con 4/4 modulos y 90,1 % de cache de prefijo).
- Contexto largo de hasta 1.048.576 tokens.
- Decodificacion especulativa mediante capas draft DSpark.
- Capacidades multilingues: no disponible.

## Casos de uso

- Procesamiento de documentos extensos: con 1M de tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo enteras en una sola pasada y responder preguntas sobre ellos sin fragmentacion.
- Asistencia de codigo en local: la prueba `asm` a 113,7 tok/s y el rendimiento en `code-thinking` (91,9 tok/s a c=1) lo hacen adecuado para completar y revisar codigo en un flujo de trabajo de desarrollador sobre un Mac de 256 GB.
- Agentes autonomos multi-paso: el soporte de tool calling y la prueba `agentic-hermes` (4/4 modulos, 14,5 s) permiten construir agentes que encadenan llamadas a herramientas con cache de prefijo del 90 %.
- Analisis de imagenes y documentos escaneados: la torre de vision conservada permite tareas de VQA o extraccion de informacion de capturas y PDFs renderizados.
- Servicio de inferencia concurrente en un solo equipo: con 288,3 tok/s agregados a concurrencia 8 y 36 tok/s por stream, puede atender a un pequeno equipo de desarrollo desde un unico Mac de 512 GB.
- Razonamiento matematico y logico por lotes: los modos `logic-off` y `logic-thinking` superan 10/10 pruebas, utiles para pipelines de verificacion y generacion de problemas resueltos.
- Investigacion sobre cuantizacion: el propio checkpoint y el repositorio de recetas sirven como referencia reproducible para estudiar el impacto de EXL3 en modelos MoE de gran escala.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M5 Ultra 512 GB con NAX v6, DSpark activado y contexto de 1M.

| Metrica | Resultado |
|---|---|
| ΔPPL (FP64, 65.472 tokens) | +1,719 % (7,406 vs 7,281) |
| KL divergencia | 0,0956 (codigo 0,0567) |
| Top-1 | 88,66 % (codigo 94,97 %) |
| Top-5 | 99,08 % |
| Throughput c=1 (prosa / codigo / JSON) | 82,4 / 134,6 / 156,5 tok/s |
| Throughput c=4 | 242,9 tok/s (60,7 por stream, 2,05x FP8) |
| Throughput c=8 | 288,3 tok/s (36,0 por stream, +66,9 % FP8) |
| Prefill 4K / 8K / 16K / 32K | 2.040 / 2.495 / 2.764 / 2.790 tok/s |
| Prefill frio 13,7K / 54,7K | 2.577 / 2.689 tok/s |
| Decodificacion a 54,7K de contexto | 162,2 tok/s |
| Latencia de verificacion (rows 1/4/16/32) | 19,2 / 24,5 / 40,3 / 53,1 ms |

## Requisitos de hardware

- Memoria: 196,5 GiB activos (167,3 GiB de pesos + 5,4 GiB de repack NAX + 15,8 GiB de buffers KV + 8,0 GiB de drafter DSpark); 166 GiB en disco.
- Hardware objetivo: Apple Silicon de 256 GB (M3 Ultra / M5 Ultra) con unos 60 GiB de margen; en Macs de 512 GB permite mayor concurrencia.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en A100/H100 de 80 GB en su configuracion completa.
- Despliegue: runtime TensorFold `dsv41-metal-serve` (comando de servicio incluido en la model card), con variables `TF_EXL3_FAST`, `TF_DSV41_CSA2_SGMM`, `TF_DSV41_DRAFT_PLAIN_STREAMS` y `TF_DSV41_CALIB`.
- Requiere las tablas Engram externas empaquetadas, referenciadas mediante `TF_DSV41_ENGRAM_DIR`.
- vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible (formato EXL3 especifico de TensorFold).
- Throughput y latencia estimados: ver tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ΔPPL vs nativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2,5bpw (este) | no disponible | 1.048.576 | +1,719 % | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3,0bpw mcg | no disponible | 1.048.576 | +0,537 % | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017-uncensored (base) | no disponible | no disponible | referencia (FP8/FP4) | MIT | Hugging Face |

La variante de 3,0 bpw ofrece mejor calidad (+0,537 % frente a +1,719 % de ΔPPL) pero mayor huella, pensada para Macs de 512 GB. El modelo base en FP8/FP4 es la referencia de calidad y velocidad nativa.

## Limitaciones y advertencias

- Modelo "uncensored": el checkpoint base ha sido modificado para reducir rechazos, lo que aumenta el riesgo de generar contenido inapropiado o danoso; requiere filtros externos en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones independientes de fidelidad.
- La cuantizacion a 2,5 bpw introduce una degradacion medible (+1,719 % de perplejidad, Top-1 del 88,66 %), superior a la variante de 3,0 bpw.
- Dependencia total del runtime TensorFold y del formato EXL3: no es portable a vLLM, llama.cpp u otros motores habituales.
- Requiere hardware Apple Silicon de 256 GB o mas; no ejecutable en GPUs convencionales.
- Idiomas soportados no documentados; el rendimiento multilingue no esta verificado.
- Licencia MIT declarada, pero conviene revisar las condiciones del modelo base y del dataset de "uncensoring".
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Variante 3,0 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mcg
- Repositorio de recetas y benchmarks: https://github.com/BobClawblaw/dsv41-abliterated-exl3-m5-ultra
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
