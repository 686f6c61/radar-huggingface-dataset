# cfkydev/Inkling-2-Mini-DGX-Spark

## Resumen

Inkling-2-Mini-DGX-Spark es una receta de servicio (serving recipe) para SGLang, publicada por el usuario cfkydev, que permite ejecutar el modelo base thinkingmachines/Inkling-2-Mini sobre hardware NVIDIA DGX Spark (GB10, arquitectura Blackwell sm_121) con una o dos unidades, manteniendo los pesos oficiales sin modificar y una caché KV en BF16 exacta de hasta 1M de tokens de contexto. No es un modelo nuevo entrenado desde cero, sino un paquete de parches, scripts de lanzamiento y artefactos de despliegue que optimizan el rendimiento del modelo base en esta plataforma concreta.

El repositorio incluye parches para habilitar MoE nativo SM120 en configuraciones EP=2 (que SGLang de serie restringe a EP=1), un AllReduce dual-rail sobre RoCE v2 denominado RoCEnante, decodificación especulativa DFlash2 con cabecera de borrador FP8 de vocabulario reducido y un esquema híbrido de coincidencia de sufijos (SAM) para cargas de trabajo de edición de repositorios y contexto largo. El objetivo declarado es ofrecer un servicio "100% lossless" con velocidades superiores al baseline Marlin.

La relevancia actual radica en que demuestra cómo exprimir hardware de sobremesa con memoria unificada de 128 GB por nodo para servir un modelo con ventana de 1M de tokens, alcanzando más del 99% del límite de ancho de banda de memoria del GB10 según el autor. La licencia del artefacto es Apache 2.0 y el modelo base pertenece a Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según el modelo base; el parche habilita MoE nativo SM120 en EP=2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (verificado con 969.111 tokens sobre KV BF16 exacta) |
| Tipos de cuantizacion | NVFP4 y MXFP8 en las GEMM agrupadas del MoE; pesos oficiales sin modificar; cabecera de borrador FP8 (52,6 MB); caché KV en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos oficiales del modelo base); parches Python y scripts de despliegue |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo: hereda la arquitectura del base thinkingmachines/Inkling-2-Mini y aporta una capa de servicio. Los parches principales son: (1) inkling2_sm121_sitecustomize.py, que rota los identificadores locales de expertos al rango [0, 64) con un AllReduce EP para permitir GEMM agrupadas nativas SM120 en NVFP4/MXFP8, con códigos de escala NVFP4 bit-exactos y un -4,06% de reducción, seguro con CUDA graphs; (2) b12x_roce_ar.py, un AllReduce one-shot sobre RoCE v2 para decodificación (≤ 2 MB) con fallback automático a NCCL a 21,4 GB/s para prefill (> 2 MB); (3) generalización de DFlash2 a TP=2 con recorte exacto de valid_vocab_size, pesos del borrador en mx8w y cabecera de borrador FP8 de 49.152 tokens (8,8 veces más pequeña que el lm_head BF16), con AllGather empaquetado en int32; y (4) SAM híbrido con DFlash2, que hace coincidencia de sufijos de 3/4 gramos por petición con encadenamiento de continuación para cargas greedy, verificando el modelo objetivo cada token.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO; esos datos corresponden a la model card de Thinking Machines, no incluida en la información proporcionada. La innovación destacable es la verificación exacta sobre los 200.058 tokens del vocabulario y la fidelidad teacher-forced medida (NLL 0,83204, PPL 2,2980, cero valores no finitos sobre 404 tokens en código, prosa y matemáticas).

## Capacidades

- Generación de texto en inglés con seis niveles de esfuerzo de razonamiento configurables mediante chat_template_kwargs.reasoning_effort: none (0.0), minimal (0.1), low (0.2), medium (0.7), high (0.9) y xhigh (0.99), todos completados en las pruebas del autor.
- Razonamiento de múltiples pasos y modo thinking, con etiquetas think gestionadas por la plantilla de chat.
- Cargas de trabajo de código y matemáticas: decodificación mono-flujo medida a 104,1 tok/s en código y 189,4 tok/s en matemáticas en la configuración EP=2.
- Edición de repositorios y contexto largo: recall verificado (PASS) con prompts de 62K, 341K y 969K tokens.
- Decodificación especulativa con DFlash2 y SAM para acelerar cargas greedy sin pérdida de fidelidad.
- Servicio concurrente: hasta C=16 con 509,9 tok/s agregados en carga de código.
- Soporte de API compatible con OpenAI (/v1/chat/completions y /v1/completions con echo=True).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Edición de repositorios a gran escala: el esquema SAM con DFlash2 mantiene la verificación exacta del modelo objetivo y acelera la edición verbatim de repositorios, alcanzando 181,4 tok/s de media y 228,4 tok/s de pico, adecuado para asistentes de código que reescriben ficheros completos.
- Análisis de trazas SWE de contexto largo: con prefill en frío de 5.759 tok/s a 32K y 1.403 tok/s a 969K, permite procesar trazas de depuración o historiales de commits extensos en una sola pasada.
- Asistente de razonamiento con coste ajustable: los seis niveles de esfuerzo permiten degradar de xhigh a none según el presupuesto de latencia, con velocidades entre 124,8 y 143,7 tok/s en las pruebas del autor.
- Servicio en laboratorio o borde con DGX Spark: una o dos unidades GB10 de 128 GB de memoria unificada bastan para servir el modelo con 1M de contexto, sin necesidad de clústeres de GPU de centro de datos.
- Evaluación y benchmarking de pilas de decodificación especulativa: el repositorio incluye tablas de fidelidad teacher-forced y escalado de concurrencia que sirven como referencia reproducible para comparar DFlash2, SAM y Marlin.
- Generación de JSON y prosa estructurada: velocidades medidas de 103,3 tok/s en JSON y 85,9 tok/s en prosa con caché KV BF16 exacta, útil para pipelines de extracción de datos.
- Despliegue multi-nodo sobre RoCE: la configuración TP=2/EP=2 con RoCEnante y fallback NCCL está pensada para entornos con interconexión 2×200GbE, como clústeres pequeños de investigación.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Carga | Baseline EP=2 Marlin | Receta EP=2 SM120 nativo |
|---|---|---|
| Decodificación mono-flujo, código | 89,0 tok/s | 104,1 tok/s |
| Decodificación mono-flujo, matemáticas | 150,7 tok/s | 189,4 tok/s |
| Decodificación mono-flujo, JSON | 86,0 tok/s | 103,3 tok/s |
| Decodificación mono-flujo, prosa | 74,3 tok/s | 85,9 tok/s |
| Edición verbatim de repo (SAM + DFlash2) | ~89 tok/s | 181,4 media / 228,4 pico |
| Concurrencia código C=1 / C=4 / C=8 / C=16 | 87,6 / 192,7 / 287,2 / no disponible | 108,8 / 241,5 / 359,7 / 509,9 tok/s |
| Prefill en frío 32K / 63K / 342K / ~1M | 3.592 / 3.451 / 2.324 / 1.217 tok/s | 5.759 / 5.347 / 3.023 / 1.403 tok/s |

| Métrica adicional | Valor |
|---|---|
| Fidelidad teacher-forced global (NLL / PPL) | 0,83204 / 2,2980 (404 tokens, 0 no finitos) |
| Contexto máximo verificado | 969.111 tokens, recall PASS |
| Paso de verificación y borrador M=8 | ~25,5-26,3 ms (>99% del SOL de ancho de banda del GB10) |
| Aceptación de borrador (α) por nivel de esfuerzo | 3,13 a 4,80 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 128 GB de memoria unificada por nodo DGX Spark (GB10); el contexto de 1M requiere una reserva de KV BF16 de 2,72M tokens según el autor.
- GPU recomendadas: 1× o 2× NVIDIA DGX Spark (GB10, sm_121). No se documenta soporte para A100, H100 ni RTX 4090.
- No cabe en GPU de consumo convencional: requiere el hardware GB10 con memoria unificada.
- Interconexión para 2 nodos: 2×200GbE RoCE v2.
- Software: driver NVIDIA 580.178.04, imagen docker lmsysorg/sglang:qwen4, CLI huggingface_hub (hf).
- Despliegue: scripts serve_1x.sh (TP=1, EP=1) y serve_2x.sh (TP=2, EP=2); endpoint en el puerto 8888.
- Latencia y throughput: TTFT en frío de 5,5 s a 32K, 12,0 s a 63K, 113,0 s a 342K y 690,9 s a 969K; decodificación posterior al TTFT de 81,6 / 34,8 / 16,3 tok/s a 63K / 342K / 969K respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-DGX-Spark (esta receta) | no disponible (hereda del base) | 1M verificado | 104,1-189,4 tok/s mono-flujo; 509,9 tok/s a C=16 | Apache 2.0 | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Baseline EP=2 Marlin (referencia del autor) | mismo modelo base | 1M | 74,3-150,7 tok/s mono-flujo; 287,2 tok/s a C=8 | Apache 2.0 (receta) | incluido como comparación |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo entrenado: su rendimiento depende enteramente del base thinkingmachines/Inkling-2-Mini y de los parches aplicados; los benchmarks son del autor y no han sido replicados de forma independiente.
- Solo soporta inglés según la etiqueta de idioma; no se documenta cobertura multilingüe.
- Requiere hardware muy específico (DGX Spark GB10, sm_121, driver 580.178.04); no es portable a GPU convencionales.
- La configuración de 1M de contexto exige una reserva de KV de 2,72M tokens y provoca TTFT de casi 12 minutos a 969K tokens, poco adecuada para uso interactivo.
- El esquema SAM está pensado para decodificación greedy con bs ≤ 4; su comportamiento fuera de ese régimen no está documentado.
- Riesgo de alucinación inherente al modelo base; la receta no incluye evaluaciones de veracidad.
- Los parches modifican el comportamiento interno de SGLang (rotación de expertos, AllReduce propio); pueden romperse con actualizaciones de la librería.
- Licencia Apache 2.0 para la receta; deben revisarse las condiciones del modelo base y de los artefactos de terceros descargados (por ejemplo, diffbot/Inkling-2-Mini-DFlash2-DGX-Spark).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica validación comunitaria mínima.

## Enlaces

- Hugging Face: https://huggingface.co/cfkydev/Inkling-2-Mini-DGX-Spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Stack DFlash2: https://huggingface.co/diffbot/Inkling-2-Mini-DFlash2-DGX-Spark
- Imagen SGLang: docker pull lmsysorg/sglang:qwen4
