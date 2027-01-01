# karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw

## Resumen

VX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw es una cuantizacion de 2,2 bits por peso (bpw) del modelo Qwen4-35B-A3B-Uncensored, publicada por el usuario karwin7664. Se trata de un GGUF v3 generado con el esquema VTQ 1.0 (trellis/lattice quantization) sin calibracion, obtenido directamente de los safetensors en BF16 del modelo base sin pasar por llama.cpp. El resultado es un artefacto de 24,5 GB en dos shards pensado para ejecutarse con los motores CUDAXceed y VoltaXceed sobre GPUs NVIDIA Volta y Turing (sm_70 y sm_75).

El modelo subyacente es un transformer MoE de tipo qwen4exp con 40 capas de cuerpo (30 GDN y 10 QSA), una capa MTP embebida (blk.40), 256 expertos enrutados con 8 activos, una tabla PLE de n-gramas en la capa 1 y una ventana de contexto de 1M tokens. Los pesos completos declarados en el Hub son 56.376.626.816 parametros, lo que da una idea de la escala total del modelo original.

La relevancia de esta ficha radica en que ejemplifica el ecosistema emergente de cuantizacion agresiva orientada a hardware legacy: permite cargar un MoE de decenas de miles de millones de parametros en GPUs de 16-24 GB (V100, T4, RTX 2080 Ti) mediante un formato propietario de cuantizacion vectorial con empaquetado de superbloques de 128 elementos. La licencia Apache-2.0 y la etiqueta "uncensored" lo orientan a usos donde se requiere ausencia de filtros de contenido, con las advertencias correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp) con 40 capas de cuerpo (30 GDN + 10 QSA) y 1 capa MTP embebida |
| Parametros totales | 56.376.626.816 (metadatos del Hub) |
| Parametros activos | 256 expertos enrutados, 8 activos (no se indica el numero total de parametros activos) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T2) a 2,2 bpw; backbone denso y output.weight en Q8_0; token_embd, hc_*, router y QSA indexer en BF16; tabla PLE en shard IQ4_NL |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (2 shards, 24,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos de la familia qwen4exp. La torre de cuerpo tiene 40 capas: 30 capas GDN (gated delta network, un mecanismo de atencion lineal/recurrente) y 10 capas QSA (query sparse attention). Adicionalmente incluye una capa MTP (multi-token prediction) embebida como blk.40, con 256 expertos enrutados y 8 activos por token, y una tabla PLE (position/length embedding de n-gramas) en la capa 1. No hay atencion densa estandar en todas las capas, lo que reduce el coste computacional del mecanismo de secuencia.

El proceso de cuantizacion es el elemento diferencial de esta publicacion. Los 40 bloques MoE (10.240 expertos enrutados) se codifican en superbloques canonicos de 128 elementos mediante libvtq_enc.so sobre GPU, con una SQNR medida de 10,216 dB en gate/up y 10,215 dB en down respecto al BF16 original. Las proyecciones densas y output.weight se cuantizan a Q8_0 (SQNR medio de 43,499 dB). Los tensores especialmente sensibles (token_embd, HyperConnection hc_*, router ffn_gate_inp, indexer.{q,k}_proj) se mantienen en BF16, mientras que las normas, ssm_a, ssm_conv1d, ssm_dt.bias, ssm_{alpha,beta} y ffn_gate_inp_shexp se conservan en precision reducida o BF16 segun el caso. No se indica si el modelo base recibio RLHF o DPO ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional multilingue (ingles, coreano, chino y japones).
- Razonamiento multi-paso con ventana de contexto nominal de 1M tokens.
- Aprovechamiento de la capa MTP embebida, que puede usarse para decodificacion especulativa o prediccion multi-token.
- Soporte de arquitectura MoE con 256 expertos y 8 activos, disenada para alto throughput por token.
- Tag `uncensored`: el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored ha sido ajustado para reducir rechazos de contenido, por lo que mantiene esta caracteristica.
- Capacidades de codigo y matematicas: no se documentan explicitamente en la informacion disponible; se asumen las del modelo base Qwen4.
- Tool calling y function calling: no documentado en la informacion disponible.
- Vision, audio o modalidades adicionales: no documentado; el pipeline es text-generation.

## Casos de uso

- Inferencia local en GPU Volta o Turing: ejecutar un MoE de 56B parametros en una V100 de 16 GB o una RTX 2080 Ti de 11 GB (con offload) gracias al formato VTQ 2,2 bpw (12,4 GB de tronco + tabla PLE en IQ4_NL).
- Chat conversacional multilingue: aprovechar el soporte de ingles, coreano, chino y japones para asistentes que atiendan usuarios en esas cuatro lenguas con una sola instancia.
- Procesamiento de documentos de contexto largo: la ventana nominal de 1M tokens permite tareas de resumen y busqueda semantica sobre corpus extensos, aunque la coherencia efectiva a largas distancias no esta medida en la informacion disponible.
- Generacion de codigo en pipelines off-line: usar el modelo en scripts de autocompletado o revision de codigo en entornos aislados, donde el sesgo a evitar rechazos ("uncensored") reduce fricciones.
- Dataset augmentation: generar datos sinteticos en ingles y chino a gran escala con bajo coste por token dada la arquitectura MoE.
- Investigacion en cuantizacion: comparar la calidad de VTQ 1.0 frente a Q4_K_M o IQ2_XXS del mismo modelo base para estudios de compresion en MoEs.
- Despliegue en T4 para inferencia batch: el soporte Turing (sm_75) en CUDAXceed permite usar instancias T4 economicas para tareas de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la SQNR de cuantizacion: 10,216 dB en gate/up, 10,215 dB en down y 43,499 dB en las proyecciones densas.

## Requisitos de hardware

- VRAM estimada: alrededor de 24,5 GB para el modelo completo en memoria (12,4 GB de tronco + 11,5 GB del shard PLE), sin contar overhead de contexto y estado.
- GPUs objetivo: Volta (V100, Titan V, sm_70) como plataforma principal, y Turing (T4, RTX 2080 Ti, Quadro RTX 6000/8000, sm_75) como plataforma compatible. Los repositorios AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed permiten ejecutarlo en A100, RTX 40, H100/H200 y RTX 50/B200 con ejecucion "portable" o nativa segun el tier.
- Uso en consumer GPU: cabe tecnicamente en GPUs de 24 GB (RTX 3090, RTX 4090, RTX 4090D) si se usa el hub CUDAXceed, pero no esta en los targets nativos de VoltaXceed/TuringXceed. En RTX 2080 Ti de 11 GB o T4 de 16 GB hara falta offload a RAM o ejecutar solo el tronco sin la tabla PLE, lo que degrada la calidad.
- Opciones de despliegue: CUDAXceed (hub unificado) o los forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed. No es compatible con llama.cpp, Ollama, vLLM ni TGI porque el formato GGUF v3 con VTQ 1.0 no es estandar.
- Latencia y throughput: no disponible. La model card no publica mediciones de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw | 56,4B totales | 1M | VTQ 1.0 / 2,2 bpw | Apache-2.0 | CUDAXceed / VoltaXceed |
| Qwen4-35B-A3B (base) | ~35B (nombre comercial) | 1M | BF16 / no cuantizado | Apache-2.0 | vLLM, transformers |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B | 1M | BF16 | Apache-2.0 | vLLM, transformers |
| Quantizaciones GGUF estandar (Q4_K_M, etc.) | ~35B | 1M | GGUF estandar | Apache-2.0 | llama.cpp, Ollama |

La comparativa detallada de rendimiento no esta disponible porque no se publican benchmarks en la informacion proporcionada. La ventaja principal de esta variante es el tamano (2,2 bpw frente a los ~4,5 bits de Q4_K_M) y la compatibilidad con hardware antiguo (sm_70/sm_75); la desventaja es que sale del ecosistema llama.cpp y queda atada a los motores de la familia CUDAXceed.

## Limitaciones y advertencias

- Riesgo de alucinacion: la cuantizacion a 2,2 bpw con SQNR de ~10 dB en los expertos MoE implica una perdida sustancial de fidelidad numerica respecto al BF16 original; se esperan degradaciones en tareas de precision (matematicas, razonamiento largo) no medidas en la informacion.
- Modelo "uncensored": el ajuste del modelo base reduce los filtros de contenido. No es adecuado para aplicaciones orientadas a usuarios finales sin una capa de moderacion externa.
- Idiomas: solo se declaran en, ko, zh y ja. El castellano no esta soportado oficialmente y el rendimiento en espanol no esta medido.
- Contexto efectivo: la ventana nominal es de 1M tokens, pero no hay evidencia de que la calidad se mantenga mas alla de decenas de miles de tokens; la arquitectura GDN/QSA puede comportarse de forma distinta a la atencion densa en longitudes extremas.
- Compatibilidad de ecosistema: el formato VTQ 1.0 y el GGUF v3 con superbloques de 128 elementos no es estandar. No funciona con llama.cpp, Ollama, vLLM, TGI, LM Studio ni herramientas derivadas.
- Dependencia de un runtime externo: el modelo requiere CUDAXceed o uno de sus forks, con soporte explicito por arquitectura. El repo ocupa 24,5 GB y los motores son proyectos de un mismo autor, con menor mantencion que ecosistemas consolidados.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y del ajuste uncensored por si hay terminos adicionales (no se detallan en la informacion disponible).
- No se proporcionan mediciones de throughput ni de latencia, por lo que la evaluacion de coste en produccion requiere prueba propia.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla cloud (Vast.ai): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw
- Cloud (RunPod): https://runpod.io?ref=f5b5tjov
- Template y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
