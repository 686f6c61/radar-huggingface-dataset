# Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF es una cuantización GGUF en Q4_K del modelo Qwen4-35B-A3B-Uncensored, una variante sin censura del modelo base Qwen/Qwen4-35B-A3B de Alibaba. El modelo emplea una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, lo que reduce el coste computacional por inferencia. La cuantización la ha realizado el usuario Beer-Gut-Boomer con un enfoque muy específico: optimizar la ejecución en GPUs NVIDIA Pascal GP102 (sm_61), como la Quadro P6000, Tesla P40 y GTX 1080 Ti, que carecen de Tensor Cores y de soporte nativo para FP16/BF16.

La relevancia de esta cuantización radica en que evita cuantizaciones no lineales como IQ4_XS o bitwidths impares (Q3_K, Q5_K) que provocan paradas de pipeline en GP102, manteniendo los tensores críticos (atención, Gated DeltaNet, expertos compartidos, LM head) en Q8_0 para preservar la precisión. El resultado es un modelo que cabe en configuraciones duales de GTX 1080 Ti (11 GB cada una) con contexto de 32K, incluyendo un drafter especulativo DFlash2 y un proyector de visión multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con Gated DeltaNet, transformer híbrido |
| Parametros totales | 35B (denominación del modelo base; recuento sin verificar) |
| Parametros activos | ~3B (denominación A3B; recuento sin verificar) |
| Longitud de contexto | 32K (configuración verificada en 2× GTX 1080 Ti); 131K en 2× Quadro P6000/Tesla P40 |
| Tipos de cuantizacion | Q4_K (expertos enrutados MoE), Q8_0 (atención, SSM, expertos compartidos, LM head), F32 (normas, routers, escalas); 6.17 BPW promedio |
| Idiomas soportados | No disponibles (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards principales + drafter DFlash2 Q8_0 + proyector de visión F16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. La arquitectura incorpora Gated DeltaNet en el tronco SSM (state space model), atención estándar en capas específicas y expertos compartidos además de los expertos enrutados. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La cuantización específica para Pascal GP102 realizada por Beer-Gut-Boomer aplica un audit de 912/912 tensores: 123 tensores MoE enrutados (ffn_gate, ffn_up, ffn_down) en Q4_K con bloques de 144 bytes alineados a la línea de caché de 128 bytes de GP102; 431 tensores críticos en Q8_0; y 358 tensores en F32. No hay tensores BF16, FP16, IQ* ni bitwidths impares. El paquete incluye un drafter especulativo DFlash2 de 5 capas en Q8_0 (K=7) y un proyector de visión multimodal mmproj en F16 con projection_dim=2048.

## Capacidades

- Generación de texto y razonamiento matemático (AIME 2024: 9/10 según el autor).
- Capacidades de visión multimodal mediante el proyector mmproj incluido (qwen3vl_merger).
- Soporte de decodificación especulativa con el drafter DFlash2 (K=7).
- Ejecución en GPUs Pascal GP102 (sm_61) sin Tensor Cores, con instrucciones __dp4a INT8.
- Compatibilidad con CPU Intel Ivy Bridge (AVX1+F16C) para el motor sFNX.
- Modo conversacional (tag conversational).
- Variante "Uncensored": el autor indica que se ha eliminado la censura del modelo base.
- Soporte de agentes y harness multi-paso según la guía referenciada (AGENT_HARNESS_AND_VISION_GUIDE.md).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Inferencia en hardware legacy Pascal: el modelo está diseñado para ejecutarse en Quadro P6000, Tesla P40 y GTX 1080 Ti, GPUs sin Tensor Cores que de otro modo no podrían cargar modelos de 35B. La cuantización Q4_K con Q8_0 en tensores críticos permite 32K de contexto en 2× GTX 1080 Ti.
- Razonamiento matemático en local: el autor reporta 90% en AIME 2024 (N=10), lo que lo hace adecuado para tareas de matemáticas de competición ejecutadas en estaciones de trabajo sin GPUs modernas.
- Procesamiento multimodal con visión: el proyector mmproj F16 permite análisis de imágenes; en 2× GTX 1080 Ti la codificación de imagen tarda 217-431 ms en GPU (512²) o 3,65-4,27 s en CPU.
- Despliegue en configuraciones multi-GPU de bajo coste: con FNX_ARENA y ExpertCache dinámico, el modelo cabe en 2× GTX 1080 Ti con ~2,5 GiB de margen por tarjeta, útil para laboratorios con hardware de segunda mano.
- Generación de código y agentes: el soporte de tool calling y harness de agentes permite integrarlo en pipelines de automatización, aunque la model card no detalla benchmarks de código.
- Investigación sobre cuantización para arquitecturas sin Tensor Cores: el audit de 912 tensores y la comparativa Q4_K vs Q8_0 sirven como referencia para estudiar el impacto de la cuantización en GP102.
- Escenarios sin censura: la variante Uncensored está orientada a aplicaciones donde se requiere menor filtrado de contenido, con las implicaciones legales y éticas que ello conlleva.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Resultado | Notas |
|---|---|---|
| AIME 2024 (N=10) | 90,0% (9/10) | Accuracy; verified: false |
| Latencia de codificación de imagen (512², GPU) | 217-431 ms | 2× GTX 1080 Ti, GPU Vision |
| Latencia de codificación de imagen (1344×756, GPU) | 2.292 ms | 2× GTX 1080 Ti, GPU Vision |
| Latencia de codificación de imagen (512², CPU) | 3,65-4,27 s | 2× GTX 1080 Ti, CPU Vision |
| Latencia de codificación de imagen (1344×756, CPU) | 22,3 s | 2× GTX 1080 Ti, CPU Vision |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,75 GiB de pesos en GPU (10,11 GiB por tarjeta en configuración dual), con 20,77 GiB de embeddings residentes en RAM del host (FNX_NGRAM=ram).
- 2× Quadro P6000 (48 GB) o 2× Tesla P40 (48 GB): ~13,0 GiB por tarjeta, 100% VRAM, contexto 131K + DFlash2, con +15,0 GiB liberados.
- 2× GTX 1080 Ti (11 GB): 8.704/8.702 MiB por tarjeta con FNX_ARENA=1 y ExpertCache dinámico, ~2,5 GiB de margen por tarjeta, contexto 32K + DFlash2.
- 4× GTX 1080 Ti (44 GB) u 8× GP102: configurable con FNX_NCARD=4 u 8.
- CPU: Intel Xeon E5 v2 (Ivy Bridge, 2013) o superior, sin instrucciones AVX2/FMA3/BMI2/AVX-512.
- RAM del sistema: >= 32 GB recomendado, >= 64 GB ideal, o FNX_NGRAM=disk sobre NVMe.
- Motor de despliegue: sFNX (multi-GPU, derivado de johnfink8/sfnx); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Visión: CPU Vision (0 MiB VRAM, ~1,15 GiB RAM) o GPU Vision (1.238 MiB en GPU 0 vía cuBLAS SGEMM, con fallback automático a CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF | 35B totales / ~3B activos (sin verificar) | 32K-131K según configuración | Apache 2.0 | Hugging Face (1.200 descargas) |
| Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF | 35B totales / ~3B activos (sin verificar) | No disponible | Apache 2.0 | Hugging Face (sibling del mismo autor) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (sin verificar) | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada, salvo que la versión Q4_K reporta AIME 2024 de 90% (9/10) coincidiendo con la versión Q8_0 pura según el autor.

## Limitaciones y advertencias

- La variante "Uncensored" elimina filtros de seguridad del modelo base; el uso en producción conlleva riesgos legales y éticos según la jurisdicción y el caso de uso.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- El resultado de AIME 2024 (90%) está marcado como no verificado (verified: false) y con N=10, una muestra muy pequeña.
- El recuento de parámetros (35B totales, 3B activos) no está verificado según la propia información de Hugging Face.
- La cuantización Q4_K en expertos enrutados puede degradar la calidad respecto a Q8_0 puro en tareas distintas a las evaluadas.
- El modelo está optimizado para GP102 (sm_61); en GPUs con Tensor Cores puede no aprovechar las unidades HMMA.
- El motor sFNX es un proyecto derivado de terceros (johnfink8/sfnx); no se garantiza mantenimiento ni soporte.
- Los idiomas soportados no están documentados en la model card.
- La latencia de visión en CPU (22,3 s para 1344×756) es elevada para aplicaciones interactivas.
- El repositorio ocupa 44,8 GB; la descarga y el almacenamiento requieren planificación.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sibling Q8_0: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF
- Motor de inferencia (GitHub): https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Guía de visión y agentes: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race/blob/main/docs/AGENT_HARNESS_AND_VISION_GUIDE.md
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor sFNX original: https://github.com/johnfink8/sfnx
