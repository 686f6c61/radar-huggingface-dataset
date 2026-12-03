# flashback2k/FlashLM-1.5B-A0.3B

## Resumen

FlashLM-1.5B-A0.3B es un modelo de lenguaje de pesos abiertos publicado por el usuario flashback2k bajo la arquitectura ACED (Asymmetric Context-Encoder Decoder), desarrollada en el marco del proyecto FlashInference. Se trata de un prototipo de investigación que combina un encoder de contexto con coste lineal y atención de ventana deslizante con un decoder de tipo Mixture-of-Experts de 16 expertos y activación Top-2. El modelo totaliza 1.515.661.041 parámetros, de los cuales aproximadamente 0.300 millones se activan por token, lo que lo sitúa en la categoría de modelos MoE de gran eficiencia computacional.

El modelo se distribuye con licencia Apache 2.0 y soporta inglés y ruso, además de código, gracias a un tokenizador ByteLevel BPE de 64K entradas. Su propuesta principal es ofrecer contexto largo (hasta 128K tokens) con un consumo de memoria KV muy reducido (~32 MB en Q8kQ4v) y velocidades de decodificación notables en hardware de consumo, como un iGPU AMD Radeon 680M (118,27 tok/s). Estas cifras lo hacen interesante para escenarios de despliegue local con requisitos de memoria ajustados.

Es relevante ahora porque demuestra que es posible separar el coste del contexto largo del coste de generación mediante una arquitectura asimétrica encoder-decoder, algo poco común en modelos abiertos de este tamaño. No obstante, se trata de un checkpoint temprano de investigación (5.240 millones de tokens de preentrenamiento y 260 pasos de LoRA SFT), por lo que su madurez y calidad final están por validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACED (Asymmetric Context-Encoder Decoder): encoder con linear delta-rule (KDA) y Sliding-Window Attention; decoder Transformer MoE con Global Cross-Attention y Self-SWA |
| Parametros totales | 1.515.661.041 (1,515B) |
| Parametros activos | ~0,3B por token (MoE Top-2 sobre 16 expertos) |
| Longitud de contexto | 128K tokens (referenciado en la model card) |
| Tipos de cuantizacion | IQ4_XS (882 MB, calibrada con imatrix); KV cache Q8kQ4v |
| Idiomas soportados | Ingles (en), ruso (ru); tokenizador entrenado tambien para codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tag del repo); safetensors referenciado para el conteo de parametros |

## Arquitectura y entrenamiento

La arquitectura ACED separa el procesamiento del contexto de la generación. El encoder emplea una regla delta lineal (KDA) con coste O(1) por token, combinada con Sliding-Window Attention (SWA), y produce un estado KV global unificado (`KV_global`) cuantizado en Q8kQ4v que ocupa aproximadamente 32 MB a 128K de contexto. El decoder consta de 16 capas: 15 de Global Cross-Attention que consultan ese estado global y 1 de Self-SWA. La componente MoE usa 16 expertos con enrutamiento Top-2 y entrenamiento sin pérdida auxiliar (AuxLossFree), lo que evita el coste habitual de balanceo de expertos.

El entrenamiento se describe como un checkpoint temprano de investigación: 5.240 millones de tokens de preentrenamiento y un ajuste LoRA SFT de 260 pasos. No se detalla la composición del dataset ni si hubo fases de RLHF o DPO. El tokenizador es un ByteLevel BPE de 64K entradas orientado a inglés, ruso y código. La innovación técnica destacable es la asimetría encoder-decoder, que desacopla el coste de memoria del contexto largo del coste de decodificación, permitiendo ventanas de 128K con una caché KV de solo decenas de megabytes.

## Capacidades

- Generación de texto en inglés y ruso con soporte de código gracias al tokenizador multilingüe.
- Contexto largo de hasta 128K tokens con huella de memoria KV reducida (~32 MB en Q8kQ4v).
- Decodificación eficiente en hardware de consumo, incluidos iGPU y CPU, con velocidades verificadas por el autor.
- Arquitectura MoE con activación Top-2, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño total.
- Soporte de cuantización GGUF IQ4_XS calibrada con imatrix para despliegue en llama.cpp y entornos compatibles.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue local en portátiles con iGPU: gracias a sus 118,27 tok/s de decodificación en una Radeon 680M y a un peso IQ4_XS de 882 MB, puede ejecutarse en equipos sin GPU dedicada para asistentes de texto offline.
- Procesamiento de documentos largos en ruso e inglés: la ventana de 128K con KV de ~32 MB permite resumir o extraer información de contratos, informes o artículos extensos sin fragmentación agresiva.
- Servicio de inferencia en CPU para entornos sin acelerador: los 59,98 tok/s en un Ryzen 7 7735U y 52,41 tok/s en un Xeon E5-2686 v4 lo hacen viable para backends de bajo coste con concurrencia moderada.
- Prototipado de investigación en arquitecturas híbridas: sirve como banco de pruebas para estudiar el comportamiento de encoders lineales con cross-attention global en tareas de contexto largo.
- Generación de código asistida en local: el tokenizador incluye soporte de código y el modelo cabe en memoria de sistemas modestos, útil para autocompletado en IDE sin conexión.
- Evaluación de técnicas de cuantización: al publicarse en GGUF IQ4_XS con calibración imatrix, es útil para comparar degradación de calidad frente a precisión completa en un MoE pequeño.
- Experimentación con enrutamiento MoE sin pérdida auxiliar: permite analizar el balanceo de expertos en un modelo de 16 expertos y Top-2 en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta velocidades de inferencia verificadas localmente:

| Hardware | Modo | Prefill | Decode |
|---|---|---|---|
| AMD Radeon 680M (iGPU, Vulkan) | IQ4_XS, Q8kQ4v | 2.231 tok/s (512 tok); 3.597 tok/s (2048 tok) | 118,27 tok/s |
| AMD Ryzen 7 7735U (CPU) | IQ4_XS, Q8kQ4v | no disponible | 59,98 tok/s |
| Intel Xeon E5-2686 v4 (CPU) | IQ4_XS, Q8kQ4v | no disponible | 52,41 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint IQ4_XS ocupa 882 MB; con overhead de runtime y caché KV Q8kQ4v (~32 MB a 128K) se puede operar por debajo de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: no se especifican GPU dedicadas en la documentación; el autor valida iGPU AMD Radeon 680M con Vulkan. Cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente para IQ4_XS.
- Cabe en GPU de consumo: sí, con amplio margen; también en iGPU y CPU.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF; el tag `endpoints_compatible` sugiere integración con servicios de endpoints. No se confirma soporte de vLLM, TGI u Ollama.
- Latencia y throughput: 118,27 tok/s de decodificación en Radeon 680M, 59,98 tok/s en Ryzen 7 7735U y 52,41 tok/s en Xeon E5-2686 v4; prefill de 2.231 tok/s (512 tokens) y 3.597 tok/s (2048 tokens) en la iGPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificables de modelos comparables en la información proporcionada. A continuación se indica una comparación estructural con alternativas de tamaño y propósito similares, marcando como "no disponible" los campos sin datos confirmados:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| FlashLM-1.5B-A0.3B | 1,515B | ~0,3B | 128K | Apache 2.0 | GGUF, safetensors |
| Alternativa MoE pequena (p. ej. familia Qwen MoE) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa densa ~1,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información disponible modelos comparables con datos verificables de rendimiento, por lo que la comparativa cuantitativa queda pendiente.

## Limitaciones y advertencias

- Checkpoint temprano de investigación: solo 5.240 millones de tokens de preentrenamiento y 260 pasos de LoRA SFT, insuficiente para garantizar calidad en producción.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni tareas estándar, lo que impide evaluar su calidad real.
- Idiomas limitados: solo inglés y ruso están declarados; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: al ser un modelo pequeño y con entrenamiento limitado, la probabilidad de generar contenido incorrecto es alta.
- Sesgos desconocidos: no se documenta la composición del dataset ni procesos de alineación, por lo que no se pueden evaluar sesgos.
- Capacidades no documentadas: no se confirma soporte de tool calling, agentes, visión ni modo thinking.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un prototipo sin validación, su uso en producción conlleva riesgo técnico.
- Compatibilidad de despliegue limitada: solo se confirma GGUF; no hay evidencia de integración con vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/flashback2k/FlashLM-1.5B-A0.3B
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos del proyecto FlashInference.
