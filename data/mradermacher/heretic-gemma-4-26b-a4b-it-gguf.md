# mradermacher/heretic-gemma-4-26B-A4B-it-GGUF

## Resumen

heretic-gemma-4-26B-A4B-it-GGUF es una cuantización estática en formato GGUF del modelo logos-flux/heretic-gemma-4-26B-A4B-it, publicada por el usuario mradermacher. Se trata de una variante "abliterated" o "decensored" de un modelo de la familia Gemma 4, es decir, una versión en la que se ha reducido o eliminado el comportamiento de rechazo (refusal) del modelo original, orientada a usos conversacionales sin las restricciones habituales de seguridad. El modelo base tiene 25.233.142.046 parámetros totales según los datos reales de safetensors.

La nomenclatura "26B-A4B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 26 mil millones de parámetros totales y alrededor de 4 mil millones de parámetros activos por token, aunque la model card no proporciona detalles explícitos sobre la arquitectura. El repositorio incluye cuantizaciones desde Q2_K (10,7 GB) hasta Q8_0 (27,0 GB), además de suplementos multimodales mmproj, lo que indica que el modelo base conserva capacidades de visión.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar localmente un modelo conversacional de gran tamaño y sin censura, con licencia Apache 2.0 y múltiples opciones de cuantización. No obstante, la información pública disponible sobre arquitectura, entrenamiento y benchmarks es muy limitada, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura A4B sugiere MoE con ~4B activos) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (probablemente ~4B por la etiqueta A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe la arquitectura interna del modelo base. La etiqueta del identificador (26B-A4B) y la presencia de suplementos multimodales (mmproj) apuntan a un transformer de tipo mezcla de expertos con componentes de visión, pero no hay confirmación explícita en la información disponible. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

El aspecto técnico destacable es el proceso de "abliteration" o "decensoring" aplicado al modelo original, que consiste en modificar los pesos para reducir la tendencia a rechazar peticiones, presumiblemente mediante edición de direcciones de activación asociadas al comportamiento de rechazo. Esta técnica se aplica antes de la cuantización; el repositorio de mradermacher es una conversión estática a GGUF (quantize_version 2, output_tensor_quantised 1, convert_type hf) sin entrenamiento adicional. Existe una variante con cuantizaciones ponderadas/imatrix en el repositorio heretic-gemma-4-26B-A4B-it-i1-GGUF.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo sin restricciones de rechazo.
- Capacidades multimodales (visión) inferidas de la presencia de ficheros mmproj en el repositorio; no confirmadas explícitamente en la model card.
- Razonamiento y generación de código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Experimentación en investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo sin refusal para analizar sesgos, toxicidad y dinámicas de respuesta en entornos controlados.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas que los modelos alineados suelen rechazar, ejecutándose localmente con llama.cpp u Ollama.
- Prototipado de asistentes conversacionales en inglés: gracias a su naturaleza conversacional y a las cuantizaciones Q4_K_M (16,9 GB) que caben en GPUs de consumo alto, sirve para validar flujos de diálogo antes de pasar a modelos alineados.
- Análisis de imágenes en pipelines locales: los suplementos mmproj permiten usar el modelo con entrada visual en herramientas compatibles con GGUF multimodal, útil para tareas de descripción o extracción de información de imágenes.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un espectro completo de cuantizaciones (de Q2_K a Q8_0) que permite medir el impacto de la compresión en la calidad de las respuestas.
- Despliegue en hardware de gama alta para pruebas de estrés: con Q8_0 (27 GB) o Q6_K (22,7 GB) se puede ejecutar en una única GPU de 32-48 GB y medir latencia y throughput en cargas conversacionales.
- Generación de datos sintéticos para entrenamiento: un modelo decensored puede producir corpus diversos en inglés para tareas de data augmentation, con la debida revisión posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~11-12 GB, Q3_K_M ~14 GB, Q4_K_S ~16 GB, Q4_K_M ~17-18 GB, Q5_K_M ~20 GB, Q6_K ~23-24 GB, Q8_0 ~28-30 GB (incluyendo overhead de contexto y KV cache).
- Suplementos multimodales: añadir ~1-1,5 GB si se usa visión (mmproj f16 o Q8_0).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_S con contexto moderado; RTX 3090 (24 GB) similar; A100 40/80 GB, H100 o RTX 6000 Ada (48 GB) para Q6_K y Q8_0 con contexto amplio.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el repositorio está etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles (dependen del hardware y de la cuantización; con arquitectura MoE de ~4B activos se espera un throughput relativamente alto, pero no hay cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| heretic-gemma-4-26B-A4B-it-GGUF | 25,2B totales (A4B) | no disponible | Apache 2.0 | GGUF en HF | Decensored, multimodal |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | ~30B (A3B) | no disponible | no disponible | GGUF en HF | Decensored, MoE, misma familia de cuantizaciones |
| Gemma 4 26B-A4B (original) | 25,2B (A4B) | no disponible | Apache 2.0 | safetensors en HF | Modelo alineado de referencia |

## Limitaciones y advertencias

- Modelo "abliterated"/"decensored": se ha reducido deliberadamente el comportamiento de rechazo, por lo que puede generar contenido tóxico, sesgado o inapropiado sin advertencia. No es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación: no hay datos de evaluación que permitan cuantificarlo, y las modificaciones de pesos pueden degradar la coherencia factual.
- Idiomas: solo inglés según la etiqueta del repositorio; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado por un modelo sin alineación de seguridad.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- Sin información sobre contexto máximo, tool calling ni benchmarks: no recomendable para producción crítica sin evaluación propia previa.
- El repositorio tiene 0 likes y fecha de creación en diciembre de 2026; es un artefacto de cuantización reciente sin validación comunitaria amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/heretic-gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/heretic-gemma-4-26B-A4B-it-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#heretic-gemma-4-26B-A4B-it-GGUF
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil del autor: https://github.com/mradermacher
