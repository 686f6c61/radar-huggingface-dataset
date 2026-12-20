# almugabo/gemma3-141m-kinyarwanda-cpt-v1

## Resumen

`gemma3-141m-kinyarwanda-cpt-v1` es un modelo de lenguaje base de 141 millones de parámetros desarrollado por el usuario `almugabo`, obtenido a partir de `google/gemma-3-270m` mediante reducción de vocabulario y preentrenamiento continuo (CPT) sobre un corpus bilingüe kinyarwanda-inglés. El objetivo es disponer de un checkpoint base compacto y eficiente para kinyarwanda, un idioma de bajos recursos, partiendo de un modelo Gemma 3 ya entrenado.

La adaptación reduce el vocabulario original de Gemma 3 de 262.144 a 64.000 tokens BPE específicos para kinyarwanda e inglés, lo que disminuye el número de parámetros de 268,1 M a 141,3 M (52,7 % del original) manteniendo los embeddings atados. El entrenamiento continuo se realizó con 253,1 millones de tokens empaquetados en una proporción exacta 70/30 kinyarwanda-inglés, con reinyección de inglés (replay) para mitigar el olvido catastrófico.

Es relevante porque demuestra una receta reproducible de adaptación de vocabulario y CPT para idiomas de bajos recursos con hardware de consumo (AMD Ryzen AI Max+ 395 / Radeon 8060S), y porque el modelo resultante es un checkpoint base pensado como punto de partida para SFT, LoRA o tareas específicas de PLN en kinyarwanda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text), embeddings atados |
| Parametros totales | 141.286.016 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenado con secuencias de 2048 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | Kinyarwanda (rw), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m`, un transformer decoder-only con embeddings atados. El proceso consta de tres fases. Primero se entrenó un tokenizador BPE de 64.000 tokens compatible con Gemma (`Metaspace("▁")` y puntuación aislada para preservar elisiones con apóstrofo del kinyarwanda como `w'u`, `cy'u` o `n'ikoranabuhanga`), conservando los IDs exactos de los tokens especiales de Gemma 3 (`<pad>=0`, `<eos>=1`, `<bos>=2`, `<unk>=3`). Segundo, se redimensionó la matriz de embeddings de entrada/salida de 262.144 a 64.000 tokens: 27.999 tokens (43,7 %) se copiaron literalmente del modelo original, 36.001 (56,3 %) se inicializaron promediando los embeddings de los subtokens originales y ninguno (0,0 %) requirió inicialización aleatoria. Tercero, se realizó preentrenamiento continuo de todos los parámetros en bfloat16 con predicción del siguiente token.

El corpus de CPT combina 368.956 documentos de entrenamiento en kinyarwanda (128,0 M palabras, con 3.000 documentos de validación estratificados) con `HuggingFaceFW/fineweb` (`sample-10BT`) como replay en inglés, en proporción exacta 70/30 por tokens: 123.588 bloques empaquetados de 2048 tokens (253.108.224 tokens en total; 177,2 M en kinyarwanda y 75,9 M en inglés). Se usó `adamw_torch_fused`, weight decay 0,01, max grad norm 1,0 y schedule coseno en dos etapas: 500 pasos de warmup con pico 2e-4 (32,8 M tokens) y 3.363 pasos de continuación con pico 1,5e-4 (220,4 M tokens), con batch efectivo de 32 (65.536 tokens/paso). El entrenamiento completo duró aproximadamente 17 horas y 43 minutos en una AMD Ryzen AI Max+ 395 / Radeon 8060S con ROCm 7.13 y PyTorch 2.12.0a0, a unos 16,5 s/paso (~4.000 tokens/s).

## Capacidades

- Generación de texto en kinyarwanda e inglés como modelo base (no instruido ni de chat).
- Modelado de lenguaje autoregresivo con ventana de entrenamiento de 2048 tokens.
- Tokenización eficiente para kinyarwanda: 1,427 tokens/palabra y 5,06 caracteres/token en validación, frente a 2,639 tokens/palabra del tokenizador original de Gemma 3.
- Preservación de elisiones con apóstrofo propias del kinyarwanda gracias al diseño del tokenizador.
- Capacidad de continuar texto, completar frases y servir de base para clasificación o extracción de información tras fine-tuning.
- No dispone de modo de razonamiento, tool calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso

- Fine-tuning supervisado (SFT) para asistentes en kinyarwanda: al ser un checkpoint base con tokenizador adaptado, sirve como punto de partida para entrenar un modelo instructivo con datos anotados en kinyarwanda, reduciendo el coste frente a partir de un modelo multilingüe grande.
- Adaptación LoRA para dominios concretos: con 141 M de parámetros y embeddings atados, el ajuste con LoRA cabe en GPU de consumo y permite especializar el modelo en dominios como salud, agricultura o administración pública en kinyarwanda.
- Clasificación y etiquetado de texto en kinyarwanda: el modelo puede usarse como encoder de facto añadiendo una cabeza de clasificación, aprovechando su tokenizador eficiente (1,427 tokens/palabra) para reducir la longitud de las secuencias.
- Completado y generación de texto en aplicaciones de bajo coste: con 141 M de parámetros, la inferencia en CPU o GPU integrada es viable para generar borradores o autocompletar en entornos con recursos limitados.
- Investigación en PLN de bajos recursos: sirve como referencia reproducible para estudiar el efecto de la reducción de vocabulario y el CPT con replay de inglés en idiomas con pocos datos.
- Educación y experimentación: al entrenarse en una APU de consumo en menos de 18 horas, el modelo y su receta son un caso práctico para cursos y talleres sobre adaptación de LLM a nuevos idiomas.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación con perplejidad en validación retenida (bloques empaquetados de 2048 tokens), pero el contenido de la tabla está truncado en la información disponible y no se muestran los valores numéricos de loss ni de perplejidad.

Resultados de eficiencia del tokenizador (validación retenida, 1.000 documentos por idioma):

| Tokenizador | Vocabulario | Solapamiento exacto con Gemma 3 | KIN tok/palabra | KIN car/token | EN tok/palabra | Round-trip exacto |
|---|---:|---:|---:|---:|---:|---:|
| Original `google/gemma-3-270m` | 262.145 | 100,0 % | 2,639 | 2,74 | 1,350 | 100 % |
| Iteración 1 (64k ByteLevel) | 64.000 | 9.140 (14,3 %) | 1,491 | 4,85 | 1,367 | 100 % |
| Iteración 2 (64k Metaspace, este modelo) | 64.000 | 27.999 (43,7 %) | 1,427 | 5,06 | 1,404 | 100 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en bfloat16 (141 M de parámetros × 2 bytes), más overhead de activaciones y contexto; el tamaño del repositorio en el Hub es de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo se entrenó en una Radeon 8060S (APU AMD Ryzen AI Max+ 395) con ROCm 7.13.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (RTX 3060, RTX 4090, integradas con suficiente memoria compartida) e incluso en CPU.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). No se mencionan GGUF, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles para inferencia; durante el entrenamiento se registraron aproximadamente 4.000 tokens/s en la APU citada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `almugabo/gemma3-141m-kinyarwanda-cpt-v1` | 141,3 M | No disponible (entrenado a 2048) | rw, en | Gemma | Hugging Face |
| `google/gemma-3-270m` (modelo base) | 268,1 M | No disponible en la información | Multilingüe (vocabulario de 262.144 tokens) | Gemma | Hugging Face |
| Iteración 1 del tokenizador (64k ByteLevel) | No disponible | No disponible | rw, en | No disponible | No disponible |

Frente a `google/gemma-3-270m`, este modelo reduce parámetros un 47,3 % y mejora la eficiencia de tokenización en kinyarwanda (1,427 frente a 2,639 tokens/palabra), a costa de perder cobertura de idiomas distintos de kinyarwanda e inglés. No se dispone de datos de rendimiento comparativo en benchmarks para establecer diferencias de calidad.

## Limitaciones y advertencias

- Es un checkpoint base de CPT: no está instruido ni ajustado para chat, por lo que no sigue instrucciones de forma fiable sin SFT previo.
- Riesgo de alucinación inherente a un modelo de 141 M de parámetros entrenado con 253 M de tokens; la calidad factual será limitada.
- Cobertura lingüística restringida a kinyarwanda e inglés tras la reducción de vocabulario; el rendimiento en otros idiomas será degradado.
- La ventana de contexto no está documentada en la información disponible; el entrenamiento usó secuencias de 2048 tokens.
- La licencia Gemma impone condiciones de uso (política de uso prohibido de Google) que deben revisarse antes de un despliegue comercial.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia comunitaria de validación externa.
- La tabla de perplejidad en validación está truncada en la información disponible, por lo que no se pueden verificar los resultados de calidad del CPT.
- El entrenamiento se realizó en una única configuración de hardware (ROCm) y con un corpus limitado; puede presentar sesgos derivados de las fuentes de datos de kinyarwanda y de FineWeb.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/almugabo/gemma3-141m-kinyarwanda-cpt-v1
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Dataset de kinyarwanda: https://huggingface.co/datasets/almugabo/kinyarwanda-cpt-v1
- Dataset de replay en inglés: https://huggingface.co/datasets/HuggingFaceFW/fineweb
