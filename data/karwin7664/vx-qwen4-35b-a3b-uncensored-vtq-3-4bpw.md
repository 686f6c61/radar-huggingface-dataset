# karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-3.4bpw

## Resumen

VX-Qwen4-35B-A3B-Uncensored-VTQ-3.4bpw es una cuantización GGUF v3 en formato VTQ 1.0 (trellis quantization) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B. La publica el usuario karwin7664 y está pensada específicamente para el stack VoltaXceed / CUDAXceed y el runtime VTQ 1.0, orientado a GPUs Volta (sm_70) y Turing (sm_75) con 3.4 bits por peso efectivos.

El modelo base es un MoE de 56.376.626.816 parámetros totales con 256 expertos enrutados y 8 activos, 40 capas de cuerpo (30 GDN + 10 QSA) más una capa MTP embebida en blk.40, una tabla PLE de n-gramas en la capa 1 y una ventana de contexto de 1M tokens. La cuantización se realiza sin calibración, directamente desde safetensors BF16 mediante GPU (libvtq_enc.so), sin dependencia de llama.cpp.

Su relevancia es doble: por un lado permite ejecutar un MoE de ~56B parámetros con 3.4 bpw en GPUs Volta/Turing, hardware habitualmente excluido de los kernels de cuantización modernos (fuera de línea desde el fin de soporte de driver de arch); por otro, la variante "uncensored" elimina las capas de rechazo del modelo original, lo que la hace útil para investigación sobre seguridad y alineación de modelos, y arriesgada para despliegues de producción sin moderación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas de cuerpo (30 GDN + 10 QSA) + 1 capa MTP embebida (blk.40); 256 expertos enrutados, 8 activos; HyperConnection (hc_*); tabla PLE de n-gramas en capa 1 |
| Parametros totales | 56.376.626.816 (~56,4B) |
| Parametros activos | ~3B (denominación "A3B"; 8 de 256 expertos activos) |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantizacion | VTQ 1.0: VTQ_T3 (gate/up) + VTQ_T3P5 (down) en expertos enrutados; Q8_0 en proyecciones densas y output.weight; IQ4_NL en PLE y expertos del MTP; BF16 en token_embd, hc_*, ffn_gate_inp, indexer.{q,k}_proj; F32 en normas, ssm_a, ssm_conv1d, ssm_dt.bias, ssm_{alpha,beta}, ffn_gate_inp_shexp |
| Idiomas soportados | Inglés, coreano, chino simplificado, japonés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 en 2 shards (17.636.800.096 B + 11.531.171.728 B), ~29,2 GB totales |

## Arquitectura y entrenamiento

La model card indica que el modelo base es "qwen4exp": un MoE de 40 capas de cuerpo compuestas por 30 capas GDN (probablemente atención lineal/gated deltanet) y 10 capas QSA (atención cuantizada con indexador separado, indexer.{q,k}_proj), más una capa MTP embebida (blk.40) con nextn.eh_proj. El enrutamiento usa ffn_gate_inp en BF16 con 256 expertos enrutados y 8 activos por token, y una tabla PLE (per-layer embeddings) de n-gramas en la capa 1 para reducir el coste de embeddings con vocabularios grandes. Esta estadounidense mezcla de attention lineal, attention cuantizada y MoE disperso es la que permite que un modelo de ~56B parámetros se ejecute con ~3B activos.

La cuantización VTQ 1.0 es la aportación técnica principal de esta ficha: codifica los 10.240 expertos enrutados en superbloques canónicos de 128 elementos mediante el codificador GPU libvtq_enc.so, con SQNR medido de 16,174 dB en gate/up y 18,929 dB en down frente al BF16 original; las proyecciones densas y output.weight van en Q8_0 con SQNR medio de 43,499 dB. Los parámetros sensibles a la precisión (normas, parámetros de estado del SSM, routers, embeddings) se mantienen en BF16 o F32. La card no proporciona datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO); solo se indica que el modelo original es Qwen/Qwen4-35B-A3B y que la variante Uncensored proviene de OpenUncensored/Qwen4-35B-A3B-Uncensored.

## Capacidades

- Generación de texto en inglés, coreano, chino simplificado y japonés.
- Razonamiento multi-paso: disponibilidad de una capa MTP nativa (blk.40) que habilita decodificación especulativa / draft tokens con el propio modelo.
- Conversación multiturno con ventana de contexto de hasta 1M tokens (según la card).
- MoE con 8 expertos activos por token, orientado a inferencia de bajo coste computacional.
- Capacidad de decodificación especulativa mediante la capa MTP embebida.
- NO contemplada en la card: tool calling / function calling, capacidades de agente, visión, audio o modo "thinking". No hay evidencia de soporte explícito en la información proporcionada.
- Variante "uncensored": aislamiento de las capas de rechazo del modelo original (relevante para investigación, ver limitaciones).

## Casos de uso

- Investigación sobre alineación y jailbreaks: al tratarse de una variante uncensored, se usa para evaluar qué comportamientos emergen al eliminar los mecanismos de rechazo, comparando respuestas con el modelo original Qwen4-35B-A3B.
- Inferencia en GPUs legado (Volta/Turing): el formato VTQ 1.0 permite ejecutar un MoE de ~56B en tarjetas como V100, T4 o RTX 2080 Ti, que no son soportadas por kernels de cuantización modernos.
- Servicio de chat multilingüe (en/ko/zh/ja): con 1M tokens de contexto la ventana permite procesar documentos largos y conversaciones extensas sin truncado; útil para atención al cliente en mercados asiáticos.
- Procesado de documentos largos: análisis, resumen y extracción sobre contratos, expedientes o libros completos, aprovechando la ventana de 1M tokens y el coste de ~3B activos.
- Decodificación especulativa en producción: usar la capa MTP embebida para acelerar generación sin necesitar un draft model externo, siempre que el runtime VoltaXceed/CUDAXceed lo soporte.
- Prototipado local en estaciones de trabajo con una sola GPU consumer de gama alta: cuantizado a ~29,2 GB, cabe en GPUs de 32 GB o en configuraciones con offload parcial, aceptable para exploración e investigación.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo se reportan métricas de fidelidad de la cuantización:

| Métrica | Valor |
|---|---|
| SQNR gate/up (VTQ_T3 vs BF16) | 16,174 dB |
| SQNR down (VTQ_T3P5 vs BF16) | 18,929 dB |
| SQNR medio Q8_0 (proyecciones densas y output.weight) | 43,499 dB |
| Tamaño del shard core | 17.102 GB / 15,928 GiB (3,9049 bpw efectivos) |
| Tamaño del shard PLE (IQ4_NL) | 11,520 GB / 10,74 GiB |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~29,2 GB de pesos; sumar KV cache según contexto. Con contexto reducido (8-16K tokens) y activos ~3B, es viable en GPUs de 32 GB (RTX 5090, A6000, etc.). Para contexto 1M el KV cache añade decenas de GB; no hay datos del fabricante al respecto.
- GPU recomendadas: Volta (V100, T4) y Turing (RTX 2080 Ti, RTX 6000/8000) son el objetivo principal de esta cuantización (sm_70, sm_75 vía CUDAXceed).
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) solo con offload de parte del shard PLE a RAM/CPU; en GPUs de 32+ GB cabe completo, siempre que el runtime soporte el formato VTQ.
- Opciones de despliegue: VoltaXceed / CUDAXceed (vx serve, vx inspect), runtime VTQ 1.0. NO es cargable directamente en llama.cpp ni en motores que no implementen VTQ 1.0. Para hardware moderno (Ampere/Ada/Blackwell/Metal) el autor recomienda la variante karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-*.
- Latencia y throughput: no disponibles; la card no publica mediciones. La decodificación especulativa vía MTP debería mejorar el throughput, pero no hay cifras.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Contexto | Cuantización mostrada | Licencia | Notas |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-Uncensored-VTQ-3.4bpw | 56,4B / ~3B | 1M | VTQ 1.0, Q8_0, IQ4_NL, BF16, F32 | Apache-2.0 | Solo Volta/Turing (sm_70/sm_75) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,4B / ~3B | 1M | safetensors BF16 (original) | Apache-2.0 | Base sin cuantizar; requiere ~112 GB BF16 |
| Qwen/Qwen4-35B-A3B | 56,4B / ~3B | 1M | safetensors BF16 | Apache-2.0 | Modelo oficial con alineación de seguridad |
| karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-* | 56,4B / ~3B | 1M | FITQ (portable) | Apache-2.0 (presumible) | Alternativa para Ampere/Ada/Blackwell/Metal |

No hay modelos equivalentes publicados en VTQ 1.0 en la información disponible; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Modelo "uncensored": las capas de rechazo del Qwen original han sido neutralizadas o eliminadas. Apto para investigación, pero riesgoso en producción sin filtros de contenido propios.
- Riesgo de alucinación no medido: no hay benchmarks de factualidad en la información disponible.
- Riesgo de degradación por cuantización: SQNR de 16-19 dB en expertos es bajo en términos absolutos; puede afectar a tareas sensibles (matemáticas, código exacto) frente al BF16. No hay evaluación empírica publicada.
- Contexto de 1M tokens: la card lo menciona, pero no hay mediciones de perplejidad o recuperación a larga distancia; el KV cache a 1M excede la VRAM de GPUs consumer.
- Idioma: la card lista solo en, ko, zh, ja; el rendimiento en castellano no está garantizado y no se ha documentado.
- Restricción de runtime: NO es compatible con llama.cpp, vLLM, Ollama ni TGI en su forma actual; requiere VoltaXceed/CUDAXceed y runtime VTQ 1.0. Esto limita fuertemente el ecosistema de despliegue.
- Licencia Apache-2.0: uso comercial permitido, pero la licencia no exime de la responsabilidad sobre las salidas de una variante uncensored; revisar términos del modelo base Qwen original por si el cambio de licencia por derivación tiene matices no documentados.
- Estado del repo: 0 descargas, 0 likes, creado el 2026-12-25; sin evidencia pública de uso en producción, ni informes de terceros, ni discusiones comunitarias.
- Sin datos sobre determinismo, comportamiento bajo tool calling, agentes, seguridad de prompts o robustez ante inyección de prompts.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-3.4bpw
- Modelo base (variante uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VTQ 1.0: https://github.com/wjsghk7664/VTQ
- Variante FITQ (Ampere/Ada/Blackwell/Metal): karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-* (buscar en Hugging Face bajo el usuario karwin7664)
