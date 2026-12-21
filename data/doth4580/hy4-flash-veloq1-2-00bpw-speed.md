# doth4580/Hy4-flash-VeloQ1-2.00bpw-Speed

## Resumen
Hy4-flash-VeloQ1-2.00bpw-Speed es una cuantización post-entrenamiento de tipo híbrido del modelo multimodal tencent/Hy4-flash, publicada por el usuario doth4580 bajo el ecosistema VeloQ1 (`velo_quant` v1). El modelo base es un transformer MoE multimodal (image-text-to-text) con arquitectura LatentMoE, atención MLA (Multi-head Latent Attention) y decodificación especulativa DFly2; el pack cuantizado reduce el backbone completo de 313,81 GB en BF16 a 53,91 GB en disco (50,21 GiB), una compresión de 5,82×.

La relevancia de esta ficha radica en que demuestra una receta de cuantización variable por subespacio arquitectónico, calibrada con información Hessiana, pensada para ejecutarse en hardware Blackwell de consumo profesional, concretamente una NVIDIA DGX Spark (GB10, sm_121a, 128 GiB de memoria unificada), dejando espacio para cachés KV de 256K–1M tokens. No obstante, el soporte nativo de Hy4-flash en el runtime veloGB10 está en desarrollo, por lo que los comandos de despliegue son plantillas asumidas y no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (LatentMoE, SwiGLU, MLA, SWA, iHC, Engram, DFly2) |
| Parametros totales | 220,3B (155,5B backbone + 63,5B Engram + 0,43B ViT + 0,85B DFly2) |
| Parametros activos | 11,3B (texto) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VeloQ1 2.00 bpw: Asym-TFQ5 (Trellis L=16, RTAQ + CMPQ + JointQ + GHA) en MoE; CHALICE-NVFP4 en MLP denso con fallback QDA a BF16; MLA en BF16/FP32 |
| Idiomas soportados | en, zh, code |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors + contenedores binarios propios TFP5/PWV5 |

## Arquitectura y entrenamiento
El modelo base tencent/Hy4-flash emplea 42 capas: 12 capas con Compressed-Indexer Sparse MLA y 30 capas con SWA-512 MLA. El bloque MoE contiene 512 expertos enrutados con top-16 más 1 experto compartido, con un cuello de botella latente de 1536 dimensiones. Incluye 4 flujos iHC, 4 capas de Engram y un ViT de 27 capas para visión, además de un decodificador especulativo DFly2 de 5 capas empaquetado.

La cuantización VeloQ1 asigna tasas de bits distintas por subespacio según su sensibilidad Hessiana. Los 62.976 matrices de expertos enrutados se almacenan en 41 contenedores TFP5 con un codebook gaussiano PWV5 verificado con XXH64, logrando 2,0006 bpw de media. La asignación RTAQ distribuye los expertos en cuatro niveles T0–T3 (1,67 a 3,33 bpw); 328 expertos críticos para la terminación del razonamiento se fijan en T3 para evitar bucles de terminación en regímenes sub-2-bit. Se aplican CMPQ (atenuación de deriva secuencial, lambda=0,05), JointQ (re-resolución acoplada de escalas con búsqueda Viterbi L=16) y GHA (permutación de signos Hadamard aprendida offline, absorbida en su/sv sin coste en runtime). La calibración emplea un pack FragCal-DC de 384×1.024 sin solapamiento.

## Capacidades
- Generación de texto y razonamiento multimodal (image-text-to-text) con entrada de imagen y texto.
- Capacidades de código y matemáticas (idioma `code` declarado).
- Modo de razonamiento con etiquetas think: la cuantización protege explícitamente los expertos asociados al token de terminación del razonamiento.
- Soporte multilingüe en inglés y chino.
- Decodificación especulativa integrada mediante el decodificador DFly2 de 5 capas.
- Contexto largo de hasta 1M tokens con caché KV gestionable en memoria unificada.
- No se documentan en la información disponible capacidades de tool calling, function calling ni agentes multi-paso.

## Casos de uso
- Despliegue en estación de trabajo DGX Spark (GB10): el pack de 50,21 GiB cabe en 128 GiB de memoria unificada con ~70 GiB libres para caché KV, permitiendo servir el modelo localmente sin GPU de datacenter.
- Servicio de contexto largo (256K–1M tokens): análisis de documentos extensos o repositorios completos aprovechando la ventana de 1M y la caché KV persistente en memoria unificada.
- Escalado en clúster con tensor parallelism: con TP=2 (~25 GiB/rank), TP=4 (~13 GiB/rank) o TP=8 (~6,3 GiB/rank) y tablas Engram externas compartidas, se puede distribuir el backbone en varias GPUs.
- Inferencia multimodal image-text-to-text: el ViT de 27 capas se mantiene en el pack, permitiendo tareas de descripción de imágenes y razonamiento visual con el modelo cuantizado.
- Evaluación de técnicas de cuantización extrema: el pack sirve como referencia reproducible de cuantización trellis a 2 bpw con métricas de SNR por capa (W_SNR, H_SNR) para investigación en compresión de modelos.
- Generación de código y razonamiento en inglés/chino: uso del modelo en entornos de desarrollo con soporte de modo de razonamiento, siempre que el runtime veloGB10 esté operativo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card reporta métricas internas de calidad de cuantización (W_SNR = 18,21 dB y H_SNR = 23,19 dB para la variante Quality de 3,35 bpw; H_SNR por capa en la variante Speed: L40 = 14,86 dB, L41 = 19,24 dB), pero no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware
- VRAM/memoria: 50,21 GiB (53,91 GB) en disco para el backbone cuantizado; ~70+ GiB libres en una DGX Spark de 128 GiB para caché KV y prefijos persistentes.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121a, 128 GiB UMA) como objetivo principal; escalado con TP=2/4/8 en GPUs Blackwell.
- Cabe en GPU de consumo profesional: sí, en GB10; no se documenta soporte para RTX 4090 u otras consumer GPU.
- Opciones de despliegue: runtime veloGB10 (soporte nativo de Hy4-flash en desarrollo); los comandos de la model card son plantillas asumidas no verificadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; pendientes de benchmarks tras completar la integración del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-VeloQ1-2.00bpw-Speed | 220,3B (11,3B activos) | 1M | 2,00 bpw VeloQ1 | tencent-hy-license | Hugging Face (34 descargas) |
| Hy4-flash-VeloQ1-3.35bpw-Quality | 220,3B (11,3B activos) | 1M | 3,35 bpw VeloQ1 | tencent-hy-license | Hugging Face |
| tencent/Hy4-flash (base) | 220,3B (11,3B activos) | 1M | BF16 (440,53 GB) | tencent-hy-license | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias
- La cuantización a 2,00 bpw introduce pérdida de calidad frente al BF16 original; la propia receta incluye protecciones específicas (expertos T3, CMPQ, JointQ) precisamente por el riesgo de degradación en regímenes sub-2-bit.
- Riesgo de bucles de terminación en el modo de razonamiento si no se respetan los expertos protegidos; el pack los fija explícitamente, pero no hay benchmarks que cuantifiquen el impacto real.
- El soporte nativo en el runtime veloGB10 está en desarrollo; los comandos de despliegue son plantillas asumidas y no verificadas, y no hay benchmarks de calidad ni throughput en vivo.
- Licencia tencent-hy-license: es necesario revisar las restricciones de uso comercial del modelo base antes de producción.
- Idiomas limitados a inglés, chino y código; no se declara soporte de español.
- El recuento de parámetros no está verificado por la plataforma; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Dependencia de contenedores binarios propios (TFP5/PWV5) y de un codebook externo, lo que limita la portabilidad a runtimes estándar.

## Enlaces
- Hugging Face: https://huggingface.co/doth4580/Hy4-flash-VeloQ1-2.00bpw-Speed
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Variante Quality: https://huggingface.co/doth4580/Hy4-flash-VeloQ1-3.35bpw-Quality
- Metodología VeloQ1: https://veloengine.ai/veloq.html
- Runtime veloGB10: https://github.com/sf-stav/veloGB10
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper GHA: https://arxiv.org/abs/2612.01389
- Paper adicional: https://arxiv.org/abs/2611.22019
