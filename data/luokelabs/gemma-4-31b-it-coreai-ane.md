# luokelabs/gemma-4-31B-it-CoreAI-ANE

## Resumen

`luokelabs/gemma-4-31B-it-CoreAI-ANE` es una conversión experimental de Gemma 4 31B (versión densa e instruction-tuned de Google) compilada para ejecutarse en el Apple Neural Engine (ANE) mediante Core AI, el framework de inferencia de macOS 27. El modelo se distribuye cuantizado a aproximadamente 3,8 bits por peso y con una ventana de contexto de 16K tokens, empaquetado en paquetes `.aimodel` multifunción que no son compatibles con transformers, MLX ni llama.cpp.

El objetivo del proyecto es demostrar que un modelo denso de 31B parámetros puede ejecutarse íntegramente en el ANE de un Mac con Apple silicon de 32 GB, combinándolo con un drafter MTP de Google en la GPU para decodificación especulativa. Según las mediciones del autor en un Mac mini M6 de 32 GB, el modelo alcanza 32,1 tok/s a 1K de contexto y 20,1 tok/s a 15K, con un consumo de 0,92 J por token generado frente a 2,24 J en la ruta GPU (MLX 4-bit QAT + MTP).

Se trata de una release de investigación de Luoke Labs sin garantías de soporte ni actualizaciones, orientada a desarrolladores e investigadores que quieran evaluar la viabilidad del ANE como plataforma de inferencia para modelos de gran tamaño en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4, instruction-tuned) compilado para Apple Neural Engine vía Core AI; 60 capas en 10 chunks multifunción de 6 capas |
| Parametros totales | 31B (modelo base `google/gemma-4-31B-it-qat-q4_0-unquantized`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16K tokens (tiers de 4K / 8K / 16K) |
| Tipos de cuantizacion | ~3,8 bits por peso: capas 0–35 en 4-bit LUT (tabla de 16 entradas por tensor, repetida cada 128 canales de salida, escala fp16 por canal); capas 36–59 en 3-bit vector LUT (pares de pesos, codebook de 64 entradas) sobre pesos rotados con block-Hadamard; GPTQ + destilación por capa + destilación de modelo completo contra logits fp32 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (sujeta además a los términos de Gemma 4) |
| Formato de pesos | Paquetes Core AI `.aimodel` (chunks `chunk_L00-05.aimodel` … `chunk_L54-59.aimodel`, `head.aimodel`) + `embed_f16.npy`, `final_norm.npy`, `manifest.json`, tokenizer y config del modelo base |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint denso instruction-tuned Gemma 4 31B de Google, originalmente cuantizado con QAT (`q4_0`). La compilación para ANE divide las 60 capas en 10 chunks multifunción de 6 capas, cada uno con entry points para 1, 8, 32 y 64 tokens y para los tiers de contexto 4K, 8K y 16K. Los embeddings se consultan en CPU (`embed_f16.npy`) y la norma final más la cabeza de salida se compilan aparte (`head.aimodel`).

La cuantización es mixta y progresiva: las primeras 36 capas usan LUT de 4 bits con escala fp16 por canal, mientras que las capas 36–59 usan LUT vectorial de 3 bits sobre pesos rotados con block-Hadamard, lo que reduce el tamaño total a 17,3 GB de repositorio. El pipeline de cuantización combina GPTQ, destilación capa a capa y destilación de modelo completo contra los logits fp32 del modelo original, usando WikiText-2 y texto de chat autogenerado. Para acelerar la decodificación, el runtime empareja el modelo con el drafter MTP de Google ejecutándose en la GPU (MLX 4-bit), aplicando decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés y chino (instruction-tuned).
- Razonamiento y matemáticas heredados del modelo base Gemma 4 31B (evaluado parcialmente con IFEval, HumanEval+ y CMMLU en un piloto de 160 ítems).
- Generación de código (HumanEval+ reportado en el piloto de evaluación).
- Decodificación especulativa con drafter MTP en GPU para acelerar la generación.
- Ejecución en Apple Neural Engine con tiers de contexto 4K / 8K / 16K.
- Solo texto: los torres de visión y audio del modelo base no están incluidas.
- Solo decodificación greedy (no se soportan sampling ni beam search en esta release).
- No se menciona soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Investigación sobre inferencia en ANE: evaluar el rendimiento real de un modelo denso de 31B ejecutándose íntegramente en el Neural Engine de un Mac de 32 GB, comparando throughput y consumo energético frente a la ruta GPU (MLX).
- Asistentes locales de texto en macOS: chat multi-turno en inglés o chino con hasta 16K tokens de contexto, aprovechando el bajo consumo (0,92 J/token) para sesiones prolongadas en un Mac mini o MacBook con 32 GB.
- Generación de código asistida en local: el modelo base está instruction-tuned y el piloto reporta 90,6% en HumanEval+, adecuado para autocompletado y explicación de código en entornos sin conexión.
- Procesamiento de documentos largos en inglés/chino: con 16K de contexto y prefill de 220–235 tok/s en 500–1000 tokens, es viable resumir o extraer información de informes y transcripciones de longitud media.
- Evaluación de pipelines de cuantización mixta: el repositorio incluye referencias fp32 (`eval/ids.npy`, `eval/logits.npy`) para verificar la divergencia KL (0,220 frente a fp32, top-1 en 59 de 64) y validar recetas de cuantización GPTQ + destilación.
- Prototipado de decodificación especulativa: sirve como banco de pruebas para medir el impacto del drafter MTP en GPU sobre un modelo ejecutado en ANE, con datos comparativos publicados a distintos niveles de contexto.
- Despliegue de bajo consumo en entornos de escritorio: aplicaciones macOS que requieran inferencia de un modelo de 31B sin depender de la GPU, liberando la GPU para otras tareas (aunque el rendimiento de decode se reduce a la mitad si otra app satura la GPU).

## Benchmarks y rendimiento

Datos publicados por el autor (Mac mini M6, 32 GB, decodificación greedy, comparados con el mismo modelo en GPU vía MLX 4-bit QAT + MTP):

| Metrica | ANE (este modelo) | GPU (MLX) |
|---|---|---|
| Decode con MTP, prompts cortos | 26,1 tok/s | 19,9 tok/s |
| Decode con MTP a 1K / 8K / 15K contexto | 32,1 / 20,5 / 20,1 tok/s | 17,8 / 13,8 / 11,2 tok/s |
| Prefill 500–1000 tokens | 220–235 tok/s | 236–244 tok/s |
| Prefill 15K tokens | 69,6–75,1 s | 71,4 s |
| Energía por token generado (equipo completo) | 0,92 J | 2,24 J |
| KL vs fp32 (ref64) / top-1 | 0,220 / 59 de 64 | 0,172 / 61 de 64 |

Piloto de evaluación de 160 ítems (IFEval / HumanEval+ / CMMLU):

| Modelo | IFEval | HumanEval+ | CMMLU |
|---|---|---|---|
| Gemma 4 31B IT CoreAI ANE (3,8 bits) | 82,8% | 90,6% | 67,2% |
| Gemma 4 31B IT GPU 4,5 bits | 85,9% | 93,8% | 68,8% |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory: requiere un Mac con Apple silicon de 32 GB; quedan 3–5 GB de memoria libre durante la ejecución.
- GPU recomendadas: no aplica GPU dedicada; el modelo se ejecuta en el Apple Neural Engine. El drafter MTP opcional corre en la GPU integrada vía MLX.
- Cabe en consumer hardware: sí, en Macs de 32 GB (probado en Mac mini M6 de 32 GB). No cabe en Macs de 16 GB.
- Requisitos de software: macOS 27 con Core AI, Xcode command line tools, Python 3.13 (o `uv`), y 30+ GB de disco libre para la caché de compilación.
- Opciones de despliegue: exclusivamente el runtime del repositorio `github.com/luokelabs/gemma4-31b-ane` (construido sobre ANEMLL Forge, MIT). Los paquetes `.aimodel` no cargan en transformers, MLX ni llama.cpp.
- Latencia y throughput: decode 26,1 tok/s con prompts cortos y 32,1 / 20,5 / 20,1 tok/s a 1K / 8K / 15K de contexto; prefill 220–235 tok/s en 500–1000 tokens y 69,6–75,1 s para 15K tokens. La primera carga compila el modelo para el ANE (varios minutos, una vez por build de macOS). El decode se reduce aproximadamente a la mitad si otra aplicación satura la GPU, y se observan paradas ocasionales de 300–900 ms del ANE tras inactividad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B IT CoreAI ANE (este modelo) | 31B denso | 16K | `.aimodel` / Apple Neural Engine (macOS 27) | Apache-2.0 + términos Gemma 4 | HF, 199 descargas |
| Gemma 4 31B IT QAT q4_0 (base) | 31B denso | No disponible | Safetensors / transformers, MLX, llama.cpp | Términos Gemma 4 | HF (google) |
| Gemma 4 31B IT GPU 4,5 bits (MLX + MTP) | 31B denso | No disponible | MLX | Términos Gemma 4 | Referencia en el repo del autor |

Frente al modelo base de Google y a la ruta GPU MLX, este modelo sacrifica algo de fidelidad (KL 0,220 frente a 0,172; 82,8% / 90,6% / 67,2% frente a 85,9% / 93,8% / 68,8% en el piloto) a cambio de mayor throughput de decode a contextos largos y menor consumo energético por token, con la contrapartida de estar restringido a macOS 27 y Apple silicon de 32 GB.

## Limitaciones y advertencias

- Solo funciona en Macs Apple silicon de 32 GB con macOS 27 y Core AI; no es portable a otras plataformas ni a otros runtimes.
- Solo texto: no incluye las torres de visión ni de audio del modelo base.
- Solo decodificación greedy; no hay soporte documentado de sampling, beam search, tool calling ni agentes.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- La cuantización a ~3,8 bits introduce degradación medible: KL de 0,220 frente a fp32 y top-1 en 59 de 64, con caídas de 1–3 puntos en IFEval, HumanEval+ y CMMLU respecto a la versión GPU de 4,5 bits.
- El decode se reduce aproximadamente a la mitad si otra aplicación satura la GPU, y hay paradas ocasionales de 300–900 ms del ANE tras inactividad.
- Las mediciones provienen de una única máquina (Mac mini M6, 32 GB); no hay validación en otros modelos de Mac.
- Release de investigación sin garantías de soporte ni actualizaciones.
- Licencia Apache-2.0, pero el uso está sujeto además a los términos de Gemma 4 de Google; conviene revisar las restricciones de uso comercial de dichos términos.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo instruction-tuned, requiere validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luokelabs/gemma-4-31B-it-CoreAI-ANE
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Repositorio de código: https://github.com/luokelabs/gemma4-31b-ane
- Resultados y caveats: https://github.com/luokelabs/gemma4-31b-ane/blob/main/docs/results.md
- Receta de cuantización: https://github.com/luokelabs/gemma4-31b-ane/blob/main/docs/quantization.md
- Términos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Runtime base ANEMLL Forge: https://github.com/Anemll/anemll-forge
