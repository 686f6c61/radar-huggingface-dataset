# mradermacher/Gloomy-Dusk-26B-A4B-i1-GGUF

## Resumen

Gloomy-Dusk-26B-A4B-i1-GGUF es una colección de cuantizaciones GGUF del modelo Gloomy-Dusk-26B-A4B, publicada por el usuario mradermacher. El modelo original, desarrollado por Sorihon, es un merge de modelos construido con mergekit, según se deduce del tag `mergekit` y del campo `base_model` de la model card. La nomenclatura "26B-A4B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parámetros totales y alrededor de 4.000 millones de parámetros activos, aunque este dato no se confirma explícitamente en la información disponible.

El repositorio proporciona cuantizaciones de tipo imatrix (etiquetadas como i1) generadas con el formato GGUF, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El tamaño del repositorio es de 309 GB, e incluye un fichero imatrix para que otros usuarios puedan generar sus propias cuantizaciones. El modelo está etiquetado como conversacional y en inglés.

La relevancia de esta publicación radica en que facilita el despliegue local de un modelo de gran tamaño mediante cuantizaciones de 1 a 6 bits, con opciones que van desde los 8,6 GB (IQ1_S) hasta los 23,3 GB (Q6_K). No se dispone de información sobre la licencia, los idiomas exactos soportados ni el pipeline de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida de la nomenclatura A4B; no confirmada explícitamente |
| Parametros totales | 25.971.339.550 (≈26B) |
| Parametros activos | No disponible (la nomenclatura A4B sugiere ≈4B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas imatrix, prefijo i1) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base está en safetensors según el campo de parámetros |

## Arquitectura y entrenamiento

El modelo base Gloomy-Dusk-26B-A4B es un merge creado con mergekit, según los tags de la model card. La nomenclatura "A4B" es característica de los modelos de mezcla de expertos con aproximadamente 4.000 millones de parámetros activos, aunque no se detalla la configuración exacta de expertos, el número de capas ni el mecanismo de enrutamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución de mradermacher consiste en la generación de cuantizaciones imatrix (i1), que utilizan una matriz de importancia para ponderar la cuantización y preservar mejor la calidad en bits bajos. El repositorio incluye el fichero imatrix original (0,2 GB) para que otros usuarios puedan generar sus propias cuantizaciones. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, según el tag `conversational`.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de razonamiento, código, matemáticas, visión o audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think) ni otras capacidades especiales.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (17,3 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, como la RTX 4090, mediante llama.cpp u Ollama.
- Prototipado de asistentes conversacionales en inglés: el modelo está etiquetado como conversacional y puede emplearse para generar respuestas multi-turno en entornos de desarrollo sin conexión a servicios en la nube.
- Experimentación con modelos MoE en hardware limitado: la naturaleza MoE con pocos parámetros activos (según la nomenclatura A4B) permite obtener velocidades de inferencia superiores a las de un modelo denso de 26B, lo que resulta útil para pruebas de concepto.
- Investigación sobre cuantización: el repositorio incluye el fichero imatrix y múltiples niveles de cuantización, lo que permite estudiar el impacto de la cuantización en la calidad del modelo comparando distintos bits.
- Evaluación comparativa de merges: al ser un merge de mergekit, puede utilizarse como referencia en estudios sobre el rendimiento de modelos fusionados frente a modelos entrenados desde cero.
- Generación de texto en pipelines offline: para tareas de generación de texto por lotes en inglés donde no se requiera conexión externa, usando la cuantización Q5_K_M (19,7 GB) para mayor fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ1_S ≈8,6 GB; IQ2_M ≈10,8 GB; IQ3_M ≈12,8 GB; IQ4_XS ≈14,4 GB; Q4_K_M ≈17,3 GB; Q5_K_M ≈19,7 GB; Q6_K ≈23,3 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones hasta Q6_K; RTX 3090 (24 GB) para las mismas; GPUs con 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para cuantizaciones hasta Q4_K_S (16,0 GB) con posible offload parcial.
- Cabe en GPU de consumo: sí, desde IQ1_S (8,6 GB) en GPUs de 12 GB como la RTX 3060, hasta Q6_K (23,3 GB) en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables de la misma categoría (MoE de ≈26B con ≈4B activos) en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está disponible, por lo que no se puede confirmar si se permite el uso comercial.
- El modelo está etiquetado únicamente en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Al ser un merge de mergekit, la calidad y coherencia del modelo dependen de los modelos originales fusionados, que no se detallan.
- Las cuantizaciones de bits muy bajos (IQ1_S, IQ1_M, IQ2_XXS) están marcadas por el autor como "for the desperate" o de baja calidad, con degradación significativa del rendimiento.
- No se documentan sesgos conocidos ni tasas de alucinación; al no haber benchmarks, no es posible evaluar su fiabilidad en producción.
- No se dispone de información sobre la longitud de contexto, lo que limita la planificación de aplicaciones que requieran ventanas largas.
- El tamaño del repositorio (309 GB) implica que la descarga completa es costosa; se recomienda descargar solo la cuantización necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gloomy-Dusk-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Gloomy-Dusk-26B-A4B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Gloomy-Dusk-26B-A4B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Gloomy-Dusk-26B-A4B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
