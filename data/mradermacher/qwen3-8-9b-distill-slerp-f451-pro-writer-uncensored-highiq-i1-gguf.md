# mradermacher/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ-i1-GGUF

## Resumen

Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ-i1-GGUF es una cuantización en formato GGUF, generada por el usuario mradermacher, del modelo base fengpeisheng1/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ. Se trata de un merge por SLERP (a través de mergekit) sobre la familia Qwen3.5/Qwen3.8, con aproximadamente 8.953.803.264 parámetros (cerca de 9 mil millones) y orientado a escritura creativa, novelas y roleplay, con contenido sin censura (uncensored/NSFW).

El repositorio recopila decenas de cuantizaciones con método imatrix (prefijo i1), desde IQ1_M (~3,1 GB) hasta Q6_K y superiores, lo que permite ejecutar el modelo en hardware de consumo. El repositorio completo ocupa 82,7 GB y los idiomas declarados son chino (zh) e inglés (en).

Es relevante ahora porque ofrece una variante desbloqueada y cuantizada de un modelo de ~9B de la familia Qwen, adecuada para despliegues locales de generación creativa en chino e inglés, sin depender de APIs cerradas, aunque con las advertencias habituales de los merges comunitarios y de las cuantizaciones de baja precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.5/Qwen3.8, transformer; metadatos de mergekit/slerp) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix (i1): IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, y superiores; también versión estática GGUF |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio estático adicional con posibles ficheros mmproj) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura ni de entrenamiento en la información proporcionada. Los metadatos indican que el modelo deriva de un merge por SLERP (tags: mergekit, merge, slerp) sobre la familia Qwen3.5/Qwen3.8, con etiquetas de "uncensored", "nsfw", "roleplay", "creative-writing" y "novel". El modelo base es fengpeisheng1/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ.

Sobre el proceso de cuantización, el autor indica quantize_version 2, output_tensor_quantised 1 y convert_type hf, con cuantizaciones ponderadas por imatrix. No se documenta número de tokens de entrenamiento, composición del dataset, ni técnicas de alineación (RLHF/DPO) en la información disponible. El repositorio declara ser un "vision model" en la model card, pero no se detallan capacidades de visión ni ficheros mmproj concretos.

## Capacidades

- Generación de texto en chino e inglés orientada a escritura creativa (novelas, ficción).
- Roleplay conversacional y diálogo multi-turno (tags: roleplay, conversational).
- Contenido sin censura (uncensored/NSFW), con menor rechazo a temáticas sensibles.
- Tareas de generación de texto general (pipeline text-generation).
- Posible soporte de visión declarado en la model card ("This is a vision model"), aunque sin detalle ni ficheros mmproj confirmados en la información.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Modo pensamiento (etiquetas think): no disponible.

## Casos de uso

- Escritura de novelas y ficción en chino e inglés: el modelo está explícitamente afinado para creative-writing y novel, por lo que se usaría para generar capítulos, tramas y diálogos coherentes.
- Roleplay y personajes interactivos: el tag "roleplay" y "conversational" lo hacen apto para chatbots de personaje con conversaciones multi-turno en local.
- Generación creativa sin censura: útil en investigación sobre modelos sin filtrado (red teaming, estudio de sesgos, análisis de contenido sensible).
- Despliegue local en hardware de consumo: las cuantizaciones IQ2/IQ3 (~3-5 GB) permiten ejecutarlo en GPUs de 6-8 GB con llama.cpp u Ollama.
- Prototipado de pipelines de texto con transformers: el repositorio está etiquetado con transformers y endpoints_compatible, lo que permite cargarlo en entornos estándar.
- Evaluación comparativa de efectos de cuantización: el amplio rango de cuantizaciones (de IQ1 a Q6) permite medir degradación de calidad frente a tamaño de fichero.
- Generación de texto bilingüe zh/en en aplicaciones de contenido multimedia (subtítulos, guiones) donde se necesite creatividad y tono natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3,1 GB (i1-IQ1_M) hasta ~5,8 GB (i1-Q4_K_M) y superiores para Q5/Q6; el modelo base en fp16 de ~9B requeriría ~18-20 GB.
- GPU recomendadas: RTX 3060/4060 (8 GB) para cuantizaciones IQ3-Q4; RTX 4090/A100/H100 para cuantizaciones altas o fp16.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ2-IQ4 (3-6 GB) en GPUs de 6-8 GB; Q4_K_M (~5,8 GB) en 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, o servidores compatibles con GGUF; también carga mediante transformers (formato hf original).
- Latencia y throughput estimados: no disponible. Se recomiendan cuantizaciones Q4_K_M ("fast, recommended") o Q4_K_S ("optimal size/speed/quality") para rendimiento equilibrado según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen3.8-9B-...-i1-GGUF (este) | ~9B | no disponible | no disponible | apache-2.0 | Hugging Face (GGUF) |
| Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ (base) | ~9B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Versión GGUF estática (mradermacher/...-GGUF) | ~9B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Modelos Qwen3.5/3.8 oficiales | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

Comparación limitada por ausencia de datos de benchmarks y contexto en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored/NSFW": carece (o tiene reducidos) los mecanismos de rechazo, lo que implica riesgo de generar contenido inapropiado o sensible; debe filtrarse en producción.
- Riesgo de alucinación: inherente a modelos de ~9B y potenciado por las cuantizaciones de baja precisión (IQ1/IQ2/Q2), que el propio autor califica como "very low quality" o "mostly desperate".
- Limitaciones de idioma: soporte declarado solo zh/en; no se garantiza calidad en otros idiomas.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas de contexto largo sin verificar el límite real.
- Licencia apache-2.0 declarada, pero al tratarse de un merge comunitario conviene verificar la procedencia de los modelos fusionados y las condiciones reales.
- Es una cuantización de terceros: la calidad final depende del proceso imatrix y puede diferir del modelo base en tareas de precisión (matemáticas, código).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado en 2026-12-30: modelo reciente y sin validación de la comunidad.
- Advertencia de modelo "vision" sin ficheros mmproj confirmados en este repo (posiblemente en el repo estático).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ-i1-GGUF
- Modelo base: https://huggingface.co/fengpeisheng1/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ
- Repositorio estático de cuantizaciones: https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ-GGUF
- Página de descargas (autor): https://hf.tst.eu/model#Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ-i1-GGUF
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
