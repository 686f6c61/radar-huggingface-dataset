# CompressedGemma/Qwen2.5-0.5b-instruct-Q2K-TQ9_128-SMQ

## Resumen

Qwen2.5-0.5B-Instruct-Q2K-TQ9_128-SMQ es una cuantización mixta de precisión reducida del modelo Qwen2.5-0.5B-Instruct, publicada por el usuario CompressedGemma. No se trata de un modelo nuevo, sino de un artefacto GGUF de 250 MiB que aplica una receta de cuantización propietaria denominada SMQ, combinando bloques Q2_K y bloques densos TQ9_128, precedida de un proceso de entrenamiento consciente de la cuantización (QAT) de forma algebraica y cerrada antes de cuantizar.

El problema que resuelve es el de la degradación de calidad típica en cuantizaciones muy agresivas (2-3 bits por peso). Según la model card, la aplicación de QAT reduce la perplejidad un 52,6 % respecto a la misma receta sin QAT, pasando de 50,72 a 24,06 sobre el corpus de calibración, frente a los 20,01 del GGUF Q8_0 original. El resultado es un fichero que ocupa una cuarta parte que el Q8_0 conservando buena parte de la calidad.

Es relevante ahora por dos motivos: primero, porque demuestra que es posible exprimir modelos pequeños de 0,5B parámetros hasta 250 MiB manteniendo un contexto de 32.768 tokens, lo que abre la puerta a despliegues en entornos con memoria muy limitada; segundo, porque introduce un tipo de tensor GGML nuevo (TQ9_128, ID 44) que exige un runtime parcheado de llama.cpp, lo que lo convierte en un artefacto de investigación más que en una opción de producción estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2 (transformer decoder-only con GQA) |
| Parametros totales | 630.167.424 (incluye token_embd y output sin atar) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Mixta: Q2_K (ffn_down) + TQ9_128 (resto de matrices) + F32 (normas y sesgos); ~3,25 bpw efectivos |
| Idiomas soportados | no disponible (heredados del modelo base Qwen2.5, sin listado explicito en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero de 262.249.824 bytes, 250 MiB) |

Otros datos técnicos: 24 capas, hidden size 896, 14 cabezas de atención, 2 cabezas KV (GQA), feed-forward de 4864, vocabulario de 151.936 tokens, RoPE base 1.000.000, RMSNorm epsilon 1e-6, tokenizador GPT-2 BPE con BOS 151643 y EOS 151645.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-0.5B-Instruct original: un transformer decoder-only denso de 24 capas con atención de consultas agrupadas (14 cabezas de atención y 2 de KV), normalización RMSNorm y embeddings de entrada y salida sin atar. El contexto nativo es de 32.768 tokens con RoPE base 1.000.000.

La innovación de este artefacto no está en la arquitectura sino en el pipeline de compresión. Antes de cuantizar, se aplica un QAT algebraico de forma cerrada sobre el GGUF Q8_0 de origen, usando un corpus de calibración y el script `train_smq_qat.py`, que produce un GGUF intermedio en F16 adaptado a la receta Q2_K. Después, `smq_gguf_convert_live.py` cuantiza ese intermedio con `--qtype q2_k` y selecciona automáticamente el formato TQ9_128 para aquellas matrices cuya longitud de fila (ne[0] = 896) no es divisible por el tamaño de bloque de 256 de Q2_K. Solo `ffn_down` (ne[0] = 4864) admite bloques Q2_K puros. El resultado son 24 tensores en Q2_K, 146 en TQ9_128 y 121 tensores en F32 que se dejan pasar sin tocar.

## Capacidades

- Generación de texto conversacional en formato chat, con la plantilla de Qwen2.5 preservada desde el GGUF de origen.
- Razonamiento básico y respuesta a preguntas sencillas, limitado por el tamaño de 0,5B parámetros.
- Generación de código y matemáticas elementales, aunque con fiabilidad reducida frente a modelos mayores.
- Soporte multilingüe heredado de Qwen2.5 (el modelo base cubre decenas de idiomas), aunque la model card no detalla la lista.
- Capacidad de instrucciones y seguimiento de formato conversacional multi-turno.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en esta model card; debe asumirse el del modelo base sin garantías adicionales.
- Capacidad de contexto largo nominal de 32.768 tokens, aunque la calidad en contextos largos con 0,5B parámetros es limitada según la propia model card.

## Casos de uso

- Despliegue en dispositivos con memoria muy restringida: con 250 MiB, el modelo cabe en Raspberry Pi, routers, móviles de gama media o entornos embebidos donde ningún otro LLM conversacional cabría, a costa de una calidad limitada.
- Clasificación y etiquetado de texto ligero: útil para tareas de categorización de tickets, detección de intención o extracción simple donde no se requiere razonamiento profundo y prima la latencia mínima.
- Prototipado rápido de pipelines conversacionales: sirve para validar plantillas de chat, formato de salida y flujos de integración antes de escalar a un modelo mayor, con un coste de cómputo despreciable.
- Generación de respuestas en asistentes de bolsillo offline: aplicaciones móviles o de escritorio que funcionan sin conexión y necesitan un modelo de chat pequeño con contexto de 32k.
- Filtrado y preprocesado en pipelines de datos: resumen de líneas, normalización de campos o generación de metadatos en grandes volúmenes donde el coste por token importa más que la precisión absoluta.
- Investigación en compresión de modelos: el artefacto es un banco de pruebas para estudiar el impacto de QAT algebraico combinado con cuantización mixta Q2_K/TQ9_128, comparando perplejidad frente a recetas sin QAT.
- Enseñanza y demostraciones: permite ejecutar un LLM real en un portátil modesto o en una CPU para talleres y clases sin necesidad de GPU.

## Benchmarks y rendimiento

La model card solo reporta perplejidad medida con `llama-perplexity` sobre el corpus de calibración, con los mismos ajustes para los tres artefactos. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Artefacto | Fichero | Perplejidad | Relativo a Q8_0 |
|---|---|---:|---:|
| Q8_0 de entrada | qwen2.5-0.5b-instruct-q8_0.gguf | 20,0075 | — |
| Q2K/TQ9_128 sin QAT | qwen2.5-0.5b-instruct-q8_0-SMQ-Q2K-qat-f16-SMQqq-Q2K.gguf | 50,7231 | +153,5 % |
| Q2K/TQ9_128 con SMQ QAT (este fichero) | qwen2.5-0.5b-instruct-Q2K-TQ9_128-SMQ.gguf | 24,0632 | +20,3 % |

El QAT reduce la perplejidad un 52,6 % frente a la misma receta sin QAT (2,11 veces menor). El autor advierte que estas cifras son de validación interna sobre el corpus de calibración y, por tanto, optimistas respecto a una evaluación en held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 250 MiB; con caché KV en F16 y contexto completo de 32k, el consumo adicional puede superar varios cientos de MiB, por lo que en la práctica conviene reservar entre 1 y 2 GB de memoria total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve; funciona bien en RTX 3060, RTX 4060, GTX 1650 y similares. En A100 o H100 el modelo es trivial y el cuello de botella será el lanzamiento de kernels, no el cómputo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada de los últimos diez años, e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: exclusivamente llama.cpp-tr (build parcheado con soporte de TQ9_128, ID de tipo GGML 44) disponible en https://github.com/ternii-ai/tritq-vllm. El llama.cpp estándar, Ollama, vLLM, TGI o LM Studio no pueden cargar el fichero por el tipo de tensor TQ9_128.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.
- Advertencia de runtime: con la build probada, usar `--cache-type-k q5_1 --cache-type-v q5_1` corrompe la generación; se debe usar la caché KV en F16 por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Runtime |
|---|---|---|---|---|---|
| Este artefacto (Qwen2.5-0.5B Q2K/TQ9_128 SMQ) | 630 M | 32.768 | GGUF mixto, 250 MiB | Apache-2.0 | llama.cpp-tr parcheado |
| Qwen2.5-0.5B-Instruct Q8_0 | 630 M | 32.768 | GGUF, ~600 MiB aprox. | Apache-2.0 | llama.cpp estándar |
| Qwen2.5-0.5B-Instruct Q4_K_M | 630 M | 32.768 | GGUF, ~400 MiB aprox. | Apache-2.0 | llama.cpp estándar |
| Qwen2.5-1.5B-Instruct Q4_K_M | 1.540 M | 32.768 | GGUF, ~1 GB aprox. | Apache-2.0 | llama.cpp estándar |

La ventaja de este artefacto es el tamaño (250 MiB) manteniendo una perplejidad un 20 % por encima del Q8_0, mejor que la receta sin QAT. La desventaja principal es la dependencia de un runtime no estándar; un Q4_K_M estándar de Qwen2.5-0.5B ofrece una calidad probablemente superior con compatibilidad total y un tamaño no mucho mayor. Los datos de perplejidad de las alternativas no están publicados en esta información, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: razonamiento, precisión factual y rendimiento en contexto largo son limitados en comparación con modelos Qwen2.5 mayores, según reconoce el propio autor.
- La perplejidad reportada se midió sobre el corpus de calibración, por lo que es optimista frente a una evaluación en held-out.
- El artefacto no ha sido evaluado en benchmarks estándar de capacidad ni de seguridad; no hay garantías de comportamiento en producción.
- TQ9_128 no está soportado por llama.cpp estándar: requiere la build parcheada llama.cpp-tr. Esto rompe la portabilidad y complica el despliegue en infraestructuras estándar.
- Bug conocido en el runtime probado con caché KV cuantizada q5_1: produce generación corrupta. Usar F16.
- Riesgo de alucinación elevado por el tamaño reducido del modelo y por la cuantización agresiva (~3,25 bpw efectivos).
- Sesgos: no documentados en la model card; deben asumirse los del modelo base Qwen2.5-0.5B-Instruct, que no se detallan aquí.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia del runtime parcheado y la ausencia de evaluación de seguridad desaconsejan su uso en producción sin validación adicional.
- Idiomas soportados no listados explícitamente; la cobertura multilingüe real con esta cuantización no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CompressedGemma/Qwen2.5-0.5b-instruct-Q2K-TQ9_128-SMQ
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Runtime llama.cpp-tr con soporte TQ9_128: https://github.com/ternii-ai/tritq-vllm
