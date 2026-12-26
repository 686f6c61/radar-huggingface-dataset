# karwin7664/VX-P6-Uncensored-VTQ-4.5bpw

## Resumen

VX-P6-Uncensored-VTQ-4.5bpw es una cuantización GGUF de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen3.8-Flash-Next en su variante sin censura, publicada por el usuario karwin7664. El modelo base es Qwen/Qwen3.8-Flash-Next (arquitectura MoE, 48 capas, aproximadamente 176.900 millones de parámetros totales según los metadatos del Hub) y esta versión ha sido derivada de orcarouter/Qwen3.8-Flash-Next-Uncensored y mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF.

La cuantización utiliza una receta VTQ 1.0 sin calibración (zero-imatrix), con expertos MoE comprimidos en tipos VTQ_T4 (gate/up) y VTQ_T5 (down) con SQNR medidos de 22,31 y 28,37 dB respectivamente, proyecciones densas en Q8_0 sin pérdida y router en BF16. Se distribuye en 72,66 GB de shards de núcleo en GPU a 4,62 bpw más 28,80 GB de PLE (embeddings posicionales ligados) en RAM en formato IQ4_NL, con un tamaño total de repositorio de 103,4 GB.

Es relevante porque está diseñado específicamente para sacar partido a las Tensor Cores de NVIDIA Volta (Tesla V100 y Titan V, sm_70) mediante una arquitectura Direct-HMMA que evita el staging en memoria compartida. Incluye además un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa y es compatible con motores de inferencia de la suite CUDAXceed/VoltaXceed, aunque no con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 48 capas, derivada de Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ_T4 (gate/up de MoE), VTQ_T5 (down de MoE), Q8_0 (proyecciones densas, lossless), BF16 (router), IQ4_NL (PLE en RAM); 4,62 bpw en núcleo GPU |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF v3 (shards de 72,66 GB en GPU + 28,80 GB PLE en RAM); drafter mtp.vxd de 1,89 GB |
| Tamano del repositorio | 103,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 48 capas, heredada de Qwen3.8-Flash-Next. La versión distribuida es una cuantización vectorial/lattice (VTQ 1.0) sin calibración y sin matriz de importancia, aplicada por el autor karwin7664 sobre el checkpoint sin censura de orcarouter. Los expertos enrutados emplean dos tipos de tensor diferenciados (VTQ_T4 para las matrices gate/up y VTQ_T5 para las matrices down), mientras que las proyecciones densas permanecen en Q8_0 sin pérdida y el router en BF16.

La innovación técnica principal es la arquitectura Direct-HMMA para Volta (sm_70): los bloques GGUF de 128 elementos (Layer 1) se reordenan en tiempo de carga mediante memcpy O(1) a super-tiles Quadpair de 8x128 en formato mma.sync.aligned.m8n8k4 (Layer 2), eliminando el staging en memoria compartida (0 B SMEM), barreras de warp y la multiplicación 32-bit IMUL. El plano residual de precisión es exacto (0x6000) con residuo central 0,0f. Se acompaña de un drafter universal mtp.vxd y un vocabulario de borrador de 64K tokens para decodificación especulativa.

No hay información sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni proceso de desafinado (uncensoring) del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino (tags: conversational, text-generation).
- Razonamiento multi-turno mediante arquitectura MoE con 48 capas.
- Capacidad de decodificación especulativa mediante el drafter mtp.vxd incluido (64K-Vocab) y compatibilidad con drafters auxiliares vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3.
- Modo sin censura (variante orcarouter Uncensored), orientado a reducir rechazos de contenido.
- Soporte para endpoints compatibles (tag: endpoints_compatible).
- Compatibilidad nativa con Tensor Cores Volta mediante Direct-HMMA (sin staging SMEM).
- Rendimiento optimizado para GPUs Volta (V100 / Titan V) a través de VoltaXceed.
- Capacidades de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- **Inferencia de modelos MoE en hardware Volta**: el modelo está diseñado explícitamente para ejecutarse con Direct-HMMA en Tesla V100 (16/32 GB) y Titan V (sm_70), por lo que permite desplegar un MoE de ~177.000 millones de parámetros en 5-6 V100-16GB o 3 V100-32GB sin necesidad de GPUs Hopper o Ampere.
- **Investigación en cuantización de lattice/vectorial**: sirve como referencia práctica para evaluar la receta VTQ 1.0 sin imatrix, con SQNR medibles (22,31 dB en gate/up y 28,37 dB en down) frente a cuantizaciones GGUF convencionales como IQ4_XS o IQ4_NL.
- **Generación de código y texto en inglés/coreano/chino**: los tres idiomas soportados (en, ko, zh) cubren escenarios de atención al cliente multilingüe o generación de documentación técnica en mercados asiáticos.
- **Decodificación especulativa con depuradores auxiliares**: el drafter mtp.vxd y los drafters vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3 permiten medir latencias y tasas de aceptación con decodificación especulativa en VoltaXceed.
- **Generación sin censura para investigación de seguridad**: la variante Uncensored permite estudiar comportamiento de modelos sin rechazos sistemáticos, útil en experimentos de red-teaming o análisis de sesgos.
- **Despliegue en infraestructura legada de centro de datos**: el bajo bpw (4,62) y el uso de PLE en RAM (28,80 GB) permiten aprovechar clústeres V100 existentes que no pueden ejecutar modelos de 177B en BF16.
- **Servicios de chat conversacional offline**: los tags conversational y endpoints_compatible sugieren uso como backend de chat con ventana de contexto no especificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona únicamente métricas de calidad de cuantización (SQNR de 22,31 dB para gate/up y 28,37 dB para down, y 4,62 bpw en el núcleo GPU) sin comparaciones con MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- **VRAM estimada**: 72,66 GB de shards de núcleo en GPU + 28,80 GB de PLE en RAM host. El autor recomienda oficialmente 80-96 GB de VRAM (por ejemplo, 5-6× V100-16GB o 3× V100-32GB) más 28,80 GB de RAM del sistema.
- **GPU recomendadas**: Volta nativa (Tesla V100 16/32 GB, Titan V) por ser el objetivo sm_70; también compatible con Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark) mediante los forks de CUDAXceed.
- **¿Cabe en GPU de consumo?** No directamente: 72,66 GB de núcleo GPU excede una RTX 4090 (24 GB) y una RTX 5090. Sí sería posible en configuraciones multi-GPU de consumo (p. ej., 4× RTX 4090 = 96 GB), aunque el autor no lo indica explícitamente.
- **Opciones de despliegue**: VoltaXceed (primario para sm_70), CUDAXceed (hub unificado para sm_61..sm_121a), y forks por arquitectura (TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed). llama.cpp estándar NO soporta los tipos VTQ_T2..VTQ_T5 (64..69). Para una alternativa compatible con llama.cpp, el autor remite a karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- **Latencia y throughput**: no disponible. El autor menciona decodificación especulativa con mtp.vxd de 64K-vocab, pero no se publican cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-4.5bpw (este) | ~176,9 B (MoE, 48 capas) | no disponible | GGUF VTQ (4,62 bpw) | qwen-community-license-1.0 | HF, requiere CUDAXceed/VoltaXceed |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | safetensors (BF16/FP16) | Qwen community license | HF (modelo base original) |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | HF |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF estándar | no disponible | HF |
| karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL | ~176,9 B (MoE) | no disponible | GGUF estándar (compatible llama.cpp) | qwen-community-license-1.0 | HF |

Los modelos comparables comparten la misma base Qwen3.8-Flash-Next y difieren en formato de cuantización, motor compatible (llama.cpp frente a CUDAXceed) y nivel de censura. La información disponible no incluye cifras de rendimiento comparado (benchmarks, throughput) para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- **Compatibilidad de motor restringida**: los tipos de tensor VTQ (64..69) no son compatibles con llama.cpp estándar ni con la mayoría de herramientas GGUF convencionales. Es necesario usar CUDAXceed o un fork de arquitectura específico (por ejemplo, VoltaXceed en V100).
- **Requisitos de memoria elevados**: 72,66 GB de núcleo GPU más 28,80 GB de PLE en RAM host. No cabe en GPUs de consumo de una sola tarjeta.
- **Censura ausente**: la variante "Uncensored" reduce filtros de contenido; puede producir outputs inseguros, sesgados o inapropiados en producción. No es apta para aplicaciones sin moderación posterior.
- **Riesgo de alucinación**: no se han publicado benchmarks de fidelidad ni evaluaciones de tasas de alucinación; el formato de cuantización de lattice reduce la calidad con respecto al checkpoint original (SQNR de 22,31 dB en gate/up indica pérdida no trivial).
- **Cobertura lingüística limitada**: solo en, ko y zh; no hay soporte anunciado de español ni de otros idiomas.
- **Contexto no especificado**: la model card no declara la longitud de contexto máxima del modelo base ni de esta cuantización.
- **Licencia**: qwen-community-license-1.0; conforme a la etiqueta "license: other", no es una licencia permisiva estándar. Hay que revisar el archivo LICENSE antes de uso comercial.
- **Procedencia y mantenimiento**: el cuantizador es un usuario particular (karwin7664) sobre los checkpoints de otros usuarios (orcarouter, mradermacher), no un lanzamiento oficial de Qwen. No hay garantías de soporte ni mantenimiento continuado; el repositorio tiene 0 likes y 523 descargas en la fecha de consulta.
- **Arquitectura Direct-HMMA específica de Volta**: aunque hay forks para Turing/Ampere/Ada/Blackwell, la optimización principal (0 SMEM, sin IMUL 32-bit) está orientada a sm_70 y el rendimiento real en otras arquitecturas no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork sm_70): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador y setup GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (antes Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
