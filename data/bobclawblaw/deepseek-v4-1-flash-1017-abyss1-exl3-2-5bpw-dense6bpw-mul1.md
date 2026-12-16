# BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mul1

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mul1 es una cuantizacion EXL3 de precision mixta del modelo MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored ("Abyss 1"), publicada por el usuario BobClawblaw. Se trata de una variante cuantizada con EXL3 Full-Hessian (`mul1`) disenada especificamente para ejecutar una ventana de contexto de 1M tokens (1,048,576) en Macs Apple Silicon de 256 GB mediante el runtime TensorFold `dsv41_metal` con Metal 4 NAX.

La cuantizacion aplica 2.5 bits por peso (bpw) a los expertos enrutados del MoE (384 expertos, top-6), 6.0 bpw a las proyecciones densas (`attn.*`, `ffn.shared_experts.*`, `engram.wkv`) y 8.0 bpw a la LM head. Conserva componentes nativos del modelo base como las capas draft DSpark (`mtp.0..2`), la torre de vision y las tablas Engram externas. El repo ocupa 188.3 GB en disco (175.3 GiB de huella declarada) y la licencia es MIT.

Su relevancia radica en que demuestra una via practica para servir un MoE de gran tamano con contexto de 1M en hardware de consumo de gama alta (Apple Silicon), manteniendo una degradacion de perplejidad declarada de solo +1.804% frente al modelo nativo FP8+FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con expertos enrutados, expertos compartidos, torre de vision y capas draft DSpark |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible (top-6 de 384 expertos enrutados, segun la model card) |
| Longitud de contexto | 1,048,576 tokens (1M), verificado en Apple M5 Ultra con TensorFold |
| Tipos de cuantizacion | EXL3 precision mixta: 2.5 bpw en expertos enrutados, 6.0 bpw en proyecciones densas, 8.0 bpw en LM head; componentes nativos FP8/FP4 preservados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3) + tablas Engram empaquetadas externas (`engram-l1-r0of1.bin`, `engram-l14-r0of1.bin`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia DeepSeek V4.1, con 384 expertos enrutados y seleccion top-6, ademas de expertos compartidos (`ffn.shared_experts.*`). Incluye una torre de vision nativa, capas draft DSpark (`mtp.0..2`) en FP8/FP4 para decodificacion especulativa, y un mecanismo Engram con tablas externas referenciadas mediante `TF_DSV41_ENGRAM_DIR`. La cuantizacion EXL3 se calibro con Hessianas completas en cascada sobre 256 muestras mixtas de prosa, codigo, matematicas y razonamiento.

El proceso de cuantizacion es Full-Hessian EXL3 (`mul1`) con asignacion diferenciada de bits por tipo de capa, orientada a minimizar el impacto en calidad de los expertos MoE (que concentran la mayor parte de los pesos) mientras se preserva mayor fidelidad en las proyecciones densas y la LM head. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (etiquetas think) verificado en las pruebas de calificacion (`logic-thinking` PASS 10/10, 0 fugas).
- Generacion de codigo y ensamblador: `asm` PASS 4/4 a 92.3 tok/s; `code` con Top-1 de 94.68% en la evaluacion de logits.
- Vision: torre de vision nativa preservada, `vision` PASS 6/6 a 37.2 tok/s.
- Tool calling / function calling: `tools` PASS 1/1.
- Agentes y razonamiento multi-paso: `agentic-hermes` PASS 4/4 modulos, 0 lecturas repetidas, 88.7% de cache de prefijo en caliente.
- Contexto largo de hasta 1M tokens con cache de prefijo (99.8% de acierto en `turns`, TTFT en caliente de 74 ms).
- Decodificacion especulativa mediante capas draft DSpark: 90.2 tok/s con draft frente a 45.0 tok/s sin draft (2.00x).
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un codebase entero y responder preguntas de arquitectura o generar parches sin fragmentar el contexto, algo inviable en modelos de 128K.
- Agentes de codigo autonomos: el soporte de tool calling y el rendimiento verificado en `agentic-hermes` (4/4 modulos, 0 lecturas repetidas) lo hacen adecuado para bucles de edicion-ejecucion-prueba en pipelines de CI/CD.
- Asistente de vision para documentacion tecnica: la torre de vision nativa permite procesar diagramas de arquitectura, capturas de errores o esquemas y convertirlos en codigo o explicaciones.
- Generacion de codigo ensamblador y bajo nivel: el rendimiento de 92.3 tok/s en la prueba `asm` lo hace util para tareas de reversing, optimizacion de kernels o generacion de rutinas en ensamblador.
- Procesamiento de documentos extensos en local: contratos, expedientes o libros tecnicos de cientos de miles de tokens se pueden analizar en un Mac de 256 GB sin enviar datos a la nube, con la licencia MIT permitiendo uso comercial.
- Servicio de inferencia multiusuario en estacion de trabajo: con `--parallel 4` y 178.7 tok/s agregados a concurrencia 8, puede atender un pequeno equipo de desarrolladores desde un unico Mac M5 Ultra.
- Razonamiento con modo thinking para tareas matematicas y logicas: las pruebas `logic-off` y `logic-thinking` superan 10/10, adecuado para verificacion formal o resolucion de problemas paso a paso.

## Benchmarks y rendimiento

Datos declarados por el autor en Apple M5 Ultra (NAX v3, DSpark activado, contexto 1M):

| Metrica | Resultado |
|---|---|
| Delta PPL vs nativo FP8+FP4 (64K tokens, vocab 129,280) | +1.804% (7.414 vs 7.281) |
| KL divergence | 0.0934 (codigo 0.0574) |
| Top-1 accuracy | 88.65% (codigo 94.68%) |
| Top-5 accuracy | 99.18% |
| TTFT hello | 240 ms en frio / 57 ms hello / 4 ms en caliente (6/6 cacheado) / 186 ms thinking |
| Prefill | 1,656 tok/s (4K), 1,935 (8K), 2,078 (16K), 2,135 (32K) |
| Decodificacion especulativa | 90.2 tok/s con draft vs 45.0 tok/s sin draft (2.00x) |
| `bench_dsv41.py` c=1 | 70.0 prosa / 110.5 codigo / 147.6 JSON / 78.6 code-thinking tok/s |
| `bench_dsv41.py` c=4 | 117.1 tok/s |
| `bench_dsv41.py` c=8 | 178.7 tok/s |
| Cache de prefijo en `turns` | 99.8% de acierto, 74 ms TTFT en caliente |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: 197.5 GiB activos en total (167.3 GiB de pesos cableados + 5.4 GiB de repack NAX denso + 15.8 GiB de buffers objetivo para 4 slots KV CSA2 de 1M + 8.0 GiB de drafter DSpark), con unos 58 GiB de margen en un Mac de 256 GB.
- Huella en disco: 175.3 GiB (repo de 188.3 GB).
- Hardware objetivo: Apple Silicon de 256 GB (verificado en Apple M5 Ultra con Metal 4 NAX). Existe una cuantizacion companera de 3.0 bpw para Macs de 512 GB con mayor fidelidad y throughput por lotes.
- GPU consumer NVIDIA: no disponible; el formato EXL3 y el runtime TensorFold `dsv41_metal` estan orientados a Metal/Apple Silicon.
- Despliegue: TensorFold `dsv41-metal-serve` (comando de servicio documentado en la model card), con variables `TF_EXPERIMENTAL=deepseek`, `TF_DSV41_ENGRAM_DIR`, `TF_DSV41_ASSETS`, `TF_EXL3_FAST=1`, `TF_DSV41_CSA2_SGMM=1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT en caliente de 4-74 ms segun cache; prefill de 1,656 a 2,135 tok/s; decodificacion de 45 a 90.2 tok/s con draft; 178.7 tok/s agregados a concurrencia 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw (este) | no disponible | 1M | EXL3 mixta 2.5/6/8 bpw | MIT | Apple Silicon 256 GB |
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw | no disponible | 1M | EXL3 3.0 bpw | MIT | Apple Silicon 512 GB |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored (base) | no disponible | no disponible | FP8/FP4 nativo | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es una variante "uncensored"; no se documentan en la informacion disponible las salvaguardas de contenido ni los sesgos del modelo base.
- La cuantizacion introduce una degradacion medible: +1.804% de perplejidad y Top-1 de 88.65% frente al nativo, con mayor perdida en prosa que en codigo (Top-1 94.68%).
- Requiere componentes externos no incluidos en el repo de forma directa: tablas Engram empaquetadas (`engram-l1-r0of1.bin`, `engram-l14-r0of1.bin`) referenciadas por `TF_DSV41_ENGRAM_DIR`, y el runtime TensorFold con soporte Metal 4 NAX (PR #7717), lo que limita la portabilidad.
- El despliegue esta atado a Apple Silicon de 256 GB o mas; no hay soporte documentado para GPUs NVIDIA ni para runtimes estandar como vLLM o llama.cpp.
- La licencia MIT aplica al artefacto de cuantizacion; la licencia y condiciones del modelo base MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored no estan disponibles en la informacion proporcionada y deben verificarse antes de uso comercial.
- El recuento de parametros del repo no esta verificado y no debe inferirse del tamano de pesos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible.
- Idiomas soportados: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mul1
- Modelo base: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Cuantizacion companera 3.0 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mul1
- TensorFold PR #7717 (Metal 4 NAX): https://github.com/ashhart/TensorFold/pull/7717
