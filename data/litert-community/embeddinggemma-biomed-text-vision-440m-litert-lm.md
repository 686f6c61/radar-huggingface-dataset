# litert-community/embeddinggemma-biomed-text-vision-440m-litert-lm

## Resumen

`litert-community/embeddinggemma-biomed-text-vision-440m-litert-lm` es una conversión al formato LiteRT-LM del modelo de embeddings biomédicos `google/embeddinggemma-biomed`, publicada por la comunidad LiteRT. Se trata de un modelo multimodal de extracción de características (texto e imagen) orientado a dominios sanitarios y biomédicos, diseñado para ejecutarse en dispositivos (on-device) mediante el runtime LiteRT de Google.

El modelo deriva de EmbeddingGemma, la familia de encoders de embeddings de Google basada en la arquitectura Gemma, y añade un ajuste específico para terminología médica y datos biomédicos bajo la licencia Health AI Developer Foundations (HAI-DEF). Su principal valor es ofrecer representaciones vectoriales de alta calidad para búsqueda semántica, recuperación aumentada (RAG) y clasificación en aplicaciones clínicas o de ciencias de la salud que deben funcionar localmente, sin depender de APIs en la nube.

La relevancia actual radica en la combinación de tres factores: dominio especializado (biomedicina), multimodalidad (texto e imagen) y despliegue en dispositivo mediante LiteRT-LM, lo que facilita casos de uso con requisitos de privacidad y latencia estrictos, habituales en entornos sanitarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia Gemma, base de EmbeddingGemma); detalles internos no disponibles |
| Parámetros totales | 440M (según el nombre del repositorio) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (formato LiteRT-LM precompilado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Health AI Developer Foundations (health-ai-developer-foundations) |
| Formato de pesos | LiteRT-LM (litert-lm); tamaño del repo 1,2 GB |
| Pipeline | feature-extraction |
| Modalidades | Texto e imagen (text-vision) |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo es una conversión de `google/embeddinggemma-biomed` al formato LiteRT-LM, un runtime de Google pensado para inferencia en dispositivo. La arquitectura subyacente corresponde a un encoder de la familia Gemma optimizado para generar embeddings densos, con capacidad multimodal texto-imagen según indica el sufijo `text-vision` del identificador. No se dispone de información detallada sobre el número de capas, dimensiones de embedding, mecanismo de atención ni estrategia de pooling en la documentación proporcionada.

En cuanto al entrenamiento, el modelo parte de EmbeddingGemma y ha sido ajustado para el dominio biomédico bajo el paraguas de HAI-DEF (Health AI Developer Foundations). No se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La conversión a LiteRT-LM implica una cuantización y empaquetado específicos para el runtime, pero no se detallan los esquemas de cuantización aplicados.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información.
- Generación de embeddings de imagen (modelo multimodal texto-visión).
- Representaciones vectoriales especializadas en terminología biomédica y sanitaria.
- Extracción de características (feature-extraction) para tareas downstream: clasificación, clustering, similitud semántica.
- Ejecución en dispositivo (on-device) mediante LiteRT-LM, sin necesidad de conexión a la nube.
- Soporte multilingüe: únicamente inglés según los metadatos.
- No se ha documentado soporte de tool calling, agentes ni modo de razonamiento extendido; el modelo es un encoder de embeddings, no un modelo generativo de chat.

## Casos de uso

- Búsqueda semántica en literatura médica: indexar artículos, guías clínicas o notas clínicas y recuperar fragmentos relevantes mediante similitud vectorial, aprovechando el ajuste específico al dominio biomédico.
- RAG clínico en dispositivo: construir un sistema de recuperación aumentada sobre corpus sanitarios que se ejecute localmente en hospitales o dispositivos médicos, evitando el envío de datos sensibles a la nube.
- Clasificación de documentos clínicos: generar embeddings de informes, diagnósticos o prescripciones para alimentar clasificadores de especialidad, urgencia o codificación CIE.
- Recuperación multimodal en salud: combinar búsqueda sobre texto e imágenes (por ejemplo, radiografías o fotografías clínicas) usando el mismo espacio de embeddings texto-visión.
- Deduplicación y clustering de registros médicos: agrupar historiales, notas o entradas de bases de datos sanitarias por similitud semántica para detectar duplicados o patrones.
- Sistemas de recomendación de contenido sanitario: sugerir artículos, protocolos o casos similares a partir de la consulta o el historial de un profesional.
- Integración en aplicaciones móviles de salud: al estar empaquetado en LiteRT-LM, puede embeberse en apps Android o dispositivos con recursos limitados para funciones de búsqueda y organización de información médica offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el repositorio ocupa 1,2 GB en disco, lo que da una cota superior aproximada del espacio de pesos.
- GPU recomendadas: no disponible; al ser un modelo LiteRT-LM orientado a on-device, está pensado para CPU, GPU móvil y aceleradores integrados (NPU/DSP) compatibles con LiteRT.
- Cabe en GPU de consumo: previsiblemente sí en GPUs de consumo con 4 GB o más de VRAM, aunque no se especifica en la información disponible.
- Opciones de despliegue: runtime LiteRT-LM (librería `litert-lm`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-biomed-440m-litert-lm (este) | 440M | No disponible | Texto e imagen | Health AI Developer Foundations | Gated en Hugging Face |
| google/embeddinggemma-biomed (base) | No disponible | No disponible | Texto e imagen | Health AI Developer Foundations | Gated en Hugging Face |
| EmbeddingGemma (generalista) | No disponible | No disponible | Texto | Gemma Terms | Público en Hugging Face |

La comparativa detallada con alternativas biomédicas (por ejemplo, BioLORD, PubMedBERT embeddings o MedCPT) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones de la licencia Health AI Developer Foundations en Hugging Face antes de la descarga.
- Licencia HAI-DEF: no es una licencia open source estándar; su uso comercial y clínico está sujeto a términos específicos que deben revisarse antes de producción.
- Idioma: solo inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Dominio: ajustado a biomedicina; su uso fuera de ese ámbito puede degradar la calidad de los embeddings.
- Riesgo de sesgo: los modelos entrenados con datos clínicos pueden heredar sesgos de las poblaciones representadas en los corpus de entrenamiento; no se documenta análisis de sesgo en la información disponible.
- No es un modelo generativo: no debe usarse para responder preguntas ni generar texto; solo produce representaciones vectoriales.
- Longitud de contexto no documentada: limita la planificación de chunking en pipelines de recuperación.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas en la información disponible.
- Al ser una conversión comunitaria (litert-community) y no oficial de Google, conviene validar la fidelidad de los embeddings frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/embeddinggemma-biomed-text-vision-440m-litert-lm
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- LiteRT-LM (runtime): no se proporciona enlace en la información disponible.
- HAI-DEF (Health AI Developer Foundations): no se proporciona enlace en la información disponible.
