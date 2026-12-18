# florianvoss/Gemma-4-E2B-it-GPTQ-Multimodal-a16w4

## Resumen

Gemma-4-E2B-it-GPTQ-Multimodal-a16w4 es una compilación cuantizada del modelo google/gemma-4-E2B-it, publicada por el usuario florianvoss, orientada a su despliegue en hardware de SiMa.ai Modalix mediante el runtime LLiMa. El modelo acepta texto, imagen y audio como entradas y produce texto como salida, lo que lo convierte en una variante multimodal de la familia Gemma 4 E2B con capacidades de descripción de imágenes, respuesta a preguntas sobre imágenes y transcripción de voz.

La particularidad de esta build es que no es un checkpoint genérico de Hugging Face, sino un paquete compilado y cuantizado para un acelerador específico: el modelo de lenguaje usa activaciones BF16 y pesos GPTQ INT4 con tamaño de grupo 256, los encoders de visión y audio emplean pesos lineales INT8 por canal, y tanto los embeddings como la caché KV están cuantizados. El contexto operativo se limita a 4.096 tokens (entrada más salida), con resolución de imagen compilada de 480 × 480 y clips de audio de hasta 30 segundos.

Su relevancia radica en que demuestra la ruta de despliegue edge de la familia Gemma 4 multimodal sobre aceleradores dedicados, con un tamaño de repositorio de 6,3 GB y licencia Apache 2.0. La información pública disponible es escasa: no hay datos de entrenamiento propios, benchmarks ni idiomas declarados en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base google/gemma-4-E2B-it (familia Gemma 4) con encoders de visión y audio; cuantizado y compilado para SiMa.ai Modalix |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens (entrada y texto generado) |
| Tipos de cuantizacion | Lenguaje: activaciones BF16 + pesos GPTQ INT4 (grupo 256); visión y audio: pesos lineales INT8 por canal; embeddings y caché KV cuantizados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete compilado para LLiMa (directorios `devkit/` y `elf_files/`); no se indica formato estándar tipo safetensors o GGUF |
| Tamaño del repositorio | 6,3 GB |
| Pipeline | image-text-to-text |
| Resolución de imagen compilada | 480 × 480 |
| Duración máxima de audio | 30 segundos por clip |
| Tamaño de grupo de prefill | 128 tokens |
| Bibliotecas / etiquetas | llima, sima-ai, modalix, gemma4, quantized, gptq, vision, audio |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-E2B-it, un modelo instruction-tuned de la familia Gemma 4 en su variante E2B. La build de florianvoss no introduce entrenamiento nuevo: es una cuantización y compilación del modelo base para el acelerador SiMa.ai Modalix. El pipeline declarado es image-text-to-text, con soporte adicional de audio, lo que implica una arquitectura multimodal compuesta por un modelo de lenguaje Gemma 4 E2B más encoders de visión y audio cuantizados de forma independiente.

Los detalles concretos de la arquitectura interna del modelo base (número de capas, dimensión de atención, mecanismo de atención, datos de entrenamiento, uso de RLHF o DPO) no están disponibles en la información proporcionada. La única información técnica específica de esta build es la configuración de cuantización descrita en la tabla: GPTQ INT4 con grupo 256 para el lenguaje, INT8 por canal para los encoders, y cuantización de embeddings y caché KV. El tamaño de grupo de prefill de 128 tokens es un parámetro de compilación del runtime LLiMa.

## Capacidades

- Generación de texto a partir de entradas de texto, imagen y audio (pipeline image-text-to-text).
- Respuesta a preguntas sobre imágenes, con resolución de entrada compilada de 480 × 480.
- Transcripción de voz y respuesta a preguntas sobre grabaciones de audio, con clips de hasta 30 segundos.
- Consultas multimodales combinadas: adjuntar imagen y audio en un mismo prompt y preguntar sobre la relación entre ambos.
- Conversación multi-turno dentro de la ventana de 4.096 tokens, con gestión de historial mediante el comando `clear history` de LLiMa.
- Instrucciones en modo instruction-tuned, heredadas del modelo base google/gemma-4-E2B-it.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de notas de voz y grabaciones cortas: el modelo acepta clips de audio de hasta 30 segundos y devuelve la transcripción en texto, lo que permite integrarlo en flujos de captura de voz en dispositivos edge con SiMa.ai Modalix.
- Asistencia visual en el borde: con imágenes de entrada compiladas a 480 × 480, el modelo puede responder preguntas sobre fotografías capturadas por una cámara local, útil en inspección visual sencilla o asistencia a usuarios en campo.
- Consultas combinadas de imagen y audio: al adjuntar una imagen y una grabación en el mismo prompt, el modelo puede responder qué dice el audio en relación con la imagen, un patrón aplicable a informes de campo, visitas técnicas o documentación de incidencias.
- Procesamiento local sin conexión en hardware Modalix: al estar compilado para el runtime LLiMa y cuantizado a INT4/INT8, el paquete permite ejecutar inferencia multimodal en un dispositivo dedicado sin depender de servicios en la nube.
- Prototipado de aplicaciones GenAI en Modalix: el flujo `llima run` y los comandos `add image` y `add audio` permiten validar rápidamente aplicaciones interactivas antes de integrarlas mediante la API de LLiMa.
- Evaluación de cuantización multimodal: el paquete sirve como referencia para medir el impacto de GPTQ INT4 (grupo 256) en el lenguaje y de INT8 por canal en los encoders sobre tareas de visión y audio en un acelerador concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: dispositivo SiMa.ai Modalix con una build del runtime Neat que incluya soporte de audio de Gemma 4 en LLiMa.
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,3 GB, pero no se especifica el consumo en memoria en tiempo de ejecución ni la distribución entre memoria del acelerador y del host.
- GPU recomendadas: no aplica; el paquete está compilado específicamente para SiMa.ai Modalix y no se indica compatibilidad con GPU convencionales (NVIDIA, AMD) ni con runtimes como vLLM, llama.cpp, Ollama o TGI.
- Cabe en GPU consumer: no disponible; el formato de pesos es un paquete compilado para LLiMa, no un checkpoint estándar.
- Opciones de despliegue: runtime LLiMa sobre Modalix, con descarga mediante `hf download` al directorio `/media/nvme/llima/models/` (o el configurado con `LLIMA_MODELS_PATH`) y ejecución con `llima run Gemma-4-E2B-it-GPTQ-Multimodal-a16w4`. Es necesario conservar la estructura del repositorio, incluidos `devkit/` y `elf_files/`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-GPTQ-Multimodal-a16w4 (esta build) | No disponible | 4.096 tokens | Texto, imagen, audio | Apache 2.0 | Paquete compilado para SiMa.ai Modalix vía LLiMa |
| google/gemma-4-E2B-it (modelo base) | No disponible | No disponible en la información proporcionada | Texto, imagen, audio (según esta build) | No disponible en la información proporcionada | Checkpoint estándar en Hugging Face |
| Otras builds cuantizadas de Gemma 4 E2B | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos suficientes para comparar parámetros, rendimiento ni contexto con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La build está compilada exclusivamente para SiMa.ai Modalix con LLiMa; no es un checkpoint portable a otros runtimes o aceleradores.
- La ventana de contexto efectiva es de 4.096 tokens incluyendo entrada y salida, lo que limita conversaciones largas y prompts con muchas imágenes o audios.
- La resolución de imagen está fijada en 480 × 480 en la compilación, y el audio se limita a 30 segundos por clip; entradas fuera de esos límites no están soportadas según la documentación.
- La cuantización GPTQ INT4 con grupo 256 y la cuantización de embeddings y caché KV pueden degradar la precisión respecto al modelo base BF16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- No se declaran idiomas soportados en la ficha, por lo que el soporte multilingüe no está garantizado.
- No hay información sobre sesgos, riesgo de alucinación ni evaluaciones de seguridad específicas de esta build.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el campo `inference: false` indica que no está habilitada la inferencia gestionada en Hugging Face; se trata de un artefacto de despliegue, no de un modelo listo para usar en el hub.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E2B-it, cuya licencia no se detalla en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/florianvoss/Gemma-4-E2B-it-GPTQ-Multimodal-a16w4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Guía de inicio de SiMa.ai: https://developer.sima.ai/software/getting-started/
- GenAI con LLiMa: https://developer.sima.ai/software/genai-llima/
