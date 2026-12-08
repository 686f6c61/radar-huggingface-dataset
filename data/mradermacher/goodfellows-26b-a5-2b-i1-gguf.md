# mradermacher/Goodfellows-26B-A5.2B-i1-GGUF

## Resumen

Goodfellows-26B-A5.2B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Goodfellows-26B-A5.2B, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado originalmente por el usuario pinkachu y publicado en Hugging Face. Las cuantizaciones han sido generadas por mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad de inferencia local, utilizando pesos ponderados con matriz de importancia (imatrix) para preservar la calidad en tasas de bits reducidas. El modelo cuenta con aproximadamente 25.970 millones de parámetros totales y, según su nombre, unos 5.200 millones de parámetros activos por token, lo que lo sitúa en la categoría de MoE de tamaño medio con coste de inferencia reducido.

El modelo base se ha construido mediante mergekit, la herramienta de fusión de modelos, lo que indica que se trata de una mezcla de pesos de otros modelos en lugar de un entrenamiento desde cero. La model card original está etiquetada como conversacional y en inglés, y el repositorio de cuantizaciones incluye una amplia gama de variantes que van desde IQ1_S hasta Q6_K, cubriendo desde 8,6 GB hasta 23,3 GB. Además, el autor de las cuantizaciones indica que el modelo es multimodal (visión), con archivos mmproj disponibles en el repositorio estático complementario.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo MoE de 26B en hardware de consumo, gracias a las cuantizaciones GGUF y a la reducida cantidad de parámetros activos. Sin embargo, la información pública disponible es muy limitada: no se detallan la licencia, los idiomas, la longitud de contexto ni los datos de entrenamiento, por lo que muchos apartados de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, fusionada con mergekit (no disponible el detalle exacto de la arquitectura) |
| Parametros totales | 25.971.339.550 (≈26B) |
| Parametros activos | ≈5.200 millones (según el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de un archivo imatrix) |
| Idiomas soportados | Inglés (según la etiqueta language: en de la model card); no se detallan otros idiomas |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base probablemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

El modelo base Goodfellows-26B-A5.2B es el resultado de una fusión de modelos realizada con mergekit, según las etiquetas del repositorio. Se trata de una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parámetros totales y alrededor de 5.200 millones activos por token, lo que reduce el coste computacional de la inferencia en comparación con un modelo denso del mismo tamaño. No obstante, la model card no proporciona detalles sobre el número de expertos, la estrategia de enrutamiento, la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de alineación como RLHF o DPO.

La model card del repositorio de cuantizaciones indica que el modelo es multimodal (visión), con archivos mmproj que se encuentran en el repositorio estático complementario (mradermacher/Goodfellows-26B-A5.2B-GGUF). Las cuantizaciones i1 utilizan una matriz de importancia (imatrix) para ponderar la cuantización, lo que según el autor suele mejorar la calidad frente a cuantizaciones estáticas del mismo tamaño. No se dispone de información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como conversacional y orientado a diálogo multi-turno.
- Razonamiento y respuesta a instrucciones: no hay documentación específica, pero es esperable en un modelo de este tipo; no confirmado.
- Capacidades multimodales (visión): la model card indica que es un modelo de visión, con archivos mmproj disponibles en el repositorio estático.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la model card solo declara inglés; no se detallan otros idiomas.
- Modo de razonamiento (thinking mode): no disponible.
- Capacidades de código y matemáticas: no documentadas.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en inglés gracias a su naturaleza conversacional y a su tamaño MoE, que permite ejecutarlo en equipos de consumo con cuantizaciones Q4 o Q5. Es adecuado para prototipos de chatbots privados sin depender de la nube.
- Análisis de imágenes en local: al ser un modelo multimodal con archivos mmproj, puede utilizarse para tareas de descripción de imágenes, respuesta a preguntas sobre imágenes o extracción de información visual, siempre que se despliegue con el proyector multimodal adecuado.
- Experimentación con modelos MoE en hardware limitado: la combinación de 26B totales y 5,2B activos permite estudiar el comportamiento de un MoE sin necesidad de GPUs de datacenter, usando llama.cpp u Ollama con cuantizaciones IQ3/IQ4.
- Generación de texto en pipelines de investigación: puede integrarse en flujos de evaluación de modelos fusionados (mergekit) para comparar calidad frente a los modelos originales que lo componen.
- Fines educativos y de divulgación: sirve para demostrar cómo funcionan las fusiones de modelos y las cuantizaciones imatrix en la práctica, con una amplia gama de variantes para comparar calidad frente a tamaño.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con GGUF, permite procesar texto e imágenes sin enviar datos a servicios externos, útil en prototipos con datos sensibles.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de 20 variantes, lo que permite medir el impacto de la cuantización en la perplejidad y la calidad de las respuestas en un modelo MoE concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización, incluyendo overhead de contexto):
  - i1-IQ1_S: ~8,6 GB de pesos; requiere al menos ~10-12 GB de VRAM para contexto moderado.
  - i1-IQ2_M: ~10,8 GB; requiere ~12-14 GB.
  - i1-IQ3_M: ~12,8 GB; requiere ~14-16 GB.
  - i1-Q4_K_M: ~17,3 GB; requiere ~19-22 GB.
  - i1-Q5_K_M: ~19,7 GB; requiere ~22-25 GB.
  - i1-Q6_K: ~23,3 GB; requiere ~26-28 GB.
- GPU recomendadas:
  - Consumer: RTX 3090/4090 (24 GB) para cuantizaciones IQ4_XS, Q4_K_S, Q4_K_M e IQ3_M; RTX 4080/4070 Ti Super (16 GB) para IQ3_S o IQ2_M; GPUs de 12 GB solo con cuantizaciones IQ2 o IQ1, con calidad reducida.
  - Profesional: A100 40/80 GB, H100, RTX A6000 (48 GB) para cuantizaciones Q5/Q6 y contextos largos.
- ¿Cabe en GPU de consumo? Sí, en GPUs de 16-24 GB con cuantizaciones IQ3/IQ4; en 12 GB solo con cuantizaciones muy agresivas (IQ1/IQ2) y calidad limitada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. Para el modo visión se requiere el archivo mmproj del repositorio estático. vLLM y TGI no soportan GGUF de forma nativa para este modelo; sería necesario usar los pesos originales en safetensors.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~5,2B parámetros activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas del modelo base, por lo que la comparación se limita a características estructurales. Se indican alternativas de la misma categoría (MoE de tamaño medio con cuantizaciones GGUF), aunque los datos de rendimiento no están disponibles.

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Goodfellows-26B-A5.2B-i1-GGUF | ≈26B | ≈5,2B | no disponible | no disponible | GGUF |
| Mixtral-8x7B (referencia) | ≈46,7B | ≈12,9B | 32k | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B (referencia) | ≈14,3B | ≈2,7B | 32k | Apache 2.0 | safetensors, GGUF |
| DeepSeek-MoE-16B (referencia) | ≈16,4B | ≈2,8B | 4k | DeepSeek License | safetensors, GGUF |

No se han publicado resultados de benchmarks del modelo Goodfellows en la información disponible, por lo que no es posible comparar rendimiento numérico con las alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor del modelo base (pinkachu) antes de usarlo en producción.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- Longitud de contexto desconocida: no se puede garantizar el soporte de contextos largos; conviene probar empíricamente antes de usarlo en tareas que requieran ventanas amplias.
- Riesgo de alucinación: al ser un modelo fusionado con mergekit y sin documentación sobre alineación (RLHF/DPO), el riesgo de respuestas inventadas puede ser elevado.
- Sesgos: no hay información sobre la composición del dataset ni sobre evaluaciones de sesgo; se deben aplicar las precauciones habituales.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 pueden degradar notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Modelo de visión: para usar las capacidades multimodales es necesario descargar el archivo mmproj del repositorio estático y un runtime compatible; no todos los frontends lo soportan.
- Fusión de modelos: al ser un merge, puede heredar inconsistencias de los modelos originales y carecer de una evaluación sistemática.
- Fecha de creación futura (2026-12-05): la fecha del repositorio es posterior a la actual, lo que puede indicar un error de metadatos; conviene verificar la vigencia del modelo.

## Enlaces

- Repositorio de cuantizaciones i1: https://huggingface.co/mradermacher/Goodfellows-26B-A5.2B-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Goodfellows-26B-A5.2B-GGUF
- Modelo base: https://huggingface.co/pinkachu/Goodfellows-26B-A5.2B
- Página de resumen del autor: https://hf.tst.eu/model#Goodfellows-26B-A5.2B-i1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
