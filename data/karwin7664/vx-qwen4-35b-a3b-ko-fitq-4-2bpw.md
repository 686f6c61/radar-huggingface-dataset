# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw es una cuantización GGUF nativa del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 bajo el ecosistema de herramientas CUDAXceed/VoltaXceed. Emplea el esquema propietario FITQ-128 (4,2 bits por peso) con el objetivo declarado de ejecutar el modelo en GPUs Volta (V100/Titan V) a velocidad nativa de Tensor Core, sin necesidad de matriz de importancia (calibración cero).

El modelo conserva la arquitectura MoE del original: 40 capas, dimensión oculta H = 2048, 256 expertos enrutados con 8 activos más 1 experto compartido y d.ff = 512, lo que da un total de 56,38 mil millones de parámetros en el repositorio de pesos. Incluye una adaptación al coreano mediante LoRA fusionada en las proyecciones densas (m = 0,15) y un cabezal de decodificación especulativa MTP oficial incrustado (blk.40) junto con un vocabulario de borrador de 64K preservador de Hangul.

La relevancia reciente del modelo radica en su enfoque de cuantización y despliegue: FITQ-128 permite reducir el peso del modelo a 32,0 GB (con núcleo GPU de 20,52 GB y un fragmento PLE IQ4_NL de 11,52 GB en RAM), habilitando inferencia en hardware Volta de gama de centros de datos y con soporte de decodificación especulativa sin GPUs adicionales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp: 40 capas, H = 2048, 256 expertos enrutados / 8 activos + 1 compartido, d.ff = 512) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no se detalla desglose) |
| Longitud de contexto | no disponible (el modelo base Qwen4-35B-A3B no especifica en la información proporcionada) |
| Tipos de cuantizacion | FITQ-128 (4,2 bpw), Q8_0 en proyecciones densas, IQ4_NL en expertos y shard PLE, BF16 en routers |
| Idiomas soportados | Coreano (ko), inglés (en), chino (zh); vocabulario de borrador de 64K preservador de Hangul |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 32,0 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer Mixture-of-Experts (MoE) con 40 capas, dimensión oculta H = 2048, 256 expertos enrutados de los que 8 están activos por token más 1 experto compartido, y dimensión feed-forward d.ff = 512. La cuantización se realizó sin matriz de importancia (zero-imatrix, calibración cero) aplicando el esquema FITQ-128: FITQ_T4 en las matrices gate/up/down, Q8_0 en las proyecciones densas, routers en BF16 (SQNR 22,25/22,25 dB) y expertos/PLE en IQ4_NL. Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La innovación técnica destacable es doble. Por un lado, la receta FITQ-128 orientada a GPUs Volta (sm_70) permite ejecutar MoE a velocidad nativa de Tensor Core con kernels propios de CUDAXceed/VoltaXceed. Por otro, la adaptación al coreano mediante LoRA (m = 0,15) fusionada en las proyecciones densas reduce la probabilidad de fuga de tokens extranjeros sin guardia de 87,7 veces (de 1,9206% a 0,0219%), que junto con la opción `--lang-guard auto` de VoltaXceed lleva las fugas CJK a 0/15 en el conjunto komix15 sin alterar prompts en chino/japonés ni solicitudes estructuradas JSON/GBNF. Además, incorpora el cabezal MTP oficial del 7 de diciembre de 2026 (blk.40, Q8_0 denso + IQ4_NL expertos) para decodificación especulativa sin GPUs extra, y es compatible opcionalmente con el borrador auxiliar KO-DMTP-v3 (770 MiB, taps attn_mix en capas L20/24/28/32/36).

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento y generación de código/contenido estructurado (se menciona soporte de solicitudes JSON/GBNF sin interferencia del guard de idioma).
- Decodificación especulativa mediante cabezal MTP oficial incrustado (blk.40) y borrador auxiliar opcional KO-DMTP-v3.
- Adaptación específica al coreano con control de fugas de tokens extranjeros (lang-guard automático en VoltaXceed).
- Preservación de vocabulario Hangul en el vocabulario de borrador de 64K.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Despliegue en GPUs Volta (V100/Titan V): el modelo está diseñado específicamente para ejecutarse con VoltaXceed a velocidad nativa de Tensor Core, lo que permite reaprovechar hardware Volta de centros de datos para inferencia MoE a 4,2 bpw.
- Asistentes conversacionales en coreano: la LoRA KO (m = 0,15) y el lang-guard reducen las fugas de tokens extranjeros (0/15 en komix15), adecuado para aplicaciones de atención al usuario en coreano con mezcla ocasional de inglés o chino.
- Servicio de chat con decodificación especulativa: el cabezal MTP oficial incrustado (blk.40) permite acelerar la generación sin GPUs adicionales, útil en entornos con presupuesto de VRAM ajustado.
- Procesamiento de solicitudes estructuradas: soporte de JSON/GBNF sin alteración por el guard de idioma, útil para extracción de datos y APIs en pipelines de producción.
- Inferencia con memoria distribuida GPU/RAM: el shard PLE IQ4_NL de 11,52 GB reside en RAM compartida, lo que permite ejecutar el modelo en GPUs con menos VRAM que el tamaño total del repositorio.
- Experimentación con cuantización FITQ-128: el repositorio y la herramienta fitq-Volta permiten verificar y reproducir la receta de cuantización sin calibración, útil para investigadores que estudian cuantización de MoE.
- Integración con borrador auxiliar KO-DMTP-v3: escenarios que requieren mayor tasa de aceptación especulativa mediante los taps attn_mix en capas intermedias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de la cuantización y de la adaptación al coreano:

| Metrica | Valor |
|---|---|
| SQNR routers (BF16) | 22,25 / 22,25 dB |
| Fuga de tokens extranjeros sin guardia (antes → después de KO-LoRA) | 1,9206% → 0,0219% (reducción de 87,7×) |
| Fugas CJK en komix15 con `--lang-guard auto` | 0/15 |
| Tamano del repo | 32,0 GB |
| Núcleo GPU / shard PLE en RAM | 20,52 GB / 11,52 GB |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas de rendimiento con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 20,52 GB de núcleo GPU más 11,52 GB de shard PLE en RAM compartida (total de pesos en disco: 32,0 GB).
- GPU recomendadas: Volta (V100, Titan V) como objetivo principal nativo (sm_70); también hay forks compatibles para Ampere (A100, RTX 30, sm_80/86), Turing (T4, Quadro RTX, sm_75), Hopper (H100/H200/GH200, sm_90a), Ada (RTX 40, L40S, sm_89) y Blackwell (B200, RTX 50, sm_100a/120a/121a).
- Cabe en GPU consumer: sí, en GPUs con ≥ 21 GB de VRAM efectiva más RAM para el shard PLE (por ejemplo, RTX 4090 de 24 GB en el fork AdaXceed); en RTX 3090 (24 GB) mediante AmpereXceed. No es viable en GPUs de 12-16 GB sin offload adicional.
- Opciones de despliegue: CUDAXceed (hub unificado) y sus forks por arquitectura (VoltaXceed, AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed); no se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la información disponible. El guard de idioma (`--lang-guard auto`) y la decodificación especulativa MTP son específicos de VoltaXceed/CUDAXceed.
- Latencia y throughput: no disponibles. La model card no publica cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw | 56,38B totales (MoE ~3B activos) | no disponible | Sin benchmarks publicados; métricas de cuantización y lang-guard | Apache-2.0 | Hugging Face (GGUF, 32,0 GB) |
| Qwen/Qwen4-35B-A3B (base) | similar (MoE) | no disponible | No disponible en la información | Apache-2.0 (según este modelo derivado) | Hugging Face |
| Qwen4-35B-A3B-KO-DMTP-v3 (borrador auxiliar) | 770 MiB (borrador) | no disponible | No disponible | no disponible | Hugging Face (karwin7664) |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks públicos (MMLU, HumanEval, GSM8K) que permitan verificar la calidad tras la cuantización FITQ-128 a 4,2 bpw.
- La cuantización agresiva (4,2 bpw con IQ4_NL en expertos y Q8_0 denso) puede degradar tareas de razonamiento o código respecto al modelo base; no se documenta la pérdida de precisión.
- El modelo está optimizado y probablemente restringido al ecosistema CUDAXceed/VoltaXceed; no se menciona soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La adaptación al coreano (KO-LoRA) puede sesgar las respuestas hacia el coreano o afectar al rendimiento en inglés y chino si no se usa el guard de idioma adecuado.
- La fuga de tokens extranjeros se midió solo en el conjunto komix15; el comportamiento en otros dominios no está verificado.
- El shard PLE reside en RAM compartida (11,52 GB), lo que añade requisitos de memoria del sistema y puede aumentar la latencia.
- La decodificación especulativa MTP y el borrador KO-DMTP-v3 dependen de implementaciones específicas (VoltaXceed) y de versiones concretas del modelo base (actualización oficial del 7 de diciembre de 2026).
- La información de la model card procede de un autor individual (karwin7664) y contiene enlaces de afiliado y promoción de herramientas propias; conviene validar independientemente las afirmaciones de rendimiento.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B y de las herramientas CUDAXceed/VoltaXceed asociadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X: https://x.com/CudaXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Borrador auxiliar KO-DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Plantilla cloud en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- RunPod: https://runpod.io?ref=f5b5tjov
