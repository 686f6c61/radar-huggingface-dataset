# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw es una cuantización GGUF de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. El modelo base es un transformer de tipo Mixture-of-Experts con 40 capas troncales, dimensión oculta de 2048, 256 expertos enrutados (8 activos) más un experto compartido y dimensión de feed-forward de 512, con un total de 56.376.690.560 parámetros según los pesos safetensors del repositorio base. La cuantización está diseñada específicamente para GPUs NVIDIA Volta (sm_70, Tesla V100 y Titan V) y requiere el motor VoltaXceed, que no es compatible con llama.cpp estándar.

El build emplea una receta de cuantización sin calibración (zero-imatrix) que combina VTQ_T4 para los expertos MoE enrutados, Q8_0 sin pérdida para las proyecciones densas y BF16 para los routers. Incluye una adaptación al coreano mediante una LoRA (m=0.15) integrada en las proyecciones densas Q8_0, y embebe la capa MTP oficial del 7 de diciembre de 2026 para decodificación especulativa, junto con un vocabulario de borrador de 64K preservando hangul.

El modelo ocupa 20,50 GB de núcleo en VRAM más 11,52 GB de shard PLE IQ4_NL residente en RAM del host, lo que lo hace desplegable en configuraciones de 1× V100-32GB, 2× V100-16GB o 4× V100-16GB. Es relevante para quienes necesitan ejecutar un MoE de 56B en hardware Volta legacy con decodificación especulativa y adaptación al coreano, un nicho que las cuantizaciones estándar de llama.cpp no cubren.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 40 capas troncales, H=2048, d_ff=512, 256 expertos enrutados + 1 compartido |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (dato exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible (la model card menciona 128K f16 KV para el tier 4.5bpw, no confirmado para este tier) |
| Tipos de cuantizacion | VTQ_T4 (gate/up y down de expertos MoE), Q8_0 (proyecciones densas), BF16 (routers), IQ4_NL (shard PLE), Q8_0 + IQ4_NL (capa MTP) |
| Idiomas soportados | ko, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (tipos nativos VTQ_T2..VTQ_T5, IDs 64..69) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas troncales, dimensión oculta de 2048, 256 expertos enrutados de los que 8 se activan por token más un experto compartido, y dimensión de feed-forward de 512. Esta cuantización no reentrena el modelo base: aplica una receta de cuantización VTQ 1.0 sin calibración (zero-imatrix) sobre los pesos originales. Los expertos MoE enrutados usan VTQ_T4 tanto en gate/up como en down, con un SQNR medido de 21,83 dB en ambos casos y un tamaño de bloques MoE un 8,3% menor que Q4_K_M. Las proyecciones densas se mantienen en Q8_0 (sin pérdida) e incorporan una LoRA coreana con magnitud m=0.15 que reduce la probabilidad de fuga de tokens extranjeros de 1,9206% a 0,0219% (factor 87,7×). Los routers se conservan en BF16.

La innovación técnica principal es el layout de dos capas de VTQ: bloques GGUF de 128 elementos independientes por fila (capa 1, 100% divisible entre offload a 1 GPU, PP, TP+EP y VRAM asimétrica) que se reordenan en tiempo de carga mediante memcpy O(1) en Super-Tiles Quadpair [M=8 × K=128] para mma.sync.aligned.m8n8k4 de Volta (capa 2), con 0 B de staging en SMEM, 0 __syncwarp, 0 IMUL y residual de centro exacto 0.0f en Direct-HMMA 0x6000. Incluye la capa MTP oficial blk.40 del checkpoint Qwen/Qwen4-35B-A3B@e45bb95 (actualización oficial MTP del 7 de diciembre de 2026) en Q8_0 denso + IQ4_NL expertos, más un vocabulario de borrador de 64K que preserva hangul. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento multi-paso y decodificación especulativa mediante la capa MTP embebida (drafter @embedded) y borradores auxiliares opcionales (DMTP-v3, DFlash2-B16).
- Soporte de peticiones estructuradas JSON/GBNF que pasan intactas a través del language guard.
- Language guard automático (--lang-guard auto) que bloquea fugas de tokens CJK no deseadas (0/15 en pruebas) manteniendo prompts en chino/japonés.
- Servidor HTTP compatible con OpenAI y Ollama mediante VoltaXceed (vx serve).
- Modo de chat interactivo con greedy estricto sin pérdida (--temperature 0 --no-relax).
- Capacidades de tool calling / function calling: no disponibles de forma explícita en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue de un MoE de 56B en infraestructura Volta legacy: permite ejecutar el modelo en 1× V100-32GB o 2× V100-16GB aprovechando el layout VTQ y el offload del shard PLE a RAM del host (11,52 GB), sin necesidad de migrar a Ampere o Hopper.
- Servicio de chat multilingüe coreano-inglés-chino: el language guard y la LoRA coreana reducen la fuga de tokens extranjeros a 0,0219%, adecuado para atención al cliente en coreano donde se requiere evitar mezclas de idioma no deseadas.
- Generación de código y respuestas estructuradas: el soporte de JSON/GBNF a través del language guard permite integrar el modelo en pipelines que requieren salida estructurada validable.
- Inferencia de baja latencia con decodificación especulativa: la capa MTP embebida alcanza hasta 663,5 tok/s en configuraciones VTQ-5.1bpw sobre 2× V100-SXM2-16GB con TP-2 + DFlash2-B16, lo que hace viable el despliegue en producción con throughput alto sobre hardware antiguo.
- Sustitución de referencia Q8_0 en entornos con VRAM limitada: el tier 4.2bpw ocupa 20,50 GB frente a los 38,13 GB del Q8_0, permitiendo servir el modelo en 2× V100-16GB en lugar de 4× V100-16GB.
- Investigación en cuantización de MoE: el repositorio documenta SQNR por receta y permite comparar los siete tiers de la escalera VTQ para estudiar el compromiso entre tamaño y calidad.
- Despliegue en clústeres heterogéneos: el layout de bloques de 128 elementos permite TP+EP y VRAM asimétrica, útil en nodos con GPUs de distinta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de cuantización (SQNR) y de velocidad especulativa, no resultados de tareas estándar como MMLU, HumanEval o GSM8K.

| Metrica | Valor |
|---|---|
| SQNR expertos MoE (gate/up) | 21,83 dB |
| SQNR expertos MoE (down) | 21,83 dB |
| Throughput especulativo (VTQ-5.1bpw, 2× V100-SXM2-16GB, TP-2 + DFlash2-B16) | hasta 663,5 tok/s |
| Mejora frente a FITQ-5.1bpw | +10% a +31,7% |
| Reducción de fuga de tokens extranjeros (LoRA KO) | 87,7× (1,9206% → 0,0219%) |
| Tamaño núcleo en VRAM | 20,50 GB (4,56 bpw) |
| Shard PLE en RAM del host | 11,52 GB (IQ4_NL) |

## Requisitos de hardware

- VRAM estimada: 20,50 GB de núcleo en GPU más 11,52 GB de shard PLE IQ4_NL en RAM del host.
- GPU recomendadas: 1× Tesla V100-32GB, 2× Tesla V100-16GB o 4× Tesla V100-16GB; también Titan V (sm_70).
- Cabe en GPU consumer: no, requiere arquitectura Volta sm_70 y el motor VoltaXceed; no es compatible con llama.cpp estándar.
- Opciones de despliegue: exclusivamente VoltaXceed (vx chat, vx serve); para referencia compatible con llama.cpp existe el build hermano VX-Qwen4-35B-A3B-KO-Q8_0.
- Latencia y throughput: hasta 663,5 tok/s en el tier 5.1bpw sobre 2× V100-SXM2-16GB con TP-2 + DFlash2-B16; no se dispone de cifras específicas para el tier 4.2bpw.
- Consumo: el tier 5.1bpw reporta 20-25 W menos por tarjeta que FITQ-5.1bpw; dato no disponible para este tier.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw | 56,4B totales (MoE) | no disponible | VTQ_T4 + Q8_0 + BF16 + IQ4_NL | apache-2.0 | Volta sm_70 (V100/Titan V) |
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw | 56,4B totales (MoE) | no disponible | VTQ_T5 + Q8_0 + BF16 + IQ4_NL | apache-2.0 | Volta sm_70, 24,53 GB núcleo |
| VX-Qwen4-35B-A3B-KO-Q8_0 | 56,4B totales (MoE) | no disponible | Q8_0 | apache-2.0 | Volta, 38,13 GB núcleo |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (MoE) | no disponible | safetensors (BF16) | apache-2.0 | Ampere/Hopper o superior |

La comparativa se limita a los tiers de la propia escalera VTQ y al modelo base, ya que no se dispone de datos de benchmarks frente a alternativas de otros autores. El tier 4.2bpw se sitúa en el punto medio de la escalera: un 46% más pequeño que el Q8_0 de referencia y un 16,4% más pequeño que el tier 5.1bpw, con SQNR de 21,83 dB frente a 27,71 dB del 5.1bpw.

## Limitaciones y advertencias

- Requiere el motor VoltaXceed y los tipos de tensor nativos VTQ_T2..VTQ_T5 (IDs 64..69); no es compatible con llama.cpp estándar ni con otras herramientas GGUF convencionales.
- Diseñado exclusivamente para NVIDIA Volta (sm_70): no se ejecutará en Ampere, Ada, Hopper ni en GPUs consumer modernas.
- El shard PLE de 11,52 GB debe residir en RAM del host, lo que impone un requisito adicional de memoria del sistema.
- La adaptación coreana está integrada en las proyecciones densas Q8_0 vía LoRA; el comportamiento en otros idiomas fuera de ko/en/zh no está documentado.
- El SQNR de 21,83 dB implica una pérdida de calidad medible frente al Q8_0 de referencia; para tareas sensibles a la precisión se recomienda el tier 5.1bpw o el Q8_0.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas reales no está cuantificado.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información proporcionada.
- Licencia apache-2.0 permite uso comercial, pero la dependencia de VoltaXceed y de hardware Volta limita la portabilidad en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Especificación VTQ y codec: https://github.com/wjsghk7664/VTQ
