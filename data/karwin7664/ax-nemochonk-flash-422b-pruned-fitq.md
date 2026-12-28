# karwin7664/AX-NemoChonk-Flash-422B-Pruned-FITQ

## Resumen

AX-NemoChonk-Flash-422B-Pruned-FITQ es una cuantización mixta de precisión FITQ 1.0 del checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicado por el usuario karwin7664 (ecosistema CUDAXceed) el 25 de diciembre de 2026. El modelo base es un Mixture of Experts (MoE) de 422B parámetros totales con 24B activos por token, de la familia Mistral5, especializado en generación de texto y razonamiento.

El artefacto aplica un pipeline de dos etapas: primero una poda de anchura de neuronas muertas (dead-neuron pruning) exacta y sin pérdida en 16 subcapas MoE tempranas (`L05..L40`), reduciendo las anchuras alineadas a 128 desde 7168 nativas hasta rangos de 1792 a 7040; después una cuantización trellis FITQ 1.0 a 3,35 bits por peso (bpw) con asignación estratégica de precisión por tipo de tensor (atención densa, atención lineal, MLP y expertos compartidos en t6; `lm_head` y `mixer` en plain8; expertos enrutados en t4/t3p5/t3).

El resultado es un contenedor `model.fitq` de 150,227 GB (139,91 GiB de pesos GPU de texto) con 56.945 tensores verificados. Su relevancia radica en hacer viable en GPUs con amplia VRAM (A100, H100, B200) un MoE de 422B reduciendo el espacio de almacenamiento manteniendo verificaciones de error extremadamente bajas en las capas podadas, aunque depende de motores de inferencia propietarios del ecosistema CUDAXceed y no de motores estándar (vLLM, llama.cpp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE, familia Mistral5) con atención densa y atención lineal |
| Parametros totales | 422B (modelo base); 350,170B de pesos empaquetados tras poda y cuantización |
| Parametros activos | 24B (según nombre `A24B` del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 trellis mixto a 3,35 bpw (t6, plain8, int8row, t4, t3p5, t3, exact) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | other (licencia personalizada; condiciones no especificadas) |
| Formato de pesos | FITQ 1.0 (`model.fitq`); no estándar (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un MoE Mistral5 de 422B parámetros totales y 24B activos por token, con 52 capas, atención densa combinada con atención lineal, MLP y expertos compartidos. Sobre él se aplica una poda de anchura de neuronas muertas en 16 subcapas MoE tempranas (`Raw L05..L40`), con anchuras alineadas a 128 reducidas desde 7168 hasta el rango 1792..7040. El autor reporta un autotest MXFP4 round-trip sobre `L5.E0.w2` con `max_abs_err = 0.000000e+00` y `cal_rel_l2 = 0.0`, y 39.544 tensores lógicos verificados en 29 shards. Las capas lineales densas se mantienen en BF16 antes de cuantizar.

La cuantización emplea FITQ 1.0 (`fitq v1.0.2`) con configuración `--bpw 3.35 --prefer-speed --cards 2 --vision omit --mtp omit --quality fast`, transformación Hadamard aleatoria (`rht=true`, `had_block_in=1024`, `had_block_out=128`, `tp_safe=2`). Las proyecciones de atención densa, atención lineal, MLP y expertos compartidos se almacenan en t6 (trellis de 6 bits); `lm_head` y `mixer` en plain8 (proxy LDLQ de `lm_head` 5.497e-06); 48 tensores pequeños de atención/indexador se promocionan a `exact` (+0,121 GB); `tok_embeddings.weight` se guarda en int8row; y los expertos MoE enrutados se reparten entre t4, t3p5 y t3 sin tensores t2 ni t2p5. La verificación `fitq.verify --write-sha256` pasa con 0 re-ejecuciones por truncamiento en las 52 capas y 56.945 hashes de payload. No se especifican datos del entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) ni detalles del ajuste fino posterior.

## Capacidades

- Generación de texto y razonamiento en inglés, coreano, chino y japonés.
- Modelo MoE con 24B parámetros activos: inferencia más económica que un modelo denso de 422B.
- Atención densa y atención lineal: soporte de secuencias largas según el diseño del base (longitud exacta no disponible).
- Capacidad de visión y MTP omitidas explícitamente en este artefacto (`--vision omit --mtp omit`): solo texto.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Modo de razonamiento (`thinking`): no documentado en la información disponible.

## Casos de uso

- Despliegue de chat multilingüe en producción para inglés, coreano, chino y japonés: el modelo cubre cuatro idiomas y 24B parámetros activos reducen el coste por token frente a un denso de 422B, aunque requiere un motor CUDAXceed compatible.
- Investigación en cuantización MoE: el artefacto sirve como referencia reproducible de poda de neuronas muertas y asignación FITQ de precisión por tipo de tensor, con métricas de verificación publicadas (`max_abs_err`, LDLQ proxy, hashes SHA-256) que permiten auditar el pipeline.
- Evaluación comparativa de estrategias de cuantización: al mantener registros t6/plain8/int8row/t4/t3p5/t3 sin t2, permite medir el impacto real de cada nivel de bits en calidad y velocidad en GPU de 80–192 GB.
- Oficina técnica de documentación interna: generación y resumen de documentos técnicos en los cuatro idiomas del modelo, desplegado en un nodo multi-GPU H100 o B200 con CUDAXceed.
- Baseline para pipelines de destilación: los modelos MoE podados de 24B activos son candidatos naturales como profesor o estudiante en procesos de compresión posteriores.
- Investigación sobre pruning lossless: el autotest MXFP4 con error 0 en `L5.E0.w2` permite validar metodologías de poda sin pérdida aplicadas a otros MoE de Mistral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño en disco del contenedor `model.fitq`: 150,227 GB (139,91 GiB). Los pesos GPU de texto son 139,890 GiB, por lo que la inferencia requiere en torno a 140 GiB de VRAM solo para pesos.
- GPUs con VRAM suficiente: NVIDIA H100 SXM5/NVL 80/141 GB, H200 141 GB, GH200, B200 180 GB, B300 Ultra, RTX PRO 6000 96 GB (requiere reparto entre varias tarjetas).
- Multi-GPU con `tp_safe=2` está previsto en la configuración; el autor documenta `--cards 2`.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni RTX 5090 (32 GB) en una única tarjeta por tamaño de pesos; el modelo está diseñado para GPUs de centro de datos.
- Motores de inferencia compatibles: CUDAXceed (hub principal), AmpereXceed (A100, RTX 30), VoltaXceed (V100), TuringXceed (T4, 2080 Ti), HopperXceed (H100/H200/GH200), AdaXceed (RTX 40, L40S), BlackwellXceed (B200, RTX PRO 6000, RTX 50). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI por el formato FITQ 1.0 propietario.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Total / activos | Contexto | Cuantización | Licencia | Motor de inferencia |
|---|---|---|---|---|---|
| AX-NemoChonk-Flash-422B-Pruned-FITQ | ~422B / 24B | no disponible | FITQ 1.0 3,35 bpw (150,2 GB) | other | CUDAXceed y forks |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | BF16 nativo | no disponible | Transformers, vLLM (previsible) |
| Otras MoE ~400B abiertas (p. ej. familia DeepSeek-V3) | ~671B / ~37B | 128K en DeepSeek-V3 | FP8, GGUF, AWQ | MIT / custom | SGLang, vLLM, llama.cpp |
| Mezcla de expertos Mistral de tamaño similar | no disponible | no disponible | safetensors | Apache 2.0 en Mistral estándar | vLLM, TGI |

La principal diferencia frente a estos modelos es que el artefacto solo se ejecuta en el ecosistema CUDAXceed y no en motores convencionales, mientras que las alternativas citadas ofrecen conversión a GGUF o AWQ y están soportadas en vLLM o llama.cpp. No hay benchmarks publicados que permitan comparar calidad.

## Limitaciones y advertencias

- Licencia `other`: las condiciones de uso comercial no están especificadas en la información disponible; conviene revisar el contrato antes de producción.
- Dependencia de un framework propietario: el formato FITQ 1.0 y los motores CUDAXceed no son estándar; sin ellos el checkpoint es inutilizable.
- Modelo base en versión Preview: `mistralai/NemoChonk-Flash-422B-A24B-Preview` puede cambiar o retirarse.
- Solo texto: visión y MTP fueron omitidos; no hay soporte multimodal ni de predicción especulativa estándar.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni tasas de alucinación; estos riesgos están presentes como en cualquier LLM.
- Longitud de contexto no publicada: no se puede dimensionar el uso en tareas de contexto largo sin verificar en el modelo base.
- Idiomas limitados a en, ko, zh, ja: no se declara soporte de español ni otros idiomas europeos.
- 0 likes y 75 descargas en el momento de la consulta: ecosistema pequeño, con escaso soporte de comunidad.
- Tamaño de 150 GB: sin opciones de cuantización adicionales (GGUF Q4, AWQ) para reducir la huella en GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-NemoChonk-Flash-422B-Pruned-FITQ
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador GPU CUDAXceed: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- X (Twitter) CUDAXceed: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
