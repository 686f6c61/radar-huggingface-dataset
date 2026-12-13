# mradermacher/Lythri-Gala-7B-Uncensored-GGUF

## Resumen

Lythri-Gala-7B-Uncensored es un modelo de lenguaje de 7.463.013.674 parámetros derivado del modelo base zaakirio/Lythri-Gala-7B-Uncensored, que a su vez se etiqueta en la model card como una variante "heretic", "abliterated" y "decensored" orientada a escritura creativa y conversación de tipo companion. La ficha que nos ocupa corresponde concretamente a las cuantizaciones GGUF generadas por mradermacher, un conocido publicador de versiones cuantizadas de modelos open source, no al modelo original en safetensors.

El modelo resuelve el problema de ejecutar localmente un modelo conversacional de 7B sin las restricciones de alineación típicas de los modelos comerciales, empaquetándolo en formatos GGUF que van desde Q2_K (4,5 GB) hasta f16 (15 GB), de modo que pueda desplegarse en GPU de consumo mediante llama.cpp, Ollama o interfaces equivalentes. La licencia declarada es Apache 2.0 según los metadatos del repositorio, aunque la model card enlaza a una licencia separada del proyecto Lythri.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización estática de un modelo de 7B, y por otro advierte de que la información técnica disponible sobre arquitectura, datos de entrenamiento y benchmarks es prácticamente nula en la documentación publicada. El repositorio ocupa 74,8 GB en total, lo que refleja la suma de todas las variantes de cuantización más los archivos auxiliares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona la etiqueta "gemma4", sin confirmación técnica) |
| Parámetros totales | 7.463.013.674 |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (según metadatos; la model card enlaza a la licencia del proyecto Lythri) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base se distribuye en safetensors |
| Tamaño del repositorio | 74,8 GB |
| Modelo base | zaakirio/Lythri-Gala-7B-Uncensored |
| Fecha de creación | 2026-12-13 |

## Arquitectura y entrenamiento

No se dispone de información verificable sobre la arquitectura interna del modelo en la documentación proporcionada. Los metadatos incluyen la etiqueta "gemma4", que sugiere una posible base en la familia Gemma de Google, pero la model card no confirma ni detalla la arquitectura (transformer denso, atención, número de capas, dimensión oculta o vocabulario). Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO o fine-tuning supervisado.

Lo que sí se explicita es el proceso de "abliteration" y "decensored" mencionado en las etiquetas, un procedimiento habitual en la comunidad que consiste en modificar los pesos para reducir la tendencia del modelo a rechazar peticiones, típicamente mediante la proyección ortogonal de la dirección de rechazo en el espacio de activaciones. Este proceso se aplica sobre el modelo base zaakirio/Lythri-Gala-7B-Uncensored, y las cuantizaciones aquí publicadas son conversiones estáticas de ese modelo, sin recuantización ponderada ni imatrix (el autor indica que estas últimas no estaban disponibles en el momento de la publicación).

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo de compañía (companion) y escritura creativa.
- Generación de narrativa y ficción sin las restricciones de contenido habituales en modelos alineados, gracias al proceso de abliteration.
- Conversación en inglés; no se declara soporte de otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo de razonamiento (thinking), visión, audio ni otras capacidades multimodales.
- No se documenta una ventana de contexto concreta, por lo que no puede confirmarse el manejo de contextos largos.

## Casos de uso

- Escritura creativa y narrativa: el modelo está etiquetado como "creative-writing" y "companion", por lo que es adecuado para generar relatos, diálogos y ficción continua en inglés, ejecutándose localmente con cuantizaciones Q4_K_M o Q5_K_M.
- Personajes conversacionales para aplicaciones de rol: su orientación a conversación multi-turno y su falta de filtros de rechazo lo hacen apto para chatbots de personaje en entornos controlados, desplegado con llama.cpp u Ollama.
- Prototipado local en GPU de consumo: con Q4_K_S (5,3 GB) o Q4_K_M (5,4 GB) cabe en tarjetas de 8 GB de VRAM, lo que permite experimentar sin infraestructura en la nube.
- Investigación sobre alineación y abliteration: sirve como caso de estudio para comparar el comportamiento de un modelo abliterated frente a su base alineada, analizando tasas de rechazo y coherencia.
- Generación de contenido en pipelines offline: al ser GGUF y funcionar con llama.cpp, puede integrarse en scripts de generación por lotes sin dependencia de APIs externas.
- Evaluación de cuantizaciones: el repositorio ofrece doce variantes de cuantización del mismo modelo, lo que permite medir el impacto de la compresión (de Q2_K a f16) en perplejidad y calidad de generación sobre una misma base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB con Q2_K, 5,4 GB con Q4_K_M, 6,3 GB con Q6_K, 8,1 GB con Q8_0 y 15 GB con f16 (tamaños de archivo; la VRAM real añade overhead de contexto y caché KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para las variantes de mayor precisión y contextos largos.
- Cabe en GPU de consumo: sí, con Q4_K_S o Q4_K_M en tarjetas de 8 GB; con Q8_0 en tarjetas de 12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio se etiqueta como "endpoints_compatible".
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lythri-Gala-7B-Uncensored (este) | 7,46B | no disponible | Apache 2.0 | GGUF | Abliterated, solo inglés, sin benchmarks |
| Modelos 7B abliterated de la comunidad (p. ej. variantes de Mistral o Llama 2 7B) | ~7B | variable según base | variable (a menudo Apache 2.0 o Llama) | safetensors, GGUF | Misma filosofía de decensoring; benchmarks escasos |
| Gemma 7B (si la etiqueta "gemma4" es correcta) | ~8,5B | 8K en la versión original | Gemma Terms of Use | safetensors, GGUF | Modelo base alineado, con benchmarks publicados |

La comparación cuantitativa no es posible porque no hay datos de rendimiento publicados para este modelo. La principal diferencia frente a alternativas es su naturaleza abliterated y su licencia Apache 2.0 declarada, frente a las licencias más restrictivas de algunas familias base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al derivar de un modelo base y aplicar abliteration es probable que se amplifiquen sesgos de género, raza y otros presentes en los datos originales.
- Riesgo de alucinación: no evaluado; sin benchmarks ni evaluaciones de fidelidad, el riesgo es desconocido y debe asumirse alto en producción.
- Limitaciones de idioma: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: los metadatos indican Apache 2.0, pero la model card enlaza a la licencia del proyecto Lythri, lo que introduce ambigüedad jurídica para uso comercial; conviene verificar la licencia del modelo base antes de desplegarlo.
- Contenido sin filtrar: al ser un modelo abliterated/uncensored, puede generar contenido ofensivo, sexual o dañino sin rechazo; requiere moderación externa en cualquier aplicación pública.
- Ausencia de datos técnicos: no se documentan contexto, arquitectura ni proceso de entrenamiento, lo que dificulta la reproducibilidad y la evaluación rigurosa.
- Repositorio de cuantizaciones: esta ficha corresponde a las versiones GGUF de mradermacher, no al modelo original; para safetensors debe consultarse zaakirio/Lythri-Gala-7B-Uncensored.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Lythri-Gala-7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/zaakirio/Lythri-Gala-7B-Uncensored
- Página de descargas del autor: https://hf.tst.eu/model#Lythri-Gala-7B-Uncensored-GGUF
- Licencia del proyecto Lythri: https://huggingface.co/Lythri/Lythri-Gala-7B/blob/main/LICENSE
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
