# karwin7664/VX-P6-Uncensored-Q8_0

## Resumen
VX-P6-Uncensored-Q8_0 es una recuantización en formato GGUF de 8 bits del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, a su vez derivado de Qwen/Qwen3.8-Flash-Next. El empaquetado lo firma karwin7664 dentro de su ecosistema Xceed (CUDAXceed y sus forks por arquitectura de GPU) y su objetivo es ofrecer el modelo completo con pesos de 8 bits (8,50 bpw) divididos en 8 shards de menos de 20 GB para descarga fiable y mmap en paralelo, reduciendo el peso total de 188,2 GB de un Q8_0 monolítico a 162,49 GB.

El modelo es un transformer de arquitectura MoE (mezcla de expertos) con 176.943.899.520 parámetros totales registrados en los metadatos del Hub, etiquetas de decodificación especulativa y MTP (multi-token prediction), y un módulo PLE separado de 28,80 GB cuantizado en IQ4_NL que reside en RAM. Su relevancia actual radica en que permite ejecutar un modelo de este tamaño —con la restricción de "uncensored" respecto al original— en GPUs veteranos como las Tesla V100 mediante backends dedicados, manteniendo compatibilidad estándar con llama.cpp.

El repo incluye además un borrador especulativo universal `mtp.vxd` de 1,89 GB (1 capa), que acelera la decodificación sin necesidad de adaptaciones por GPU. Es un artefacto técnico muy especializado, dirigido a entornos con hardware NVIDIA antiguo y a casos de uso donde se requiere evitar los filtros de seguridad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), derivada de Qwen/Qwen3.8-Flash-Next (tag `qwen4exp`, mecanismo MTP y decodificación especulativa) |
| Parametros totales | 176.943.899.520 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se han ejecutado pruebas con 4K, 16K y 32K tokens) |
| Tipos de cuantizacion | Q8_0 en el cuerpo principal (8,50 bpw); PLE en IQ4_NL; matrices 2D densas en BF16; borrador `mtp.vxd` en formato propietario cuantizado |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiqueta `other`) |
| Formato de pesos | GGUF sharded en 8 archivos (< 20 GB cada uno) + `mtp.vxd` |
| Tamano del repo | 164,4 GB |
| Tamano total empaquetado | 162,49 GB (133,69 GB cuerpo + 28,80 GB PLE) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de la familia Qwen3.8-Flash-Next, con mecanismos de decodificación especulativa y MTP (multi-token prediction) integrados, según las etiquetas proporcionadas. No se dispone de información sobre el número de expertos, el número de capas, la dimensión oculta ni el número de tokens de entrenamiento, la composición del dataset o si se aplicó RLHF o DPO; la model card no detalla ninguno de estos extremos.

Este empaquetado concreto no ha sido reentrenado por karwin7664: es una recuantización/repack del modelo `orcarouter/Qwen3.8-Flash-Next-Uncensored` con las siguientes optimizaciones aplicadas: conversión de todas las matrices 2D densas de FP32 a BF16 (sin FP32 2D residual), separación del módulo PLE como shard 8 en IQ4_NL residente en RAM, división en shards de menos de 20 GB para descarga fiable y mmap paralelo, e inclusión de un borrador especulativo de 1 capa (`mtp.vxd`, 1,89 GB) con huella verificada (`5a393b88a1ee86be`) y 0 discrepancias. El tag `uncensored` indica que la variante de orcarouter elimina o reduce los filtros de seguridad del modelo original, aunque no se especifica el procedimiento.

## Capacidades
- Generación de texto conversacional multi-turno (tag `conversational`).
- Razonamiento y generación de contenido en inglés, coreano y chino.
- Decodificación especulativa mediante el borrador `mtp.vxd` de 1 capa, que acelera la generación sin depender de adaptaciones por GPU.
- MTP (multi-token prediction) nativo del modelo base, según las etiquetas.
- Ejecución en GPUs de arquitecturas Volta, Turing, Ampere, Ada, Hopper y Blackwell mediante los forks del ecosistema Xceed, y compatibilidad con llama.cpp estándar.
- Respuestas sin los filtros de seguridad habituales del modelo base, orientado a escenarios con requisitos de censura reducidos.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso
- **Atención al cliente con contenido restringido o sensible**: el modelo puede gestionar conversaciones multi-turno en inglés, coreano o chino para dominios donde los filtros del modelo base resultan problemáticos (por ejemplo, forense, seguridad, análisis de contenido sensible), aunque no se especifica la longitud de contexto máxima soportada.
- **Generación de narrativa y guiones sin censura editorial**: útil en producción editorial donde se necesita evitar negativas automáticas a temas adultos o controvertidos, con la salvedad legal y de responsabilidad que implica el tag `uncensored`.
- **Investigación sobre seguridad de modelos**: como punto de comparación frente a variantes censuradas de Qwen3.8-Flash-Next, para estudiar cómo cambia el comportamiento al aplicar el procedimiento de "uncensoring" de orcarouter.
- **Inferencia en GPUs V100 en datacenter**: con 4× V100-16GB se obtienen 88,14 tok/s en decodificación con el borrador y 742,3 tok/s de prefill a 32K tokens, lo que permite reutilizar infraestructura Volta en producción sin comprar GPUs nuevas.
- **Despliegue en servidor local con modelos de 170B+ en 8 bits**: los shards de menos de 20 GB facilitan descargas reanudables y mmap en paralelo; es adecuado para equipos con 160 GB+ de almacenamiento y varias GPU (no cabe en una sola GPU consumer).
- **Aplicaciones en coreano o chino con requisitos de contexto largo**: las pruebas muestran prefill funcional a 32K tokens (hasta 742 tok/s en 4× V100), lo que permite tareas de resumen y análisis de documentos extensos en esos idiomas.

## Benchmarks y rendimiento
La model card incluye benchmarks de velocidad de inferencia, no de calidad (no hay MMLU, HumanEval, GSM8K ni similares).

| Hardware y topologia | Decode con `mtp.vxd` | Prefill (pf_hi) |
|---|---:|---:|
| 4× V100-16GB (PP-4, PCIe x8, 877,5 MHz) | 88,14 tok/s | 32K: 742,3 tok/s |
| 4× V100-16GB NVLink (Gen3 x16, 1.053 MHz) | 78,69 tok/s | 4K: 206,2 / 16K: 376,8 tok/s |
| 1× V100-32GB (PCIe x16, 877,5 MHz) | 49,93 tok/s | 32K: 494,3 tok/s |
| 1× V100-16GB (PCIe x8, 877,5 MHz) | 30,60 tok/s | 32K: 392,3 tok/s |

Condiciones declaradas: 12 prompts, 512 tokens, KV en f16, `relax 0,30`, ejecutado en Tesla V100. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- **VRAM**: el empaquetado requiere aproximadamente 133,69 GB de GPU/RAM para el cuerpo en Q8_0 más 28,80 GB de PLE en RAM (IQ4_NL), total 162,49 GB. La variante compacta del mismo autor (VX-P6-NL3-XXS) ocupa 46,5 GB de VRAM en GPU + 28,8 GB de PLE en RAM.
- **GPU recomendadas**: V100 16/32GB (objetivo principal), T4, Quadro RTX 6000/8000, RTX 2080 Ti, A100, CMP 170HX, RTX 3090/40xx/50xx, L40S, H100/H200, B200/B300, RTX PRO 6000, DGX Spark.
- **Consumer GPU**: no cabe en una sola RTX 4090 ni en GPUs de 24 GB; requiere múltiples GPU.
- **Backends**: VoltaXceed (fork nativo para Volta), TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, CUDAXceed (hub unificado) y llama.cpp estándar.
- **Latencia y throughput**: 88,14 tok/s en decode (4× V100-16GB) y 742,3 tok/s de prefill a 32K; 49,93 tok/s en decode con 1× V100-32GB; 30,60 tok/s con 1× V100-16GB.
- **Almacenamiento**: 164,4 GB de repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-Q8_0 (este) | 176,94B (MoE) | no disponible | 88,14 tok/s decode en 4× V100; sin benchmarks de calidad | qwen-community-1.0 | GGUF sharded en HF |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | qwen-community-1.0 | HF |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | HF (variante uncensored) |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | no disponible | no disponible | HF (cuantizaciones GGUF) |
| karwin7664/VX-P6-NL3-XXS | no disponible | no disponible | no disponible | qwen-community-1.0 | HF (cuantización compacta 46,5 GB + 28,8 GB PLE) |

## Limitaciones y advertencias
- **Sesgos y alucinación**: al tratarse de una variante "uncensored", el modelo puede generar contenido dañino, ofensivo o inseguro con mayor facilidad que el original; no se han publicado evaluaciones de seguridad o sesgo.
- **Riesgo de alucinación**: no hay benchmarks de fiabilidad o precisión; el uso en producción sensible exige validación propia.
- **Idiomas**: solo inglés, coreano y chino; no hay soporte documentado de español ni de otros idiomas.
- **Contexto no documentado**: se desconocen la longitud máxima de contexto oficial y cualquier restricción asociada; las pruebas solo llegan a 32K.
- **Licencia**: qwen-community-1.0 (etiqueta `other`) con enlace `LICENSE` en el repo; debe revisarse el texto antes de cualquier uso comercial, especialmente por la variante uncensored y por el requisito de atribución o restricciones comunitarias de Qwen.
- **Hardware**: no cabe en GPUs consumer; el ecosistema de ejecución recomendado (Xceed) es un conjunto de forks mantenido por un solo autor y no goza de la madurez de llama.cpp o vLLM.
- **Artefactos no estándar**: el borrador `mtp.vxd` y el procedimiento PLE son propietarios; su funcionamiento fuera del ecosistema Xceed no está garantizado.
- **Mantenimiento**: el repo tiene 496 descargas y 0 likes; la comunidad de validación es pequeña y no hay verificación independiente de los benchmarks reportados.
- **Licencia de terceros**: el modelo base tiene una licencia comunitaria propia que puede imponer condiciones adicionales de uso (restricción para servicios comerciales con más de 100-200M de MAU, u otras), no detalladas en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Repo base (variante sin censura): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante compacta del mismo autor: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del autor: https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
