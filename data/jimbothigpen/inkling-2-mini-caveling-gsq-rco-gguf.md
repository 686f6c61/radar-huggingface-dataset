# jimbothigpen/Inkling-2-Mini-Caveling-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-Caveling-GSQ-RCO-GGUF es una cuantizacion GGUF del modelo multimodal Inkling-2-Mini, publicada por el usuario jimbothigpen. Se trata de un injerto quirurgico de pesos: toma los tensores de atencion del fine-tune de razonamiento conciso caveling-2-mini y los inserta en los GGUFs de compresion extrema GSQ-RCO de ISTA-DASLab, que a su vez derivan del modelo base thinkingmachines/Inkling-2-Mini. El resultado es un modelo de 26.070.385.152 parametros totales (arquitectura MoE, segun los tags) con vision, que ocupa entre 9,28 y 11,64 GB segun la cuantizacion.

El objetivo declarado es doble: reducir la longitud de las cadenas de razonamiento (entre un 19% y un 33% menos de tokens en benchmarks de razonamiento, con mejoras de +5,0 puntos en GSM8K y +8,0 puntos en MMLU-Pro bajo un presupuesto de 2.048 tokens) y mantener una calidad de atencion casi sin perdida mediante Q8_0/BF16 en las proyecciones de atencion, mientras los expertos MoE permanecen bit a bit identicos a los del donante GSQ-RCO.

Es relevante porque demuestra una tecnica de composicion modular de pesos (graft tensor a tensor sobre GGUF v3) que permite combinar un fine-tune de comportamiento con una cuantizacion agresiva de otro linaje, manteniendo divergencia KL inferior a la del donante original con solo 0,21-0,30 GB de sobrecoste. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion con sink y vision encoder (segun tags y nombres de tensores) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks usan n_ctx=512 y presupuesto de 2.048 tokens) |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, Q2_K_XL, IQ2_S (con atencion Q8_0/BF16); mmproj Q8_0; dspark Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (v3), con mmproj y cabecera DSpark separados |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con 24 capas, atencion con proyecciones relativas y sink (tensores attn_rel y attn_sink_proj), encoder de vision y una cabeza de decodificacion especulativa DSpark. Los pesos del donante GSQ-RCO emplean expertos MoE cuantizados originalmente en NVFP4/MXFP8 y optimizados con Gumbel-Softmax y Riemannian Constrained Optimization (GSQ-RCO). El fine-tune caveling-2-mini modifica exclusivamente 168 tensores BF16 de proyeccion de atencion (wq_du, wk_dv, wv_dv, wo_ud, gate_attn, wr_du, attn_sink_proj) en las 24 capas; los otros 1.076 de 1.298 tensores safetensors son identicos byte a byte al modelo base.

La construccion del GGUF se realiza con el script graft_gsq_rco.py incluido: 536 de 704 tensores GGUF (todos los expertos MoE GSQ-RCO, capas compartidas, embeddings, norms y las 65 entradas de metadatos KV) se copian literalmente del donante ISTA-DASLab; 120 proyecciones de atencion principales se cuantizan desde BF16 de Caveling a Q8_0; y 48 tensores de atencion relativa/sink se conservan en BF16 nativo. No se documenta en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo conciso: el fine-tune Caveling reduce entre un 19% y un 33% los tokens de razonamiento en benchmarks, con mejora reportada en GSM8K y MMLU-Pro.
- Capacidades multimodales image-text-to-text mediante el proyector mmproj opcional (Q8_0, 330 MB).
- Decodificacion especulativa mediante la cabeza DSpark opcional (Q8_0, 481 MB) para acelerar la inferencia.
- Compatibilidad con llama.cpp y endpoints compatibles (tag endpoints_compatible).
- Soporte de imatrix en la cuantizacion.
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Razonamiento matematico con presupuesto de tokens ajustado: el ajuste Caveling reduce la longitud de las cadenas de pensamiento un 19-33%, lo que permite resolver problemas de GSM8K en menos tokens y con +5,0 puntos de acierto bajo un limite de 2.048 tokens, adecuado para pipelines con coste por token controlado.
- Despliegue en equipos de 12-16 GB de VRAM o memoria unificada: la variante IQ3_XXS (10,87 GB) o IQ3_S (11,64 GB) deja espacio para cache KV en GPUs consumer y sistemas UMA, manteniendo atencion en Q8_0.
- Inferencia en CPU con llama.cpp: los GGUFs IQ2_S (9,28 GB) y Q2_K_XL (10,07 GB) permiten ejecutar un MoE de 26.000 millones de parametros en estaciones de trabajo sin GPU dedicada, con perplexity WikiText-2 de 7,81 en Q2_K_XL.
- Asistentes con entrada de imagen: el mmproj Q8_0 opcional habilita tareas image-text-to-text (descripcion de imagenes, preguntas sobre capturas o documentos escaneados) en el mismo binario de llama.cpp.
- Servicio de chat de baja latencia: la cabeza DSpark permite decodificacion especulativa, util para reducir latencia en atencion al cliente o asistentes interactivos donde el tiempo por token es critico.
- Evaluacion y experimentacion de tecnicas de composicion de pesos: el script graft_gsq_rco.py es reutilizable con cualquier fine-tune de solo atencion, lo que sirve para reproducir el injerto o aplicarlo a otros linajes.
- Investigacion sobre cuantizacion extrema: las cuatro variantes con sus metricas de KLD y RMS delta-p frente a la referencia BF16 permiten estudiar el compromiso tamano/calidad en MoE con expertos comprimidos.

## Benchmarks y rendimiento

Perplexity WikiText-2 y divergencia KL exacta medidas con llama-perplexity sobre 24 fragmentos (12.288 tokens, n_ctx=512, flash-attention FP16 en Vulkan), frente a la referencia nativa caveling-2-mini desempaquetada en BF16 (48,63 GiB, PPL 7,3610 ± 0,2384):

| Modelo | Tamano (GiB) | PPL WikiText-2 | KLD media vs BF16 | RMS delta-p | Mismo top-1 |
|---|---:|---:|---:|---:|---:|
| Caveling-2-Mini nativo BF16 (referencia) | 48,63 | 7,3610 ± 0,2384 | 0,000000 | 0,00% | 100,00% |
| Base UD-IQ4_XS (referencia) | 14,64 | 7,3739 ± 0,2391 | 0,005291 ± 0,000186 | 1,89% | 96,67% |
| Base GSQ-RCO IQ3_S (donante) | 10,63 | 7,5490 ± 0,2427 | 0,042648 ± 0,001296 | 5,85% | 90,88% |
| Caveling GSQ-RCO IQ3_S-attnQ8_0 | 10,83 | 7,5612 ± 0,2432 | 0,041627 ± 0,001395 | 5,69% | 91,08% |

La model card solo incluye la fila completa del IQ3_S; el resto de variantes se describe cualitativamente (mejor KLD que el donante, PPL 7,81 para Q2_K_XL) sin tabla completa en la informacion disponible. No se publican resultados de MMLU, HumanEval ni GSM8K absolutos en esta ficha, solo los deltas atribuidos al fine-tune Caveling (+5,0 en GSM8K, +8,0 en MMLU-Pro).

## Requisitos de hardware

- VRAM estimada para pesos: 9,28 GB (IQ2_S), 10,07 GB (Q2_K_XL), 10,87 GB (IQ3_XXS) y 11,64 GB (IQ3_S); anadir 0,33 GB si se usa mmproj y 0,48 GB si se usa DSpark.
- Cache KV adicional necesaria segun contexto; no disponible el calculo exacto por capa.
- Cabe en GPUs consumer de 12 GB (RTX 3060 12 GB, RTX 4070) con las variantes IQ2_S, Q2_K_XL e IQ3_XXS; la IQ3_S requiere 16 GB o memoria unificada para dejar margen de cache KV.
- GPUs de datacenter (A100, H100) no son necesarias para estas cuantizaciones; el modelo esta pensado para inferencia local.
- Despliegue via llama.cpp (formato GGUF v3, con soporte de imatrix y flash-attention); otros runners compatibles con GGUF como Ollama o LM Studio no se mencionan explicitamente en la informacion disponible.
- Throughput y latencia: no disponibles; la decodificacion especulativa DSpark esta soportada pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Caveling-GSQ-RCO (este) | 26,07 B (MoE) | no disponible | 9,28-11,64 GB | Apache 2.0 | Razonamiento conciso + atencion Q8_0, vision opcional |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF (donante) | 26,07 B (MoE) | no disponible | 10,63 GB (IQ3_S) | Apache 2.0 | Sin ajuste Caveling; KLD 0,042648 en IQ3_S |
| Base UD-IQ4_XS de Inkling-2-Mini | 26,07 B (MoE) | no disponible | 14,64-15,72 GB | Apache 2.0 | Mayor tamano, KLD 0,005291, sin razonamiento conciso |
| caveman-so/caveling-2-mini (BF16) | 26,07 B (MoE) | no disponible | 48,63 GiB | Apache 2.0 | Referencia de maxima calidad, no practico en consumer |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El modelo es una cuantizacion de 2-3 bits en los expertos MoE: la perplexity sube de 7,36 (BF16) a 7,55-7,81 segun variante, y el KLD frente a la referencia es de aproximadamente 0,04, muy superior al 0,005 de UD-IQ4_XS.
- Riesgo de alucinacion inherente al modelo base y acentuado por la compresion extrema; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones de los modelos base (thinkingmachines/Inkling-2-Mini y caveman-so/caveling-2-mini), que no se detallan mas alla de Apache 2.0 en esta ficha.
- El injerto modifica unicamente la atencion; cualquier comportamiento de los expertos MoE, routers y encoder de vision es identico al donante GSQ-RCO, con sus mismas limitaciones.
- Existe una variante hermana abliterada (Inkling-2-Mini-Caveling-Abliterated-GSQ-RCO-GGUF) con menor rechazo; esta version preserva la alineacion de seguridad del base, lo que puede implicar rechazos en consultas sensibles.
- No se dispone de datos sobre tool calling, agentes multi-paso ni contexto maximo verificado; conviene validar estos extremos antes de usarlo en produccion.
- El modelo se publico el 30 de noviembre de 2026 y solo tiene 2 likes y 3.977 descargas: ecosistema de validacion muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/jimbothigpen/Inkling-2-Mini-Caveling-GSQ-RCO-GGUF
- Variante abliterada: https://huggingface.co/jimbothigpen/Inkling-2-Mini-Caveling-Abliterated-GSQ-RCO-GGUF
- Donante GSQ-RCO: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Fine-tune Caveling: https://huggingface.co/caveman-so/caveling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUFs oficiales (mmproj y DSpark): https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Paper GSQ-RCO: arXiv:2604.18556
- Paper adicional: arXiv:2605.00649
