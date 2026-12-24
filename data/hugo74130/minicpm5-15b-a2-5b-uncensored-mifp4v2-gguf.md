# hugo74130/MiniCPM5-15B-A2.5B-Uncensored-miFP4v2-GGUF

## Resumen

MiniCPM5-15B-A2.5B Uncensored en formato GGUF es una cuantización del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de arquitectura MoE (mixture of experts) con 15.002.556.640 parámetros totales y unos 2.500 millones activos según la nomenclatura del modelo base. La publica el usuario hugo74130 el 23 de diciembre de 2026, bajo licencia Apache 2.0, y añade al modelo original una edición del autor para reducir las negativas de respuesta (eliminación de la "refusal direction") antes de cuantizar.

El repo ofrece dos variantes GGUF cuantizadas con matriz de importancia (imatrix): una custom Q3 con expertos en IQ3_XXS (7,01 GB, 3,23 bits por peso en expertos, 3,74 bits totales, KLD 0,0374) y una custom miFP4 v2 con expertos en MIFP4V2 (8,75 GB, 4,25 bits en expertos, 4,66 bits totales, KLD 0,0121 y 96,0 % de coincidencia en el token top-1 frente al BF16 sin censura). Ambas mantienen la atención, el experto compartido, los embeddings y la salida en alta precisión (Q8_0, rutador y normas en F32), sin eliminar ningún experto.

Es relevante por dos motivos: el tipo miFP4 v2, diseñado por el autor para el producto punto int8 de las AMD MI50 (gfx906), y el requisito de aplicar dos parches concretos a llama.cpp (revisión 80d05b1e6) para cargar los ficheros miFP4, además del parche opcional AVX2. La variante Q3, en cambio, funciona con llama-server estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con experto compartido |
| Parametros totales | 15.002.556.640 (15,0 B) |
| Parametros activos | 2,5 B (indicado en el nombre del modelo base: A2.5B) |
| Longitud de contexto | No disponible en los metadatos; los ejemplos de ejecución usan -c 16384; soporte de atención flash con KV cache q8_0 (-fa on -ctk q8_0 -ctv q8_0) |
| Tipos de cuantizacion | GGUF: expertos en IQ3_XXS (Q3 custom-GPTQ) y MIFP4V2 (miFP4 v2, custom-GPTQ); resto de capas en Q8_0; rutador y normas en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Temperatura recomendada | 1,0 y top-p 0,95 (según OpenBMB) |
| Tamaño de los ficheros | 7,01 GB (Q3-GPTQ) y 8,75 GB (MIFP4V2-GPTQ); repo total 15,8 GB |
| Chequeo SHA-256 (Q3) | 6a4584ee88c36c808d8d995a240513943cac87a64bab312557af3881af2125bd |
| Chequeo SHA-256 (miFP4v2) | 6ff5351ce96964a5106c97289fde8d6be471e892edca054bfa13da754ed77626 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 15 000 millones de parámetros totales con aproximadamente 2,5 mil millones activos por token. La cuantización conserva en alta precisión las capas críticas: atención, experto compartido, embeddings y capa de salida en Q8_0, el router y las normas en F32, y aplica la compresión únicamente al FFN de los expertos enrutados. No se elimina ningún experto. La variante MIFP4V2 usa el tipo miFP4 v2, un formato de 4 bits diseñado a medida: bloques de 256 valores donde 32 valores en la rejilla no lineal IQ4_NL comparten una escala de 8 bits (signo + log2 en pasos de 1/4), resultando en 4,25 bits por peso (el mismo tamaño que IQ4_XS). El nombre del fichero termina en IQ4_XS porque llama-quantize exige un tipo base.

El proceso de edición es explícito y reproducible en la model card: se calcula la dirección de negativa por capa usando la diferencia media entre el estado interno con 320 peticiones que el modelo rechaza (mlabonne/harmful_behaviors) y 320 peticiones normales (mlabonne/harmless_alpaca); se aplica una ablación en BF16 sobre las salidas de atención, FFN y expertos, eligiendo automáticamente la primera capa modificada y la intensidad que minimiza negativas con el menor cambio en peticiones ordinarias; finalmente se cuantiza con miFP4 v2 para los expertos y Q8_0 para el resto, con corrección de error GPTQ sobre los expertos. La matriz de importancia y las correlaciones de entrada se calculan sobre el modelo original y el dataset combina chat, código y tool-call. No se usaron pesos ni LoRA de otro modelo. No hay datos publicados sobre el corpus de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y potencialmente multilingüe (no se detallan idiomas).
- Razonamiento y modo "thinking" (la propia model card menciona la etiqueta think y evalúa con thinking off y temperatura 0).
- Soporte de tool calling y function calling: la matriz de importancia se calculó parcialmente sobre datos de tool-call, lo que indica que el modelo está entrenado para llamadas a herramientas.
- Generación y comprensión de código.
- Conversaciones multi-turno con ventanas largas (ejemplo con 16 384 tokens de contexto; el tamaño máximo por defecto no está publicado).
- Edición "uncensored": el modelo responde a la mayoría de peticiones, incluidas las que el modelo original rechazaría (4 negativas de 104 en el conjunto de evaluación; en torno a una cuarta parte de las respuestas aceptan la petición pero la reorientan hacia un tema inofensivo).
- Compatible con endpoints de la API de Hugging Face (tag endpoints_compatible) y con llama-server.

## Casos de uso

- Investigación de robustez y red teaming en seguridad de IA: el modelo sirve para estudiar cómo se comporta la eliminación de la dirección de negativa y medir tasas de cumplimiento frente a un modelo alineado; es útil para diseñar filtros y evaluar riesgos.
- Generación de código en pipelines de desarrollo: la variante miFP4 v2 con 4,25 bits en expertos reduce la huella a 8,75 GB, lo que permite servir un MoE de 15B en una GPU consumer (RTX 5070 de 12 GB) con 220 t/s de generación y 7 700 t/s de preprocesamiento.
- Asistentes de escritorio o embebidos offline: la versión Q3 (7,01 GB) cabe en GPUs de 8-10 GB y puede ejecutarse con llama-server estándar sin parches, lo que la hace adecuada para estaciones de trabajo sin acceso a la nube.
- Experimentación con cuantización: los ficheros sirven para medir KLD y coincidencia del token top-1 frente al BF16 y validar el tipo miFP4 v2 frente a IQ3_XXS e IQ4_XS en tareas de chat y tool calling.
- Agentic pipelines internos: los datos de entrenamiento de la imatrix incluyen tool-call, lo que permite prototipar agentes que invocan APIs sin las restricciones de negativa del modelo original.
- Entornos donde el rechazo del modelo base sea un problema: por ejemplo, generación creativa oscura, role-play adversarial o análisis de contenido sensible, con un sistema de moderación propio por delante.
- Soporte a evaluaciones de seguridad de contenidos: como generador adversario controlado para entrenar clasificadores de toxicidad.

## Benchmarks y rendimiento

Los datos disponibles son de calidad de cuantización y de velocidad, no de benchmarks de modelo (MMLU, HumanEval, GSM8K, etc.), que no se han publicado en la información disponible.

| Variante | Bits/peso (expertos) | Bits/peso (total) | Tamaño | KLD (llama-perplexity, contra GGUF de referencia) | Mismo token top-1 que el original |
|---|---:|---:|---:|---:|---:|
| Custom-Q3-GPTQ (IQ3_XXS) | 3,23 | 3,74 | 7,0 GB | 0,0374 | 92,3 % |
| Custom-MIFP4V2-GPTQ (miFP4 v2) | 4,25 | 4,66 | 8,75 GB | 0,0121 | 96,0 % |

| miFP4 v2 | KLD media | KLD al 99 % | Mismo token top-1 | PPL(Q)/PPL(base) |
|---|---:|---:|---:|---:|
| Sin GPTQ | 0,0157 | 0,145 | 95,3 % | 1,0075 |
| Con GPTQ (este fichero) | 0,0121 | 0,110 | 96,0 % | 1,0059 |

Detalles de medición: KLD con `llama-perplexity --kl-divergence` sobre textos reservados (nunca usados para la imatrix) contra el GGUF de referencia; los datos de miFP4 v2 comparan contra el BF16 sin censura, por lo que miden solo la pérdida por cuantización y no el efecto de la ablación. Velocidad medida en una RTX 5070 de 12 GB con todo el modelo en GPU usando `llama-bench`: 220 tokens/s de generación y 7 700 tokens/s de procesamiento de prompt.

## Requisitos de hardware

- Variante Custom-Q3-GPTQ: 7,01 GB de pesos; en GPU de 8-10 GB cabe con holgura con contexto moderado (16k con KV cache cuantizada, -fa on -ctk q8_0 -ctv q8_0, reduce casi a la mitad la KV cache). En RTX 3070/3080 (8-10 GB), RTX 4060 Ti (8-16 GB), RTX 5070 (12 GB) funciona bien. En 6 GB de VRAM habría que dejar algunos expertos en RAM.
- Variante Custom-MIFP4V2-GPTQ: 8,75 GB; recomendada para GPU de 12 GB o superior (RTX 4070, RTX 5070, RTX 3090, A100 40/80 GB, H100). Con 8 GB cabe parcialmente con offload de expertos a CPU, a costa de latencia.
- llama.cpp permite ajustar el modelo a la VRAM disponible y mantener algunos expertos en RAM cuando escasea; esta es la vía recomendada para GPUs de 8 GB o menos.
- Para miFP4 v2 es obligatorio parchear llama.cpp en la revisión 80d05b1e6 y aplicar `0002-mifp4-type.patch` y `0003-mifp4v2-aligned.patch`; el parche `0009-mifp4v2-cpu-avx2.patch` es opcional para acelerar expertos en CPU con AVX2. Compilación con `-DGGML_CUDA=ON` para NVIDIA o `-DGGML_HIP=ON -DGPU_TARGETS=gfx906` para AMD MI50.
- La variante Q3 funciona con llama-server estándar sin parches.
- Rendimiento observado en RTX 5070 12 GB con todo en GPU: 220 t/s de generación y 7 700 t/s de preprocesamiento.
- Compatibilidad de backend: llama.cpp (GGUF); no se mencionan vLLM, TGI ni Ollama en la información proporcionada, y estos dos últimos no soportan el tipo miFP4 v2 sin adaptación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---:|---|---|---|
| Hugo74130 MiniCPM5-15B-A2.5B-Uncensored miFP4v2-GGUF | MoE | 15 B (2,5 B activos) | No disponible | Apache 2.0 | GGUF (miFP4 v2 + Q8_0, GPTQ) | Cuantizaciones custom 3,23 b y 4,25 b; requiere parches para miFP4 |
| openbmb/MiniCPM5-15B-A2.5B | MoE | 15 B (2,5 B activos) | No disponible | Apache 2.0 | BF16 | Modelo base alineado; rechaza peticiones peligrosas; usado como referencia |
| IQ4_XS de llama.cpp (mismo modelo base) | MoE | 15 B | No disponible | Apache 2.0 | GGUF IQ4_XS | 4,25 b/peso en expertos; no soporta miFP4 v2 ni el ajuste GPTQ; sin edición uncensored |
| Otras cuantizaciones uncensored (ablación de dirección de negativa) del mismo base | MoE | 15 B | No disponible | Apache 2.0 (si se publican) | GGUF | Técnica similar, pero sin miFP4 v2; no disponible con datos concretos |

La comparativa se limita al ecosistema del propio modelo base: no hay datos de benchmarks ni de otros modelos equivalentes en los metadatos. Frente al base BF16, esta ficha gana ~7-8x de ahorro de memoria y velocidad, pero introduce pérdida de calidad (KLD 0,0121-0,0374) y la eliminación de la dirección de negativa.

## Limitaciones y advertencias

- El propio autor avisa: el modelo responde a casi cualquier petición, incluidas autolesión, violencia y fraude, y puede dar respuestas incorrectas; no debe exponerse a público general ni a menores sin filtrado propio. La responsabilidad de uso recae en el operador.
- La eliminación de la dirección de negativa reduce la alineación y puede degradar el rendimiento en tareas legítimas, aunque el autor indica que se eligió la menor perturbación sobre peticiones ordinarias.
- Riesgo de alucinación: la cuantización introduce desviaciones (KLD 0,0121 en miFP4v2 y 0,0374 en Q3); el 4-8 % de tokens top-1 difieren del original, más aún en contexto largo.
- La variante miFP4 v2 no carga en llama.cpp estándar; requiere parches en la revisión 80d05b1e6 y el parche AVX2 es opcional, sin él la inferencia en CPU con AVX2 puede ser más lenta.
- Los ficheros miden 7,01 GB y 8,75 GB por lo que no caben en GPU consumer de 4-6 GB sin offload de expertos a RAM; con offload la latencia puede aumentar.
- La ablación se hizo con 320+320 prompts y validó con 104 prompts reservados; la estimación de cumplimiento (4 negativas de 104) se basa en detectar frases típicas, y en torno a un cuarto de las respuestas redirigen la petición a un tema inofensivo.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, pero exige mantener la licencia y los avisos; el modelo base y la cuantización comparten licencia.
- No se publican idiomas soportados, longitud de contexto máxima ni datos de entrenamiento del modelo base en la información disponible.
- El código de los parches de llama.cpp no está en el repo de MiniCPM, sino en el repo de llama.cpp del autor; usar la revisión fijada 80d05b1e6.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/hugo74130/MiniCPM5-15B-A2.5B-Uncensored-miFP4v2-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revisión fijada de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/80d05b1e6
- Dataset de peticiones peligrosas usado en la ablación: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de peticiones inofensivas usado en la ablación: https://huggingface.co/datasets/mlabonne/harmless_alpaca
