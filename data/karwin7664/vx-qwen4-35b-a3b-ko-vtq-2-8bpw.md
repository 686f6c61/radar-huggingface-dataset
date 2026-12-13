# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw es una cuantización GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 bajo el formato propietario VTQ 1.0 (Volta Tensor-Core Lattice Quantization). El objetivo del autor es doble: reducir el peso del modelo a un núcleo de 15,14 GB (3,34 bpw efectivos) y hacerlo ejecutable de forma nativa en GPUs NVIDIA Volta (sm_70), es decir, Tesla V100 y Titan V, mediante el motor VoltaXceed. Incorpora además una adaptación al coreano (KO-LoRA m=0.15) sobre las proyecciones densas y un drafter MTP oficial embebido para decodificación especulativa.

El modelo base es un transformer de tipo Mixture-of-Experts con 40 capas troncales, dimensión oculta H=2048, 256 expertos enrutados de los que 8 están activos más 1 experto compartido, y d_ff=512. Los parámetros totales reales del repositorio safetensors ascienden a 56.376.690.560. La cuantización está pensada para despliegues con VRAM limitada: 1× V100-32GB o 2× V100-16GB, más 11,52 GB de RAM del host para el shard PLE en IQ4_NL.

La relevancia de esta ficha es que ilustra una tendencia de cuantización extrema orientada a hardware legacy: en lugar de asumir GPUs modernas, el autor diseña un layout de bloques de 128 elementos que se reordena en tiempo de carga mediante memcpy O(1) a super-tiles mma.sync.aligned.m8n8k4, sin staging en SMEM ni sincronización warp. Es un caso de ingeniería de kernels más que un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas troncales, H=2048, 256 expertos enrutados / 8 activos + 1 compartido, d_ff=512) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 8 expertos enrutados + 1 compartido (no se especifica el recuento exacto de parametros activos) |
| Longitud de contexto | no disponible (la tabla menciona 128K f16 KV para el tier 4.5bpw, pero no se confirma para este tier) |
| Tipos de cuantizacion | VTQ_T2P5 (gate/up), VTQ_T3 (down), Q8_0 (proyecciones densas), BF16 (routers), IQ4_NL (shard PLE) |
| Idiomas soportados | coreano (ko), ingles (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (tipos nativos VTQ_T2..VTQ_T5, IDs 64..69) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 40 capas troncales, dimensión oculta 2048, 256 expertos enrutados con 8 activos por token más un experto compartido, y dimensión de feed-forward de 512. Sobre esa base, esta cuantización aplica la receta VTQ 1.0 del autor: VTQ_T2P5 en las proyecciones gate y up, VTQ_T3 en las down, Q8_0 sin pérdida en las proyecciones densas (con la citada KO-LoRA m=0.15 integrada), BF16 en los routers y un shard PLE en IQ4_NL residente en RAM del host. El autor reporta SQNR de 12,81 dB en gate/up y 16,17 dB en down, equivalente a calidad Q3_K_M–Q4_0 con tamaño de clase Q2_K.

La innovación técnica principal es el layout de dos capas: bloques de disco GGUF de 128 elementos independientes por fila (capa 1, 100% sliceable en offload a 1 GPU, PP, TP+EP y VRAM asimétrica) que se reordenan en carga mediante memcpy O(1) a super-tiles Quadpair de 8×128 para mma.sync.aligned.m8n8k4 en Volta (capa 2), con 0 bytes de staging en SMEM, 0 __syncwarp, 0 IMUL y un residuo central exacto 0.0f de 0x6000 en HMMA directo. La cuantización es calibration-free (zero-imatrix). Incluye el drafter MTP oficial embebido (blk.40) del commit e45bb95 del 7 de diciembre de 2026, con vocabulario draft de 64K preservando hangul.

## Capacidades

- Generación de texto conversacional multi-turno en coreano, inglés y chino.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas adicionales en la información disponible).
- Decodificación especulativa con drafter MTP embebido y vocabulario draft de 64K.
- Soporte de drafter auxiliar externo (karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 o DFlash2-B16) en una V100 auxiliar.
- Guard de idioma (--lang-guard auto) que filtra fugas de tokens CJK no deseados: según el autor, 0/15 fugas, pasando prompts en chino/japonés y peticiones estructuradas JSON/GBNF sin alteración.
- Adaptación al coreano mediante KO-LoRA m=0.15, que según el autor reduce la probabilidad de fuga de tokens extranjeros 87,7× (de 1,9206% a 0,0219%).
- Servidor HTTP compatible con OpenAI y Ollama (./build-volta/vx serve).
- Modo de chat interactivo con greedy estricto sin pérdida (--temperature 0 --no-relax).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Despliegue en infraestructura Volta legacy: equipos con Tesla V100-32GB o 2× V100-16GB que de otro modo no podrían ejecutar un MoE de ~56B. El núcleo de 15,14 GB más 11,52 GB de RAM para el shard PLE encaja en esas configuraciones.
- Asistente conversacional en coreano: la KO-LoRA integrada y el guard de idioma reducen fugas de tokens extranjeros, lo que lo hace adecuado para atención al cliente o chat interno en coreano con prompts ocasionales en inglés o chino.
- Servicio HTTP compatible con OpenAI/Ollama: se puede levantar con ./build-volta/vx serve y conectar clientes existentes que hablen la API de OpenAI, útil para prototipado rápido sobre V100.
- Generación de código asistida en pipelines internos: al heredar el modelo base Qwen4, puede integrarse en flujos de autocompletado o revisión, aunque sin garantías de tool calling documentadas.
- Experimentación con decodificación especulativa: el drafter MTP embebido y el soporte de drafters auxiliares permiten medir ganancias de throughput (el autor reporta hasta 663,5 tok/s en el tier 5.1bpw sobre 2× V100-16GB con TP-2 y DFlash2-B16).
- Investigación en cuantización extrema: el formato VTQ y el layout de super-tiles son reproducibles vía el repositorio wjsghk7664/VTQ, lo que sirve para estudiar el compromiso entre bpw, SQNR y latencia en sm_70.
- Entornos con VRAM asimétrica: el layout sliceable permite repartir capas entre GPUs de distinta capacidad y hacer offload parcial a CPU, útil en clústeres heterogéneos de V100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor únicamente reporta métricas internas de cuantización y velocidad:

| Metrica | Valor reportado por el autor |
|---|---|
| SQNR gate/up (VTQ_T2P5) | 12,81 dB |
| SQNR down (VTQ_T3) | 16,17 dB |
| Throughput (tier 5.1bpw, 2× V100-16GB, TP-2 + DFlash2-B16) | hasta 663,5 tok/s |
| Ganancia vs FITQ-5.1bpw (tier 5.1bpw) | +10% a +31,7% |
| Consumo adicional ahorrado (tier 5.1bpw) | 20–25 W menos por tarjeta |
| Reduccion de fuga de tokens extranjeros (KO-LoRA) | 87,7× (1,9206% → 0,0219%) |
| Fugas CJK con --lang-guard auto | 0/15 |

## Requisitos de hardware

- VRAM estimada: núcleo de 15,14 GB en VRAM (3,34 bpw) más 11,52 GB de RAM del host para el shard PLE en IQ4_NL.
- GPU recomendadas: 1× Tesla V100-32GB o 2× Tesla V100-16GB. El autor indica que el formato requiere VoltaXceed y GPUs sm_70 (V100, Titan V).
- Cabe en GPU consumer: no disponible; el formato está orientado explícitamente a Volta sm_70, no a arquitecturas Ampere/Ada/Hopper.
- Opciones de despliegue: VoltaXceed (./build-volta/vx chat y ./build-volta/vx serve). No es compatible con llama.cpp estándar; para una referencia Q8_0 compatible con llama.cpp, el autor remite a karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0.
- Latencia y throughput: el autor reporta hasta 663,5 tok/s para el tier 5.1bpw en 2× V100-16GB con TP-2 y DFlash2-B16; no se proporcionan cifras específicas para este tier 2.8bpw.
- Espacio en disco: repositorio de 26,7 GB, dividido en al menos dos ficheros GGUF (00001-of-00002 y presumiblemente 00002-of-00002) con SHA256SUMS.txt para verificación de integridad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw (este) | 56,4B totales (MoE, 8+1 activos) | no disponible | VTQ 2.8bpw (nucleo 15,14 GB) | apache-2.0 | 1× V100-32GB / 2× V100-16GB |
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw | 56,4B totales (MoE) | no disponible | VTQ 5.1bpw (nucleo 24,53 GB) | apache-2.0 | 2× V100-16GB / 4× V100-16GB / 1× V100-32GB |
| VX-Qwen4-35B-A3B-KO-Q8_0 | 56,4B totales (MoE) | no disponible | Q8_0 (38,13 GB) | apache-2.0 | 4× V100-16GB / 2× V100-32GB |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (MoE) | no disponible | BF16 original | apache-2.0 | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Requiere el motor VoltaXceed y los tipos tensoriales nativos VTQ_T2..VTQ_T5 (IDs 64..69); no funciona con llama.cpp estándar ni con runtimes convencionales.
- Orientado exclusivamente a NVIDIA Volta (sm_70); no se garantiza funcionamiento en Ampere, Ada, Hopper ni en GPUs consumer.
- La cuantización a 2,8bpw (3,34 bpw efectivos) implica pérdida de calidad respecto al modelo base; el autor reporta SQNR de 12,81/16,17 dB, equivalente a Q3_K_M–Q4_0, lo que puede degradar tareas de razonamiento complejo o código.
- La adaptación al coreano (KO-LoRA m=0.15) está integrada en las proyecciones densas Q8_0; el comportamiento en otros idiomas distintos de ko/en/zh no está documentado y podría degradarse.
- El guard de idioma (--lang-guard auto) es una capa de post-procesado del motor, no del modelo; su eficacia fuera de los entornos probados (0/15 fugas CJK) no está verificada de forma independiente.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) publicados por el autor, por lo que la comparación con alternativas es limitada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 13 de diciembre de 2026) sin validación comunitaria.
- La licencia apache-2.0 se hereda del modelo base, pero conviene verificar las condiciones del modelo Qwen4-35B-A3B original antes de uso comercial.
- El shard PLE requiere 11,52 GB de RAM del host; en entornos con poca RAM el despliegue fallará aunque haya VRAM suficiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del formato VTQ: https://github.com/wjsghk7664/VTQ
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Referencia Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw
