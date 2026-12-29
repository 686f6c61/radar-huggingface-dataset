# karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw

## Resumen

VX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (calibration-free) del modelo Qwen4-35B-A3B en su variante sin censura, publicada por el usuario karwin7664. Deriva de OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es un ajuste del modelo base Qwen/Qwen4-35B-A3B, y está pensada para ejecutarse con el ecosistema CUDAXceed/VoltaXceed (principalmente GPU Volta y Turing, sm_70 y sm_75).

Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 40 capas de cuerpo (30 GDN y 10 QSA), 256 expertos enrutados con 8 activos, una capa MTP embebida (blk.40), tabla PLE de n-gramas en la capa 1 y ventana de contexto de 1M tokens. Los metadatos del Hub indican 56.376.626.816 parámetros totales y un tamaño de repositorio de 36,6 GB, distribuidos en tres shards: un núcleo trunk de 24,484 GB a 5,5904 bpw y un shard IQ4_NL de tabla PLE de 11,520 GB.

Su relevancia radica en que ofrece una cuantización de muy bajo peso (apenas ~5,1 bpw nominales) con calidad medida en SQNR frente a BF16 (28,367 dB en gate/up y 28,368 dB en down; 43,499 dB en proyecciones densas Q8_0), permitiendo ejecutar un modelo MoE de gran tamaño en GPU Volta/Turing con menos de 24 GB de memoria para el núcleo principal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer híbrido (qwen4exp): 40 capas de cuerpo (30 GDN + 10 QSA) + 1 capa MTP embebida (blk.40), PLE en capa 1 |
| Parámetros totales | 56.376.626.816 (según metadatos del Hub); variante 35B-A3B |
| Parámetros activos | 8 expertos activos de 256 enrutados (no se indica el número exacto de parámetros activos) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | VTQ 1.0 (VTQ_T5, 128-element superblocks), Q8_0, IQ4_NL, BF16, F32 (capas concretas); ~5,1 bpw nominales, 5,5904 bpw en el trunk |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3, 3 shards (24,484 GB trunk + 11,520 GB shard PLE IQ4_NL) |

## Arquitectura y entrenamiento

La arquitectura subyacente es qwen4exp, una variante MoE de Qwen4 con 40 capas de cuerpo que combinan 30 capas GDN (atención lineal/gated delta) con 10 capas QSA, más una capa MTP (multi-token prediction) embebida en blk.40 con `nextn.eh_proj`, proyecciones densas Q8_0 y expertos enrutados IQ4_NL. Se añade una tabla PLE (n-gram embedding) en la capa 1 y un router (`ffn_gate_inp`) que enruta hacia 256 expertos, de los cuales 8 están activos por token. El contexto es de 1M tokens.

El proceso de cuantización es *calibration-free* VTQ 1.0 aplicado directamente desde los safetensors de BF16 con GPU (libvtq_enc.so), sin dependencia de llama.cpp. Los 40 capas MoE (10.240 expertos enrutados) se codifican en superbloques canónicos de 128 elementos, con SQNR medido de 28,367 dB (gate/up) y 28,368 dB (down) frente a BF16. Las proyecciones densas y `output.weight` pasan a Q8_0 (SQNR medio 43,499 dB); `token_embd`, HyperConnection, router y proyecciones `indexer.{q,k}_proj` se mantienen en BF16; normas, `ssm_a`, `ssm_conv1d`, sesgos `ssm_dt`, `ssm_{alpha,beta}` y `ffn_gate_inp_shexp` permanecen en F32. La model card no documenta el entrenamiento del modelo base ni el proceso de ajuste uncensored.

## Capacidades

- Generación de texto conversacional multilingüe (en, ko, zh, ja).
- Arquitectura MoE con enrutamiento de expertos y multi-token prediction (capa MTP embebida habilitando decodificación predictiva).
- Ventana de contexto de 1M tokens, adecuada para documentos largos y flujos multi-turno largos.
- Recomendado para uso sin restricciones de contenido (uncensored), sin filtros de seguridad aplicados por el autor.
- Compatible con endpoints (tag `endpoints_compatible`) y pipeline `text-generation`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo "thinking" en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con 1M de contexto puede mantener conversaciones multi-turno con historial de soporte extenso y documentación adjunta sin truncamiento agresivo.
- Procesamiento de documentación legal o técnica: la ventana de 1M tokens permite ingerir manuales o contratos completos en una sola pasada, manteniendo coherencia entre secciones.
- Generación creativa sin restricciones: la variante uncensored evita filtros de contenido en tareas de escritura ficción, guiones o juegos de rol que requieren tono y temáticas sin bloqueos.
- Análisis de conversaciones multilingües: el soporte de en/ko/zh/ja permite atender flujos de trabajo con usuarios en inglés, coreano, chino y japonés sin traducción intermedia.
- Investigación sobre cuantización extrema de MoE: sirve como caso de estudio para evaluar calidad SQNR de VTQ 1.0 a ~5,1 bpw en GPU Volta/Turing sin recalibración.
- Despliegue en hardware legacy (V100/Titan V/Turing): permite ejecutar un MoE de gran tamaño en GPUs sin tensor cores modernos utilizando kernels específicos de CUDAXceed y VoltaXceed.
- Decodificación especulativa con MTP: la capa MTP embebida permite acelerar generación en entornos de inferencia que la aprovechen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son los SQNR de cuantización:

| Métrica | Valor |
|---|---|
| SQNR gate/up (VTQ 1.0) | 28,367 dB vs BF16 |
| SQNR down (VTQ 1.0) | 28,368 dB vs BF16 |
| SQNR proyecciones densas (Q8_0) | 43,499 dB medio |
| bpw nominal / trunk | ~5,1 bpw / 5,5904 bpw |

## Requisitos de hardware

- VRAM estimada para inferencia: ~24,5 GB para el trunk principal + ~11,5 GB para el shard PLE, total ~36 GB en disco. Dependiendo del offload y de la gestión de la tabla PLE, la VRAM mínima efectiva puede oscilar entre ~24 y ~36 GB.
- GPU recomendadas: Volta (V100 / Titan V, sm_70) y Turing (Quadro RTX 6000/8000, 2080 Ti, T4, sm_75) como targets nativos. Compatible además con Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell (B200, RTX 50).
- Consumer GPU: no indicado en los datos disponibles; por el tamaño (24 GB+ en el trunk) no encaja en GPUs consumer con menos de 24 GB.
- Opciones de despliegue: CUDAXceed v1.1.0 (hub unificado), VoltaXceed (target primario para este checkpoint), TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed; cuantizador VTQ 1.0. No se indica compatibilidad con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | VX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw | Qwen/Qwen4-35B-A3B (base) | OpenUncensored/Qwen4-35B-A3B-Uncensored |
|---|---|---|---|
| Parámetros totales | 56,37B (metadatos Hub) | no disponible | no disponible |
| Arquitectura | MoE qwen4exp, 40 capas + MTP | MoE qwen4exp | MoE qwen4exp (ajuste) |
| Contexto | 1M | 1M | no disponible |
| Cuantización | VTQ 1.0 (~5,1 bpw) | BF16 en origen | BF16 en origen |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible |
| Tamaño en disco | 36,6 GB (3 shards) | no disponible | no disponible |
| Enfoque | Cuantizado extremo + sin censura | Modelo base | Sin censura |

## Limitaciones y advertencias

- El modelo es una variante *uncensored*: no aplica filtros de seguridad y puede generar contenido sensible o dañino; requiere mitigaciones externas en producción.
- Riesgo de alucinación inherente al modelo base, no evaluado en los datos disponibles.
- Los idiomas oficialmente soportados son solo en, ko, zh y ja; el rendimiento en otros idiomas, incluido español, no está garantizado.
- La cuantización a ~5,1 bpw introduce degradación medible (SQNR ~28,4 dB en expertos MoE) respecto a BF16; tareas sensibles a precisión pueden verse afectadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo original tiene restricciones adicionales no documentadas aquí que conviene verificar; el ajuste uncensored procede de OpenUncensored y su licencia no consta.
- La compatibilidad de ejecución está restringida al ecosistema CUDAXceed/VoltaXceed; no hay soporte documentado en llama.cpp, vLLM ni Ollama, lo que limita la portabilidad.
- La cuantización VTQ 1.0 es un formato propietario (GGUF v3 con superbloques VTQ) y requiere kernels específicos; otros runtimes GGUF estándar podrían no interpretarlo.
- No hay benchmarks ni evaluación de calidad humana publicados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (target primario): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
