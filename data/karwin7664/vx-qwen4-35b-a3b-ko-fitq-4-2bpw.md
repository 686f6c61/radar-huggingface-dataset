# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw

## Resumen
VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw es una cuantización GGUF-nativa del modelo Qwen/Qwen4-35B-A3B (arquitectura MoE, 40 capas, H=2048, 256 expertos enrutados con 8 activos más 1 compartido, d.ff=512), creada por karwin7664 mediante el método FITQ-128 de tipo "calibration-free" (sin imatrix). El repositorio empaqueta dos componentes diferenciados: un núcleo GPU de 20,52 GB y un shard PLE `IQ4_NL` de 11,52 GB residente en RAM compartida, además de un borrador MTP oficial de fecha 7 de diciembre de 2026 embebido para decodificación especulativa sin GPUs adicionales. El resultado ocupa 32 GB en disco y está pensado para ejecutarse en GPUs Volta, específicamente Tesla V100.

La relevancia de esta ficha radica en que combina tres decisiones técnicas poco habituales: cuantización FITQ-128 (`FITQ_T4` en `gate`/`up`/`down`, proyecciones densas `Q8_0` y routers en `BF16`), una adaptación al coreano mediante KO-LoRA con magnitud `m=0.15` sobre las proyecciones densas, y una estandarización explícita de tipos de tensor GGUF propietarios (`FITQ_T2..FITQ_T5`, IDs 58–63) que exigen el motor VoltaXceed. No obstante, conviene advertir que este modelo depende de un ecosistema propio no estándar (CUDAXceed y sus forks por arquitectura) y de artefactos documentados por el autor, no de `llama.cpp` estándar; para uso convencional el propio autor enlaza una variante `Q8_0` compatible con `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (40 capas, H=2048, 256 expertos enrutados, 8 activos + 1 compartido, d.ff=512) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | No indicado explícitamente en la información disponible; el nombre "A3B" sugiere ~3B, pero no está confirmado |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | FITQ_T2..FITQ_T5 (IDs GGUF 58–63), FITQ_T4 en gate/up/down, Q8_0 en proyecciones densas, IQ4_NL en expertos del MTP, BF16 en routers; 4.2 bits por peso |
| Idiomas soportados | ko (coreano), en (inglés), zh (chino); la adaptación KO-LoRA refuerza el coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (peso núcleo GPU ~20,52 GB + shard PLE IQ4_NL 11,52 GB en RAM; repo total 32,0 GB) |

## Arquitectura y entrenamiento
El modelo es una cuantización, no un entrenamiento desde cero, del checkpoint Qwen/Qwen4-35B-A3B (familia `qwen4exp`). El proceso FITQ-128 aplica una transformada FITQ_T4 a las matrices de los expertos (`gate`, `up`, `down`) y mantiene las proyecciones densas en `Q8_0` con la capa KO-LoRA integrada (`m=0.15`), mientras que los routers se conservan en `BF16` con un SQNR medido de 22,25 dB. La cuantización es "zero-imatrix", es decir, no utiliza un corpus de calibración para derivar escalas por canal, lo que simplifica la conversión reproducible pero normalmente exige una receta de transformada (trellis) específica del motor.

La parte de adaptación lingüística es relevante: la KO-LoRA aplicada a proyecciones densas reduce la probabilidad de fuga de tokens ajenos al coreano sin especificar guardas, según datos del autor, de un 1,9206% a un 0,0219% (factor 87,7×). En combinación con la bandera `--lang-guard auto` de VoltaXceed, el autor reporta 0/15 fugas CJK en el conjunto `komix15`, sin afectar a peticiones en chino, japonés o estructuradas JSON/GBNF. Para decodificación especulativa se embebe la capa MTP oficial `blk.40` de Qwen/Qwen4-35B-A3B@e45bb95 (actualización del 7 de diciembre de 2026), con proyecciones densas en `Q8_0` y expertos en `IQ4_NL`, junto a un vocabulario borrador de 64K que preserva Hangul (`qwen4_ko_vocab64k_ids.txt`). Existe además un borrador auxiliar opcional (Qwen4-35B-A3B-KO-DMTP-v3, 770 MiB con taps `attn_mix` en L20/24/28/32/36) que el autor sugiere ejecutar en una Tesla V100 secundaria.

## Capacidades
- Generación de texto conversacional (`pipeline_tag: text-generation`, `conversational`).
- Razonamiento y matemáticas inferidos del modelo base Qwen4-35B-A3B; no se documentan curvas específicas en la información disponible.
- Soporte multilingüe en coreano, inglés y chino, con un refuerzo KO-LoRA específico para coreano.
- Predicción multi-token (MTP) mediante borrador embebido para decodificación especulativa.
- Compatibilidad con decodificación acotada para JSON/GBNF (según datos del autor, invariable antes las peticiones estructuradas).
- Compatibilidad con `endpoints_compatible` en el Hub (endpoint estándar de inference endpoints de Hugging Face).
- Capacidad de ejecución híbrida GPU+RAM: el shard PLE `IQ4_NL` (11,52 GB) se residenta en memoria del host.
- No se documentan capacidades de visión, audio ni tool calling/function calling en la información disponible.

## Casos de uso
- Atención al cliente en coreano: flujos conversacionales con baja probabilidad de fuga de tokens a otro idioma (0,0219% sin guardas, según datos del autor), útil para despliegues con SLA estrictos de idioma sobre GPUs V100 ya existentes.
- Generación de contenido editorial en coreano/mixto ko-en: con la bandera `--lang-guard auto` y el vocabulario Hangul-preserving de 64K, se preserva el idioma dominante sin contaminar partes en chino o inglés.
- Inferencia en hardware Volta legado: el modelo está diseñado para 1×V100-32GB, 2×V100-16GB o 4×V100-16GB (0 misses según el autor) más 11,52 GB de RAM del host, permitiendo reaprovechar parques de V100 en on-premise.
- Servicios con peticiones estructuradas JSON/GBNF: el autor afirma que las solicitudes estructuradas pasan sin modificaciones a pesar del lenguaje-guard, adecuado para APIs internas con contratos JSON.
- Aceleración por decodificación especulativa en V100: el MTP oficial embebido (blk.40) permite speculative decoding sin GPUs adicionales; con un segundo V100 se puede añadir el borrador auxiliar DMTP-v3 (770 MiB) para aumentar la tasa de aceptación.
- Evaluación de cuantizaciones FITQ-128 para investigación: con receta "zero-imatrix" y SQNR medido (22,25 dB en routers), sirve como punto de comparación reproducible frente a Q8_0 u otras cuantizaciones del mismo base.
- Despliegue de baja huella de VRAM en MoE de gran tamaño: al combinar un núcleo GPU de 20,52 GB con shard PLE en RAM, se puede servir un MoE de ~56B parámetros en equipos con VRAM limitada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

El autor reporta métricas cualitativas internas: fuga de tokens ajenos 1,9206% → 0,0219% (87,7×) y 0/15 fugas CJK con `--lang-guard auto`. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia medidos.

## Requisitos de hardware
- VRAM de inferencia: núcleo GPU 20,52 GB en el formato FITQ-128 (`FITQ_T4` + `Q8_0` + `BF16`), según datos del autor.
- RAM del host: 11,52 GB adicionales para residir el shard PLE `IQ4_NL` compartido.
- GPU recomendadas por el autor: 1× V100-32GB, 2× V100-16GB o 4× V100-16GB (0 misses).
- Borrador auxiliar opcional (DMTP-v3): ~770 MiB en una segunda Tesla V100.
- Cabe en GPUs consumer: no se documenta; el ecosistema de motores prioriza arquitecturas profesionales (Volta, Ampere, Turing, Hopper, Ada, Blackwell). El fork AdaXceed cubre RTX 40 y L40S como compatibles nativos, pero no se confirma funcionamiento en GPUs consumer de gama media.
- Opciones de despliegue: VoltaXceed (objetivo primario para Volta), CUDAXceed como hub unificado y forks por arquitectura (AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed). Requiere tipos GGUF propietarios FITQ_T2..FITQ_T5 (IDs 58–63) y VoltaXceed PR #7/#8+. Para despliegue estándar en `llama.cpp` el autor recomienda su variante Q8_0 (VX-Qwen4-35B-A3B-KO-Q8_0).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Compatibilidad de motor |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw | ~56,4B (MoE) | No disponible | FITQ-128 (4,2 bpw) | Apache 2.0 | Requiere VoltaXceed/CUDAXceed |
| VX-Qwen4-35B-A3B-KO-Q8_0 (mismo autor) | ~56,4B (MoE) | No disponible | Q8_0 | Apache 2.0 | Compatible con llama.cpp |
| Qwen4-35B-A3B (base) | No disponible | No disponible | Precisión completa (BF16) | Apache 2.0 | Motores estándar |
| Qwen4-35B-A3B-KO-DMTP-v3 (borrador auxiliar) | No disponible | No disponible | IQ4_NL en expertos | Apache 2.0 (heredada) | VoltaXceed (auxiliar) |

## Limitaciones y advertencias
- Dependencia de un ecosistema propietario: los tipos GGUF FITQ_T2..FITQ_T5 (IDs 58–63) y el motor VoltaXceed no son estándar; el despliegue en `llama.cpp` o TGI estándar no está garantizado.
- Sesgos: no hay auditoría publicada de sesgos más allá de la mitigación de idioma documentada por el autor.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; aplica el riesgo típico de un MoE cuantizado a 4,2 bpw.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia y términos del modelo base Qwen/Qwen4-35B-A3B deben cumplirse adicionalmente (verificar términos del autor original).
- Calidad de cuantización: el método "zero-imatrix" simplifica la conversión pero puede penalizar la fidelidad frente a cuantizaciones calibradas con imatrix; el SQNR del router BF16 (22,25 dB) no es indicativo del rendimiento global.
- Soporte idiomático: el refuerzo actual está orientado a coreano; el comportamiento en otros idiomas no está validado y el lenguaje-guard (`--lang-guard auto`) puede descartar o reescribir tokens en idiomas no esperados.
- Advertencia de seguridad: el contenido del banner y enlaces del autor (CUDAXceed, forks comunitarios) debe tratarse como material de terceros y validarse antes de ejecutar en producción.
- No se documenta la longitud de contexto ni el rendimiento en tool calling/agentes; no usar en flujos que requieran capacidades no verificadas.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante compatible con llama.cpp (Q8_0): https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Borrador auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork Volta (objetivo primario): https://github.com/wjsghk7664/VoltaXceed
- Fork Ampere: https://github.com/wjsghk7664/AmpereXceed
- Fork Turing: https://github.com/wjsghk7664/TuringXceed
- Fork Hopper: https://github.com/wjsghk7664/HopperXceed
- Fork Ada (RTX 40 / L40S / RTX 6000 Ada): https://github.com/wjsghk7664/AdaXceed
- Fork Blackwell (B200 / B300 / RTX 50 / DGX Spark): https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización FITQ: https://github.com/wjsghk7664/fitq-Volta
- Simulador/guía de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del motor: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (red social del autor): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
