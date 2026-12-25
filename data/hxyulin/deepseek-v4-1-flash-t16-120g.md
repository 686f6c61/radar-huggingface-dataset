# hxyulin/DeepSeek-V4.1-Flash-T16-120G

## Resumen

DeepSeek-V4.1-Flash-T16-120G es una cuantización extrema de 120,58 GiB del modelo DeepSeek-V4.1-Flash-1017 (748B parámetros totales, arquitectura MoE de 40 capas con 384 expertos enrutados por capa y top-6 activos), publicada por el usuario hxyulin el 22 de diciembre de 2026. La cuantización emplea una técnica propia de trellis gaussiano de 12 bits de estado (S=12, 4.096 estados) con codebook basado en la CDF inversa gaussiana, escalas de 1 byte UE4M4 y rotación Hadamard H_256, alcanzando 1,733 bits por peso (bpw) en las capas MoE. El resultado es un checkpoint que reduce el peso en disco de los 301 GiB de la referencia NVFP4 a 120,58 GiB, es decir, un 60% menos, manteniendo un ΔPPL de +0,1594 sobre corpus fuera de distribución.

La relevancia inmediata de esta ficha radica en que permite ejecutar un modelo de 748B parámetros en hardware de consumo: una RTX 5090 de 32 GB combinada con 128 GB de DDR5, o un Mac con memoria unificada de 128 GiB. Incluye además un drafter MTP DSpark integrado de 3,11 GiB para decodificación especulativa, caché KV NVFP4 nativo y un índice de caché INT8 simétrico que reduce el consumo por token a 1,52–2,33 KiB en las 40 capas, lo que habilita contextos de 512K a 2M tokens en RAM.

La cuantización es 100% data-free: no requiere calibración con corpus, y el autor reporta que supera a métodos calibrados como Hessian/LDLQ en texto fuera de distribución. Requiere los motores Laminar y Siphon Engine del mismo autor para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base DeepSeek-V4.1-Flash: 40 capas, 384 expertos enrutados por capa, top-6) |
| Parametros totales | 748B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M+ (hasta 2M según el autor; consumo KV de ~0,76 GiB a 512K, ~1,52 GiB a 1M, ~3,04 GiB a 2M) |
| Tipos de cuantizacion | Trellis gaussiano S=12 (4.096 estados, 1,73 bpw en MoE), escalas UE4M4 de 1 byte por 256 pesos, FP8 en capas densas, NVFP4 en lm_head, INT8 en embeddings, caché KV NVFP4 nativo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (46 shards, 120,58 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados por capa y activación top-6, con 748B parámetros totales. Sobre él, la cuantización T16-120G aplica un trellis gaussiano de 12 bits de estado en espacio rotado por Hadamard H_256 (desplazamiento de grupo 8, escala UE4M4 por cada 256 pesos), con un multiplicador impar canónico. El esquema aprovecha instrucciones nativas: `vpermi2b` y `__dp4a` en CUDA y x86 AVX-512 VBMI, y LUT `half4` en L1 en Apple Metal. Incluye un calentamiento circular de 32 pasos y un cierre de costura de 48 pasos para evitar artefactos de envolvente entre bloques de 256 pesos.

No hubo fase de entrenamiento ni calibración: la cuantización es 100% data-free, con corrección analítica de ganancia de salida (factor `data-free-var`) que restablece la varianza exacta por capa sin coste adicional de bits. El autor reporta que esta corrección reduce el ΔPPL de 40 capas en un 74,7% frente al redondeo directo. La capa de salida `lm_head` es NVFP4 nativa, y siete capas W2 (L4, L13, L15, L19, L20, L21 y L23) se actualizan de K3 a K4. El drafter MTP DSpark integrado ocupa 3,11 GiB y permite hasta 4,34 GiB extra de caché de expertos en GPU en una RTX 5090 de 32 GB.

## Capacidades

- Generación de texto autoregresiva con el pipeline `text-generation`.
- Razonamiento de múltiples pasos y agentes con contextos largos (512K a 2M tokens según la configuración de KV).
- Generación de código, matemáticas, prosa, JSON y chino, según los corpus OOD usados por el autor para evaluar la cuantización.
- Decodificación especulativa mediante el drafter MTP DSpark integrado (3,11 GiB), con incremento de throughput del 13–15% según el autor.
- Caché KV NVFP4 nativa con índice INT8 simétrico (130 B por latente frente a 256 B en BF16, 1,97× más pequeño).
- Caché de expertos en GPU con política SLRU/LFU y prefetch asíncrono desde NVMe mediante `F_NOCACHE` pread (7,3–8,8 GB/s).
- Soporte multilingüe: no disponible como dato explícito; el chino está mencionado entre los dominios evaluados.
- Tool calling / function calling: no disponible como dato explícito en la model card.

## Casos de uso

- Servicio de razonamiento con contexto de 1M tokens en una estación de trabajo: el modelo consume ~1,52 GiB de caché KV a 1M tokens en las 40 capas, por lo que cabe en RAM junto con los 120,58 GiB de pesos en un Mac de 128 GiB. Adecuado para análisis de repositorios completos o documentos extensos.
- Atención al cliente multi-turno con contexto largo: la ventana de 512K–2M tokens permite mantener historiales largos sin truncar, y el drafter DSpark acelera la generación en turnos cortos.
- Generación de código en producción con contexto de repositorio: la cuantización mantiene un Top-1 del 88,45% respecto a la referencia NVFP4 en tokens OOD, y el modelo base está orientado a código según los dominios evaluados.
- Agentes autónomos con razonamiento multi-paso: la arquitectura MoE top-6 y los contextos largos permiten cadenas de herramientas y planificación extendida; el caché de expertos con prefetch NVMe evita swaps del sistema operativo.
- Evaluación de investigación sobre cuantización extrema: el checkpoint sirve como referencia reproducible de 1,73 bpw 100% data-free, útil para comparar métodos de calibración (Hessian, LDLQ, post-SwiGLU) en corpus disjuntos.
- Despliegue híbrido en GPU de consumo: una RTX 5090 de 32 GB con 128 GB de DDR5 puede servir el modelo con caché de expertos en GPU (13,38–17,72 GiB) y pesos en RAM del sistema, habilitando prototipos de investigación con presupuesto limitado.

## Benchmarks y rendimiento

Evaluaciones de 40 capas end-to-end contra la referencia NVFP4 (301,0 GiB, 4,5 bpw) en corpus OOD disjuntos, con ventana de 512 tokens:

| Variante | Disco (GiB) | MoE bpw | PPL OOD 512-tok | ΔPPL | Mean KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 referencia | 301,00 | 4,500 | 2,8564 | +0,0000 | 0,0000 | 100,00% | 100,00% |
| t16-225gib-asym (S=10) | 220,60 | 3,160 | 2,9246 | +0,1256 | 0,0503 | 94,50% | 99,80% |
| t16-167g-knapsack (S=10) | 166,80 | 2,340 | 2,8602 | +0,0612 | 0,0980 | 91,40% | 99,20% |
| **t16-120g-s12 (este repo)** | **120,58** | **1,733** | **3,0158** | **+0,1594** | **0,1484** | **88,45%** | **97,85%** |
| t16-137g-knapsack (S=10 legacy) | 137,00 | 1,900 | 3,0548 | +0,2558 | 0,1242 | 91,40% | 99,40% |
| t16-120g (S=10 Bates-2 legacy) | 120,77 | 1,704 | 2,9991 | +0,2001 | 0,1628 | 88,85% | 98,24% |
| t16-102g-mac-s12-v2 (T16-108G) | 107,70 (105,7 wired) | 1,587 | 3,4366 | +0,5801 | 0,2282 | 86,50% | 96,09% |
| t16-102g-mac-s12 | 105,74 (104,14 wired) | 1,562 | 3,3622 | +0,5058 | 0,2218 | 85,91% | 96,67% |

No se han publicado resultados de benchmarks específicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 120,58 GiB en disco; con cuantización 1,73 bpw se requiere almacenamiento equivalente en RAM/VRAM más los buffers de activación. En una RTX 5090 de 32 GB el reparto es: ~17,72 GiB para caché de expertos en GPU tras el ahorro del drafter MTP, con el resto de pesos en los 128 GB de DDR5 del sistema.
- GPU recomendadas: RTX 5090 de 32 GB (con 128 GB DDR5), RTX PRO 6000 y H200 de 141 GB para servidores de GPU única, Apple Silicon con memoria unificada (M5 Max / M3–M5 Ultra), y Mac stock de 128 GiB con el release hermano T16-108G.
- Cabe en consumer GPU: sí, en RTX 5090 de 32 GB, siempre que se use el reparto híbrido con la memoria del sistema o el checkpoint T16-108G (105,7 GiB wired) para Mac de 128 GiB.
- Despliegue: motores Laminar y Siphon Engine del mismo autor; no se reporta soporte de vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: el drafter DSpark reporta un 13–15% más de velocidad que el drafter NVFP4 de 7,36 GiB en throughput especulativo; el prefetch NVMe alcanza 7,3–8,8 GB/s. No se publican cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disco / bpw | ΔPPL OOD | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-T16-120G | 748B (base) | 1M–2M | MIT | 120,58 GiB / 1,733 | +0,1594 | Hugging Face |
| DeepSeek-V4.1-Flash-T16-108G | 748B (base) | 1M+ | MIT | 107,7 GiB / 1,587 | +0,5801 | Hugging Face |
| NVFP4 referencia | 748B (base) | no disponible | no disponible | 301,00 GiB / 4,500 | +0,0000 | no disponible |
| t16-137g-knapsack (S=10 legacy) | 748B (base) | no disponible | MIT | 137,00 GiB / 1,900 | +0,2558 | Hugging Face |

La comparativa con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Cuantización de 1,73 bpw: la degradación de calidad es medible (ΔPPL +0,1594, Top-1 88,45% frente a la referencia NVFP4), y el autor reporta que el release T16-108G para Mac empeora hasta δPPL +0,5801, por lo que el margen de cuantización no es trivial en contextos de producción.
- Sesgos conocidos: no disponible; la model card no reporta análisis de sesgos del modelo base.
- Riesgo de alucinación: no se publican tasas de alucinación ni evaluaciones de faithfulness para esta cuantización.
- Limitaciones de idioma: no se especifica la lista de idiomas soportados; las evaluaciones cubren código, matemáticas, prosa, JSON y chino.
- El modelo requiere los motores Laminar y Siphon Engine del autor; no hay ruta de despliegue estándar documentada con vLLM, llama.cpp u Ollama.
- En Mac de 128 GiB, el checkpoint de 120 GiB excede la memoria gestionable sin el release T16-108G, por lo que la selección de variante es crítica.
- El caché de expertos en GPU y el prefetch NVMe añaden complejidad operativa y dependen de la política SLRU/LFU implementada en los motores propios.
- Licencia MIT: permite uso comercial sin restricciones explícitas en la model card, aunque debe verificarse la licencia del modelo base DeepSeek-V4.1-Flash para obligaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hxyulin/DeepSeek-V4.1-Flash-T16-120G
- Release hermano para Mac de 128 GiB: https://huggingface.co/hxyulin/DeepSeek-V4.1-Flash-T16-108G
- Motor Laminar: https://github.com/hxyulin/laminar
- Motor Siphon Engine: https://github.com/hxyulin/siphon-engine
- Modelo base: no hay enlace directo en la información proporcionada (referenciado como deepseek-ai/DeepSeek-V4.1-Flash-1017)
- Paper: no disponible
- Demo: no disponible
