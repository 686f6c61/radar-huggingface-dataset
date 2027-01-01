# karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ

## Resumen

`BX-Gemma-4-31B-Win12G-DFlash-VTQ` es un paquete GGUF cuantizado de forma agresiva del modelo base `nvidia/Gemma-4-31B-IT-NVFP4`, publicado por el usuario `karwin7664`. El paquete combina el modelo principal de 31 000 millones de parámetros reducido a 2,87 bits por peso (aproximadamente 10,26 GiB en disco), un drafter DFlash de 5 capas para decodificación especulativa y una torre de visión Gemma 4 de 27 capas en F16. El objetivo explícito es ejecutar un modelo denso multimodal de 31B en GPU Blackwell de consumo (RTX 5060 Ti de 16 GB y RTX 5070 de 12 GB) con ventanas de contexto de 48K a 64K y sin desbordamiento de memoria.

La relevancia de esta ficha radica en que muestra una ruta de despliegue local para modelos de 31B en hardware de gama media: usa cuantización vectorial VTQ (calibration-free, GGUF v3), cuantización NVFP4 para embeddings y el drafter, y streaming híbrido por PCIe/AVX2 para las capas FFN que no caben en VRAM. No es un modelo nuevo entrenado desde cero, sino un artefacto de compresión y empaquetado sobre el modelo base de NVIDIA.

El artefacto está pensado para el motor BlackwellXceed-Dense (`bxd` v0.3.0+) y no para los runners GGUF genéricos (llama.cpp, Ollama), ya que depende de kernels CUDA específicos para `sm_120a` y de formatos de tensor propietarios. La licencia declarada es `other`, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4) con torre de vision de 27 capas; decodificacion especulativa con drafter DFlash de 5 capas |
| Parametros totales | 31B nominales segun el nombre del modelo; metadatos del Hub: 575.743.536 parametros en el repo (no representativo del modelo completo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 64K en 16 GB Linux con 0% offload; 48K en 12 GB / Windows WDDM con DFlash VTQ_T3 |
| Tipos de cuantizacion | VTQ (VTQ_T3, VTQ_T2P5, VTQ_T3P5), NVFP4, F16 (torre de vision); media de 2,87 bpw |
| Idiomas soportados | ingles, coreano, multilingue |
| Licencia | other |
| Formato de pesos | GGUF (v3, variante VTQ) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B en su variante instruct (`Gemma-4-31B-IT`), un transformer denso con torre de vision de 27 capas. Sobre ese modelo, NVIDIA publico una version cuantizada en NVFP4 (`nvidia/Gemma-4-31B-IT-NVFP4`), y este repositorio aplica encima una segunda capa de compresion: cuantizacion vectorial VTQ 1.0 sin calibracion, con asignacion de bits por bloque de tensor (VTQ_T3 para atencion y FFN global, VTQ_T2P5 para FFN local, VTQ_T3P5 para la cabeza de salida y NVFP4 para los embeddings). El resultado es un GGUF de 10,26 GiB con una relacion senal-ruido de cuantizacion (SQNR) declarada de 14,95 dB.

La innovacion principal no esta en el entrenamiento, sino en el empaquetado para inferencia: se incluye un drafter DFlash de 5 capas (en dos variantes, VTQ_T3 de 572,4 MiB y NVFP4 de 824,2 MiB) para decodificacion especulativa, y una torre de vision F16 sin perdida (1,07 GiB en disco, 153 MiB de VRAM en modo streaming). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles, coreano y multilingue.
- Razonamiento y generacion de codigo (el autor reporta benchmarks en Silicon Real de tareas `code_c1` y `structured_c1`).
- Vision: soporte multimodal mediante la torre de vision de 27 capas en F16, con modo `--vision-mode stream` que consume 153 MiB de VRAM.
- Decodificacion especulativa: integra un drafter DFlash de 5 capas con tamano de bloque B=16, que acelera la generacion sin perdida de calidad segun el autor (`lossless=yes`).
- Ejecucion con streaming hibrido PCIe/AVX2 para capas FFN que no caben en la GPU (3-Way Hybrid en GPUs de 12 GB).
- Soporte de tool calling y agentes: no confirmado en la informacion proporcionada.
- Capacidades de audio, thinking mode o multi-step reasoning explicitas: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo de 31B en una RTX 5060 Ti de 16 GB: es el caso principal para el que se disena el paquete; permite ejecutar el modelo completo con 64K de contexto y 0% de offload en Linux, evitando costes de API y manteniendo los datos en local.
- Ejecucion en RTX 5070 de 12 GB con streaming de capas: el streaming hibrido keep 86-96% de las capas FFN en VRAM, lo que hace viable un modelo de 31B en una GPU de 12 GB sin OOM, a cambio de latencia adicional en las capas descargadas.
- Asistencia multimodal local: la torre de vision en F16 permite tareas de descripcion de imagenes, OCR o analisis visual en modo streaming con poco consumo de VRAM adicional.
- Servicio de generacion con procesado por lotes en Blackwell de gama alta (B200, RTX PRO 6000, DGX Spark): el motor BlackwellXceed-Dense soporta `sm_100a/103a/120a/121a`, por lo que el mismo paquete puede desplegarse en GPUs de datacenter/estacion de trabajo Blackwell.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de 2,87 bpw VTQ frente a NVFP4 puro o a GGUF Q4/Q5 clasicos en tareas de codigo y estructuradas.
- Prototipado en entornos con Windows WDDM: el paquete incluye una variante DFlash VTQ_T3 pensada para 48K en Windows, lo que permite desarrollo en estaciones de trabajo Windows con GPUs RTX 50.

## Benchmarks y rendimiento

Resultados reportados por el autor en RTX 5060 Ti 16GB con `Win12G-DFlash + DF VTQ_T3`, T=0,0 y `--no-relax`:

| Tarea | Rendimiento | Metricas adicionales |
|---|---|---|
| EN `structured_c1` | 228,37 tok/s | E[τ]=11,59, lossless=yes |
| EN `code_c1` | 168,08 tok/s | E[τ]=8,23, lossless=yes |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son mediciones de velocidad del autor, no de calidad del modelo.

## Requisitos de hardware

- VRAM estimada: el modelo principal ocupa 10,26 GiB en disco; con DFlash NVFP4 (824,2 MiB) y torre de vision en streaming (153 MiB) se situa alrededor de 11-12 GiB de VRAM activa en configuracion optima.
- GPU objetivo principal: NVIDIA Blackwell con compute capability `sm_120a`, es decir, RTX 5070, RTX 5060 Ti, RTX 5080 y superiores de la serie RTX 50.
- GPUs compatibles segun el ecosistema del autor: Blackwell `sm_100a/103a/120a/121a` (B200, B300 Ultra, RTX PRO 6000, DGX Spark); forks compatibles para Ada (`sm_89`) y Hopper (`sm_90a`).
- En tarjetas de 16 GB (RTX 5060 Ti, RTX 5080): 64K de contexto con 0% offload en Linux; 48K en Windows WDDM con DFlash VTQ_T3.
- En tarjetas de 12 GB (RTX 5070): 86-96% de las capas FFN en VRAM con streaming hibrido PCIe/AVX2, sin OOM.
- Motores de despliegue: exclusivamente BlackwellXceed-Dense (`bxd` v0.3.0+) o el hub CUDAXceed y sus forks. No es directamente compatible con llama.cpp, Ollama ni vLLM estandar, al depender de formatos VTQ y kernels CUDA propios.
- Throughput declarado: hasta 228,37 tok/s en tareas estructuradas y 168,08 tok/s en codigo sobre RTX 5060 Ti 16GB con decodificacion especulativa DFlash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ` (este) | 31B denso | 64K Linux / 48K Windows | 2,87 bpw VTQ + NVFP4 | other | Hugging Face, motor bxd/CUDAXceed |
| `nvidia/Gemma-4-31B-IT-NVFP4` (base) | 31B denso | no disponible | NVFP4 | other | Hugging Face |
| `karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ` | 31B denso | 16K-32K segun ficha | 3,34 bpw VTQ | other | Hugging Face |

No se dispone de informacion sobre resultados de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un motor propietario: el paquete solo funciona con BlackwellXceed-Dense / CUDAXceed y sus forks; no es portable a llama.cpp, Ollama, vLLM o TGI estandar, lo que limita su integracion en infraestructura existente.
- Plataforma hardware restringida: el paquete esta optimizado para `sm_120a` (RTX 50); en otras arquitecturas NVIDIA requiere los forks especificos (AdaXceed-Dense, HopperXceed-Dense), con soporte condicionado a `src/arch/execution_tier.h`.
- Cuantizacion muy agresiva (2,87 bpw) con SQNR declarada de 14,95 dB: el autor advierte que para mayor fidelidad de pesos (3,34 bpw, 16K-32K) existe otro repositorio, lo que indica perdida de calidad medible frente al modelo base.
- Licencia `other`: no se especifican en la informacion proporcionada los terminos exactos de uso comercial; debe consultarse el modelo base y la licencia de Gemma antes de desplegar en produccion.
- Riesgo de alucinacion: no se han publicado metricas de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que el impacto de la cuantizacion sobre la fiabilidad no esta cuantificado por terceros.
- Idiomas: el soporte declarado es ingles, coreano y multilingue; no hay garantia explicita de rendimiento en castellano.
- Codigo y agentes: no se confirma soporte de tool calling, function calling ni multi-step reasoning en la model card.
- El README contiene enlaces de afiliado y promocionales (Vast.ai, RunPod); conviene revisar la documentacion oficial del modelo base antes de adoptar la solucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ
- Modelo base: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Repositorio hermano (16 GB): https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Foros y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Cuenta en X: https://x.com/CudaXceed
