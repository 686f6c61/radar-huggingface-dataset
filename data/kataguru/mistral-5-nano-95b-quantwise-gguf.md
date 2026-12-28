# kataguru/Mistral-5-Nano-95B-QuantWise-GGUF

## Resumen

Mistral-5-Nano-95B-QuantWise-GGUF es un repositorio de cuantizaciones GGUF de precisión mixta, creado por el usuario kataguru, sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un modelo MoE de espacio latente con 95,19B de parámetros totales y 7B activos, que incorpora expertos con activación squared_relu, visión Pixtral (pipeline image-text-to-text) y una cabeza MTP para decodificación especulativa.

El valor diferencial del repositorio no es el modelo en sí, sino el método de cuantización propietario QuantWise v2 combinado con zsign-v2_full, una técnica de equilibrio de signos ceros por activación pensada específicamente para arquitecturas MoE con squared_relu. Según la model card, este método reduce el sesgo DC por fila 662 veces y rebaja el KLD de 0,7763 a 0,0494 frente a llama-quantize estándar, manteniendo compatibilidad total con llama.cpp, LM Studio y Ollama sin bytes adicionales.

Es relevante ahora porque permite ejecutar un modelo de 95B en GPUs de consumo (una RTX 5090 de 32 GiB con la variante de 29 GiB) con velocidades de 200-213 tok/s, algo fuera de alcance con cuantizaciones convencionales que degradan gravemente los expertos squared_relu. El repositorio está en transición: la model card advierte de que la edición de 42 GiB ha sido sustituida por QuantWise v4.1, alojada en otro repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de espacio latente (Latent-Space MoE) con expertos squared_relu, visión Pixtral y cabeza MTP |
| Parametros totales | 95,19B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precisión mixta: MXFP4, IQ3_S + zsign-v2_full, IQ2_S + zsign-v2_full, IQ2_XS, Q8_0, Q4_K_M, Q6_K, BF16 (proyector de visión) |
| Idiomas soportados | en, fi, de, fr, it, cs, hu |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de espacio latente con 95,19B de parámetros totales y 7B activos por token. Los expertos emplean una activación gateless squared_relu, es decir, h = (max(0, W_up · x))², que alimenta ffn_down_exps. Esta formulación eleva al cuadrado los errores en ffn_up_exps y provoca que entre el 9,3% y el 29,7% de los pesos nativos MXFP4 sean ceros exactos (L00 = 29,70%, L03 = 21,04%, L02 = 19,48%, L01 = 16,39%). El modelo integra además un proyector de visión Pixtral en BF16 y una cabeza MTP (Multi-Token Prediction) para decodificación especulativa, separada en un GGUF independiente de 4,75 GiB.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica documentada pertenece al proceso de cuantización, no al entrenamiento. zsign-v2_full calcula el error esperado de cada peso cero a partir de los primeros momentos de llama-imatrix, inicializa el acumulador de equilibrio de cada fila con el residuo de cuantización de los pesos no nulos y asigna los bits de signo de los ceros de mayor a menor peso. Complementariamente, la ley de asignación UP > DOWN reparte más precisión a ffn_up_exps que a ffn_down_exps, y el mapa de capas ATLAS v1 (perfilado de 58,72M de neuronas en 46 dominios) identifica que las 12 capas MoE superiores concentran el 89,61% de la energía protegida, mientras que las 10 capas más frías (35,7% de los bytes de expertos) solo aportan el 2,93%.

## Capacidades

- Generación de texto multilingüe en inglés, finés, alemán, francés, italiano, checo y húngaro.
- Razonamiento y conocimiento científico: la variante de 42 GiB alcanza 75,25% en GPQA-198 frente al 75,76% del modelo nativo.
- Comprensión de imágenes y texto (image-text-to-text) mediante el proyector Pixtral incluido.
- Generación de código: la variante de 29 GiB pasa pruebas reales de Python (459 líneas, 6/6 tests) y HTML5 Canvas (600 líneas, node --check OK).
- Decodificación especulativa mediante cabeza MTP separada: +19,8% de velocidad en codificación Python (170,8 → 204,5 tok/s).
- Ajuste fino de idiomas de Europa central y oriental, con especial atención al finés (Kotus-200).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de modelos de 95B en GPU de consumo: la variante de 29 GiB cabe en una RTX 5090 de 32 GiB y rinde 200-213 tok/s, lo que permite usar un modelo de escala 95B en estaciones de trabajo individuales sin infraestructura de servidor.
- Servicio multilingüe para idiomas europeos de menor recursos: el énfasis en finés y la cobertura de checo y húngaro lo hacen adecuado para aplicaciones de atención al cliente o traducción en mercados nórdicos y centroeuropeos, donde otros modelos suelen degradar.
- Aceleración de pipelines con decodificación especulativa: la cabeza MTP independiente (4,75 GiB) permite activar speculative decoding en llama.cpp con el flag -md, reduciendo la latencia en tareas de generación larga como codificación.
- Generación de código y prototipado web: los resultados documentados en Python y HTML5 Canvas permiten usarlo en asistentes de desarrollo y generación de front-end, aunque la variante de 29 GiB pierde 7,6 pp de GPQA respecto al nativo.
- Investigación de cuantización de MoE: el repositorio publica recetas exactas (--tensor-type-file) y código C/OpenMP (zsign_opt.c, apply_zsign_opt_gguf.py), lo que lo convierte en referencia reproducible para experimentar con zsign y la ley UP > DOWN.
- Monitorización y análisis multimodal en entornos de capacidad limitada: con el proyector Pixtral de 3,15 GiB puede procesarse imagen y texto conjuntamente, ejecutando el proyector en GPU (variante 42 GiB) o en CPU con --no-mmproj-offload (variante 29 GiB en una sola 5090).
- Evaluación de calidad multilingüe en investigación: las métricas Kotus-200 y Euro-120 documentadas sirven como punto de partida para comparar estrategias de cuantización en idiomas de Europa central y oriental.

## Benchmarks y rendimiento

La model card solo proporciona métricas parciales; la tabla de benchmarks end-to-end queda truncada en la información disponible. Los datos verificables son:

| Metrica | Nativo MXFP4/BF16 | QuantWise v2 42 GiB | QuantWise v2 29 GiB |
|---|---|---|---|
| KLD medio | 0,7763 (llama-quantize stock) | 0,0447 | no disponible |
| GPQA-198 | 75,76% | 75,25% | -7,6 pp vs. nativo |
| Velocidad de generación | 122,9 tok/s (2× RTX 5090) | 170,8 tok/s | 200-213 tok/s (1× RTX 5090) |
| KLD de código | no disponible | -13,7% vs. alternación ingenua | no disponible |

Adicionalmente, zsign-v2_full reduce el sesgo DC por fila de 0,0834 a 0,000126 (662×) y el KLD de 0,7763 a 0,0494 (15,7×). La variante 29 GiB obtiene 0/120 de contaminación CJK/Cirílico en Euro-120. No se han publicado cifras de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 43,11 GiB para la variante QuantWise v2 42 GiB; 30,05 GiB para la variante 29 GiB; proyector de visión 3,15 GiB; cabeza MTP 4,75 GiB.
- GPU recomendadas: 2× RTX 5090 (48 GiB) o 2× 24 GiB / 2× 32 GiB para la variante 42 GiB; 1× RTX 5090 de 32 GiB para la variante 29 GiB.
- En GPU de consumo: sí, la variante 29 GiB cabe en una RTX 5090. No hay datos de ejecución en GPUs de 16 GiB o inferiores.
- Despliegue: llama.cpp (b13709 probado), LM Studio, Ollama; el proyector de visión puede ejecutarse en CPU con --no-mmproj-offload.
- Latencia y rendimiento: 170,8 tok/s con 2× RTX 5090 (variante 42 GiB), 200-213 tok/s con 1× RTX 5090 (variante 29 GiB), 204,5 tok/s con MTP activo en codificación Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado del repo |
|---|---|---|---|---|
| Mistral-5-Nano-95B-QuantWise v2 (este) | 95,19B (7B activos) | no disponible | mistral-5-ecosystem-open-weight-license | Sustituido por v4.1 |
| Mistral-5-Nano-95B-QuantWise v4.1 | 95,19B (7B activos) | no disponible | mistral-5-ecosystem-open-weight-license | Activo, 43,11 GiB |
| Modelo nativo MXFP4 (mistralai/NemoChonk-Nano-95B-A7B-Preview) | 95,19B (7B activos) | no disponible | no disponible | Modelo base |

La comparativa con modelos de otras familias no está disponible en la información proporcionada. Frente al modelo nativo MXFP4 de 54 GiB, la variante v4.1 alcanza 69,50% en Kotus-200 frente a 56,50%, y el v2 42 GiB mantiene paridad de GPQA con una velocidad un 38,9% superior.

## Limitaciones y advertencias

- Repositorio parcialmente obsoleto: la model card declara que la edición de 42 GiB ha sido sustituida por QuantWise v4.1 (DOI: 10.5281/zenodo.25700661) y que el archivo antiguo ya se ha eliminado; solo permanece temporalmente el fichero de 29 GiB.
- Pérdida de calidad en la variante de 29 GiB: -7,6 pp en GPQA y menor recall en hechos y normativa poco frecuentes respecto al modelo nativo.
- Los aciertos en código (459 líneas de Python, 600 de HTML5) son pruebas puntuales documentadas por el autor, no benchmarks estandarizados.
- Riesgo de alucinación: no disponible de forma cuantificada; la model card no publica tasas de alucinación.
- Idiomas: solo siete lenguas europeas soportadas; no hay validación documentada en español ni en la mayoría de idiomas asiáticos, con especial cautela por el cero en contaminación CJK/Cirílico, que indica ausencia de entrenamiento en esos alfabetos.
- Licencia: mistral-5-ecosystem-open-weight-license, marcada como "other"; las condiciones de uso comercial no se detallan en la información disponible y requieren consulta del archivo LICENSE.md.
- Artefactos numéricos de la cuantización: los expertos squared_relu son sensibles a la precisión de ffn_up_exps; usar cuantizaciones estándar de llama-quantize en lugar de zsign-v2_full degrada gravemente el KLD (0,7763 frente a 0,0494).
- No hay información sobre longitud de contexto ni sobre soporte de tool calling o agentes, lo que impide garantizar su uso en pipelines de agentes complejos.
- El repositorio tiene 1 like y 8.738 descargas, de modo que la validación por parte de la comunidad es limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kataguru/Mistral-5-Nano-95B-QuantWise-GGUF
- Repositorio sucesor v4.1: https://huggingface.co/kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- DOI Zenodo de QuantWise v4.1: 10.5281/zenodo.25700661
- Incidencia de llama.cpp sobre sesgo de ceros: ggml-org/llama.cpp#35179
