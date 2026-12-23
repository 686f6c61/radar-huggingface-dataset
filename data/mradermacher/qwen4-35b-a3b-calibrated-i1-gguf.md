# mradermacher/Qwen4-35B-A3B-calibrated-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-calibrated-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo base `abacusai/Qwen4-35B-A3B-calibrated`, publicado por el usuario mradermacher. Se trata de una conversión a formato GGUF pensada para inferencia local con llama.cpp y derivados (Ollama, LM Studio, etc.), generada con el método de cuantización con importancia (imatrix) del autor.

El modelo base es un MoE (Mixture of Experts) de la familia Qwen4, con 35B de parámetros totales y 3B activos por token, según indica el propio nombre del repositorio. Los metadatos del Hub reportan 56.376.690.560 parámetros en los pesos completos, cifra que no coincide con la nomenclatura del nombre y que conviene verificar en la model card del modelo base.

La relevancia de este repositorio reside en que ofrece una batería amplia de cuantizaciones (desde IQ1_S hasta Q6_K, además de Q4_0, Q4_1 y Q8-like) que permiten desplegar un MoE de gran tamaño en hardware de consumo, manteniendo un número reducido de parámetros activos por token. No obstante, la información pública disponible en el Hub es muy escasa: no hay licencia declarada, ni idiomas, ni pipeline, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de la familia Qwen4, según nomenclatura del repositorio; detalles internos no disponibles |
| Parametros totales | 35B según nombre del repositorio; metadatos del Hub reportan 56.376.690.560 parámetros en los pesos completos (discrepancia no resuelta) |
| Parametros activos | 3B (según nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix, quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

El repositorio contiene únicamente artefactos GGUF derivados de `abacusai/Qwen4-35B-A3B-calibrated`. La nomenclatura indica una arquitectura MoE con 35B de parámetros totales y 3B activos, lo que sugiere un enrutamiento disperso por token típico de los modelos Qwen MoE recientes. No se dispone de información sobre el número de expertos, la dimensión de las capas, el mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Las cuantizaciones han sido generadas con el flujo de trabajo de mradermacher, que emplea matrices de importancia (imatrix) calculadas sobre un corpus de calibración para reducir el error de cuantización en capas sensibles. La model card indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma una conversión desde pesos Hugging Face con cuantización de tensores de salida. No hay información sobre el dataset de entrenamiento del modelo base, ni sobre si se aplicó RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Razonamiento y generación de código: capacidades esperables en la familia Qwen, pero no verificadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas en el Hub).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en estación de trabajo: desplegar la cuantización Q4_K_M o Q5_K_M con llama.cpp u Ollama para ejecutar un MoE de 35B totales y 3B activos en una GPU de consumo, aprovechando que solo se activa una fracción de los parámetros por token.
- Asistente conversacional offline: usar las variantes Q4_K_S o Q4_K_M como backend de un chatbot local con el tag `conversational`, sin dependencia de servicios en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 24 variantes (desde IQ1_S hasta Q6_K), lo que permite medir el impacto de la cuantización en calidad y velocidad sobre un mismo modelo base.
- Servidores de inferencia compatibles con la API de OpenAI: el tag `endpoints_compatible` sugiere que las cuantizaciones pueden servirse a través de endpoints tipo OpenAI, integrándose en aplicaciones existentes.
- Prototipado en entornos con VRAM limitada: las variantes IQ2_XXS, IQ2_XS, IQ2_S e IQ1_M permiten probar el modelo en GPUs de gama media-baja o incluso en CPU con RAM suficiente, a costa de mayor degradación de calidad.
- Pipeline de generación de texto por lotes: usar la variante Q6_K o Q5_K_M para tareas de generación masiva offline donde la fidelidad frente al modelo original sea prioritaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en el tamaño del repo (362,5 GB para el conjunto de todas las cuantizaciones) y en el tamaño del modelo base (35B totales), las variantes Q4_K_M ocuparían aproximadamente 20-22 GB, Q5_K_M en torno a 24-26 GB y Q6_K cerca de 28-30 GB; estas cifras son estimaciones y no están confirmadas en la información proporcionada.
- GPU recomendadas: no disponible en la model card. Por tamaño, las variantes Q4_K_M y superiores requerirían GPUs con 24 GB o más (RTX 4090, A6000, A100 40GB, H100), mientras que las variantes IQ2/IQ3 podrían caber en GPUs de 12-16 GB.
- Cabe en GPU de consumo: previsiblemente sí para cuantizaciones IQ2/IQ3/IQ4 en GPUs de 12-24 GB, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con endpoints OpenAI según el tag `endpoints_compatible`. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-calibrated-i1-GGUF | 35B totales / 3B activos (según nombre) | no disponible | no disponible | GGUF (24 cuantizaciones) | Hugging Face |
| abacusai/Qwen4-35B-A3B-calibrated | 35B totales / 3B activos (según nombre) | no disponible | no disponible | Pesos Hugging Face | Hugging Face |
| Otros MoE de ~30-40B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La model card del repositorio no declara licencia; antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base `abacusai/Qwen4-35B-A3B-calibrated`.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- No hay resultados de benchmarks publicados; no es posible evaluar la degradación de calidad introducida por cada cuantización.
- Existe una discrepancia entre el nombre del repositorio (35B) y los metadatos del Hub (56,4B parámetros en los pesos completos); conviene verificar el tamaño real del modelo base.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S) pueden degradar notablemente la calidad de generación y el razonamiento; no se recomiendan para producción sin evaluación previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Riesgo de alucinación: no evaluado en la información disponible.
- El tamaño del repo (362,5 GB) implica un coste de almacenamiento considerable si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-calibrated-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Qwen4-35B-A3B-calibrated
