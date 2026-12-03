# J0kerMDK/Ternary-Bonsai-2.5-27B-GGUF

## Resumen

Ternary Bonsai 2.5 27B es un modelo de lenguaje de 27.360 millones de parámetros publicado por Prism ML (con el repositorio GGUF alojado por el usuario J0kerMDK) que aplica una cuantización ternaria extrema sobre el modelo base Qwen3.8-27B. Cada peso toma un valor en {−1, 0, +1} con un factor de escala FP16 compartido por cada grupo de 128 pesos, lo que se traduce en 1,76 bits por peso y un tamaño de 5,93 GB frente a los 53,8 GB del modelo en FP16. El objetivo declarado es ofrecer capacidades agénticas y de tool calling a nivel de FP16 en un paquete que cabe en memoria de consumo.

La arquitectura subyacente es la de Qwen3.8-27B: un transformer causal de atención híbrida (aproximadamente 75 % atención lineal y 25 % atención completa), MLP con SwiGLU, RoPE y RMSNorm, con una ventana de contexto de 262.000 tokens. Incluye una torre de visión de 0,47B de parámetros, por lo que el modelo es multimodal. La versión 2.5 se centra en tareas de agente de horizonte largo y añade variantes con cabeza de predicción multi-token (MTP) para decodificación especulativa.

La relevancia del modelo reside en la combinación de tres factores: un formato ternario que reduce el peso aproximadamente 9 veces respecto a FP16, un rendimiento agéntico que el autor sitúa al nivel de FP16 (77,2 frente a 77,7 en la media de cinco benchmarks de tool calling) y compatibilidad con llama.cpp estándar mediante los ficheros Q2_0. Está publicado bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de atención híbrida (~75 % lineal / ~25 % completa), SwiGLU MLP, RoPE, RMSNorm |
| Parametros totales | 27,36B (24,35B lenguaje en 64 bloques + 0,47B torre de visión en 27 bloques + 2,54B embedding/lm-head); 26.895.998.464 en safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | Ternaria g128 (1,76 bits por peso, escala FP16 por grupo de 128 pesos); packs PTQ1_0 y PQ2_0, más Q2_0 para llama.cpp estándar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 44,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: 64 bloques con atención híbrida en la que la mayor parte de las capas emplea atención lineal y una minoría atención completa, lo que reduce el coste computacional del contexto largo. La representación de pesos es la del formato Bonsai 2: pesos exactamente ternarios en {−1, 0, +1} con un factor de escala FP16 compartido cada 128 pesos, almacenados en una base rotada. Cada matriz se transforma por bloques mediante una rotación ortogonal de Hadamard antes de la asignación ternaria, y el runtime aplica la transformación correspondiente a las activaciones; la rotación se incorpora offline en los pesos, sin coste adicional de bits ni de tráfico de pesos.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card sí especifica dos niveles de esfuerzo de razonamiento (`xhigh`, por defecto y más preciso, y `medium`) y la inclusión de una cabeza de predicción multi-token (MTP) en las variantes correspondientes, que actúa como modelo borrador para decodificación especulativa. El autor reporta aceleraciones de decodificación de 1,5 a 1,8 veces en GPUs NVIDIA con MTP, y de 2,3 a 3,0 veces respecto al día de lanzamiento de Bonsai 2 en seis de las siete GPUs medidas, alcanzando unos 300 tokens/s en H200 y B200.

## Capacidades

- Generación de texto y razonamiento con dos niveles de esfuerzo configurables (`xhigh` y `medium`).
- Tool calling y function calling con rendimiento declarado a nivel de FP16 en cinco benchmarks (τ²-Bench, τ³-Bench, BFCL v3, BFCL v4 y AppWorld).
- Trabajo agéntico de horizonte largo: uso de terminal, resolución de incidencias en repositorios y tareas de codificación agéntica (Terminal-Bench 2.1, SWE-bench Verified, DeepSWE).
- Codificación agéntica con un 90 % del rendimiento de FP16 según el autor.
- Capacidades de visión gracias a la torre de visión de 0,47B de parámetros integrada en la arquitectura.
- Decodificación especulativa mediante cabeza MTP en las variantes que la incluyen.
- Contexto largo de hasta 262K tokens para conversaciones y documentos extensos.
- Despliegue en llama.cpp (CUDA, Metal, CPU, SYCL) y MLX (Python, Swift), incluida ejecución on-device.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de codificación autónomos: el modelo puede operar sobre un repositorio, ejecutar comandos de terminal e iterar sobre fallos de tests; sus resultados en SWE-bench Verified (75,6) y Terminal-Bench 2.1 (60,1) lo hacen adecuado para pipelines de resolución automática de incidencias.
- Asistentes con tool calling en producción: la media de 77,2 en benchmarks de tool calling, prácticamente idéntica a los 77,7 de FP16, permite integrarlo como planificador de llamadas a APIs en flujos de automatización sin degradar la fiabilidad respecto al modelo completo.
- Despliegue on-device y en estaciones de trabajo sin GPU de datacenter: con 5,93 GB en PTQ1_0, el modelo cabe en memoria unificada de Apple Silicon (backend MLX y mlx-swift) y en GPUs de consumo, lo que habilita asistentes locales con contexto de 262K tokens.
- Automatización de soporte técnico multi-turno: la ventana de 262K tokens permite mantener historiales de conversación e documentación de producto extensos en contexto, con la ventaja de que el modelo puede invocar herramientas internas para consultar estado de pedidos o tickets.
- Procesamiento de documentos con componente visual: la torre de visión permite extraer información de capturas, diagramas o formularios escaneados dentro de flujos agénticos que después actúan sobre APIs.
- Servicio de inferencia de alto throughput: con decodificación especulativa MTP y los kernels de baja precisión, el autor reporta unos 300 tokens/s en H200 y B200, adecuado para servir múltiples sesiones agénticas concurrentes con llama.cpp.
- Evaluación e investigación sobre cuantización extrema: el formato ternario con rotación de Hadamard y escala por grupo constituye una referencia práctica para estudiar la degradación de capacidades agénticas a 1,76 bits por peso.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (medias agregadas y benchmarks individuales):

| Benchmark | Bonsai 2.5 27B | FP16 (Qwen3.8-27B) |
|---|---|---|
| Media tool calling (τ²-Bench, τ³-Bench, BFCL v3, BFCL v4, AppWorld) | 77,2 | 77,7 |
| Media capacidades generales (16 benchmarks, 5 categorías) | 82,1 | 84,3 |
| SWE-bench Verified | 75,6 | 60,8 (Bonsai 2) |
| Terminal-Bench 2.1 | 60,1 | 52,8 (Bonsai 2) |
| DeepSWE | 27,0 | 0 (Bonsai 2) |

Comparación con otros builds de baja precisión de Qwen3.8-27B citada por el autor:

| Modelo | Tool calling | Coding agéntico | Tamaño relativo |
|---|---|---|---|
| Bonsai 2.5 27B | 77,2 | 54,2 | 1× (5,93 GB) |
| GSQ-RCO IQ3_XXS | 75,3 | 55,5 | 1,7× |

No se han publicado en la información disponible resultados desglosados por benchmark individual de tool calling, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: 5,93 GB para los pesos en PTQ1_0 (1,76 bits por peso); hay que añadir la caché KV para contextos largos, que con 262K tokens puede ser el factor dominante de memoria.
- GPU recomendadas: el autor reporta mediciones en siete GPUs NVIDIA, con aproximadamente 300 tokens/s en H200 y B200; también hay soporte CUDA y Metal en el fork de llama.cpp y backend MLX para Apple Silicon.
- GPU de consumo: el tamaño de 5,93 GB permite ejecución en GPUs consumer con suficiente VRAM para pesos más caché KV; el autor lo describe como el modelo agéntico más fuerte por debajo de 10 GB.
- Opciones de despliegue: llama.cpp estándar con los ficheros Q2_0; fork de llama.cpp de Prism ML con kernels de baja precisión para CUDA y Metal; fork de MLX para Python y mlx-swift para iOS/macOS; soporte SYCL en el backend de llama.cpp.
- Latencia y throughput: 1,5 a 1,8 veces de aceleración de decodificación con MTP en GPUs NVIDIA; 2,3 a 3,0 veces más rápido que en el lanzamiento de Bonsai 2 en seis de las siete GPUs medidas; aproximadamente 300 tokens/s en H200 y B200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling (media) | Coding agéntico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B | 27,36B (1,76 bits/peso, 5,93 GB) | 262K | 77,2 | 54,2 | Apache 2.0 | GGUF en Hugging Face, llama.cpp y MLX |
| Qwen3.8-27B FP16 | 27,36B (16 bits) | 262K | 77,7 | No disponible en la información | No disponible en la información | Modelo base referenciado |
| GSQ-RCO IQ3_XXS (build de Qwen3.8-27B) | 27B aprox. (1,7× el tamaño de Bonsai 2.5) | No disponible | 75,3 | 55,5 | No disponible | GGUF de baja precisión |
| Bonsai 2 27B | 27B (formato ternario) | No disponible | No disponible | 63 % de FP16 | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- La cuantización ternaria introduce una pérdida medible en capacidades generales: 82,1 frente a 84,3 en la media de 16 benchmarks, es decir, unos 2,2 puntos por debajo de FP16.
- El rendimiento en coding agéntico se sitúa en torno al 90 % de FP16 según el autor, por lo que en tareas de código de alta exigencia puede haber degradación frente al modelo completo.
- El soporte de los ficheros PTQ1_0 está en revisión en llama.cpp upstream; solo los Q2_0 se ejecutan en llama.cpp estándar, lo que condiciona el despliegue sin forks.
- La caché KV para contextos cercanos a 262K tokens no está cuantificada en la información disponible y puede superar ampliamente el tamaño de los pesos.
- No se especifican los idiomas soportados ni la composición del dataset de entrenamiento, lo que impide evaluar sesgos lingüísticos o de dominio.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.8-27B y conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El repositorio tiene muy poca tracción comunitaria (1 like, 2.078 descargas) y fue creado y actualizado el mismo día, lo que reduce la validación independiente de los resultados reportados.
- Las cifras de benchmarks y velocidad proceden exclusivamente del whitepaper y la model card del autor; no se han verificado de forma independiente en la información disponible.

## Enlaces

- [Hugging Face: J0kerMDK/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/J0kerMDK/Ternary-Bonsai-2.5-27B-GGUF)
- [Web de Prism ML](https://prismml.com)
- [Whitepaper de Bonsai 2.5 27B](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-5-27b-whitepaper.pdf)
- [Whitepaper de Bonsai 2 27B](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-27b-whitepaper.pdf)
- [Demo y ejemplos (PrismML-Eng/Bonsai-demo)](https://github.com/PrismML-Eng/Bonsai-demo)
- [Fork de llama.cpp con kernels de baja precisión](https://github.com/PrismML-Eng/llama.cpp)
- [Fork de MLX](https://github.com/PrismML-Eng/mlx)
- [Fork de mlx-swift](https://github.com/PrismML-Eng/mlx-swift)
- [Discord de Prism ML](https://discord.gg/prismml)
- [Modelo base: Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
