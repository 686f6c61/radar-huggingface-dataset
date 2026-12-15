# BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mcg es una cuantizacion EXL3 de codigo abierto del modelo MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored ("Abyss 1"), publicada por el usuario BobClawblaw. Se trata de un checkpoint cuantizado con codebook `mcg` y calibracion Full-Hessian en cascada, disenado especificamente para ejecutarse en Apple Silicon de 512 GB (M3 Ultra / M5 Ultra) mediante el runtime TensorFold (`dsv41_metal`, `NAX v6` con Metal 4 NAX), con una ventana de contexto de 1M tokens (1.048.576).

La cuantizacion aplica 3,0 bpw a los expertos MoE enrutados (384 expertos, top-6), 6,0 bpw a las proyecciones densas y 8,0 bpw a la cabeza LM, conservando intactos los componentes nativos FP8/FP4 (capas draft DSpark `mtp.0..2`, torre de vision y tablas Engram externas). El objetivo es habilitar kernels MoE enrutados de Metal 4 NAX con cero sobrecoste ALU (`mcg_6`) y mantener una calidad practicamente sin perdida (+0,537 % de delta PPL frente al modelo nativo FP8+FP4).

Su relevancia radica en que demuestra inferencia de un modelo DeepSeek-V4.1 de gran escala en hardware de consumo profesional (Mac Studio/Ultra) con contexto de 1M y throughput competitivo (hasta 265,6 tok/s agregados con `--parallel 8`), algo historicamente reservado a clusters de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1, `deepseek_v41`) con 384 expertos enrutados top-6, expertos compartidos y capas draft DSpark (`mtp.0..2`) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 con codebook `mcg`: 3,0 bpw en expertos MoE enrutados (`mcg_6`), 6,0 bpw en proyecciones densas (`mcg_12`), 8,0 bpw en `lm_head` (`mul1_16`); componentes nativos conservados en FP8/FP4 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3); tablas Engram externas empaquetadas como `.bin` (`engram-l1-r0of1.bin`, `engram-l14-r0of1.bin`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts de la familia DeepSeek-V4.1, con 384 expertos enrutados y top-6 activacion, expertos compartidos (`ffn.shared_experts.*`), modulos de atencion (`attn.*`) y una estructura `engram` (`engram.wkv`) que referencia tablas externas de conocimiento empaquetadas. Incluye ademas una torre de vision nativa y capas draft DSpark (`mtp.0..2`) en FP8/FP4 que habilitan decodificacion especulativa.

Esta publicacion no entrena un modelo nuevo: es una cuantizacion post-entrenamiento de MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored. La calibracion emplea Hessianas completas en cascada sobre 256 muestras mixtas de prosa, codigo, matematicas y razonamiento. La innovacion tecnica principal es el uso del codebook `mcg` para desbloquear kernels MoE enrutados de Metal 4 NAX (`mcg_6`) con cero sobrecoste ALU, lo que permite maximizar el throughput de decode y prefill en Apple Silicon. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base, ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en prosa abierta, ensayo tecnico y narracion (evaluado con `recipe-harness` `story`/`prose`).
- Razonamiento con modo thinking (etiquetas think) y modo sin thinking, ambos con 10/10 en la cualificacion `logic-off` y `logic-thinking`.
- Generacion de codigo (133,2 tok/s en `c=1`) y codigo con razonamiento (94,8 tok/s).
- Generacion de JSON estructurado (174,1 tok/s en `c=1`).
- Vision: torre de vision nativa conservada, 6/6 en la prueba `vision` a 43,5 tok/s.
- Tool calling / function calling: prueba `tools` superada (1/1).
- Comportamiento agentico multi-paso: `agentic-hermes` 4/4 modulos, 0 lecturas repetidas, 88,7 % de acierto en cache de prefijo en caliente.
- Decodificacion especulativa mediante capas draft DSpark (`mtp.0..2`), con verificacion exacta en `sampling` 9/9.
- Contexto largo de hasta 1M tokens con cache de prefijo (99,8 % de acierto en `turns`, 78 ms TTFT en caliente).
- Generacion de ensamblador (`asm` 4/4 a 107,6 tok/s) y cadenas logicas (`chain` 4/4).
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).

## Casos de uso

- Asistencia de codigo en local sobre Mac Studio: con 133,2 tok/s en codigo y soporte de tool calling, el modelo puede integrarse en un IDE o pipeline de CI/CD para autocompletado, generacion de tests y refactorizacion, sin salir del hardware local.
- Agentes autonomos de larga duracion: la ventana de 1M tokens y el 88,7 % de acierto en cache de prefijo permiten mantener sesiones agenticas extensas con multiples herramientas y lecturas de ficheros sin perder contexto.
- Analisis de documentos extensos: el contexto de 1.048.576 tokens hace viable resumir, extraer y razonar sobre libros tecnicos, expedientes o bases de codigo completas en una sola pasada.
- Atencion al cliente multi-turno: el modo thinking con 0 fugas de etiquetas y la cache de prefijo (99,8 % en `turns`) permiten conversaciones largas y coherentes con TTFT en caliente de 78 ms.
- Generacion de JSON estructurado para integracion de APIs: 174,1 tok/s en `c=1` y prueba `tools` superada lo hacen adecuado para extraccion de datos y orquestacion de llamadas a servicios.
- Procesamiento multimodal en local: la torre de vision nativa permite describir imagenes, extraer informacion de capturas o documentos escaneados sin enviar datos a la nube.
- Razonamiento matematico y logico en modo thinking: util para tutoria, verificacion de demostraciones o resolucion de problemas paso a paso con trazabilidad.
- Generacion de codigo ensamblador y tareas de bajo nivel: 107,6 tok/s en `asm` lo habilitan para ingenieria inversa, analisis de binarios o desarrollo de firmware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos disponibles son de cualificacion interna y throughput en Apple M5 Ultra 512 GB (`NAX v6`, DSpark activado, contexto 1M):

| Metrica | Resultado |
|---|---|
| Delta PPL (FP64, 65.472 tokens vs FP8+FP4 nativo) | +0,537 % (7,309 vs 7,270) |
| KL divergence | 0,0637 (codigo 0,0425) |
| Top-1 accuracy | 91,03 % (codigo 95,74 %) |
| Top-5 accuracy | 99,50 % |
| `logic-off` / `logic-thinking` | 10/10 / 10/10 (41-70 tok/s / 45-60 tok/s) |
| `agentic-hermes` | 4/4 modulos, 88,7 % cache prefijo, 14,2 s |
| `vision` / `asm` / `chain` / `tools` | 6/6 / 4/4 / 4/4 / 1/1 |
| Prefill (4K / 8K / 16K / 32K) | 2.228 / 2.648 / 2.853 / 2.930 tok/s |
| Decode `c=1` prosa / ensayo / codigo / JSON / codigo-thinking | 72-74 / 81,0 / 133,2 / 174,1 / 94,8 tok/s |
| Decode `c=4` / `c=8` | 247,5 tok/s (61,9/stream, 2,09x FP8) / 265,6 tok/s (33,2/stream) |
| Prefill frio 13,7K / 54,7K | 2.531 / 2.638 tok/s (141,5 tok/s decode a 54,7K) |
| Latencia de verificacion (rows=1/4/16/32) | 19,7 / 25,4 / 43,0 / 54,6 ms |

## Requisitos de hardware

- VRAM/ memoria unificada estimada: ~197 GiB en disco; 199,0 GiB de pesos cableados + 5,4 GiB de repack NAX denso + buffers KV/cache de prompt + 8,0 GiB del drafter DSpark. Se recomienda Apple Silicon de 512 GB (M3 Ultra / M5 Ultra) con ~280+ GiB de margen.
- Existe una cuantizacion companera de 2,5 bpw `mcg` para Macs Apple Silicon de 256 GB.
- GPU recomendadas: Apple M3 Ultra / M5 Ultra de 512 GB. No se documenta soporte en A100, H100 ni RTX 4090 (el runtime objetivo es TensorFold `dsv41_metal` con Metal 4 NAX).
- Cabe en consumer GPU: no disponible; el diseno apunta exclusivamente a Apple Silicon.
- Opciones de despliegue: TensorFold `dsv41-metal-serve` (comando de ejemplo en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 52 ms en `hello` (5 ms en caliente), 131 ms en thinking; throughput agregado de hasta 265,6 tok/s con `--parallel 8`.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Este modelo (Abyss1 EXL3 3.0 bpw mcg) | EXL3 3,0/6,0/8,0 bpw | 1.048.576 | MIT | Apple Silicon 512 GB | Delta PPL +0,537 % vs FP8+FP4 nativo |
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mcg | EXL3 2,5 bpw | 1.048.576 (presumible) | MIT | Apple Silicon 256 GB | Companera para 256 GB; no se detalla delta PPL |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored (base) | FP8/FP4 nativo | 1.048.576 | no disponible | GPU/cluster | Referencia de calidad (PPL 7,270) |

## Limitaciones y advertencias

- El modelo base es una variante "uncensored", lo que implica ausencia o relajacion de filtros de seguridad; no es adecuado para despliegues publicos sin capas de moderacion adicionales.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado tasas de alucinacion especificas.
- La cuantizacion introduce una perdida minima pero medible: delta PPL de +0,537 % y Top-1 de 91,03 % (frente al 100 % teorico del nativo).
- El checkpoint esta disenado y cualificado exclusivamente para TensorFold `dsv41_metal` en Apple Silicon; no se garantiza su funcionamiento en otros runtimes ni en GPU NVIDIA/AMD.
- Requiere tablas Engram externas (`engram-l1-r0of1.bin`, `engram-l14-r0of1.bin`) referenciadas via `TF_DSV41_ENGRAM_DIR`; sin ellas la inferencia no es correcta.
- El repo ocupa 222,2 GB y necesita al menos 512 GB de memoria unificada para el contexto completo de 1M; en 256 GB hay que usar la variante de 2,5 bpw.
- No se especifican idiomas soportados ni sesgos conocidos; el modelo base proviene de un linaje DeepSeek-V4.1 cuyas caracteristicas multilingues no se detallan en la informacion disponible.
- La licencia MIT aplica a esta cuantizacion, pero las condiciones del modelo base (MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored) no se detallan; conviene verificar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Cuantizacion companera 2,5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mcg
- Repositorio de receta y benchmarks: https://github.com/BobClawblaw/dsv41-abliterated-exl3-m5-ultra
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
