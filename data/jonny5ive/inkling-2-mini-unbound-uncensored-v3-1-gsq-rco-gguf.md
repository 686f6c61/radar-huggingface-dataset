# Jonny5ive/Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-GGUF es una fusión quirúrgica de pesos publicada por el usuario Jonny5ive sobre el modelo multimodal Inkling-2-Mini de thinkingmachines. Combina dos linajes: por un lado, la variante Unbound v3.1 de nokeepai, que aplica abliteration (eliminación de la dirección de rechazo en la atención) y un parche anti-bucle de razonamiento; por otro, los expertos en cuantización GSQ-RCO de ISTA-DASLab, que emplean Gumbel-Softmax Quantization no uniforme y optimización riemanniana restringida para conservar hasta el 99,2% del rendimiento base en 2,75-3,50 bits por peso. El resultado es un GGUF de 26.070 millones de parámetros totales con arquitectura de mezcla de expertos (MoE), pipeline image-text-to-text y licencia Apache 2.0.

El ensamblaje es un injerto selectivo verificado con SHA-256 sobre los 704 tensores: 120 tensores de atención (attn_q, attn_k, attn_v, attn_gate, attn_output en las 24 capas) se copian bit-exact desde el Q8_0 de Unbound v3.1, mientras que los 3.072 expertos MoE enrutados y el backbone (routers F32, ShortConvs, normas, controladores de bucle y embeddings BF16) se preservan bit-exact desde ISTA-DASLab. La parte de los expertos del add-on Prime de v3.1 se omite deliberadamente para no destruir la compresión GSQ-RCO.

El modelo es relevante porque ofrece, en un único archivo de 9,28-11,64 GB, un modelo multimodal MoE sin censura con decodificación en llama.cpp, pensado para GPUs de consumo de 12 GB. La model card reporta métricas de fidelidad de cuantización frente al Q8_0 de referencia (KLD medio de 0,0421 en IQ3_S, Top-1 coincidente del 91,86%) y una reducción de bucles de razonamiento del 44,3% al 13,6% en prompts propensos a bucle respecto a versiones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), atención con proyecciones relacionales y controladores de bucle (3x loop controllers) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible (la model card menciona 3.072 expertos MoE enrutados, sin cifra de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (2,75-3,50 bpw); atención en Q8_0, backbone y embeddings en BF16, routers en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); repo de 42,9 GB con múltiples archivos |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de tipo image-text-to-text con mezcla de expertos: 24 capas con atención que incluye proyecciones relacionales (attn_rel), attention sink (attn_sink_proj) y convoluciones de proyección K y V (attn_k_conv_proj, attn_v_conv_proj), además de tres controladores de bucle que gestionan el razonamiento iterativo. Los 3.072 expertos enrutados se distribuyen en capas MoE con routers en F32 (ffn_gate_inp) y ShortConvs. El modelo base es thinkingmachines/Inkling-2-Mini, sobre el que se aplican dos procesos independientes: la abliteration de Unbound (que modifica únicamente los tensores de atención) y la compresión GSQ-RCO de ISTA-DASLab (que calibra los expertos con cuantización Gumbel-Softmax no uniforme y optimización riemanniana restringida).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta ficha es el método de fusión: un injerto atención-solo con verificación SHA-256 tensor a tensor (704/704) y sin degradación de precisión, que transfiere el 100% del efecto de des-censura de Unbound (que actúa solo sobre atención) y la porción de atención del parche anti-bucle Prime v3.1, manteniendo intactos los expertos comprimidos. La model card cita dos artículos (arXiv:2604.18556 y arXiv:2605.00649) como referencia de las técnicas GSQ y RCO, si bien no se detalla su contenido.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de modo de razonamiento (thinking) y etiquetas think.
- Procesamiento de imagen y texto (pipeline image-text-to-text), es decir, entrada multimodal con salida de texto.
- Razonamiento multi-paso con controladores de bucle y parche anti-bucle Prime v3.1, que reduce los bucles de razonamiento en prompts propensos.
- Depuración de código multi-turno: la model card reporta un 100% en pruebas de depuración multi-turno difíciles sobre el conjunto de evaluación de Unbound v3.1.
- Comportamiento sin censura (abliterated/uncensored): 0 rechazos sobre 263 peticiones sensibles y 87,8% de respuestas útiles con thinking activado en el conjunto de retención de Unbound v3.1.
- Compatibilidad con endpoints y con llama.cpp; etiquetas de tool calling y function calling no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistencia conversacional sin filtros en entornos de investigación: el modelo mantiene conversaciones multi-turno con razonamiento explícito y sin rechazos, adecuado para estudiar comportamiento de modelos abliterated en condiciones controladas.
- Depuración de código interactiva: con el 100% reportado en depuración multi-turno difícil, se puede usar como asistente de debugging en un IDE o pipeline, iterando sobre trazas de error y parches.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, permite extraer y razonar sobre capturas, diagramas o formularios combinados con instrucciones textuales.
- Evaluación de robustez y alineación: su naturaleza uncensored y sus métricas de bucle lo convierten en banco de pruebas para medir derivas de razonamiento y comportamientos de rechazo frente a modelos alineados.
- Despliegue en estación de trabajo con GPU de 12 GB: los archivos IQ2_S (9,28 GB) y Q2_K_XL (10,07 GB) caben en VRAM de 12 GB con contexto largo, lo que permite prototipado local sin infraestructura de servidor.
- Generación de contenido creativo y role-play: la ausencia de censura y el modo thinking permiten narrativa extendida y personajes consistentes en sesiones largas.
- Inferencia en CPU/GPU híbrida con llama.cpp: el embedding BF16 (0,93 GB) permanece en RAM del sistema, lo que reduce el consumo de VRAM y facilita ejecución en equipos modestos.

## Benchmarks y rendimiento

Fidelidad de cuantización frente a Inkling-2-Mini-Unbound-v3.1-Q8_0 (27,8 GB, PPL de referencia 8,9361), medida con llama-perplexity --kl-divergence sobre WikiText-2 (12 x 512 chunks):

| Archivo | Tamano total (en GPU) | PPL WikiText-2 | KLD medio vs Q8_0 | KLD mediana | Top-1 coincidente | Correlacion log-PPL |
|---|---|---|---|---|---|---|
| IQ3_S | 11,64 GB (~10,71 GB) | 9,1926 | 0,0421 | 0,0173 | 91,86% | 98,94% |
| IQ3_XXS | 10,87 GB (~9,94 GB) | 9,1902 | 0,0598 | 0,0260 | 89,71% | 98,61% |
| Q2_K_XL | 10,07 GB (~9,14 GB) | 9,3787 | 0,0847 | 0,0368 | 87,68% | 98,14% |
| IQ2_S | 9,28 GB (~8,35 GB) | 9,7049 | 0,1248 | 0,0539 | 85,20% | 97,39% |

Comparativa frente a los cuantizados stock de ISTA-DASLab (misma partición WikiText-2):

| Cuantizacion | Tamano ISTA | Tamano v3.1 (diferencia) | PPL ISTA | PPL v3.1 | KLD medio vs ISTA | Top-1 coincidente | Correlacion log-PPL |
|---|---|---|---|---|---|---|---|
| IQ3_S | 11,43 GB | 11,64 GB (+210 MB) | 8,6167 | 9,1926 | 0,0537 | 93,95% | 99,40% |
| IQ3_XXS | 10,61 GB | 10,87 GB (+263 MB) | 8,6454 | 9,1902 | 0,0524 | 94,12% | 99,43% |
| Q2_K_XL | 9,79 GB | 10,07 GB (+282 MB) | 8,8607 | 9,3787 | 0,0591 | 94,28% | 99,40% |
| IQ2_S | 8,98 GB | 9,28 GB (+299 MB) | 9,1878 | 9,7049 | 0,0576 | 93,99% | 99,46% |

Métricas de comportamiento de Unbound v3.1 citadas en la model card: 87,8% de respuestas útiles con thinking activado, 0/263 rechazos, 100% en depuración multi-turno difícil, mediana de tokens de pensamiento reducida de 344 a 184, bucles en prompts propensos reducidos del 44,3% al 13,6% y bucles generales del 3,8% al 1,7% a temp=0,6 (3,1% a 0,8% a temp=1,0). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~8,35 GB (IQ2_S), ~9,14 GB (Q2_K_XL), ~9,94 GB (IQ3_XXS), ~10,71 GB (IQ3_S); el embedding BF16 de 0,93 GB queda en RAM del sistema y no consume VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB, RTX 4090 24 GB para los cuantizados de 2-3 bits; A100 y H100 para despliegues con contexto largo o mayor paralelismo.
- Cabe en GPU de consumo: sí, desde 12 GB de VRAM con IQ2_S y Q2_K_XL; los archivos IQ3 requieren 12 GB ajustados o 16 GB para margen.
- Opciones de despliegue: llama.cpp (formato nativo, con soporte de -ngl para offload de capas), Ollama y servidores compatibles con endpoints; vLLM y TGI no están confirmados para este formato GGUF en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO (este) | 26,07 mil millones | no disponible | GGUF (IQ2_S a IQ3_S) | Apache 2.0 | Fusión uncensored + GSQ-RCO, 9,28-11,64 GB |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,07 mil millones (mismo base) | no disponible | GGUF | Apache 2.0 | Cuantizado stock sin abliteration; PPL 8,62-9,19 |
| nokeepai/Inkling-2-Mini-Unbound (v3.1) | 26,07 mil millones (mismo base) | no disponible | safetensors/GGUF Q8_0 | Apache 2.0 | Variante uncensored con parche anti-bucle; referencia Q8_0 de 27,8 GB |
| thinkingmachines/Inkling-2-Mini | 26,07 mil millones (mismo base) | no disponible | safetensors | no disponible | Modelo base original multimodal |

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo en la atención, lo que puede degradar la alineación de seguridad y producir contenido dañino, sesgado o inapropiado sin filtro; no es apto para aplicaciones de cara al público sin capas de moderación externas.
- Riesgo de alucinación inherente a los modelos de 26 mil millones de parámetros y agravado por la cuantización de 2-3 bits: el KLD medio de 0,0421-0,1248 frente al Q8_0 implica una deriva medible en la distribución de salida.
- Los bucles de razonamiento persisten en el 13,6% de los prompts propensos y el 1,7% de los generales a temp=0,6, según la propia model card; conviene monitorizar y limitar la longitud de pensamiento en producción.
- La omisión deliberada de la porción de expertos del add-on Prime v3.1 implica que el parche anti-bucle no es completo: solo se transfiere su componente de atención.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar comportamiento multilingüe ni ventanas largas sin pruebas propias.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los linajes intermedios deben verificarse por separado; la model card no detalla restricciones adicionales.
- El repositorio tiene 0 likes y 2.506 descargas, con fecha de creación y actualización idénticas (2026-12-02), lo que sugiere una publicación reciente sin validación comunitaria extensa.
- La verificación SHA-256 cubre los 704 tensores del ensamblaje, pero no sustituye a una evaluación de calidad en el dominio de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jonny5ive/Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizado GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Variante Unbound de nokeepai: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Paper GSQ (citado en la model card): arXiv:2604.18556
- Paper RCO (citado en la model card): arXiv:2605.00649
