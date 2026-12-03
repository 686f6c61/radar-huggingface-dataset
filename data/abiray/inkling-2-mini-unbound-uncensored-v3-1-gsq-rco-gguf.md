# Abiray/Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-GGUF es una cuantización GGUF híbrida del modelo multimodal Inkling-2-Mini, publicada por el usuario Abiray. Combina dos linajes: por un lado, la variante "Unbound" de nokeepai, que elimina los mecanismos de rechazo (abliterated) y aplica una corrección de bucles de razonamiento ("Prime thinking-loop fix"); por otro, la cuantización GSQ-RCO de ISTA-DASLab, que emplea cuantización dinámica no uniforme Gumbel-Softmax (GSQ) junto con optimización riemanniana restringida (RCO) para preservar hasta el 99,2 % del rendimiento del modelo base en un espacio de 2,75–3,50 bits por peso.

El resultado es un modelo de 26.070 millones de parámetros totales con arquitectura Mixture-of-Experts (MoE), pipeline image-text-to-text y licencia Apache 2.0, distribuido en cuatro cuantizaciones que van de 9,28 GB a 11,64 GB en disco. El autor verifica mediante SHA-256 los 704 tensores del GGUF y realiza un injerto selectivo de atención: copia bit-exacta de las capas de atención en Q8_0 desde Unbound v3.1, mientras preserva íntegros los 3.072 expertos enrutados de ISTA-DASLab y el backbone en BF16/F32.

La relevancia actual del modelo radica en su enfoque de "zero-downgrade": demuestra que es posible fusionar un ajuste de comportamiento (uncensoring) con una cuantización agresiva de precisión mixta sin degradar la fidelidad respecto al modelo de referencia Q8_0, con una divergencia KL media de 0,0421 y un 91,86 % de coincidencia Top-1 en la variante IQ3_S. Está pensado para ejecución local en llama.cpp con GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal image-text-to-text, con capas de atención con proyecciones convolucionales (attn_k_conv_proj, attn_v_conv_proj), attention sink y controladores de bucle |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO en IQ3_S, IQ3_XXS, Q2_K_XL e IQ2_S; atención injertada en Q8_0; backbone en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con verificacion SHA-256 de los 704 tensores |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura Mixture-of-Experts con 24 capas, 3.072 expertos enrutados y componentes auxiliares poco habituales: proyecciones convolucionales en las claves y valores de atención (attn_k_conv_proj, attn_v_conv_proj), una proyección de attention sink (attn_sink_proj), un tensor de atención relativa (attn_rel) y tres controladores de bucle que gestionan el razonamiento iterativo ("thinking loop"). El pipeline es image-text-to-text, por lo que integra un codificador visual además del tronco de lenguaje.

El proceso de construcción de esta ficha es un injerto selectivo verificado criptográficamente: 120 tensores de atención (attn_q, attn_k, attn_v, attn_gate, attn_output en las 24 capas) se copian bit-exactos desde Inkling-2-Mini-Unbound-v3.1-Q8_0, lo que transfiere el uncensoring y la parte de atención del parche anti-bucle Prime; 48 tensores de expertos MoE se conservan bit-exactos de la cuantización GSQ-RCO de ISTA-DASLab; 56 tensores de control (attn_rel, attn_sink_proj, attn_k_conv_proj, attn_v_conv_proj) se mantienen en BF16 sin pérdida; y 480 tensores de backbone, embeddings, routers F32, ShortConvs, normas y controladores de bucle se preservan también bit-exactos. La parte de expertos del parche Prime se omite intencionadamente (habría destruido la compresión GSQ-RCO), lo que supone una actualización relativa L2 de ~1,31 % no aplicada en esos tensores. La cuantización GSQ-RCO combina Gumbel-Softmax dinámico no uniforme con optimización riemanniana restringida para asignar bits por tensor de forma adaptativa. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de modo "thinking" (razonamiento explícito) que el parche v3.1 optimiza para reducir bucles.
- Procesamiento multimodal image-text-to-text: acepta imágenes junto con texto como entrada (pipeline declarado).
- Razonamiento multi-paso y depuración iterativa: la model card reporta 100 % de éxito en pruebas de depuración multi-turno duras.
- Comportamiento "uncensored": 0 rechazos en 263 solicitudes sensibles de un conjunto de evaluación, con 87,8 % de respuestas útiles con thinking activado.
- Reducción de bucles de razonamiento: el parche v3.1 baja los bucles en prompts propensos del 44,3 % al 13,6 % y los bucles generales del 3,8 % al 1,7 % a temperatura 0,6.
- Ejecución local en llama.cpp con soporte de cuantizaciones de 2 y 3 bits.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede mantener conversaciones multi-turno sobre temas que los modelos alineados rechazan, gracias a la eliminación de rechazos (0/263) y a la preservación del uncensoring en las capas de atención. Adecuado para investigación en seguridad y análisis de comportamiento de modelos.
- Depuración de código iterativa: la model card reporta 100 % de éxito en escenarios de depuración multi-turno exigentes, lo que lo hace útil como asistente de desarrollo que recibe trazas de error, propone correcciones y las refina en sucesivas rondas.
- Análisis de imágenes con descripción textual: al ser un modelo image-text-to-text, puede emplearse para extraer descripciones, responder preguntas sobre capturas o clasificar contenido visual acompañado de instrucciones textuales, ejecutándose en local.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes IQ2_S (9,28 GB) y Q2_K_XL (10,07 GB) caben en GPUs de 12 GB de VRAM con contexto largo, lo que permite prototipado sin infraestructura de servidor.
- Evaluación de técnicas de cuantización: investigadores que estudien GSQ-RCO o métodos de precisión mixta pueden usar este repositorio como referencia reproducible, con métricas de KLD, perplejidad y correlación log-PPL publicadas frente al Q8_0.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o material que aborde temas sensibles, aprovechando la ausencia de rechazos y el modo thinking para mantener coherencia en textos largos.
- Investigación sobre bucles de razonamiento: el parche anti-bucle y sus métricas (reducción del 44,3 % al 13,6 %) lo convierten en un banco de pruebas para estudiar la estabilidad del razonamiento iterativo en modelos MoE.

## Benchmarks y rendimiento

Fidelidad de cuantización frente a Inkling-2-Mini-Unbound-v3.1-Q8_0 (27,8 GB, PPL de referencia 8,9361), medida con `llama-perplexity --kl-divergence` sobre WikiText-2 (12 × 512 chunks):

| Fichero | Tamano en disco | Tamano en GPU | PPL WikiText-2 | KLD media | KLD mediana | Top-1 coincidente | Correlacion log-PPL |
|---|---|---|---|---|---|---|---|
| IQ3_S | 11,64 GB | ~10,71 GB | 9,1926 | 0,0421 | 0,0173 | 91,86 % | 98,94 % |
| IQ3_XXS | 10,87 GB | ~9,94 GB | 9,1902 | 0,0598 | 0,0260 | 89,71 % | 98,61 % |
| Q2_K_XL | 10,07 GB | ~9,14 GB | 9,3787 | 0,0847 | 0,0368 | 87,68 % | 98,14 % |
| IQ2_S | 9,28 GB | ~8,35 GB | 9,7049 | 0,1248 | 0,0539 | 85,20 % | 97,39 % |

El tensor `token_embd.weight` (0,93 GB, BF16) permanece en RAM del sistema en llama.cpp independientemente de `-ngl`. La comparación frente a las cuantizaciones stock de ISTA-DASLab muestra una KLD consistente de 0,052–0,059 y una correlación log-PPL superior al 99,4 % en las cuatro anchuras de bits. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~8,35 GB (IQ2_S) y ~10,71 GB (IQ3_S) en GPU, más 0,93 GB del tensor de embeddings que llama.cpp mantiene en RAM del sistema.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para las variantes de 2–3 bits; A100 o H100 no son necesarias para estas cuantizaciones.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs de 12 GB de VRAM; IQ2_S e IQ3_XXS dejan margen para contexto largo.
- Opciones de despliegue: llama.cpp (mainline), con soporte de `llama-perplexity` y `-ngl`; compatible con endpoints (tag `endpoints_compatible`). Otras opciones (vLLM, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO (este) | 26,07 mil M (MoE) | no disponible | IQ2_S a IQ3_S, atencion Q8_0 | Apache 2.0 | Fusion uncensored + GSQ-RCO, 704 tensores verificados |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,07 mil M (MoE) | no disponible | GSQ-RCO (2,75–3,50 bpw) | Apache 2.0 | Base cuantizada sin uncensoring; referencia de fidelidad |
| nokeepai/Inkling-2-Mini-Unbound (v3.1) | 26,07 mil M (MoE) | no disponible | Q8_0 (27,8 GB) | Apache 2.0 | Uncensored con parche anti-bucle; referencia de comportamiento |
| Abiray/Inkling-2-Mini-Uncensored-Ortho-GGUF | 26,07 mil M (MoE) | no disponible | AP-IQ2_XXS (8,61 GB), AP-Q3_K_XL (13,70 GB), GSQ-RCO | Apache 2.0 | Sucesor con preservacion completa de expertos y fusion ortogonal |

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": no aplica rechazos ante solicitudes sensibles, lo que lo hace inadecuado para despliegues de cara al público sin capas de moderación externas.
- Riesgo elevado de alucinación inherente a los modelos de lenguaje; la ausencia de rechazos puede agravar la presentación de información falsa con aparente seguridad.
- La parte de expertos del parche anti-bucle Prime se omite intencionadamente, por lo que la reducción de bucles en los tensores de expertos no está aplicada; el autor remite a la variante Ortho como sucesora que corrige esto.
- Existe una versión más reciente (Inkling-2-Mini-Uncensored-Ortho-GGUF) que preserva el 100 % de los expertos MoE y elimina los bucles de razonamiento; este repositorio debe considerarse una versión anterior.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros traslada al desplegador toda la responsabilidad legal y ética sobre el contenido generado.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe más allá del inglés.
- Longitud de contexto no especificada en la información disponible; el rendimiento con contextos muy largos no está validado.
- Requiere llama.cpp mainline reciente; las variantes Ortho mencionan compatibilidad con builds b12818+, lo que sugiere que builds antiguos pueden fallar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Abiray/Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Variante Unbound de nokeepai: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Sucesor Ortho: https://huggingface.co/Abiray/Inkling-2-Mini-Uncensored-Ortho-GGUF
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
