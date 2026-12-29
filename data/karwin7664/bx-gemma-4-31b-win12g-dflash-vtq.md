# karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ

## Resumen

BX-Gemma-4-31B-Win12G-DFlash-VTQ es un paquete GGUF cuantizado de forma agresiva del modelo `nvidia/Gemma-4-31B-IT-NVFP4`, acompanado de un drafter especulativo DFlash (`z-lab/gemma-4-31B-it-DFlash`) y de la torre de vision de 27 capas del propio Gemma 4. Lo publica el usuario `karwin7664` dentro del ecosistema CUDAXceed, con el objetivo de ejecutar un VLM denso de 31B en GPUs de consumo con 12 GB y 16 GB de VRAM (RTX 5070 12 GB, RTX 5060 Ti 16 GB, RTX 5080).

La pieza central pesa 10,26 GiB y esta cuantizada a `2.87 bpw` combinando VTQ (`VTQ_T3` en atencion y FFN global, `VTQ_T2P5` en FFN local, `VTQ_T3P5` en la cabeza de salida) con `NVFP4` para los embeddings. El drafter DFlash de 5 capas y `B=16` anade 572,4 MiB en `VTQ_T3` o 824,2 MiB en `NVFP4`, y la torre de vision va en `F16` (1,07 GiB). El resultado es un bundle de 13,6 GB en el repositorio pensado para el motor BlackwellXceed-Dense (`bxd` v0.3.0+) sobre arquitectura Blackwell (`sm_120a`) con Tensor Cores nativos.

Es relevante porque demuestra una via realista de despliegue local de un modelo de 31B con vision y contexto largo (64K) en hardware de consumo: segun la model card, en 16 GB se consigue `64K` con `0%` de offload en Linux y `48K` en Windows WDDM, y en 12 GB se mantiene entre el 86% y el 96% de las capas FFN en VRAM mediante streaming hibrido PCIe/AVX2 en tres direcciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4) con torre de vision de 27 capas; drafter especulativo DFlash de 5 capas |
| Parametros totales | 31B (modelo base); 575.743.536 segun metadatos del Hub para el artefacto publicado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 64K en Linux con 16 GB y 0% de offload; 48K en Windows WDDM; 48K recomendado con drafter `VTQ_T3` en 16 GB |
| Tipos de cuantizacion | VTQ (`VTQ_T3`, `VTQ_T2P5`, `VTQ_T3P5`), `NVFP4` en embeddings y drafter; `F16` en la torre de vision; `2.87 bpw` globales |
| Idiomas soportados | Ingles, coreano y multilingue |
| Licencia | other |
| Formato de pesos | GGUF v3 (bundle de 4 ficheros: modelo principal, dos drafters alternativos y `mmproj` de vision) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Gemma-4-31B-IT-NVFP4`, una version cuantizada a NVFP4 del Gemma 4 31B instruct de Google. Sobre ese artefacto se aplica una receta de cuantizacion mixta denominada VTQ 1.0 (calibration-free, GGUF v3 con cuantizacion vectorial/de red): el backbone principal se divide en grupos diferenciados (atencion y FFN global en `VTQ_T3`, FFN local en `VTQ_T2P5`, cabeza de salida en `VTQ_T3P5`), mientras que los embeddings permanecen en `NVFP4`. La model card reporta una relacion senal-ruido de cuantizacion de `14.95 dB` para el backbone a `2.87 bpw`.

Encima se acopla DFlash, un drafter especulativo de 5 capas con bloque de prediccion `B=16`, disponible en dos variantes (`VTQ_T3` de 572,4 MiB y `NVFP4` de 824,2 MiB) para ajustar memoria segun GPU y sistema operativo. La torre de vision de Gemma 4 (27 capas) se incluye en `F16` sin perdida de precision y puede operar en modo stream con unos 153 MiB de VRAM adicionales. No se detallan en la informacion disponible los datos de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y coreano, con soporte multilingue adicional.
- Generacion y analisis de codigo en el backbone de 31B.
- Matemati cas y tareas de razonamiento estructurado (las del modelo base Gemma 4-31B-IT).
- Vision por imagen mediante la torre de 27 capas incluida como `mmproj` en `F16`.
- Decodificacion especulativa con drafter DFlash, con perdida declarada nula (`lossless=yes`) en las pruebas publicadas.
- Modo de vision con streaming opcional para minimizar el uso de VRAM.
- Ejecucion en Blackwell nativo (`sm_120a`) con Tensor Cores, y ejecucion compatible (nativa o portable por CUDA) en Hopper (`sm_90a`) y Ada (`sm_89`) a traves de los forks de CUDAXceed.
- Offload hibrido automatico PCIe/AVX2 en tres direcciones para GPUs de 12 GB sin OOM.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible (el modelo base IT de Gemma 4 suele incluirlo, pero la model card no lo explicita para este bundle).

## Casos de uso

- Inferencia local de un VLM de 31B en equipos de consumo: permite ejecutar modelo principal, drafter y vision en una RTX 5060 Ti de 16 GB con contexto de `64K` en Linux sin offload, algo fuera del alcance de cuantizaciones convencionales de 4 bits.
- Estaciones de trabajo con RTX 5070 de 12 GB: el streaming hibrido PCIe/AVX2 mantiene el 86–96% de las capas FFN en VRAM y evita OOM en sesiones interactivas de chat o analisis de documentos.
- Procesamiento de imagenes y documentos con contexto extenso: la torre de vision en `F16` preserva la calidad y el modo `--vision-mode stream` limita el coste en VRAM, util en clasificacion de capturas, OCR asistido y descripcion tecnica.
- Generacion de codigo asistida en local: el modelo principal de 31B maneja contexto de decenas de miles de tokens, adecuado para refactorizacion y explicacion de modulos dentro del IDE sin enviar codigo a la nube.
- Prototipado de research con decodificacion especulativa: la combinacion DFlash + VTQ permite medir aceleraciones reales de throughput (`228,37 tok/s` en salida estructurada, `168,08 tok/s` en codigo y `78,75 tok/s` en prosa sobre RTX 5060 Ti a temperatura 0,0) sobre hardware asequible.
- Despliegue multiusuario en servidores Hopper o Ada: aunque el bundle esta optimizado para Blackwell (`sm_120a`), los motores compatibles (AdaXceed-Dense, HopperXceed-Dense) permiten llevar el mismo artefacto a H100/H200 o L40S/RTX 6000 Ada con ejecucion CUDA nativa o portable.
- Entornos aislados sin internet o con requisitos de privacidad: el bundle reside en disco (13,6 GB) y se ejecuta con `bxd serve`, sin dependencias de API remotas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son mediciones de rendimiento en hardware real: RTX 5060 Ti 16 GB, Windows, `Win12G-DFlash + DF VTQ_T3`, `T=0.0`, `--no-relax`.

| Tarea | Throughput | E[τ] | Perdida |
|---|---|---|---|
| EN `structured_c1` | 228,37 tok/s | 11,59 | no (`lossless=yes`) |
| EN `code_c1` | 168,08 tok/s | 8,23 | no (`lossless=yes`) |
| EN `prose_c1` | 78,75 tok/s | 3,54 | no (`lossless=yes`) |

## Requisitos de hardware

- VRAM estimada para inferencia: modelo principal de `10,26 GiB` a `2.87 bpw`, mas `572,4 MiB` (drafter DFlash `VTQ_T3`) o `824,2 MiB` (`NVFP4`), mas `1,07 GiB` de torre de vision (`F16`, con unos `153 MiB` extra en VRAM en `--vision-mode stream`).
- GPUs objetivo principales: RTX 5070 12 GB (clase de 12 GB con streaming hibrido PCIe/AVX2) y RTX 5060 Ti o RTX 5080 de 16 GB (clase de 16 GB, hasta `64K` sin offload en Linux y `48K` en Windows WDDM).
- Familia Blackwell soportada de forma nativa: `sm_100a`, `sm_103a`, `sm_120a`, `sm_121a` (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark) via BlackwellXceed-Dense; compatibles con Hopper (`sm_90a`) y Ada (`sm_89`) a traves de HopperXceed-Dense y AdaXceed-Dense.
- Cabe en GPU de consumo: si, en RTX 5060 Ti 16 GB, RTX 5080 16 GB y RTX 5070 12 GB.
- Opciones de despliegue: BlackwellXceed-Dense (`bxd serve`, version 0.3.0 o superior) y el hub CUDAXceed para GPUs NVIDIA de `sm_61` a `sm_121a`. El bundle es GGUF v3, pero la model card no confirma compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: ver tabla de benchmarks (228,37 tok/s en salida estructurada, 168,08 tok/s en codigo, 78,75 tok/s en prosa en RTX 5060 Ti 16 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto en 16 GB | Licencia | Notas |
|---|---|---|---|---|---|
| BX-Gemma-4-31B-Win12G-DFlash-VTQ | 31B (base) | VTQ 2.87 bpw + NVFP4 + DFlash | 64K (Linux) / 48K (Windows) | other | Bundle para BlackwellXceed-Dense; torre de vision F16 incluida |
| BX-Gemma-4-31B-Win16G-DFlash-VTQ | 31B (base) | VTQ 3.34 bpw + DFlash | 16K–32K | other | Misma familia; mas fidelidad de pesos, menos contexto |
| `nvidia/Gemma-4-31B-IT-NVFP4` | 31B | NVFP4 | no disponible | other | Modelo base de NVIDIA; sin drafter ni tuneado para 12–16 GB |
| Otros VLM de 27–32B cuantizados en 4 bits | 27–32B | Q4 aprox. | 8K–16K | variable | Benches no comparables directamente; la model card no aporta datos |

## Limitaciones y advertencias

- La cuantizacion a `2.87 bpw` con SQNR de 14,95 dB implica una perdida de fidelidad apreciable en comparacion con el modelo base; la model card recomienda la variante Win16G (3,34 bpw) para mayor precision en 16 GB.
- La licencia es `other`; se recomienda revisar los terminos de uso de Gemma 4 y de NVIDIA antes de cualquier despliegue comercial.
- Dependencia de motores propios del autor (CUDAXceed, BlackwellXceed-Dense, VTQ): no se acredita compatibilidad con llama.cpp, Ollama, vLLM o TGI, lo que puede limitar la portabilidad en pipelines estandar.
- Optimizacion especifica para Blackwell `sm_120a`; en GPU Hopper o Ada solo se garantiza ejecucion compatible segun `src/arch/execution_tier.h`, con rendimiento no medido en la model card.
- Windows WDDM limita el contexto maximo a `48K` con el drafter `VTQ_T3`; `64K` con `0%` offload solo se documenta en Linux.
- No hay informacion publicada sobre sesgos, tasas de alucinacion ni evaluaciones multilingues del bundle.
- El idioma principal es el ingles, con soporte de coreano y multilingue; no se documenta rendimiento en espanol.
- Posible deriva de calidad en cadenas de razonamiento largo al operar con offload hibrido PCIe/AVX2 en GPUs de 12 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ
- README en coreano: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ/blob/main/README.ko.md
- Variante de mayor fidelidad: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ
- Modelo base: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Motor BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Forks compatibles: AdaXceed-Dense (https://github.com/wjsghk7664/AdaXceed-Dense), HopperXceed-Dense (https://github.com/wjsghk7664/HopperXceed-Dense), BlackwellXceed (https://github.com/wjsghk7664/BlackwellXceed), AdaXceed (https://github.com/wjsghk7664/AdaXceed), HopperXceed (https://github.com/wjsghk7664/HopperXceed)
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil del autor en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Drafter base: `z-lab/gemma-4-31B-it-DFlash` (referenciado en la model card, sin URL completa en la informacion disponible)
