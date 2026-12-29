# mradermacher/Nezou-2.0-35B-A3B-i1-GGUF

## Resumen

Nezou-2.0-35B-A3B-i1-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo Nezou-2.0-35B-A3B, publicado por el usuario mradermacher. El modelo base, alojado en el repositorio dancingfrog/Nezou-2.0-35B-A3B, presenta una nomenclatura que indica 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos, lo que sugiere una arquitectura de mezcla de expertos (MoE). El sufijo "i1" del nombre del repositorio indica que las cuantizaciones se han generado con pesos ponderados o matriz de importancia (imatrix), una técnica que reduce la pérdida de calidad en niveles de cuantización agresivos.

El propósito de este repositorio es facilitar la ejecución local del modelo en hardware de consumo mediante el formato GGUF, compatible con motores como llama.cpp, Ollama y otras herramientas del ecosistema. El repositorio ofrece un abanico amplio de niveles de cuantización, desde IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre tamaño en disco y fidelidad de los pesos según la VRAM disponible.

La relevancia de este lote radica en que permite evaluar y desplegar un modelo MoE de gran tamaño total pero bajo coste de inferencia por token activo en equipos modestos. No obstante, la información pública disponible sobre el modelo base es muy escasa: no se documentan licencia, idiomas, contexto ni resultados de benchmarks en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la nomenclatura 35B-A3B; detalles de la arquitectura base no disponibles |
| Parametros totales | 35B (segun nomenclatura del nombre); metadatos del Hub indican 99.693.460 parametros de pesos completos, dato no coherente con el nombre y no verificable |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones de un modelo base en formato HF) |

## Arquitectura y entrenamiento

La nomenclatura "35B-A3B" indica un modelo de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamaño. El modelo base fue publicado por dancingfrog y las cuantizaciones de este repositorio se han generado con el pipeline de mradermacher, con versión de cuantización 2, tipo de conversión "hf" y tensores cuantizados con matriz de importancia ponderada (weighted/imatrix), lo que mejora la retención de calidad en niveles bajos de bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. Tampoco se documenta el mecanismo de enrutamiento de expertos ni la longitud de contexto nativa.

## Capacidades

- Generación de texto en formato GGUF ejecutable localmente con llama.cpp y derivados.
- Razonamiento y generación de código: capacidad inferida por el tipo de modelo, no documentada explícitamente.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en GPUs con 24 GB de VRAM o en configuraciones con offload parcial a CPU, aprovechando que solo ~3B parámetros están activos por token.
- Prototipado de asistentes conversacionales en entornos sin conectividad: al distribuirse en GGUF, el modelo puede empaquetarse con llama.cpp u Ollama en entornos aislados.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes que permiten medir la degradación de calidad entre IQ1_S y Q6_K en tareas propias del desarrollador.
- Despliegue en servidores con CPU y memoria limitada: las variantes IQ2 y Q3 reducen el tamaño en disco por debajo de lo que requeriría un modelo denso equivalente, útil para pruebas de concepto internas.
- Integración en pipelines de generación de texto por lotes: el bajo número de parámetros activos reduce el coste por token frente a modelos densos de 35B, aunque el rendimiento real no está documentado.
- Base para ajuste fino posterior: las cuantizaciones de mayor precisión (Q5_K_M, Q6_K) pueden servir para evaluar si el modelo base merece invertir en adaptación con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de 35B en Q4_K_M ocupa del orden de 20-22 GB en disco, en IQ2 entre 10 y 12 GB, y en Q6_K entre 28 y 30 GB. Estas cifras son estimaciones basadas en el tamaño nominal, no datos del autor.
- GPU recomendadas: no disponibles. Por tamaño, un modelo de este tipo encaja en A100 40/80 GB, H100, o GPUs de consumo de 24 GB (RTX 3090, RTX 4090) con cuantizaciones Q3/Q4 y offload parcial.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3090/4090 con cuantizaciones IQ2 a Q4_K_M; no hay confirmación del autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros motores compatibles con GGUF. vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables en la misma categoría (MoE de ~35B totales y ~3B activos) ni benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia del modelo base y de las cuantizaciones no está documentada, lo que impide confirmar si se permite uso comercial.
- El dato de parámetros de los metadatos del Hub (99.693.460) no coincide con la nomenclatura del nombre (35B) y no se ha podido verificar; conviene consultar el repositorio base antes de asumir el tamaño real.
- No hay información sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- Al ser cuantizaciones de un modelo base poco documentado, el riesgo de alucinación y de degradación en tareas sensibles no está cuantificado.
- Las cuantizaciones IQ1 e IQ2, aunque reducen drásticamente el tamaño, suelen degradar la calidad; para producción se recomienda partir de Q4_K_M o superior y validar con evaluaciones propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales; no deben asumirse.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Nezou-2.0-35B-A3B-i1-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/dancingfrog/Nezou-2.0-35B-A3B
