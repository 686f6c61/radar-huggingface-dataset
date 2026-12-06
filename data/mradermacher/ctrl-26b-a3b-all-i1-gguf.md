# mradermacher/CTRL-26B-A3B-All-i1-GGUF

## Resumen

CTRL-26B-A3B-All-i1-GGUF es una recopilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo base CTRL-26B-A3B-All, publicado por expedient-ai. Se trata de un modelo de lenguaje de 26.070.385.152 parámetros totales (26B) con una nomenclatura "A3B" que, por convención habitual en modelos MoE, sugiere 3B parámetros activos por token, aunque la model card disponible no confirma explícitamente esta arquitectura. El repositorio incluye un conjunto amplio de cuantizaciones con y sin imatrix, orientadas a facilitar el despliegue en hardware con distintas restricciones de memoria.

El valor principal de este repositorio no es el modelo en sí, sino el conjunto de pesos cuantizados listos para usar con llama.cpp y derivados (Ollama, LM Studio, etc.). Al tratarse de una cuantización de terceros, la licencia, los idiomas y las capacidades reales del modelo dependen del modelo base original, sobre el que la información disponible es muy limitada.

La información publicada es escasa: no se detallan benchmarks, licencia, idiomas ni composición del entrenamiento. Esta ficha refleja únicamente lo que puede verificarse a partir de los metadatos y la model card, marcando como "no disponible" todo aquello que no se puede confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (nomenclatura "A3B" sugiere MoE con ~3B activos, sin confirmar) |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | no disponible (posiblemente ~3B por la etiqueta A3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (con y sin imatrix) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base CTRL-26B-A3B-All más allá del recuento de parámetros (26B) y de la etiqueta "A3B" en su nombre, que en la convención habitual de modelos Mixture-of-Experts indica aproximadamente 3B parámetros activos por token. No se confirma en la información proporcionada que sea efectivamente un MoE, ni se detallan el número de expertos, la estrategia de enrutamiento ni el tipo de atención.

Tampoco se dispone de datos sobre el corpus de entrenamiento (número de tokens, composición, proporción de código o multilingüe), ni sobre si se aplicaron fases de alineación como RLHF o DPO. La model card del repositorio de cuantización se limita a indicar que se trata de cuantizaciones ponderadas con imatrix del modelo `expedient-ai/CTRL-26B-A3B-All`, generadas con `convert_type: hf` y `quantize_version: 2`. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del repositorio indica uso previsto para diálogo.
- Razonamiento y generación de código: no confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar un modelo de 26B en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, algo inviable con los pesos en precisión completa.
- Experimentación e investigación: investigadores sin acceso a clústeres pueden evaluar el comportamiento del modelo base en tareas de razonamiento o generación usando las variantes IQ2/IQ3 en equipos modestos.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" sugiere uso en chatbots; las cuantizaciones intermedias permiten iterar rápido en local antes de escalar a un despliegue mayor.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de veinte variantes, lo que permite medir el impacto de la cuantización (de IQ1 a Q6_K) en la calidad de salida para el mismo modelo base.
- Inferencia en CPU: las variantes Q4_0, Q4_1 y Q4_K_S son adecuadas para ejecución en CPU con llama.cpp, útil en entornos sin GPU dedicada.
- Pruebas de integración con endpoints compatibles: la etiqueta `endpoints_compatible` indica que los GGUF pueden servirse mediante servidores compatibles con la API de OpenAI, facilitando pruebas de integración en pipelines existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 26B en Q4_K_M ocupa aproximadamente 16-17 GB; en Q5_K_M alrededor de 19-20 GB; en Q6_K en torno a 22-23 GB; las variantes IQ2/IQ3 quedan por debajo de 12-13 GB. Estas cifras son estimaciones por tamaño de pesos y no mediciones publicadas.
- GPU recomendadas: A100 40/80 GB o H100 para precisión completa y cuantizaciones altas con contexto largo; RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; RTX 3090/4080 (16-24 GB) para cuantizaciones medias.
- GPU de consumo: sí, cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantizaciones IQ2/IQ3, en GPUs de 12 GB como RTX 3060 o RTX 4070.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con endpoints (la etiqueta `endpoints_compatible` lo indica), y cualquier runtime que soporte GGUF.
- Latencia y throughput: no disponibles; dependerán de la cuantización, del hardware y del número de parámetros activos reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CTRL-26B-A3B-All (este repo, GGUF) | 26B | no disponible | no disponible | GGUF | Cuantizaciones de terceros con imatrix |
| Modelo base expedient-ai/CTRL-26B-A3B-All | 26B | no disponible | no disponible | safetensors | Origen de las cuantizaciones |
| Alternativas de 26B-30B MoE open source | ~26-30B | variable | variable | safetensors/GGUF | No se dispone de comparación verificable con este modelo |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría; los datos del modelo base (licencia, contexto, rendimiento) no están publicados en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base `expedient-ai/CTRL-26B-A3B-All` antes de cualquier despliegue en producción.
- Idiomas no confirmados: no hay información sobre el soporte multilingüe real.
- Sin benchmarks: no existen datos publicados que permitan estimar la calidad del modelo en tareas concretas.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de alineación no puede evaluarse su magnitud.
- Cuantizaciones de terceros: las variantes IQ1/IQ2 pueden degradar notablemente la calidad respecto a los pesos originales; conviene validar la cuantización elegida en la tarea objetivo.
- Sesgos: no documentados; no puede descartarse la presencia de sesgos del corpus de entrenamiento original.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni validación externa del funcionamiento de estas cuantizaciones.
- Fecha de creación futura en los metadatos (2026-12-06): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/CTRL-26B-A3B-All-i1-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-26B-A3B-All
