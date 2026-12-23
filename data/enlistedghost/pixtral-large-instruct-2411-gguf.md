# EnlistedGhost/Pixtral-Large-Instruct-2411-GGUF

## Resumen

Pixtral-Large-Instruct-2411-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Pixtral-Large-Instruct-2411 de Mistral AI, publicada por el usuario EnlistedGhost en Hugging Face. El modelo base es un modelo de imagen-texto-a-texto de 124B parámetros (122.610.069.504 según los metadatos del Hub) que combina un codificador de visión con un LLM de Mistral para tareas que requieren comprender imágenes y generar texto. Esta versión GGUF permite ejecutar el modelo con llama.cpp, Ollama y otras herramientas compatibles con GGML, lo que facilita el despliegue local en entornos donde no hay acceso a la infraestructura original.

El modelo resuelve el problema de análisis y razonamiento visual en aplicaciones conversacionales, incluyendo descripción de imágenes, extracción de información de documentos visuales y respuesta a preguntas sobre contenido visual. Su relevancia actual radica en que ofrece una alternativa de código abierto (bajo licencia de investigación de Mistral) a modelos propietarios de gran escala, con soporte para 10 idiomas y formato cuantizado para diferentes niveles de VRAM.

La licencia es la Mistral AI Research License (MRL-0.1), que restringe el uso a fines de investigación, por lo que no está autorizado el uso comercial sin una licencia adicional de Mistral AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de visión + LLM), detalles específicos no disponibles |
| Parámetros totales | 122.610.069.504 (≈124B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF (múltiples cuantizaciones; el repositorio ocupa 468.2 GB) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko |
| Licencia | Mistral AI Research License (MRL-0.1) |
| Formato de pesos | GGUF (además del formato original del modelo base, safetensors) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo multimodal de tipo imagen-texto-a-texto con 124B parámetros, desarrollado por Mistral AI. Los detalles específicos de la arquitectura (como el número de capas, dimensiones ocultas o el mecanismo de fusión visión-lenguaje) no están disponibles en la información proporcionada. El modelo utiliza el formato de pesos GGUF para su versión cuantizada, lo que permite su ejecución con llama.cpp y herramientas derivadas como Ollama. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y texto
- Comprensión de imagen-texto-a-texto: descripción, análisis y respuesta a preguntas sobre imágenes
- Capacidades conversacionales multi-turno
- Soporte multilingüe en 10 idiomas (inglés, francés, alemán, español, italiano, portugués, chino, japonés, ruso y coreano)
- Ejecución local mediante llama.cpp y Ollama (formato GGUF)
- No se dispone de información sobre soporte de tool calling, function calling, agentes, modo de razonamiento (thinking mode) ni capacidades de audio

## Casos de uso

- **Análisis de documentos visuales**: el modelo puede extraer información de capturas de pantalla, formularios o gráficos, lo que resulta adecuado para tareas de revisión documental en investigación.
- **Asistente conversacional multimodal**: permite mantener conversaciones multi-turno donde el usuario adjunta imágenes y pregunta sobre ellas, gracias a su naturaleza imagen-texto-a-texto.
- **Descripción automática de imágenes para accesibilidad**: generación de descripciones textuales de contenido visual para sistemas de lectura de pantalla en entornos de investigación.
- **Investigación en visión por computador**: evaluación de modelos multimodales de gran escala en entornos académicos con restricciones de acceso a APIs propietarias.
- **Prototipado local con Ollama**: integración rápida en flujos de trabajo de desarrolladores que utilizan Ollama para experimentar con modelos cuantizados sin infraestructura cloud.
- **Clasificación y etiquetado visual asistido**: uso del modelo para generar etiquetas o categorías a partir de imágenes en proyectos de investigación con datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio GGUF ocupa 468.2 GB, lo que indica que las cuantizaciones incluidas son de gran tamaño y requieren infraestructura de servidor.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo (124B parámetros), se requiere hardware de clase servidor (A100, H100 o similar) para ejecución completa.
- ¿Cabe en consumer GPU?: no es viable en GPUs de consumo (RTX 4090, etc.) con las cuantizaciones disponibles, dado el tamaño del repositorio.
- Opciones de despliegue: llama.cpp y Ollama (indicados en los tags del repositorio); compatibilidad con vLLM o TGI no está confirmada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Licencia restrictiva**: la Mistral AI Research License (MRL-0.1) limita el uso a fines de investigación; cualquier uso comercial requiere una licencia adicional de Mistral AI.
- **Riesgo de alucinación**: como todo modelo generativo de gran escala, no se dispone de datos específicos sobre tasas de alucinación en esta versión cuantizada.
- **Cuantización**: al ser una versión GGUF cuantizada, puede presentar degradación en la calidad de las respuestas respecto al modelo base original en safetensors.
- **Contexto e idioma**: la longitud de contexto no está disponible en la información proporcionada; el soporte multilingüe se limita a los 10 idiomas listados.
- **Tamaño del repositorio**: 468.2 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.
- **Atribución obligatoria**: la licencia exige mantener el aviso de atribución "Licensed by Mistral AI under the Mistral AI Research License" en las copias distribuidas.
- **Prohibición de representación**: no se puede implicar que las derivaciones son productos oficiales de Mistral AI sin autorización escrita.

## Enlaces

- [Hugging Face: EnlistedGhost/Pixtral-Large-Instruct-2411-GGUF](https://huggingface.co/EnlistedGhost/Pixtral-Large-Instruct-2411-GGUF)
- [Modelo base: mistralai/Pixtral-Large-Instruct-2411](https://huggingface.co/mistralai/Pixtral-Large-Instruct-2411)
- [Licencia Mistral AI Research License](https://mistral.ai/licenses/MRL-0.1.md)
- [Formulario de contacto de Mistral AI](https://mistral.ai/contact/)
