# freriadoc/Qwen4-35B-A3B-Avalon-GGUF

## Resumen

Qwen4-35B-A3B-Avalon-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario freriadoc. No se trata de un modelo nuevo, sino de una receta de cuantización específica diseñada para funcionar exclusivamente con Avalon, un fork de llama.cpp desarrollado por el mismo autor que permite ejecutar modelos MoE de gran tamaño en una única GPU de 20 GB manteniendo los expertos en RAM del sistema y una caché de expertos en GPU. El modelo base es un transformer MoE con 256 expertos enrutados (8 activos) más 1 compartido por capa, 40 capas, y una tabla de embeddings n-gram por capa (PLE) de 20.500 millones de valores, con contexto nativo de 1M de tokens (medido aquí a 256k).

La relevancia de esta ficha radica en que demuestra una vía práctica para servir un MoE de ~43.800 millones de parámetros totales en hardware de consumo, algo que las cuantizaciones convencionales de llama.cpp no permiten con esta arquitectura. La receta prioriza calidad sobre compresión: los expertos enrutados se cuantizan a IQ4_K/IQ5_K/IQ6_K (5,09 bits por peso de media, 20,5 GB) y el resto del modelo a Q8_0, logrando un 92,37 % de agreement top-1 y una divergencia KL de 0,0627 frente a BF16, superando a la alternativa Strata Balanced en su propio test de calidad.

El modelo se publicó el 5 de diciembre de 2026 y se actualizó el 13 de diciembre de 2026. Acumula 8.791 descargas y 4 likes. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados (8 activos) + 1 compartido por capa; 40 capas; tabla PLE por capa; hyper-connections |
| Parámetros totales | 43.815.957.632 (metadatos del Hub); ~35B nominales en el nombre del modelo base |
| Parámetros activos | 8 de 256 expertos enrutados + 1 compartido por capa (no se especifica el total activo exacto) |
| Longitud de contexto | 1M nativo en el modelo base; medido a 256k en esta publicación |
| Tipos de cuantización | Expertos enrutados: IQ4_K (gate/up capas 4-33), IQ5_K (down capas 4-33; gate/up capas 0-3 y 34-39), IQ6_K (down capas 0-3 y 34-39); parte densa: Q8_0; normas: F32; tabla PLE: Q5_1; cabecera MTP: Q8_0 |
| Idiomas soportados | No disponible (la model card menciona pruebas en inglés y francés, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres particiones para el modelo principal + tabla PLE separada + cabecera MTP opcional) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 40 capas, 256 expertos enrutados por capa de los cuales se activan 8, más un experto compartido por capa. Incorpora dos elementos poco habituales: una tabla de embeddings n-gram por capa (PLE) de 20.500 millones de valores, que se lee desde RAM fila a fila, y pesos de hyper-connection FFN (120 tensores) que se leen completos en cada capa y en cada token. El modelo base soporta contexto nativo de 1M de tokens.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La model card de esta cuantización se centra en el proceso de cuantización, no en el entrenamiento.

La innovación técnica de esta publicación es la receta de cuantización y el runtime que la soporta. Los expertos enrutados usan tres tipos (IQ4_K, IQ5_K, IQ6_K) portados desde ik_llama.cpp con los mismos formatos de bloque pero con identificadores de tipo propios de Avalon, y se empaquetan por capa (up | gate | down contiguos) para que el llenado de la caché de GPU sea una sola copia por experto. Las capas de los extremos (0-3 y 34-39) reciben cuantización más alta (5,88 bits) que las centrales (4,83 bits), siguiendo el patrón de los paquetes de Strata. La parte densa va en Q8_0 y las normas en F32. La tabla PLE se cuantiza a Q5_1 (15,4 GB, RMSE relativo de 0,038 frente a BF16). Se incluye además una cabecera MTP (multi-token prediction) para decodificación especulativa de 2 tokens, derivada del fichero Q8_0 de ggml-org sin sus embeddings ni LM head, que Avalon toma del modelo principal y construye al cargar a partir de una lista de tokens por idioma (FR-Spec). Desde el 14 de diciembre de 2026 los pesos de hyper-connection FFN pasan de BF16 a Q8_0, lo que según las mediciones del autor mejora la velocidad de decodificación entre un 2,4 % y un 4,8 % en una RX 6800 XT y entre un 3,0 % y un 5,7 % en generación en una RX 7800 XT, a costa de una pérdida mínima de calidad (top-1 de 92,51 % a 91,87 %, KL de 0,0643 a 0,0651).

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y se ha evaluado en chat corto, prompts largos y contextos de hasta 250k tokens.
- Razonamiento y contexto largo: soporta ventanas de hasta 256k tokens medidos (1M nativo en el modelo base), con velocidad de prefill estable (en torno a 5.000 t/s en la RX 7900 XT de referencia).
- Decodificación especulativa: incluye cabecera MTP de 2 tokens de borrador, con listas de vocabulario por idioma (inglés, francés) para acelerar la generación.
- Capacidades multilingües: la model card reporta pruebas en inglés y francés, pero no se declara una lista formal de idiomas soportados.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con la infraestructura de endpoints de Hugging Face, aunque no se detalla el alcance.

## Casos de uso

- Servicio de chat de contexto largo en una sola GPU de consumo: con 256k tokens de contexto medidos y un prefill de ~5.000 t/s, el modelo puede gestionar conversaciones multi-turno con documentos extensos adjuntos en una estación de trabajo con una RX 7900 XT de 20 GB y 64 GB de RAM.
- Asistente de código en local: la receta mantiene la parte densa en Q8_0 y los expertos en 4-6 bits, lo que preserva calidad en generación de código; se puede integrar en editores o pipelines de CI/CD mediante el servidor de Avalon compatible con la API de llama.cpp.
- Análisis de repositorios y documentación técnica: la ventana de 256k permite ingerir ficheros completos o varios documentos y hacer preguntas sobre ellos sin trocear, con velocidad de prefill suficiente para uso interactivo.
- Traducción y redacción asistida en inglés y francés: la cabecera MTP incluye listas de vocabulario específicas por idioma que aceleran la decodificación en esos idiomas (hasta un 7 % en francés según el autor).
- Despliegue en hardware AMD con ROCm: la model card documenta el rendimiento en RDNA3 con ROCm 10.2, por lo que es una opción realista para equipos con GPU AMD que no pueden usar CUDA.
- Experimentación e investigación en cuantización: el paquete sirve como referencia reproducible para estudiar el equilibrio entre bits por peso de expertos, calidad (agreement top-1, KL) y velocidad en MoE, con comparaciones directas frente a Strata Balanced y Compact.
- Inferencia de bajo coste en una sola máquina: al mantener los expertos en RAM del sistema y solo una caché en GPU, permite servir un MoE de ~43.800 millones de parámetros sin clúster ni GPUs de datacenter.

## Benchmarks y rendimiento

Calidad frente a BF16 (tabla PLE a Q8_0) en el test de calidad de Strata (`quant_quality`, 5 × 1.000 tokens):

| Cuantización | Ficheros (pesos + PLE) | Agreement top-1 | KL media |
|---|---|---|---|
| Este modelo | 23,7 + 15,4 GB | 92,37 % | 0,0627 |
| Strata Balanced | 22,6 + 21,8 GB | 91,71 / 91,87 % | 0,0676 / 0,0678 |
| Strata Compact | 11,5 + 21,8 GB | 79,42 % | 0,342 |

Velocidad en RX 7900 XT 20 GB (RDNA3, PCIe 3.0 x16), Ryzen 7 3800XT, 64 GB DDR4-3200, ROCm 10.2, contexto 256k, MTP de 2 tokens, KV q8_0/q4_0:

| Caso | Generación Avalon | Prefill Avalon | Generación Strata Compact | Prefill Strata Compact |
|---|---|---|---|---|
| Chat corto | 122,2 t/s | — | 87,8 t/s | — |
| Prompt de 19k | 133,6 t/s | 5.245 t/s | 83,9 t/s | 1.100 t/s |
| Contexto 32k | 146,5 t/s | 5.232 t/s | 85,2 t/s | 1.041 t/s |
| Contexto 131k | 136,5 t/s | 5.149 t/s | 65,3 t/s | 566 t/s |
| Contexto 250k | 123,0 t/s | 4.952 t/s | 47,3 t/s | 304 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el paquete está diseñado para una GPU de 20 GB. Los pesos principales ocupan 23,7 GB (partes 1 y 2 más la tabla PLE de 15,4 GB, que se lee desde RAM), por lo que la GPU solo mantiene una caché de expertos; se recomienda al menos 20 GB de VRAM y 64 GB de RAM de sistema.
- GPU documentadas: RX 7900 XT 20 GB (RDNA3, ROCm 10.2) como referencia principal; también se reportan mediciones en RX 6800 XT y RX 7800 XT. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: sí cabe en GPUs de consumo de 20 GB con el runtime Avalon; no es compatible con llama.cpp estándar ni con ik_llama.cpp, que rechazan los tipos de cuantización de los expertos.
- Despliegue: exclusivamente mediante Avalon (fork de llama.cpp), desde el commit `32e1250dd` del 5 de diciembre de 2026. El instalador de Avalon permite seleccionar los pesos de hyper-connection en BF16 con `AVALON_HC_BF16=1`.
- Latencia y throughput: generación de 122-146 t/s y prefill de ~5.000 t/s en la configuración de referencia con MTP de 2 tokens; la velocidad de generación con MTP depende de la previsibilidad del texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (top-1 / KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Avalon (este) | 43,8B totales, 8+1 expertos activos | 256k medidos (1M nativo) | 92,37 % / 0,0627 | Apache 2.0 | GGUF solo para Avalon |
| Strata Balanced (Qwen4-35B-A3B) | Mismo modelo base | 256k | 91,71-91,87 % / 0,0676-0,0678 | Apache 2.0 (heredada) | Paquete Strata |
| Strata Compact (Qwen4-35B-A3B) | Mismo modelo base | 256k | 79,42 % / 0,342 | Apache 2.0 (heredada) | Paquete Strata |
| ggml-org/Qwen4-35B-A3B-GGUF | Mismo modelo base | 256k | No disponible | Apache 2.0 (heredada) | GGUF para llama.cpp estándar (sin estos tipos de experto) |

La comparación se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks frente a otros MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo cargan en Avalon; llama.cpp estándar e ik_llama.cpp los rechazan por los identificadores de tipo de experto propios. Esto limita el ecosistema de herramientas disponibles.
- Requiere Avalon desde el commit `32e1250dd` (5 de diciembre de 2026); versiones anteriores no cargan el modelo.
- Riesgo de alucinación: no se documenta ninguna evaluación de veracidad ni de tasas de alucinación en la información disponible.
- Sesgos: no se documentan sesgos conocidos del modelo base ni de la cuantización.
- Idiomas: no se declara una lista formal de idiomas soportados; las pruebas se limitan a inglés y francés, por lo que el rendimiento en castellano u otros idiomas no está verificado.
- Contexto: aunque el modelo base declara 1M nativo, esta publicación solo mide hasta 256k; más allá de esa longitud el comportamiento no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantización de un modelo de terceros conviene verificar los términos del modelo base Qwen4-35B-A3B.
- Calidad de la cuantización: la pérdida frente a BF16 es medible (92,37 % de agreement top-1, KL 0,0627), aceptable para la mayoría de usos pero no despreciable en tareas sensibles a la precisión.
- Dependencia de la RAM del sistema: el rendimiento depende del ancho de banda de la memoria DDR4/DDR5 y del bus PCIe; los números reportados corresponden a DDR4-3200 dual channel y PCIe 3.0 x16, y pueden variar en otras configuraciones.
- Los pesos de hyper-connection en Q8_0 (desde el 14 de diciembre de 2026) introducen una pequeña pérdida adicional de calidad frente a la variante BF16 en `hc-bf16/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF
- Repositorio de Avalon: https://github.com/freriadoc/Avalon
- Issue #148 de Avalon (mediciones de hyper-connection FFN en Q8_0): https://github.com/freriadoc/Avalon/issues/148
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de ggml-org con la cabecera MTP: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Imagen del proyecto: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF/resolve/main/avalon-qwen4.jpg
- Póster comparativo de generación: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF/resolve/main/poster-1of2.jpg
