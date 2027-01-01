# karwin7664/VX-P6-Uncensored-VTQ-4.5bpw

## Resumen

VX-P6-Uncensored-VTQ-4.5bpw es una cuantización GGUF v3 del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. Se trata de un transformer MoE de 48 capas y 176.943.899.520 parámetros totales (según metadatos del Hub), orientado a generación de texto conversacional en inglés, coreano y chino bajo la licencia Qwen Community License 1.0.

Su rasgo diferencial es el esquema de cuantización VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un método sin calibración (zero-imatrix) que produce bloques de 128 elementos cuantizados a 4,62 bpw con SQNR declarado de 22,31 dB (gate/up) y 28,37 dB (down) en los expertos MoE enrutados. El repositorio, de 103,4 GB, separa 72,66 GB de shards de núcleo en GPU a 4,62 bpw de 28,80 GB de PLE en RAM con cuantización IQ4_NL, e incluye un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa con vocabulario de borrador de 64K.

El modelo está diseñado específicamente para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el runtime VoltaXceed, con forks compatibles para Turing, Ampere, Ada, Hopper y Blackwell. Esto lo hace relevante para entornos de inferencia con hardware heredado de centro de datos de 80–96 GB de VRAM, donde los formatos GGUF habituales no aprovechan las tensor cores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, prefijo qwen4exp) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 calibración libre (VTQ_T4 gate/up, VTQ_T5 down, 4,62 bpw), Q8_0 lossless en proyecciones densas, BF16 en router, IQ4_NL en PLE, Q8_0 |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF v3 (VTQ 1.0, shards de 128 elementos), drafter mtp.vxd |
| Tamano del repositorio | 103,4 GB |
| Descargas | 1.427 |
| Likes | 0 |
| Fecha de creacion | 2026-12-14 |
| Ultima actualizacion | 2026-12-30 |
| Modelo base | Qwen/Qwen3.8-Flash-Next |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 48 capas denominado internamente qwen4exp, del que esta publicación hereda el diseño mediante su modelo base Qwen/Qwen3.8-Flash-Next y su derivado sin censura orcarouter/Qwen3.8-Flash-Next-Uncensored. No se especifican datos de entrenamiento (número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO). El ajuste sin censura y la consiguiente remoción de barreras de rechazo corresponden a las etapas previas del linaje (orcarouter y mradermacher), no al autor de esta cuantización.

La innovación técnica de esta publicación es la cuantización VTQ 1.0, un esquema de cuantización vectorial/en retícula por bloques que no utiliza estadísticas de calibración (zero-imatrix). Los bloques de 128 elementos se organizan de forma que en tiempo de carga se reorganizan con un memcpy O(1) en super-tiles [M=8 × K=128] que alimentan mma.sync.aligned.m8n8k4 (Quadpair) sobre tensor cores Volta sm_70. El README afirma que este diseño elimina el staging en memoria compartida (0 B SMEM), las barreras de warp, las instrucciones IMUL de 32 bits y los planos residuales xsum, con un residuo central exacto de 0,0f en Direct-HMMA (0x6000). Los expertos MoE enrutados usan VTQ_T4 en gate/up y VTQ_T5 en down; el router se conserva en BF16 y las proyecciones densas en Q8_0 sin pérdida. Se incluye además un drafter universal mtp.vxd (1,89 GB) con vocabulario de borrador de 64K y una lista de popularidad para decodificación especulativa (MTP, multi-token prediction).

## Capacidades

- Generación de texto conversacional multi-turno con los idiomas declarados (en, ko, zh).
- Razonamiento y generación de código y matemáticas: no se documentan, pero son herencia del modelo base Qwen3.8-Flash-Next; no hay evidencia publicada en la información disponible.
- Decodificación especulativa con MTP: incorpora el drafter mtp.vxd y vocabulario de borrador de 64K (qwen38fn_vocab64k_ids.txt, qwen38fn_popularity.txt), lo que permite decodificación especulativa sin dependencia del modelo verificador completo.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" del Hub indica que puede servirse desde infraestructura gestionada compatible.
- Modo sin censura: el linaje Uncensored elimina o reduce las barreras de rechazo del modelo base, ampliando el rango de respuestas permitidas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni ventana de contexto concreta en la información disponible.

## Casos de uso

- Inferencia en Tesla V100: el modelo está optimizado para sm_70 y permite desplegar un MoE de ~177.000 millones de parámetros en un nodo de 80–96 GB (5–6× V100-16GB o 3× V100-32GB) usando VoltaXceed, aprovechando los super-tiles Direct-HMMA y el PLE residente en RAM.
- Chat conversacional multilingüe en inglés, coreano y chino: el pipeline text-generation y la etiqueta conversational, junto con un modelo base de 48 capas, permiten atender consultas multi-turno en un servicio de chat con endpoint compatible.
- Generación de texto sin restricciones de rechazo: aplicaciones creativas, periodísticas o de investigación donde el filtrado de contenido del modelo base es un obstáculo, siempre que el operador asuma la responsabilidad sobre el contenido.
- Servicio con decodificación especulativa en producción: el drafter mtp.vxd permite activar predicción multi-token sin descargar un modelo draft independiente, reduciendo la infraestructura adicional de despliegue.
- Benchmarking y evaluación de cuantizaciones VTQ: repositorios como CUDAXceed y VTQ permiten comparar SQNR, latencia y uso de memoria frente a Q4_K_M o IQ4_XS en el mismo modelo base.
- Sustitución de pipelines GGUF en entornos con GPUs Turing/Ampere/Ada/Hopper/Blackwell: los forks compatibles (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) permiten ejecutar el mismo GGUF sobre distintos sm, facilitando entornos homogéneos entre centros de datos.
- Despliegue en la nube con un solo clic: el README ofrece plantillas para Vast.ai y RunPod con un gate de 5 segundos de GPU, útil para pruebas rápidas del modelo sin aprovisionamiento propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí incluye métricas de calidad de cuantización (SQNR de 22,31 dB en gate/up y 28,37 dB en down, con residuo central exacto 0,0f en Direct-HMMA), pero no datos de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a modelos equivalentes.

## Requisitos de hardware

- VRAM estimada: 80–96 GB en total (README: 5–6× V100-16GB o 3× V100-32GB), a 4,62 bpw en shards GPU de 72,66 GB, más 28,80 GB de PLE en RAM de host.
- GPUs recomendadas: NVIDIA Volta sm_70 (Tesla V100, Titan V) como objetivo nativo; compatible con Turing (sm_75: T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (sm_80/86: A100, RTX 30, CMP 170HX), Ada (sm_89: RTX 40, L40S, RTX 6000 Ada), Hopper (sm_90a: H100 SXM5/PCIe/NVL, H200, GH200) y Blackwell (sm_100a/103a/120a/121a: B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark).
- GPU consumer: no cabe en una única RTX 4090 (24 GB) ni en inferencia solo GPU; requeriría offload extensivo a RAM que el README no documenta.
- Opciones de despliegue: VoltaXceed (objetivo principal sm_70), CUDAXceed (hub unificado) y forks por arquitectura (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed); plantillas de un clic en Vast.ai y RunPod; se desconoce si los runtimes estándar (llama.cpp, vLLM, TGI, Ollama) soportan el formato VTQ 1.0, dado que no aparecen en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-4.5bpw | 176.943.899.520 | no disponible | GGUF v3 VTQ 1.0 (4,62 bpw) | qwen-community-license-1.0 | Hugging Face (1.427 descargas) |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen Community License | Hugging Face (modelo base) |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face (derivado sin censura) |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF (cuantizaciones estándar) | no disponible | Hugging Face (derivado GGUF) |

Frente a mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF, la variante VTQ se distingue por la cuantización calibración-libre de 4,62 bpw, la optimización Direct-HMMA para sm_70 y el drafter mtp.vxd incluido; no hay datos comparativos de calidad o velocidad publicados.

## Limitaciones y advertencias

- Alucinaciones: como todo modelo de lenguaje de ~177.000 millones de parámetros, puede generar hechos falsos o referencias inexistentes; no hay evaluación publicada que acote su tasa.
- Sin censura: la variante Uncensored relaja las barreras de rechazo del modelo base y puede responder a solicitudes dañinas o ilegales; el operador debe implementar filtros propios.
- Idiomas limitados: solo en, ko y zh; el rendimiento en español u otras lenguas no está documentado.
- Contexto no disponible: no se declara la longitud de ventana, por lo que no conviene asumir capacidades de contexto largo sin verificación empírica.
- Licencia: qwen-community-license-1.0, etiquetada como "other"; impone condiciones específicas que deben revisarse antes de uso comercial o redistribución.
- Dependencia de runtime propietario de facto: el formato VTQ 1.0 es un formato propio del ecosistema Xceed; su soporte en llama.cpp, vLLM, TGI u Ollama no está documentado. El despliegue realista exige VoltaXceed, CUDAXceed o un fork compatible.
- Requisito de memoria no trivial: ~72,66 GB en VRAM más ~28,80 GB de RAM de host por instancia; en un nodo con 3× V100-32GB no hay margen para batching amplio ni para fragmentar cargas.
- Repositorio con pocos likes (0) y comunidad reducida; ausencia de benchmarks publicados y de documentación sobre calidad del ajuste sin censura.
- Fecha de publicación y actualización recientes (2026-12) y autor único (karwin7664); sin evidencia de soporte a largo plazo.
- La model card está mayoritariamente en inglés y coreano; la documentación en castellano y en otros idiomas europeos es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Derivado sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Derivado GGUF: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (objetivo principal sm_70): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla de despliegue en nube: https://github.com/wjsghk7664/cudaxceed-cloud
- X (CudaXceed): https://x.com/CudaXceed
- Vast.ai (1-Click): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-P6-Uncensored-VTQ-4.5bpw
- RunPod: https://runpod.io?ref=f5b5tjov
- Patrocinio: https://github.com/sponsors/wjsghk7664
