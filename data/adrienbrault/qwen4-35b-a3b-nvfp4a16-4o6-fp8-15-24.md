# AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24

## Resumen

Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24 es un checkpoint cuantizado del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por AdrienBrault. Se trata de una cuantizacion mixta de precision sin datos de calibracion ("data-free") que combina expertos enrutados en FP8 E4M3 en la banda central de capas (15-24) con cuantizacion Four-Over-Six NVFP4 W4A16 en las 30 capas restantes. El objetivo es reducir el peso en VRAM manteniendo la fidelidad respecto al modelo base en BF16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades image-text-to-text, es decir, acepta imagenes y texto como entrada. El checkpoint total declara 44.743.666.323 parametros en safetensors (etiquetado comercialmente como "35B-A3B", con aproximadamente 3B parametros activos por token segun la convencion del nombre). La licencia es Apache 2.0 y esta pensado para servirse con vLLM sobre GPUs modernas con soporte de FP8 y NVFP4.

Su relevancia actual radica en la estrategia de cuantizacion selectiva: demuestra que aplicar FP8 solo a las capas mas sensibles permite recuperar aproximadamente el 45% de la brecha de calidad frente al checkpoint totalmente NVFP4, con un coste de solo +3.5 GB de VRAM. Es un ejemplo practico de cuantizacion mixta reproducible byte a byte mediante una receta incluida en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con capas densas, atencion, GDN, vision y MTP; tag `qwen4_moe` |
| Parametros totales | 44.743.666.323 (safetensors) |
| Parametros activos | no disponible (nombre comercial "A3B" sugiere ~3B activos) |
| Longitud de contexto | no disponible (evaluado hasta 64K en las pruebas de KL) |
| Tipos de cuantizacion | NVFP4 W4A16 (grupo 16) en expertos enrutados de capas 0-14 y 25-39; FP8 E4M3 per-channel en expertos de capas 15-24; BF16 en densas, atencion, GDN, vision y MTP; FP8 E4M3 per-tensor en tabla N-gram PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm |

## Arquitectura y entrenamiento

El checkpoint no entrena desde cero: es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B (commit `c93e56b8`). La arquitectura subyacente es un transformer MoE con componentes multimodales (vision), capas GDN (gated delta network, segun la nomenclatura del autor), atencion y un modulo MTP (multi-token prediction). La cuantizacion se aplica exclusivamente a los expertos enrutados, mientras que las capas densas, atencion, GDN, vision y MTP se conservan en BF16 como copia exacta del base.

La innovacion tecnica es la cuantizacion mixta "data-free" con dos esquemas: FP8 E4M3 con escala por canal en las capas 15-24 (la "banda media sensible") y NVFP4 W4A16 con grupo 16 y esquema Four-Over-Six en el resto. Ademas, la tabla N-gram PLE de 20B parametros se cuantiza a FP8 E4M3 con escala por tensor y se coloca en RAM del host (20.5 GB fijados en DRAM por vLLM). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF/DPO en la informacion proporcionada. La receta de cuantizacion se incluye en el repositorio bajo licencia MIT y reproduce el checkpoint byte a byte.

## Capacidades

- Generacion de texto y razonamiento, con modos chat y chat-think (segun los corpus de evaluacion chat, chat-think, code-think, math-think y tool-think).
- Generacion de codigo y matematicas, evaluados en los corpus de KL por categoria (code, math, structured, prose).
- Capacidades multimodales image-text-to-text: el pipeline declarado es image-text-to-text y las pruebas incluyen imagenes de 1, 16, 32 y 64.
- Tool calling / function calling, con corpus de evaluacion especifico (tool y tool-think).
- Razonamiento multi-turno y de multiples pasos, con pruebas de igualdad en dos turnos (16/16) y de "churn" (16/16).
- Decodificacion especulativa mediante MTP (multi-token prediction), soportada en la pila de vLLM.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de un MoE multimodal en 2x RTX 5090 (24/32 GB): el checkpoint ocupa ~29.9 GB de VRAM (~15.0 GB por GPU con TP2) mas 20.5 GB en RAM del host, lo que permite servir un modelo de 44.7B parametros en hardware de consumo de gama alta.
- Atencion al cliente multimodal: al aceptar imagen y texto y mantener contexto largo (evaluado hasta 64K), puede gestionar conversaciones multi-turno con capturas o documentos adjuntos.
- Generacion de codigo en produccion: los corpus code y code-think muestran la menor divergencia respecto a BF16 (KL 0.0074 en corpus congelado), lo que lo hace adecuado para asistentes de codigo servidos con vLLM.
- Agentes con tool calling: el soporte de function calling y los modos think permiten construir pipelines de agentes multi-paso con llamadas a herramientas.
- Razonamiento matematico asistido: el corpus math (KL 0.0104 en muestreo BF16) respalda su uso en tutoria o resolucion de problemas paso a paso.
- Servicio con cache KV en NVFP4: la opcion `--kv-cache-dtype nvfp4` reduce memoria del cache KV con un coste de ~0.005 nats, util para maximizar el pool de tokens en contextos largos.
- Reproducibilidad de cuantizacion: la receta MIT incluida permite a equipos de infraestructura regenerar el checkpoint byte a byte y adaptar la estrategia de capas FP8 a otros modelos.

## Benchmarks y rendimiento

Los datos disponibles son divergencias KL medias frente al modelo base en BF16 (nats, menor es mejor) con acuerdo top-1, medidas en vLLM (`vllm/vllm-openai:qwen4`, TP2 en 2x RTX 5090, cache KV BF16, sin decodificacion especulativa).

| Checkpoint | Expertos | GPU GB | KL congelado | KL muestreado |
|---|---|--:|--:|--:|
| primitive-ai mixed | W4A16 + 20x FP8 | 33.5 | 0.0153 (96.4%) | 0.0310 (95.7%) |
| Este checkpoint (4o6-FP8-15-24) | W4A16 + 10x FP8 | 29.9 | 0.0158 (95.3%) | 0.0341 (95.3%) |
| AdrienBrault 4o6 | W4A16 (4/6) | 26.4 | 0.0171 (94.9%) | 0.0408 (94.9%) |
| philbert440 | W4A16 | 26.4 | 0.0175 (95.6%) | 0.0427 (94.9%) |
| primitive-ai NVFP4A16 | W4A16 (min-max) | 26.4 | 0.0197 (95.6%) | 0.0443 (94.7%) |
| ProCreations | W4A4 nativo | 26.4 | 0.0273 (94.2%) | 0.0624 (93.6%) |
| RadixArk | W4A4 nativo | 26.4 | 0.0265 (94.6%) | 0.0653 (93.6%) |
| Enntity | W4A4 + MXFP8 | 25.0 | 0.0955 (89.8%) | 0.2028 (88.4%) |

Con cache KV en NVFP4 y pila parcheada: KL congelado 0.0178 (94.8%), KL muestreado 0.0376 (95.0%) y KL a 16K/64K de 0.0231 (94.9%). Con vLLM estandar + MTP + backend Humming: KL congelado 0.0177 (95.4%) y muestreado 0.0390 (95.0%). El desglose por categoria en corpus congelado es: code 0.0074, structured 0.0153, math 0.0168, prose 0.0412. No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~29.9 GB de pesos en GPU (~15.0 GB por GPU con TP2); con cache KV BF16 el pool es de 1.112.563 tokens frente a 961.882 del checkpoint mixed de primitive-ai en la misma configuracion de memoria.
- RAM del host: 20.5 GB fijados en DRAM por vLLM para la tabla N-gram PLE en FP8 (41.0 GB en BF16).
- GPU recomendadas: 2x RTX 5090 (24/32 GB) en TP2, o 1 GPU de 48 GB o mas. Para una sola GPU de 32 GB con maximo margen de KV, el autor remite al checkpoint all-NVFP4 (26.4 GB de VRAM).
- Cabe en GPU de consumo: si, en 2x RTX 5090; no en una unica GPU de 24 GB.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), con soporte de `--kv-cache-dtype nvfp4`, backend MoE Humming y MTP para decodificacion especulativa.
- Latencia y throughput: el paso de decodificacion se incrementa un 3.0-5.1% respecto al checkpoint all-NVFP4, a cambio de una reduccion del 13.2% en el pool de KV. No se proporcionan valores absolutos de latencia o tokens por segundo.
- Disco: 50.5 GB (85.867 tensores) frente a 113.6 GB en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL muestreado) | VRAM GPU | Licencia | Disponibilidad |
|---|---|--:|--:|--:|---|---|
| Este checkpoint | 44.7B (MoE) | evaluado hasta 64K | 0.0341 | 29.9 GB | Apache 2.0 | Hugging Face |
| primitive-ai mixed NVFP4-FP8 | 44.7B (MoE) | no disponible | 0.0310 | 33.5 GB | no disponible | Hugging Face |
| AdrienBrault 4o6 (all-NVFP4) | 44.7B (MoE) | no disponible | 0.0408 | 26.4 GB | Apache 2.0 | Hugging Face |
| ProCreations NVFP4 (W4A4) | 44.7B (MoE) | no disponible | 0.0624 | 26.4 GB | no disponible | Hugging Face |

La comparativa se limita a otros checkpoints cuantizados del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: no hay datos especificos; como todo modelo generativo, presenta riesgo de alucinacion, y la cuantizacion anade divergencia respecto a BF16 (KL muestreado 0.0341).
- Sensibilidad de capas: la eleccion de FP8 en capas 15-24 es empirica y especifica de este modelo; extrapolarla a otros modelos requiere recalibrar.
- Dependencia de la pila: algunas metricas requieren parches no liberados o el backend Humming; en vLLM estandar los resultados difieren ligeramente (KL congelado 0.0177 con MTP + Humming).
- Comportamiento en generacion greedy: en una prueba de ciudades capitales, la generacion greedy invierte un empate cercano de 0.125 nats en BF16 y produce `**Canberra**` en negrita markdown en lugar de `Canberra` simple (pasa 12/12 en texto plano con 4 streams).
- Cache KV en NVFP4: anade ~0.005 nats de divergencia; debe valorarse frente al ahorro de memoria.
- RAM del host: requiere 20.5 GB de DRAM fijada, lo que limita el despliegue en entornos con poca memoria del sistema.
- Idiomas: no se especifican los idiomas soportados; no se puede garantizar calidad multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint all-NVFP4 del mismo autor: https://huggingface.co/AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6
- primitive-ai mixed NVFP4-FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- primitive-ai NVFP4A16: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- philbert440 NVFP4A16: https://huggingface.co/philbert440/Qwen4-35B-A3B-NVFP4A16
- ProCreations NVFP4: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- RadixArk NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Enntity NVFP4: https://huggingface.co/Enntity/Qwen4-35B-A3B-NVFP4
