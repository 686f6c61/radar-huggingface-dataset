# mradermacher/zia-ai-assistant-e4b-i1-GGUF

## Resumen

zia-ai-assistant-e4b-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo Ziaullah102/zia-ai-assistant-e4b, un asistente conversacional afinado para urdu y roman-urdu (urdu escrito con alfabeto latino) con soporte de inglés. El modelo base emplea una arquitectura de la familia Gemma 4 (etiquetada como `gemma4` en los tags) y cuenta con aproximadamente 7.518 millones de parámetros en formato safetensors, lo que lo sitúa en la categoría de modelos de ~7-8B.

La relevancia de esta ficha radica en que cubre un nicho poco atendido: asistentes conversacionales de calidad para urdu, un idioma con escasa representación en el ecosistema open source. Las cuantizaciones i1 (imatrix) de mradermacher permiten ejecutar el modelo en hardware de consumo, desde ~3,4 GB en IQ1_S hasta ~6,3 GB en Q6_K, facilitando su despliegue local con llama.cpp u Ollama.

El repositorio incluye además un archivo imatrix para generar cuantizaciones propias y, según la model card, el modelo es de tipo visión, con posibles archivos mmproj alojados en el repositorio estático complementario. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (según tag `gemma4`); detalles no disponibles |
| Parámetros totales | 7.518.069.290 (~7,5B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; además de cuantizaciones estáticas en repositorio separado |
| Idiomas soportados | urdu (ur), roman-urdu, inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Ziaullah102/zia-ai-assistant-e4b está etiquetado como `gemma4`, lo que indica que deriva de la familia Gemma 4 de Google, aunque la model card no detalla la arquitectura interna (número de capas, dimensiones ocultas, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa). Con 7.518 millones de parámetros, encaja en el rango típico de los modelos Gemma de tamaño medio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de afinado, ni si se emplearon técnicas de RLHF, DPO o SFT. Los tags indican un ajuste orientado a chat conversacional en urdu y roman-urdu. Las cuantizaciones de este repositorio se generaron con el método i1 (imatrix), que emplea una matriz de importancia para preservar mejor la calidad en tasas de bits bajas; el archivo imatrix está incluido en el repositorio para que otros puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto conversacional en urdu, roman-urdu e inglés.
- Asistencia tipo chat multi-turno (tag `conversational`).
- Procesamiento de visión: la model card indica explícitamente que es un modelo de visión, con posibles archivos mmproj en el repositorio estático.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a urdu, roman-urdu e inglés según los metadatos.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia conversacional en urdu para atención al cliente: el modelo puede mantener diálogos multi-turno en urdu y roman-urdu, adecuado para negocios con clientela pakistaní o diáspora que escribe en alfabeto latino.
- Traducción y normalización urdu-roman urdu: útil para convertir texto entre ambos sistemas de escritura en flujos de moderación de contenido o preprocesamiento de datos.
- Chatbot local en hardware de consumo: con cuantizaciones de 5,3-5,9 GB (Q4_K_S a Q5_K_M) puede ejecutarse en GPUs de 8 GB o en CPU con llama.cpp, ideal para prototipos sin infraestructura cloud.
- Educación y tutoría en urdu: respuestas conversacionales en el idioma del estudiante, desplegable en entornos con conectividad limitada gracias a su tamaño reducido.
- Procesamiento de documentos con componente visual: al ser un modelo de visión, puede emplearse para describir o responder preguntas sobre imágenes en contextos donde el usuario opera en urdu.
- Investigación lingüística sobre urdu: generación de texto y variantes para estudios de corpus o evaluación de modelos de bajo recursos.
- Integración en pipelines de CI/CD para generación de respuestas en aplicaciones multilingües: el formato GGUF permite servirlo con llama.cpp u Ollama dentro de contenedores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): ~3,4 GB (IQ1_S) hasta ~6,3 GB (Q6_K); las cuantizaciones recomendadas Q4_K_M (~5,4 GB) y Q5_K_M (~5,9 GB) requieren GPUs de 8 GB o más para dejar margen al contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con cuantizaciones Q4 o inferiores; en 6 GB solo con IQ3 o menores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face. vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| zia-ai-assistant-e4b (este) | ~7,5B | no disponible | urdu, roman-urdu, inglés | Apache 2.0 | GGUF, safetensors |
| Gemma 2 9B | ~9B | 8K | multilingüe (no urdu específico) | Gemma license | safetensors, GGUF |
| Qwen2.5 7B | ~7,6B | 128K | multilingüe (incluye urdu parcial) | Apache 2.0 | safetensors, GGUF |
| Mistral 7B | ~7,2B | 32K | principalmente inglés | Apache 2.0 | safetensors, GGUF |

Los datos de la comparativa para los modelos alternativos provienen de conocimiento general; la información proporcionada no incluye comparaciones directas ni benchmarks del modelo evaluado frente a ellos.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas es desconocido.
- El modelo está especializado en urdu y roman-urdu; su calidad en castellano u otros idiomas distintos del inglés es previsiblemente baja.
- Riesgo de alucinación inherente a los modelos de ~7B afinados para chat, sin datos de evaluación que lo cuantifiquen.
- Sesgos conocidos: no documentados; al entrenarse sobre datos de urdu, puede reflejar sesgos culturales o lingüísticos de ese corpus.
- Longitud de contexto no disponible: limita la planificación de aplicaciones con documentos largos.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_*) degradan notablemente la calidad; mradermacher las etiqueta como "for the desperate" o "very low quality".
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Ziaullah102/zia-ai-assistant-e4b antes de uso comercial, ya que hereda las restricciones de la familia Gemma si aplica.
- El repositorio ocupa 111,7 GB por incluir todas las cuantizaciones; descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/zia-ai-assistant-e4b-i1-GGUF
- Modelo base: https://huggingface.co/Ziaullah102/zia-ai-assistant-e4b
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/zia-ai-assistant-e4b-GGUF
- Página de descargas del modelo: https://hf.tst.eu/model#zia-ai-assistant-e4b-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://nethype.de
