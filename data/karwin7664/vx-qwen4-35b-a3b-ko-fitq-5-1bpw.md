# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw

## Resumen
VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw es una cuantización GGUF-nativa en formato FITQ-128 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. La cuantización emplea una receta "calibration-free" (sin imatrix) a 5,1 bits por peso (bpw) y está optimizada específicamente para el motor de inferencia VoltaXceed sobre GPUs Volta (V100 / Titan V). Incluye adaptación al coreano mediante una LoRA incorporada en las proyecciones densas y un drafter MTP (multi-token prediction) oficial embebido para decodificación especulativa.

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas con dimensión oculta de 2048, 256 expertos enrutados (8 activos más 1 experto compartido) y dimensión feed-forward de 512. La cuantización reduce el peso total a aproximadamente 36,1 GB en repositorio (24,54 GB en núcleo GPU más 11,52 GB en shard PLE residente en RAM), lo que permite ejecutar el modelo en hardware de gama alta con VRAM limitada. Por su combinación de licencia Apache 2.0, soporte multilingüe (coreano, inglés, chino) y decodificación especulativa integrada, es relevante para despliegues de generación de texto en producción sobre infraestructura Volta o Ampere existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B, 40 capas, H=2048, d.ff=512) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 3B (8 expertos activos de 256 enrutados + 1 compartido) |
| Longitud de contexto | 64K en vocabulario de borrador; longitud de contexto completa del modelo base no disponible |
| Tipos de cuantizacion | FITQ-128 a 5,1 bpw (FITQ_T5 en gate/up/down), Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en shard PLE y expertos del drafter |
| Idiomas soportados | Coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con 40 capas, dimensión oculta de 2048 y 256 expertos enrutados de los cuales se activan 8 por token, más un experto compartido, con dimensión feed-forward de 512. La cuantización FITQ-128 aplica el formato FITQ_T5 a las proyecciones gate, up y down, cuantiza las proyecciones densas en Q8_0 e incorpora una LoRA coreana (m=0,15) que reduce la fuga de tokens extranjeros en aproximadamente 87,7 veces (de 1,9206 % a 0,0219 %). Los routers se mantienen en BF16 con un SQNR de 27,95 dB.

El proceso es "calibration-free" (sin imatrix), lo que simplifica la reproducción de la cuantización. El drafter MTP oficial está embebido como capa blk.40 (Q8_0 en proyecciones densas, IQ4_NL en expertos) e incluye un vocabulario de borrador de 64K con preservación de hangul. Se puede acoplar opcionalmente un drafter auxiliar DMTP de cuatro capas (karwin7664/Qwen4-35B-A3B-KO-DMTP-v3, 770 MiB) sobre taps attn_mix. No se proporcionan datos sobre el conjunto de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades
- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento y generación de código (propiedades heredadas del modelo base Qwen4-35B-A3B; no se detallan en la model card).
- Decodificación especulativa con MTP oficial embebido, sin GPU adicional.
- Adaptación específica al coreano con mitigación de fuga de tokens extranjeros y modo `--lang-guard auto` en VoltaXceed.
- Soporte de peticiones estructuradas con JSON y gramáticas GBNF.
- Capacidad MoE con 8 expertos activos y 1 compartido por token.
- Ejecución nativa en GPUs Volta (V100, Titan V) a través de VoltaXceed.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso
- Generación de texto en coreano en producción: el modelo está adaptado con una LoRA coreana que reduce la fuga de tokens extranjeros en 87,7 veces, lo que lo hace adecuado para aplicaciones de cara al usuario donde la pureza lingüística es crítica.
- Despliegue en infraestructura Volta (V100): al estar optimizado para VoltaXceed y requerir solo 24,54 GB de VRAM más 11,52 GB en RAM, permite ejecutar un MoE de 35B en servidores con V100 de 32 GB.
- Decodificación especulativa sin coste adicional de GPU: el drafter MTP embebido acelera la generación sin necesidad de un segundo modelo en GPU, útil en entornos con recursos limitados.
- Respuestas estructuradas JSON/GBNF: soporta peticiones de salida estructurada, adecuado para integraciones con APIs y pipelines que requieren formato fijo.
- Aplicaciones multilingües ko/en/zh: cubre los tres idiomas declarados, apropiado para atención al cliente y traducción entre esos idiomas.
- Experimentación e investigación con cuantización FITQ-128: el formato calibration-free y las métricas de SQNR publicadas permiten reproducir y comparar técnicas de cuantización de MoE.
- Razonamiento y generación de código heredados del base Qwen4-35B-A3B: apto para tareas de asistencia de desarrollo en entornos con recursos GPU limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card proporciona métricas internas de la cuantización (SQNR de routers de 27,95 dB, reducción de fuga de 1,9206 % a 0,0219 % con la LoRA coreana, 0/15 fugas CJK en komix15) pero no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware
- VRAM estimada para inferencia: 24,54 GB en núcleo GPU más 11,52 GB de shard PLE residente en RAM para el formato FITQ-128 a 5,1 bpw.
- GPU recomendadas: Volta (V100, Titan V) como objetivo primario; compatibles con Ampere (A100, RTX 30), Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Hopper (H100, H200), Ada Lovelace (RTX 40, L40S) y Blackwell (B200, RTX 50) mediante los forks correspondientes de Xceed.
- ¿Cabe en consumer GPU?: sí, en RTX 3090/4090 de 24 GB o superiores, siempre que se contemple la parte del shard en RAM; no cabe en GPUs de menos de 24 GB de VRAM.
- Opciones de despliegue: VoltaXceed (y forks CUDAXceed, AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed); despliegue en la nube mediante plantillas de Vast.ai y RunPod; soporte de llama.cpp no confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | 56,4B totales (3B activos) | 64K (vocab borrador) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Apache 2.0 | Hugging Face, oficial |
| Qwen4-35B-A3B-KO-DMTP-v3 (drafter auxiliar) | 770 MiB | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con otros modelos de la misma categoría.

## Limitaciones y advertencias
- La model card está mayoritariamente en coreano e inglés; la documentación completa de prestaciones puede ser limitada.
- Al ser una cuantización a 5,1 bpw, puede haber degradación de calidad frente al modelo base en tareas sensibles a la precisión numérica.
- El riesgo de alucinación y los sesgos heredados del modelo base Qwen4-35B-A3B no se detallan en la información disponible.
- La adaptación coreana (KO-LoRA m=0,15) puede introducir un sesgo hacia el coreano en detecciones de idioma si no se configura el flag `--lang-guard auto`.
- El soporte depende en gran medida del ecosistema Xceed (VoltaXceed y forks); no se confirma compatibilidad con motores estándar como llama.cpp, vLLM o TGI.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los pesos derivados.
- El modelo está optimizado para V100; en otras arquitecturas puede requerir compilaciones específicas (forks) y no se garantiza paridad de rendimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
- Drafter auxiliar DMTP: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Herramienta de cuantización fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
