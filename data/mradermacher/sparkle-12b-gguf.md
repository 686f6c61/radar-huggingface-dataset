# mradermacher/Sparkle-12B-GGUF

## Resumen

Sparkle-12B-GGUF es la versión cuantizada en formato GGUF del modelo soob3123/Sparkle-12B, un modelo de lenguaje de aproximadamente 11.770 millones de parámetros (11,77 B) afinado para narración, escritura creativa y roleplay con un tono positivo, alegre y descriptivo. La cuantización la publica mradermacher en Hugging Face bajo licencia Apache 2.0, lo que permite su uso comercial con atribución y redistribución. El modelo base está entrenado únicamente en inglés y se distribuye como una colección de ficheros GGUF con distintos niveles de compresión (de Q2_K a Q8_0) más dos ficheros mmproj (Q8_0 y f16) que actúan como suplemento multimodal.

La relevancia de esta ficha radica en que los GGUF de mradermacher permiten ejecutar un modelo de 12 B en hardware de consumo (GPU de 8-24 GB o incluso CPU con RAM suficiente) mediante llama.cpp, Ollama o LM Studio, sin necesidad de infraestructura de centro de datos. El modelo está pensado para generar ficción, diálogos de personajes y descripciones vívidas, no para tareas de razonamiento técnico o código. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada: la model card del cuantizador solo describe el proceso de cuantización, no las características del modelo original.

El repositorio ocupa 83,9 GB e incluye 12 ficheros GGUF más 2 ficheros mmproj. La fecha de creación es el 11 de abril de 2025 y la última actualización registrada es el 13 de diciembre de 2026. El modelo acumula 564 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, según la librería transformers; detalles no publicados) |
| Parámetros totales | 11.766.034.176 (11,77 B) |
| Parámetros activos | no aplica (no es MoE, según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original se distribuye en safetensors |
| Modelo base | soob3123/Sparkle-12B |
| Dataset de entrenamiento | soob3123/rp_dataset |
| Tamaño del repositorio | 83,9 GB |
| Librería | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base soob3123/Sparkle-12B. La etiqueta `transformers` y el recuento de parámetros (11,77 B) son compatibles con un transformer decoder-only de escala 12 B, pero la model card del cuantizador no especifica número de capas, dimensiones ocultas, tipo de atención ni si emplea alguna variante como GQA o atención lineal. Tampoco se indica la longitud de contexto nativa ni el tokenizador utilizado.

Respecto al entrenamiento, la única información disponible es que el modelo se afinó sobre el dataset `soob3123/rp_dataset`, orientado a roleplay, y que las etiquetas del modelo incluyen narración, storytelling, escritura creativa, tono feliz, positivo y descriptivo. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. El proceso de cuantización sí está documentado por mradermacher: se generaron cuantizaciones estáticas (no imatrix) a partir de los pesos en formato Hugging Face, con `quantize_version: 2` y `output_tensor_quantised: 1`. Las cuantizaciones ponderadas/imatrix están disponibles en un repositorio separado (mradermacher/Sparkle-12B-i1-GGUF).

## Capacidades

- Generación de texto narrativo y descriptivo en inglés, con énfasis en tono positivo, alegre y vívido.
- Escritura creativa: relatos, ficción, descripciones de escenas y diálogos de personajes.
- Roleplay conversacional multi-turno, entrenado específicamente sobre un dataset de roleplay.
- Capacidad multimodal potencial: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que sugiere soporte de entrada visual en el modelo base, aunque no se detalla en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el enfoque del modelo es creativo, no agéntico.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking explícito: no disponible.

## Casos de uso

- Generación de ficción y relatos cortos: el modelo puede producir narrativa descriptiva y con tono positivo, adecuado para talleres literarios, blogs de ficción o generación de contenido editorial en inglés.
- Roleplay y chatbots de personajes: al estar afinado sobre un dataset de roleplay, es adecuado para construir asistentes conversacionales con personalidad definida y diálogos multi-turno.
- Escritura de descripciones de producto o marketing con tono alegre: su sesgo hacia lo positivo y descriptivo encaja en copywriting comercial en inglés.
- Guiones para videojuegos o narrativa interactiva: puede generar diálogos de personajes y descripciones de escenarios para prototipos de juegos o experiencias interactivas.
- Asistente de escritura creativa en local: al distribuirse en GGUF, puede ejecutarse en un portátil con GPU de consumo mediante Ollama o LM Studio, sin enviar datos a la nube, lo que es útil para autores que trabajan con material confidencial.
- Generación de contenido para comunidades de rol online: foros, servidores de Discord o plataformas de rol por texto pueden integrar el modelo vía llama.cpp para responder a los usuarios con estilo narrativo.
- Prototipado multimodal (si se confirma el soporte de visión): los ficheros mmproj permiten, en teoría, combinar el modelo con un proyector visual en llama.cpp para tareas de descripción de imágenes, aunque esta capacidad no está documentada en detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del cuantizador no incluye métricas como MMLU, HumanEval, GSM8K ni evaluaciones de calidad narrativa, y no se dispone de datos del modelo base soob3123/Sparkle-12B en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,9 GB
  - Q3_K_S: ~5,6 GB
  - Q3_K_M: ~6,1 GB
  - Q3_K_L: ~6,6 GB
  - IQ4_XS: ~6,7 GB
  - Q4_K_S: ~7,0 GB
  - Q4_K_M: ~7,4 GB
  - Q5_K_S: ~8,3 GB
  - Q5_K_M: ~8,5 GB
  - Q6_K: ~9,8 GB
  - Q8_0: ~12,6 GB
  - mmproj Q8_0: ~0,7 GB; mmproj f16: ~1,0 GB
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M/Q5_K_M; RTX 4090 24 GB para Q8_0 con contexto amplio; A100/H100 solo si se necesita servir a muchos usuarios en paralelo.
- Cabe en GPU de consumo: sí, desde una RTX 3060 12 GB (Q4_K_M) hasta una RTX 4090 (Q8_0). En GPUs de 8 GB solo caben las cuantizaciones Q2_K a Q3_K_L, con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para los ficheros mmproj se requiere llama.cpp con soporte multimodal.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría (modelos creativos de ~12 B en inglés). Se indica "no disponible" para evitar comparaciones sin base.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sparkle-12B-GGUF | 11,77 B | no disponible | Apache 2.0 | GGUF | Afinado para narración y roleplay |
| Alternativas de ~12 B para escritura creativa | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Idiomas: el modelo solo está entrenado y documentado en inglés; su rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Sesgos: al estar afinado para un tono "feliz, positivo y descriptivo", puede producir respuestas excesivamente optimistas o edulcoradas, y carecer de registro para temas serios, tristes o conflictivos.
- Alucinación: como todo modelo generativo, puede inventar hechos, personajes o detalles; no es adecuado para tareas de recuperación de información factual sin verificación.
- Contexto: se desconoce la longitud de contexto nativa, lo que impide garantizar conversaciones largas o documentos extensos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base soob3123/Sparkle-12B, ya que la licencia del derivado no exime de posibles restricciones adicionales del original.
- Producción: no hay benchmarks publicados, por lo que no se puede avalar su calidad frente a alternativas; se recomienda evaluar en el caso de uso concreto antes de desplegarlo.
- Multimodalidad: la presencia de ficheros mmproj sugiere capacidad de visión, pero no está documentada ni verificada en la información disponible.
- Repositorio: 83,9 GB de tamaño total; descargar solo el fichero GGUF necesario, no el repositorio completo.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Sparkle-12B-GGUF
- Modelo base: https://huggingface.co/soob3123/Sparkle-12B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Sparkle-12B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Sparkle-12B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/soob3123/rp_dataset
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
