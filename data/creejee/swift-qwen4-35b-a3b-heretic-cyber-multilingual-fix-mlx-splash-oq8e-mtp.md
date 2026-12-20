# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp es un checkpoint derivado (merge) publicado por el usuario CreeJee sobre la familia Qwen4-35B-A3B, una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos. El modelo combina mediante fusion ortogonal en precision FP64 varias fuentes: el tronco de razonamiento conciso Swift (ukisai), la reduccion de rechazos Heretic (OS-Software), dos fine-tunes de ciberseguridad ofensiva y defensiva (Blackfrost-AI Cyber-Frost y rezraf Cyber v3) y correcciones multilingues/anti-fuga de coreano (Baguvics y LPFchan). El resultado es un modelo "uncensored" orientado a investigacion autorizada en seguridad, red-team, blue-team y AppSec.

La pieza tecnica mas destacable es la congelacion total de las 150 capas recurrentes Gated DeltaNet (linear_attn), lo que preserva la recurrencia de contexto largo (hasta 1M de tokens segun la model card) mientras se editan unicamente 160 modulos no recurrentes (QSA y shared_expert). El checkpoint se distribuye en formato MLX de 8 bits (oQ8e-mtp) con 13 shards y unos 57,8 GiB en disco, pensado para ejecucion en Apple Silicon con offload de embeddings (PLE) a SSD. Su relevancia actual radica en ser un ejemplo avanzado de merging quirurgico con proyeccion ortogonal, verificacion SHA-256 por tensor y control de re-cuantizacion, aunque con advertencias serias sobre sesgos, alucinacion y uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida Qwen4 (QSA no recurrente + Gated DeltaNet recurrente) |
| Parametros totales | 35B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | Hasta 1M de tokens (recurrencia Gated DeltaNet, segun model card) |
| Tipos de cuantizacion | 8-bit MLX (oQ8e-mtp); prototipo 4-bit referenciado |
| Idiomas soportados | No disponible (incluye correcciones para coreano/CJK) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 13 shards, ~57,8 GiB) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE hibrida de Qwen4 con 35B totales y 3B activos. Combina 40 modulos QSA (atencion no recurrente) con 150 modulos linear_attn de tipo Gated DeltaNet, lo que permite una recurrencia de contexto muy largo (hasta 1M de tokens) con trazas think mas cortas. El merge se realizo en FP64 mediante proyeccion ortogonal de subespacios: se congelaron al 100% las 150 capas recurrentes Gated DeltaNet (16 de ellas out_proj con Heretic+Baguvics, el resto intactas) para evitar bucles y degradacion de la recurrencia, y se editaron 160 matrices no recurrentes (QSA y shared_expert) con escalas ponderadas: QSA 0,35, shared_expert 0,25 y linear_attn 0,0.

Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. Si se detallan las fuentes del merge: el tronco Swift de ukisai, 44 writers Heretic de OS-Software (top-6 direcciones SVD protegidas), Cyber-Frost (rango 32 SVD) y rezraf Cyber v3 (r=32, alpha=32, con Fable-5 Coding/Tool-Use y Dr. GRPO anti-bucle), mas las LoRA de correccion de fuga en coreano/CJK (Baguvics y LPFchan v3.2). La model card reporta metricas de verificacion: cosine de pesos minimo 0,999885 y medio 0,999944 en 176 modulos parcheados, residual ortogonal maximo 1,63e-16, y payload total de 62.090.498.682 bytes en 3.260 claves.

## Capacidades

- Generacion de texto y razonamiento conciso con trazas think reducidas ("Swift").
- Capacidad multimodal de imagen-a-texto (pipeline image-text-to-text, tag vision).
- Razonamiento de codigo y uso de herramientas (tool calling/function calling, segun la fuente Fable-5 Coding/Tool-Use de rezraf).
- Conocimiento de ciberseguridad ofensiva (red-team, reversing, bug-hunting) y defensiva (blue-team, AppSec, reglas YARA).
- Comportamiento "uncensored"/abliterated: reduccion direccional de rechazos (Heretic).
- Soporte multilingue con correccion especifica anti-fuga para coreano/CJK.
- Recurrencia de contexto largo (hasta 1M tokens) mediante Gated DeltaNet congelada.
- Capacidad de decodificacion especulativa/MTP (tag mtp, dflash2) orientada a acelerar inferencia.

## Casos de uso

- Analisis de vulnerabilidades en laboratorios autorizados: el modelo puede asistir en revision de codigo, identificacion de patrones de exploit y redaccion de informes tecnicos gracias a su fine-tune de reversing y bug-hunting, siempre en entornos controlados.
- Generacion de reglas de deteccion (YARA/Sigma): su componente blue-team/AppSec permite redactar y depurar reglas de deteccion a partir de muestras o descripciones de incidentes.
- Red-team y CTF: adecuado para laboratorios de seguridad ofensiva y competiciones CTF donde se requiere razonamiento sobre vectores de ataque sin filtros de rechazo.
- Investigacion de seguridad local y unaligned research: su naturaleza uncensored lo hace util para estudiar comportamiento de modelos sin alineacion en entornos aislados.
- Analisis de logs y triaje SecOps: el fine-tune rezraf reporta Rook-SecOps y SecLog-Bench, lo que permite asistir en interpretacion de eventos y alertas.
- Razonamiento multimodal en entornos Apple Silicon: al ser un modelo MLX con vision, puede usarse para describir capturas, diagramas de red o interfaces en flujos de analisis local.
- Asistencia de codigo en pipelines locales: con tool calling y contexto largo, puede integrarse en flujos de revision de codigo o generacion de scripts en maquinas Apple con memoria unificada amplia.

## Benchmarks y rendimiento

La model card cita resultados de los modelos fuente (no del merge final verificado de forma independiente):

| Benchmark | Resultado | Fuente / notas |
|---|---|---|
| SecBench EN (Q4) | 83,0% | rezraf Cyber v3 (upstream) |
| SecBench EN (BF16) | 78,0% | rezraf Cyber v3 (upstream) |
| Rook-SecOps | 96,1% | rezraf Cyber v3 (upstream) |
| SecLog-Bench | 36,1% | rezraf Cyber v3 (upstream) |
| Bucles (loops) | 0 | rezraf Cyber v3 (upstream) |

No se han publicado resultados de benchmarks propios del merge final en la informacion disponible; los datos anteriores corresponden a los checkpoints fuente.

## Requisitos de hardware

- VRAM/memoria estimada: ~57,8 GiB en disco y ~36,3 GiB residentes con offload PLE a SSD (segun model card, en 8-bit MLX). No se dispone de estimacion verificada de VRAM por cuantizacion adicional.
- GPU recomendadas: el checkpoint es MLX (Apple Silicon), por lo que el objetivo principal son equipos Mac con memoria unificada amplia (>= 48-64 GB recomendable para 8-bit; el offload PLE reduce el requisito residente). No esta pensado para CUDA/A100/H100 en este formato.
- Cabe en GPU consumer: en Apple Silicon de gama alta (Mac Studio/MacBook Pro con memoria unificada grande) si; en GPUs consumer NVIDIA no aplica directamente por el formato MLX.
- Opciones de despliegue: MLX (libreria declarada), con soporte de decodificacion especulativa MTP/dflash2 citado en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp (este) | 35B / 3B activos | Hasta 1M | Uncensored + ciberseguridad + multilingue, MLX 8-bit | Apache 2.0 | Hugging Face (MLX) |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B activos | Hasta 1M | Tronco base Swift | Apache 2.0 (segun base) | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B activos | Hasta 1M | Reduccion de rechazos (Heretic) | Apache 2.0 (segun base) | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / 3B activos | Hasta 1M | Ciberseguridad ofensiva/defensiva | Apache 2.0 (segun base) | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B / 3B activos | Hasta 1M | Ciberseguridad red-team | Apache 2.0 (segun base) | Hugging Face |

La comparativa se basa en la denominacion y metadatos de los modelos fuente; no hay datos de benchmarks comparativos publicados del merge frente a los upstream en la informacion disponible.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: la reduccion de rechazos implica mayor probabilidad de generar contenido sensible o inapropiado; no debe exponerse sin filtros a usuarios finales no confiables (aviso explicito del autor).
- Riesgo de alucinacion: como todo LLM, puede inventar codigo, exploits, reglas o referencias; requiere validacion humana en contextos de seguridad.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los merges de fine-tunes pueden amplificar sesgos de dominio (seguridad ofensiva).
- Limitaciones de contexto e idioma: aunque declara hasta 1M de tokens y correcciones para coreano/CJK, no hay evaluaciones independientes de calidad multilingue; los idiomas soportados figuran como "no disponibles".
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso responsable de un modelo uncensored con conocimiento ofensivo debe restringirse a investigacion autorizada; el autor advierte explicitamente contra uso malicioso.
- Caveats de produccion: formato MLX limita el despliegue a Apple Silicon; el offload PLE a SSD puede degradar latencia; el recuento de parametros no esta verificado y el tamano de repo (72,4 GB) es elevado.
- Verificacion: las metricas de fidelidad y ortogonalidad provienen de la model card del autor; no hay evaluacion independiente del merge final.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelo base ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base OS-Software Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base Blackfrost-AI Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo base rezraf Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Modelo base mlx-community oQ8e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- LoRA Baguvics langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA LPFchan Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Checkpoint intermedio del autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
