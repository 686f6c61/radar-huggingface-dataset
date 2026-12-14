# karwin7664/VX-P6-Uncensored-VTQ-2.8bpw

## Resumen

VX-P6-Uncensored-VTQ-2.8bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo MoE Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. El modelo base tiene 176.943.899.520 parámetros y 48 capas, y esta build concreta ocupa 47,49 GB de shards de núcleo GPU a 3,02 bits por peso (bpw), más 28,80 GB de PLE (embeddings posicionales o de capa) en IQ4_NL residentes en RAM del host.

La relevancia de esta ficha radica en que no es una cuantización estándar de llama.cpp, sino un formato propietario (`VTQ_T2..VTQ_T5`, tipos de tensor GGUF 64..69) diseñado específicamente para GPUs NVIDIA Volta (`sm_70`: Tesla V100 y Titan V) y decodificado de forma nativa por el motor VoltaXceed. Se distribuye además un drafter universal `mtp.vxd` (1,89 GB) y un vocabulario de borrador de 64K para decodificación especulativa, lo que permite acelerar la inferencia en hardware Volta sin necesidad de calibración (zero-imatrix).

El modelo está orientado a generación de texto conversacional multilingüe (inglés, coreano y chino) y se distribuye bajo la Qwen Community License 1.0. Su principal caveat es que no es compatible con el `llama.cpp` estándar: requiere el motor VoltaXceed para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 48 capas, familia qwen4exp |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la tier 3.4bpw de la misma escalera menciona 128K f16 KV; esta tier no lo especifica) |
| Tipos de cuantizacion | VTQ 1.0: VTQ_T2P5 (gate/up) + VTQ_T3 (down) en expertos MoE enrutados; Q8_0 sin pérdida en proyecciones densas; BF16 en router; IQ4_NL para PLE (28,80 GB en RAM); 3,02 bpw efectivos |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF v3 con tipos de tensor VTQ nativos (64..69); shards de núcleo GPU de 47,49 GB + PLE IQ4_NL de 28,80 GB + drafter mtp.vxd de 1,89 GB |
| Tamano del repo | 78,2 GB |
| Descargas | 263 |
| Likes | 0 |
| Creado / actualizado | 2026-12-14T03:11:33Z / 2026-12-14T04:36:06Z |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas de la familia qwen4exp, con 176,9 mil millones de parámetros totales. Esta build no reentrena el modelo: es una cuantización del checkpoint sin censura de orcarouter, que a su vez deriva del Qwen3.8-Flash-Next oficial. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta build es el formato VTQ 1.0 (Volta Tensor-Core Lattice Quantization), una cuantización en rejilla sin calibración (zero-imatrix). Los bloques GGUF estándar de 128 elementos (Layer 1) se reordenan en tiempo de carga mediante un `memcpy` O(1) a super-tiles Quadpair `[M=8 × K=128]` para la instrucción `mma.sync.aligned.m8n8k4` de Volta (Layer 2). Esto elimina el staging en memoria compartida (0 B de SMEM), las barreras de warp, las multiplicaciones `IMUL` de 32 bits y los planos residuales `xsum`, con un residuo central exacto de `0.0f` en `0x6000` Direct-HMMA. La receta de cuantización usa `VTQ_T2P5` para las proyecciones gate/up y `VTQ_T3` para las down de los expertos MoE enrutados, con SQNR medido de 12,81 dB y 16,17 dB respectivamente. Las proyecciones densas se conservan en Q8_0 sin pérdida y el router en BF16. La decodificación especulativa se apoya en el drafter universal `mtp.vxd` incluido y en un vocabulario de borrador de 64K.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano y chino.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.8-Flash-Next (no se detallan benchmarks en la información disponible).
- Generación de código: no se documenta explícitamente en la model card, pero es una capacidad esperable del modelo base; no disponible como dato verificado.
- Tool calling / function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el formato GGUF y el pipeline `text-generation` son compatibles con servidores OpenAI/Ollama mediante VoltaXceed (`vx serve`).
- Decodificación especulativa nativa mediante el drafter `mtp.vxd` incluido (1,89 GB) y vocabulario de borrador de 64K; compatible también con drafters auxiliares `4+1` (vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3) a través del path Q8_0 de embeddings/head de VoltaXceed.
- Modo "uncensored": el checkpoint base elimina las restricciones de contenido del modelo original (sin detalles sobre el método de ablación en la información disponible).
- Sin capacidades de visión, audio ni modalidades adicionales documentadas.

## Casos de uso

- Inferencia en clústeres Volta heredados: el caso de uso principal es ejecutar un MoE de 176,9B parámetros en 4× V100-16GB o 2× V100-32GB (64 GB de VRAM) más 28,80 GB de RAM de host para el PLE, aprovechando los Tensor Cores `sm_70` mediante los super-tiles Direct-HMMA de VTQ. Es adecuado porque el formato está diseñado específicamente para esa arquitectura y evita el staging en SMEM.
- Servicio conversacional multilingüe (en/ko/zh): desplegando `vx serve` con endpoint compatible OpenAI/Ollama en `127.0.0.1:8080`, el modelo puede atender conversaciones multi-turno en los tres idiomas soportados. Adecuado por el pipeline `conversational` y los tags de idioma del checkpoint.
- Aceleración de inferencia con decodificación especulativa: el drafter `mtp.vxd` incluido permite usar `--no-relax` para decodificación especulativa estricta sin pérdida, reduciendo la latencia por token en generación autoregresiva. Adecuado porque el drafter y el vocabulario de 64K vienen empaquetados en el repo.
- Investigación sobre cuantización en rejilla: el formato VTQ 1.0 y su receta `VTQ_T2P5/T3` con SQNR medido (12,81/16,17 dB) sirven como referencia reproducible para estudiar el compromiso entre bpw y calidad en MoE. Adecuado porque la escalera de 7 tiers del mismo autor permite comparar configuraciones.
- Evaluación de modelos sin censura: para investigadores que necesitan estudiar el comportamiento de un MoE grande sin filtros de contenido en tareas de red teaming o análisis de sesgos. Adecuado porque el checkpoint base es la variante Uncensored de orcarouter.
- Prototipado de pipelines de decodificación especulativa con drafters auxiliares: el modelo es compatible con `vx-p6-ko-dmtp` y `vx-p6-ko-dflash2-gen3` mediante el path Q8_0 de embeddings/head, útil para comparar estrategias de borrador en hardware Volta.
- Despliegue en entornos con VRAM limitada pero RAM abundante: al separar 47,49 GB de núcleo GPU y 28,80 GB de PLE en RAM del host, permite ejecutar un modelo de 176,9B en configuraciones de 64 GB de VRAM que no soportarían el checkpoint completo en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización (SQNR) de la receta VTQ:

| Metrica | Valor |
|---|---|
| SQNR gate/up (VTQ_T2P5) | 12,81 dB |
| SQNR down (VTQ_T3) | 16,17 dB |
| bpw efectivos del núcleo GPU | 3,02 |
| Tamano del núcleo GPU | 47,49 GB |
| Tamano del PLE en RAM | 28,80 GB |
| Tamano del drafter mtp.vxd | 1,89 GB |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas de rendimiento frente a otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 64 GB para el núcleo GPU (4× V100-16GB o 2× V100-32GB), según la model card. Adicionalmente, 28,80 GB de RAM del host para el PLE en IQ4_NL.
- GPU recomendadas: NVIDIA Volta `sm_70` exclusivamente (Tesla V100-16GB, V100-32GB y Titan V). El formato VTQ y el motor VoltaXceed están diseñados para esa arquitectura; no se documenta soporte para Ampere, Hopper ni Ada.
- Cabe en consumer GPU: no. La VRAM mínima documentada es de 64 GB en GPUs de datacenter Volta; no se menciona compatibilidad con RTX 4090 ni otras consumer.
- Opciones de despliegue: VoltaXceed (`./build-volta/vx chat` para CLI y `./build-volta/vx serve` para servidor HTTP compatible OpenAI/Ollama). El `llama.cpp` estándar no soporta los tipos de tensor VTQ (64..69); para una tier compatible con llama.cpp estándar, la model card remite a `karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL`.
- Latencia y throughput estimados: no disponible. La model card menciona decodificación especulativa con `--no-relax` y drafter `mtp.vxd`, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | VRAM recomendada |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-2.2bpw | 176,9B (MoE) | no disponible | GGUF VTQ / VoltaXceed | Qwen Community 1.0 | 48 GB (3× V100-16GB / 2× V100-32GB) |
| VX-P6-Uncensored-VTQ-2.8bpw (este) | 176,9B (MoE) | no disponible | GGUF VTQ / VoltaXceed | Qwen Community 1.0 | 64 GB (4× V100-16GB / 2× V100-32GB) |
| VX-P6-Uncensored-VTQ-3.4bpw | 176,9B (MoE) | 128K f16 KV | GGUF VTQ / VoltaXceed | Qwen Community 1.0 | 64 GB (flagship) |
| VX-P6-Uncensored-VTQ-5.1bpw | 176,9B (MoE) | no disponible | GGUF VTQ / VoltaXceed | Qwen Community 1.0 | 96 GB (6× V100-16GB / 3× V100-32GB) |
| VX-P6-Uncensored-Q8_0 (referencia) | 176,9B (MoE) | no disponible | GGUF Q8_0 | Qwen Community 1.0 | Multi-node / offload a RAM |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 176,9B (MoE) | no disponible | GGUF IQ4XS/IQ4NL / llama.cpp estándar | Qwen Community 1.0 | no disponible |

La comparativa se limita a las tiers del mismo autor y modelo base, ya que no se proporcionan datos de modelos de otros desarrolladores en la misma categoría. La diferencia clave entre tiers es el bpw (2,38 a 8,50), el SQNR de la receta MoE (10,22 a 28,37 dB) y la VRAM recomendada (48 a 96 GB).

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor VTQ (64..69) solo los decodifica VoltaXceed. El `llama.cpp` estándar no los soporta; para ese ecosistema hay que usar la tier `VX-P6-Uncensored-T4-IQ4XS-IQ4NL`.
- Hardware exclusivo: requiere GPUs NVIDIA Volta (`sm_70`). No hay soporte documentado para Ampere, Hopper, Ada ni consumer RTX.
- RAM del host: además de los 64 GB de VRAM, se necesitan 28,80 GB de RAM para el PLE en IQ4_NL; no debe subestimarse este requisito en servidores.
- Modelo "uncensored": el checkpoint base elimina filtros de contenido; no se documenta el método de ablación ni se evalúan riesgos de sesgo, toxicidad o contenido dañino. No es adecuado para producción orientada al público sin moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni benchmarks del modelo base en la información disponible.
- Idiomas: solo se declaran en, ko y zh; el rendimiento en castellano no está verificado.
- Licencia: Qwen Community License 1.0 (etiquetada como "other" en el Hub). Las restricciones concretas de uso comercial no se detallan en la información proporcionada; debe revisarse el archivo LICENSE del repo.
- Contexto: la longitud de contexto de esta tier no está especificada; solo la tier 3.4bpw menciona 128K con KV en f16.
- Madurez: el repo se creó y actualizó el mismo día (2026-12-14), con 263 descargas y 0 likes; no hay evidencia de validación comunitaria extensa.
- Métricas de calidad: solo se publica SQNR de la cuantización (12,81/16,17 dB), no evaluaciones de calidad de generación (perplejidad, benchmarks de tareas).

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-2.8bpw
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF Uncensored (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible con llama.cpp estándar: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-2.2bpw
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.4bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.7bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-5.1bpw
- Referencia Q8_0: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter auxiliar vx-p6-ko-dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar vx-p6-ko-dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Repositorio VTQ (formato y codec): https://github.com/wjsghk7664/VTQ
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
