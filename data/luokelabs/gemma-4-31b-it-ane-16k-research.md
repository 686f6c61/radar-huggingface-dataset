# luokelabs/gemma-4-31B-it-ane-16k-research

## Resumen

Gemma 4 31B IT para Apple Neural Engine (ANE) es una release de investigación de Luoke Labs que compila el modelo denso e instruction-tuned Gemma 4 31B de Google para ejecutarse íntegramente en la Neural Engine de los Macs con Apple Silicon, a través de Core AI en macOS 27. El resultado es un paquete de pesos cuantizados a aproximadamente 3,8 bits por peso que cabe y funciona en un Mac de 32 GB, un escenario históricamente inviable para un modelo de 31 000 millones de parámetros en hardware de consumo.

El interés técnico reside en la estrategia de cuantización mixta: las capas 0-35 usan LUT de 4 bits y las capas 36-59 usan LUT vectorial de 3 bits sobre pesos rotados con Hadamard por bloques, con GPTQ, destilación por capas y destilación de modelo completo contra logits fp32. Además, el runtime empareja el modelo con el drafter MTP de Google en la GPU para decodificación especulativa, lo que eleva el throughput por encima de la ejecución equivalente en GPU con MLX 4-bit.

No es un modelo para producción: el propio autor lo describe como un experimento sin garantías de soporte ni actualizaciones. Su valor es demostrar que un transformer denso de 31B puede inferirse en la ANE con un consumo energético de 0,92 J por token generado, frente a 2,24 J en la GPU, con una degradación de calidad medida y acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), compilado para Apple Neural Engine mediante Core AI |
| Parametros totales | 31 000 millones (31B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16 384 tokens (tiers de 4K, 8K y 16K) |
| Tipos de cuantizacion | ~3,8 bits por peso: LUT de 4 bits (capas 0-35) y LUT vectorial de 3 bits (capas 36-59) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0, sujeta ademas a los terminos de Gemma 4 |
| Formato de pesos | Paquetes Core AI `.aimodel` (mas `.npy` para embeddings y norm final) |
| Tamano del repo | 17,3 GB |
| Modelo base | google/gemma-4-31B-it-qat-q4_0-unquantized |
| Requisito de hardware | Mac con Apple Silicon de 32 GB y macOS 27 con Core AI |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B en su variante instruction-tuned y densa, sin mezcla de expertos. Sobre esa base, Luoke Labs aplica un pipeline de cuantizacion en tres fases: primero GPTQ, después destilación por capas y finalmente destilación de modelo completo contra los logits fp32 del modelo original, usando WikiText-2 y texto de chat autogenerado como datos de calibración. La asignación de bits es heterogénea: las 36 primeras capas retienen 4 bits con tablas LUT de 16 entradas repetidas cada 128 canales de salida y escala fp16 por canal, mientras que las capas 36-59 bajan a 3 bits con LUT vectorial de 64 entradas sobre pares de pesos y rotación Hadamard por bloques.

El despliegue se organiza en 10 chunks multifunción de 6 capas cada uno, con puntos de entrada para 1, 8, 32 y 64 tokens y para los tiers de contexto de 4K, 8K y 16K. Los embeddings de tokens se consultan en CPU y el head final se empaqueta aparte. La decodificación especulativa se apoya en el drafter MTP de Google ejecutado en la GPU vía MLX, de modo que la ANE hace el trabajo pesado y la GPU propone tokens candidatos. El runtime se construye sobre ANEMLL Forge (MIT).

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento instruction-tuned heredado de Gemma 4 IT.
- Generación de código, evaluada en el piloto con HumanEval+ (90,6 %).
- Seguimiento de instrucciones, evaluado con IFEval (82,8 %).
- Conocimiento en chino, evaluado con CMMLU (67,2 %).
- Contexto largo de hasta 16K tokens con tiers dedicados de 4K y 8K.
- Decodificación especulativa integrada mediante drafter MTP en GPU.
- Solo texto: las torres de visión y audio del modelo base no están incluidas.
- Solo decodificación greedy; no se documenta soporte de sampling, tool calling ni modos de agente.

## Casos de uso

- Investigación en inferencia sobre ANE: sirve como banco de pruebas reproducible para medir latencia, throughput y energía de un modelo de 31B en la Neural Engine, con scripts y resultados publicados en el repositorio.
- Evaluación de recetas de cuantización mixta: la combinación de 4 bits en capas iniciales y 3 bits con rotación Hadamard en las finales permite estudiar el impacto de asignar menos bits a las capas tardías, comparando KL y top-1 contra la referencia fp32 incluida en `eval/`.
- Prototipado de asistentes locales en Mac: un Mac mini de 32 GB puede sostener conversaciones multi-turno con 16K de contexto sin conexión ni GPU dedicada, útil para demos de privacidad y despliegue on-device.
- Decodificación especulativa en hardware heterogéneo: el par ANE (modelo) más GPU (drafter MTP) es un caso de estudio para diseñar pipelines que reparten carga entre unidades de cómputo con memorias y anchos de banda distintos.
- Medición de eficiencia energética: con 0,92 J por token generado frente a 2,24 J en GPU, es adecuado para experimentos de coste energético en inferencia de modelos grandes.
- Validación de portabilidad de pesos: permite comprobar hasta qué punto un checkpoint QAT de Gemma 4 puede recompilarse a un formato propietario de plataforma (`.aimodel`) manteniendo calidad aceptable en tareas de instrucciones y código.

## Benchmarks y rendimiento

Datos publicados por el autor, decodificación greedy en un Mac mini (M6, 32 GB), comparando ANE (este modelo) con GPU (MLX 4-bit QAT + MTP):

| Metrica | ANE (este modelo) | GPU (MLX) |
|---|---|---|
| Decode con MTP, prompts cortos | 26,1 tok/s | 19,9 tok/s |
| Decode con MTP a 1K de contexto | 32,1 tok/s | 17,8 tok/s |
| Decode con MTP a 8K de contexto | 20,5 tok/s | 13,8 tok/s |
| Decode con MTP a 15K de contexto | 20,1 tok/s | 11,2 tok/s |
| Prefill, 500-1000 tokens | 220-235 tok/s | 236-244 tok/s |
| Prefill, 15K tokens | 69,6-75,1 s | 71,4 s |
| Energia por token generado | 0,92 J | 2,24 J |
| KL vs fp32 (ref64) | 0,220 | 0,172 |
| Top-1 vs fp32 (de 64) | 59 | 61 |

Calidad en piloto de 160 items:

| Benchmark | ANE ~3,8 bits | GPU 4,5 bits |
|---|---|---|
| IFEval | 82,8 % | 85,9 % |
| HumanEval+ | 90,6 % | 93,8 % |
| CMMLU | 67,2 % | 68,8 % |

## Requisitos de hardware

- Mac con Apple Silicon y 32 GB de memoria unificada; el autor indica que quedan 3-5 GB libres durante la ejecución.
- macOS 27 con Core AI, Xcode command line tools y Python 3.13 (o `uv`).
- 30 GB o más de disco libre para la caché de compilación.
- La primera carga compila el modelo para la ANE y tarda varios minutos, una vez por build de macOS.
- No hay soporte para GPU NVIDIA ni para CUDA; no se ejecuta en transformers, MLX ni llama.cpp.
- Decodificación especulativa opcional con el drafter MTP en GPU vía MLX.
- Throughput medido: 26,1 tok/s en prompts cortos y 20,1 tok/s a 15K de contexto; prefill de 220-235 tok/s en prompts de 500-1000 tokens.
- La decodificación se reduce aproximadamente a la mitad si otra aplicación satura la GPU; se observan paradas de la ANE de 300-900 ms tras inactividad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Calidad medida |
|---|---|---|---|---|---|
| luokelabs/gemma-4-31B-it-ane-16k-research | 31B densos | 16K | `.aimodel` (ANE, macOS 27) | Apache-2.0 + terminos Gemma 4 | IFEval 82,8 %, HumanEval+ 90,6 %, CMMLU 67,2 % |
| google/gemma-4-31B-it-qat-q4_0-unquantized (base) | 31B densos | No disponible | Safetensors | Terminos Gemma 4 | Referencia de cuantizacion QAT |
| Gemma 4 31B IT en MLX 4,5 bits (GPU) | 31B densos | No disponible | MLX | Terminos Gemma 4 | IFEval 85,9 %, HumanEval+ 93,8 %, CMMLU 68,8 % |

No se dispone de datos de benchmarks frente a otros modelos de la misma categoría (por ejemplo, Llama o Qwen de tamano comparable) en la información proporcionada.

## Limitaciones y advertencias

- Release de investigación sin garantías de soporte ni de actualizaciones; el autor no lo usa en sus productos.
- Solo funciona en Macs de 32 GB con macOS 27 y Core AI; no es portable a otras plataformas ni a otros runtimes.
- Solo texto: no incluye visión ni audio aunque el modelo base los soporte.
- Solo decodificación greedy; no se documenta sampling, tool calling ni razonamiento multi-paso.
- Idiomas limitados a inglés y chino; el castellano no figura entre los idiomas declarados.
- Pérdida de calidad medible frente a la versión de 4,5 bits en GPU: KL de 0,220 frente a 0,172 y top-1 de 59/64 frente a 61/64.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de sesgo ni de seguridad para esta versión.
- El uso comercial está permitido por Apache-2.0, pero queda sujeto adicionalmente a los términos de licencia de Gemma 4, que deben revisarse.
- Las mediciones proceden de una única máquina (Mac mini M6, 32 GB); el rendimiento puede variar en otros chips.
- Los pesos no cargan en transformers, MLX ni llama.cpp; requieren el repositorio de código y la compilación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luokelabs/gemma-4-31B-it-ane-16k-research
- Repositorio de código: https://github.com/luokelabs/gemma4-31b-ane
- Resultados y caveats: https://github.com/luokelabs/gemma4-31b-ane/blob/main/docs/results.md
- Receta de cuantización: https://github.com/luokelabs/gemma4-31b-ane/blob/main/docs/quantization.md
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Términos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Runtime ANEMLL Forge: https://github.com/Anemll/anemll-forge
- Documentación de uv: https://docs.astral.sh/uv/
