# karwin7664/VX-P6-Uncensored-VTQ-4.2bpw

## Resumen

VX-P6-Uncensored-VTQ-4.2bpw es una cuantización GGUF de tipo VTQ 1.0, sin calibración (zero-imatrix), del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored). Lo publica el usuario karwin7664 (ecosistema Xceed) y está diseñado específicamente para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el motor VoltaXceed, con compatibilidad adicional declarada para arquitecturas Turing, Ampere, Ada Lovelace y Blackwell a través de los forks de CUDAXceed.

El modelo base es un transformer MoE de 48 capas con 176.943.899.520 parámetros totales según los metadatos del Hub. El build ocupa 98,3 GB en el repositorio, distribuidos en 67,63 GB de shards de núcleo GPU a 4,30 bpw y 28,80 GB de PLE (embeddings posicionales/por capa) en IQ4_NL residentes en RAM, más un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa.

Su relevancia radica en dos factores: permite ejecutar un modelo MoE de casi 177.000 millones de parámetros en hardware Volta de 80 GB de VRAM total (5× V100-16GB o 3× V100-32GB) con kernels HMMA nativos, y ofrece una variante sin filtros de contenido para casos de uso que requieren menor rechazo. No obstante, depende de un motor de inferencia propio (VoltaXceed) y no es compatible con llama.cpp estándar, lo que limita su adopción fuera del ecosistema Xceed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp), 48 capas |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T4 en expertos MoE gate/up y down, Q8_0 sin pérdida en proyecciones densas, BF16 en router, IQ4_NL en PLE, 4,30 bpw efectivos) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF v3 (tipos de tensor nativos VTQ_T2..VTQ_T5, ids 64..69) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de 48 capas identificado en la model card como "qwen4exp", derivado de Qwen/Qwen3.8-Flash-Next y pasado por una fase de "uncensoring" en orcarouter/Qwen3.8-Flash-Next-Uncensored. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de este build está en la cuantización y el runtime. VTQ 1.0 es un cuantizador vectorial/lattice sin calibración que asigna VTQ_T4 a los expertos MoE enrutados (gate/up y down), con un SQNR medido de 22,31 dB en ambas proyecciones, Q8_0 sin pérdida a las proyecciones densas y BF16 al router. Los bloques GGUF de 128 elementos se reordenan en tiempo de carga mediante memcpy O(1) a super-tiles Volta mma.sync.aligned.m8n8k4 de dimensión [M=8 × K=128], lo que elimina el staging en memoria compartida (0 B SMEM), las barreras de warp, las multiplicaciones IMUL de 32 bits y los planos residuales xsum. El paquete incluye además un drafter mtp.vxd universal (1,89 GB) con vocabulario de borrador de 64K para decodificación especulativa, y es compatible con drafters auxiliares "4+1" publicados por el mismo autor.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.8-Flash-Next, sin datos cuantitativos publicados en la información disponible.
- Generación de código: no se documentan benchmarks ni capacidades específicas en la model card.
- Sin censura: variante "uncensored" derivada de orcarouter/Qwen3.8-Flash-Next-Uncensored, orientada a reducir rechazos de contenido.
- Decodificación especulativa: soporte nativo mediante mtp.vxd y drafters auxiliares (vx-p6-ko-dmtp, vx-p6-ko-dflash2-gen3).
- Multilingüe: inglés, coreano y chino según los metadatos del Hub.
- Compatibilidad con endpoints: etiqueta endpoints_compatible en el Hub.
- Tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de un MoE de ~177.000 millones de parámetros en clústeres Volta existentes: el build está optimizado para 5× V100-16GB o 3× V100-32GB con 28,80 GB de RAM de host para el PLE, lo que permite reutilizar hardware V100 ya amortizado en lugar de migrar a Ampere o Hopper.
- Investigación sobre cuantización lattice: VTQ 1.0 sin imatrix permite reproducir el pipeline de cuantización (repositorio wjsghk7664/VTQ) y comparar SQNR (22,31 dB en expertos) frente a métodos como IQ4_XS o IQ4_NL.
- Evaluación de decodificación especulativa: el mtp.vxd incluido y los drafters auxiliares permiten medir aceleraciones de decodificación en VoltaXceed con vocabulario de borrador de 64K.
- Generación de texto multilingüe en inglés, coreano y chino: adecuado para aplicaciones conversacionales en esos tres idiomas, aunque sin datos de calidad publicados.
- Contenido con menor filtrado: casos donde los rechazos del modelo base son un problema (ficción, guiones, roleplay), asumiendo los riesgos de la variante uncensored.
- Benchmarking de kernels HMMA en sm_70: el diseño de super-tiles sin SMEM ni barreras de warp sirve como referencia para estudiar el rendimiento de mma.sync.aligned.m8n8k4 en V100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de cuantización: SQNR de 22,31 dB en gate/up y 22,31 dB en down para los expertos MoE con VTQ_T4, y residual exacto 0.0f en el centro de los bloques Direct-HMMA (0x6000).

## Requisitos de hardware

- VRAM estimada: 80 GB en GPU (5× V100-16GB o 3× V100-32GB) más 28,80 GB de RAM de host para el PLE en IQ4_NL.
- GPU recomendadas: Tesla V100 (16GB o 32GB) y Titan V como objetivo principal (sm_70, VoltaXceed); compatibilidad declarada con Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark) mediante los forks correspondientes de CUDAXceed.
- GPU de consumo: no cabe en una única GPU de consumo; requiere configuración multi-GPU de 80 GB totales más el PLE en RAM.
- Opciones de despliegue: VoltaXceed o CUDAXceed (hub unificado); llama.cpp estándar NO soporta los tipos de tensor VTQ (ids 64..69). Para una alternativa compatible con llama.cpp, el autor remite a karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL. No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-4.2bpw | 176.943.899.520 | no disponible | VTQ 1.0, 4,30 bpw | qwen-community-license-1.0 | VoltaXceed / CUDAXceed |
| karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | no disponible | IQ4_XS / IQ4_NL | no disponible | llama.cpp estándar |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | pesos originales | no disponible | no disponible |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF estándar (mradermacher) | no disponible | llama.cpp |

Los tres modelos de la tabla son modelos base o cuantizaciones alternativas del mismo Qwen3.8-Flash-Next-Uncensored; no se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Dependencia de motor: los tipos de tensor VTQ_T2..VTQ_T5 (ids 64..69) solo los decodifica VoltaXceed/CUDAXceed; llama.cpp estándar no los soporta.
- Hardware: el objetivo nativo es Volta (sm_70); en otras arquitecturas se ejecuta a través de forks "Compatible", cuyo rendimiento real no se documenta.
- Memoria: requiere 80 GB de VRAM en GPU más 28,80 GB de RAM de host; no es viable en una sola GPU de consumo.
- Licencia: qwen-community-license-1.0 (etiquetada como "other"), con términos comunitarios que deben revisarse antes de uso comercial.
- Variante uncensored: al eliminar filtros de contenido aumenta el riesgo de generar material dañino, sesgado o inexacto; no se han publicado evaluaciones de seguridad.
- Idiomas: solo inglés, coreano y chino; no se declara soporte de español.
- Sesgos y alucinación: no hay información publicada sobre sesgos ni tasas de alucinación del modelo base ni de la variante uncensored.
- Datos incompletos: no se publican parámetros activos, longitud de contexto, benchmarks ni latencia, lo que impide evaluar su calidad frente a alternativas.
- Repositorio de 98,3 GB: la descarga y el despliegue exigen almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
