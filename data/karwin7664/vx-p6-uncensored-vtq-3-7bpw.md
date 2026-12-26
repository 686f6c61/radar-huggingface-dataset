# karwin7664/VX-P6-Uncensored-VTQ-3.7bpw

## Resumen

VX-P6-Uncensored-VTQ-3.7bpw es una cuantificación GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen3.8-Flash-Next-Uncensored, una variante sin censura del modelo base Qwen/Qwen3.8-Flash-Next. Lo publica el usuario karwin7664 en Hugging Face y está diseñado específicamente para GPUs NVIDIA Volta (sm_70, como la Tesla V100 y la Titan V) mediante el motor de inferencia VoltaXceed. El modelo tiene 176.943.899.520 parámetros totales (metadatos del Hub) y una arquitectura MoE de 48 capas.

La cuantización se realiza sin calibración (zero-imatrix) y no requiere ficheros imatrix: el núcleo para GPU ocupa 60,08 GB a 3,82 bpw y el componente PLE (embedding de una capa) de 28,80 GB se mantiene en RAM en formato IQ4_NL. La build incluye un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa y un vocabulario de borrador de 64K. El repo completo pesa 90,8 GB.

Es relevante porque propone un formato de cuantización vectorial/lattice pensado para acelerar la inferencia en hardware Volta mediante instrucciones HMMA nativas (mma.sync.aligned.m8n8k4), algo que las builds estándar de llama.cpp no soportan. Está etiquetado como uncensored, con descargas muy limitadas (410 descargas, 0 likes) y actualizado el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (48 capas), familia qwen4exp |
| Parametros totales | 176.943.899.520 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información disponible |
| Tipos de cuantizacion | GGUF v3 VTQ 1.0 (VTQ_T3P5 en gate/up y down de expertos MoE, Q8_0 en proyecciones densas, BF16 en router, IQ4_NL para PLE en RAM), 3,82 bpw |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (fichero LICENSE en el repo) |
| Formato de pesos | GGUF v3 con tipos VTQ_T2..VTQ_T5 (64..69) y mtp.vxd (drafter) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next (familia qwen4exp), sobre el que actúa orcarouter/Qwen3.8-Flash-Next-Uncensored. La versión VX-P6 es una cuantización de mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF que aplica el recetario VTQ 1.0 sin calibrar: VTQ_T3P5 en las proyecciones gate/up y down de los expertos enrutados MoE (SQNR medido de 18,93 dB en ambas), Q8_0 sin pérdida en las proyecciones densas y BF16 en el router. El PLE de una capa se mantiene en ram en IQ4_NL (28,80 GB).

La innovación técnica destacada es la disposición de bloques GGUF de 128 elementos reordenables por fila (Layer 1), que mediante un memcpy en tiempo de carga se transforman en super-tiles Volta mma.sync.aligned.m8n8k4 (Layer 2). Según la model card, esto elimina el staging en memoria compartida (0 B SMEM), las barreras de warp, IMUL de 32 bits y los planos residuales xsum. Incluye decodificación especulativa con drafter mtp.vxd universal y compatibilidad con drafters auxiliares karwin7664/vx-p6-ko-dmtp y karwin7664/vx-p6-ko-dflash2-gen3. No se detallan datos de entrenamiento, tokens ni proceso de ajuste (RLHF/DPO) en la información disponible; la parte "uncensored" procede del modelo base intermedio orcarouter.

## Capacidades

- Generación de texto y conversación multi-turno, etiquetada por el pipeline como text-generation y conversational.
- Uso como modelo MoE, con expertos enrutados cuantizados en VTQ_T3P5.
- Decodificación especulativa con drafter mtp.vxd incluido y horizonte de vocabulario draft de 64K.
- Soporte de idiomas en, ko y zh según los metadatos.
- Compatibilidad de ejecución con CUDAXceed, VoltaXceed (target primario), TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed, con ejecución nativa o portable CUDA según src/arch/execution_tier.h.
- Razonamiento, tool calling, matemáticas o visión: no disponible en la información disponible.

## Casos de uso

- Inferencia en clústeres de Tesla V100 (4–5× V100-16GB o 3× V100-32GB): es el escenario para el que está optimizado, con bloques HMMA nativos que aprovechan los Tensor Cores Volta sm_70.
- Servicio on-premise con Ubuntu + VoltaXceed: despliegue de un modelo uncensored de 176.943.899.520 parámetros en hardware legacy sin necesidad de A100/H100.
- Evaluación de decodificación especulativa: uso de mtp.vxd y del vocabulario draft de 64K para medir el factor de aceleración en generación de texto largo con VoltaXceed.
- Comprobación de calidad de cuantizaciones VTQ: comparar el tier VTQ 3.82 bpw con otros tiers de la ladder (T2..T5) y con la build IQ4XS/IQ4NL compatible con llama.cpp.
- Generación de texto en inglés, coreano y chino: uso de las capacidades multilingües declaradas en los metadatos.
- Experimentación con fine-tunes uncensored: la cadena base (Qwen3.8-Flash-Next → Uncensored → GGUF → VTQ) permite adaptar el modelo base a variantes sin restricciones y empaquetarlas en GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí reporta SQNR de la cuantización: 18,93 dB en gate/up y 18,93 dB en down de los expertos MoE.

| Metric | Valor |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| SQNR MoE gate/up | 18,93 dB |
| SQNR MoE down | 18,93 dB |

## Requisitos de hardware

- VRAM estimada: 60,08 GB (núcleo de GPU en shards VTQ a 3,82 bpw) más 28,80 GB de host RAM para el PLE en IQ4_NL.
- GPU objetivo: 64–80 GB de VRAM o combinación de varias tarjetas; la card recomienda 4–5× V100-16GB o 3× V100-32GB.
- GPU recomendadas: Tesla V100 y Titan V (sm_70, target primario VoltaXceed); soporte compatible en Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark) mediante CUDAXceed y sus forks.
- No cabe en una GPU de consumo de un solo slot tipo RTX 4090 (24 GB) en este formato 3,82 bpw; la build comparable para llama.cpp estándar es karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Motor de despliegue: VoltaXceed o CUDAXceed (llama.cpp estándar no soporta los tipos VTQ_T2..VTQ_T5, IDs 64..69). Herramienta de cuantización: wjsghk7664/VTQ.
- Latencia y throughput: no disponible en la información disponible.

## Comparativa con modelos similares

| Modelo | Formato / bpw | Núcleo GPU | Host RAM | Motor | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-3.7bpw (este) | GGUF v3 VTQ 1.0, 3,82 bpw | 60,08 GB | 28,80 GB (IQ4_NL) | VoltaXceed / CUDAXceed | qwen-community-license-1.0 | en, ko, zh |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | GGUF IQ4XS/IQ4NL | no disponible | no disponible | llama.cpp estándar | no disponible | no disponible |
| Qwen/Qwen3.8-Flash-Next (base) | BF16/FP16 original | no disponible (pesos completos ~177B) | no disponible | no disponible | Qwen community license 1.0 | en, ko, zh |
| Otros tiers de la ladder VTQ T2..T5 | GGUF v3 VTQ | no disponible | no disponible | VoltaXceed | no disponible | no disponible |

## Limitaciones y advertencias

- Es una build "uncensored": hereda el comportamiento sin restricciones del modelo base intermedio orcarouter/Qwen3.8-Flash-Next-Uncensored y puede generar contenido ofensivo o inapropiado; se recomienda moderación externa en producción.
- Riesgo de alucinación típico de modelos de lenguaje de gran escala; no hay benchmarks publicados que permitan estimar su tasa de aciertos.
- Requiere una GPU de 64–80 GB de VRAM o varias tarjetas, más 28,80 GB de RAM de host; el despliegue en V100 tiene coste energético y de infraestructura elevado.
- Incompatible con llama.cpp upstream: los tipos VTQ_T2..VTQ_T5 (64..69) solo los decodifica VoltaXceed; sin esa build no puede ejecutarse.
- Licencia qwen-community-license-1.0 con términos comunitarios; no se puede asumir uso comercial irrestricto sin leer el fichero LICENSE del repo.
- Idiomas soportados limitados a en, ko y zh; no consta soporte explícito de español.
- Descargas muy bajas (410) y 0 likes: sin validación comunitaria significativa ni resultados de benchmarks independientes.
- No se dispone de información sobre parámetros activos, contexto máximo ni datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo intermedio uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de origen: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Build compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
