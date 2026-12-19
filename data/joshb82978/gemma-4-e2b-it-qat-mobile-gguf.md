# Joshb82978/gemma-4-E2B-it-qat-mobile-GGUF

## Resumen

`Joshb82978/gemma-4-E2B-it-qat-mobile-GGUF` es una cuantización en formato GGUF del checkpoint QAT (Quantization-Aware Training) móvil de Gemma 4 E2B instruction-tuned, el modelo multimodal pequeño de la familia Gemma 4 de Google DeepMind. El modelo base, `google/gemma-4-E2B-it-qat-mobile-transformers`, está optimizado mediante entrenamiento consciente de cuantización para conservar una calidad cercana a bfloat16 con una huella de memoria muy reducida, y esta réplica del repositorio lo empaqueta en GGUF para su despliegue en el ecosistema llama.cpp y Ollama.

Gemma 4 es una familia multimodal de modelos abiertos que procesa texto, imagen, vídeo y audio (audio nativo en E2B, E4B y 12B) y genera texto, con una ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas. El E2B es la variante más pequeña de la familia, pensada para ejecución local en portátiles y dispositivos móviles.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo multimodal de razonamiento con modos de pensamiento configurables en hardware muy limitado; por otro, el repo incluye un drafter de Multi-Token Prediction (MTP) para decodificación especulativa, lo que acelera la generación sin alterar la salida verificada por el modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any), variante E2B de Gemma 4; detalles internos no disponibles |
| Parametros totales | 4.628.569.635 (metadatos del Hub para el checkpoint base) |
| Parametros activos | no disponible (no se indica que E2B sea MoE) |
| Longitud de contexto | hasta 256K tokens (familia Gemma 4) |
| Tipos de cuantizacion | GGUF; esquema móvil wNa8o8 (capas de decodificación de 2 bits, KV cache optimizada, activaciones estáticas); Q4_0; QAT con preservación de calidad frente a bfloat16 |
| Idiomas soportados | más de 140 (familia Gemma 4); lista concreta no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (repo de 6,6 GB); drafter MTP en `mtp-gemma-4-E2B-it.gguf` (Q4_0) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts según el tamaño (E2B, E4B, 12B, 26B A4B y 31B). El checkpoint E2B es multimodal: acepta texto, imagen con soporte de relación de aspecto y resolución variables, vídeo y audio, y produce texto. Incluye modos de pensamiento configurables, lo que implica un entrenamiento orientado a razonamiento además de la instrucción estándar.

El rasgo técnico diferencial es el Quantization-Aware Training (QAT): los pesos se entrenan simulando la cuantización para que, al serializarse en formatos de baja precisión (Q4_0, wNa8o8 móvil o compressed-tensors w4a16), la degradación de calidad sea mínima frente a bfloat16. La variante móvil wNa8o8 emplea capas de decodificación de 2 bits, KV cache optimizada y activaciones estáticas para maximizar el ahorro de VRAM. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

El repo añade soporte de Multi-Token Prediction: un drafter `mtp-gemma-4-E2B-it.gguf` (Q4_0, casi sin pérdida) que comparte la KV cache del modelo objetivo y permite decodificación especulativa con `--spec-type draft-mtp` en llama.cpp; el objetivo verifica cada token propuesto, por lo que la salida no cambia.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal: texto, imagen (relación de aspecto y resolución variables), vídeo y audio nativo en E2B.
- Generación de código y resolución de tareas matemáticas (familia Gemma 4 orientada a coding y reasoning).
- Soporte multilingüe en más de 140 idiomas.
- Capacidad de conversación multi-turno con contexto de hasta 256K tokens.
- Tool calling / function calling: el ejemplo de la model card muestra Gemma 4 E4B en Unsloth Studio con tool-calling; para E2B no se detalla explícitamente, pero la familia lo soporta.
- Decodificación especulativa mediante drafter MTP integrado en llama.cpp.
- Pipeline `any-to-any` y compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Asistente en dispositivo móvil: el esquema wNa8o8 con capas de decodificación de 2 bits y KV cache optimizada permite ejecutar el modelo en teléfonos de gama alta, gestionando conversaciones multi-turno con contexto largo (hasta 256K tokens) sin conexión.
- Atención al cliente automatizada: con más de 140 idiomas y ventana de 256K, el modelo puede mantener hilos de soporte largos con historial completo y responder en el idioma del usuario.
- Análisis de documentos con imágenes: al aceptar imagen con resolución y relación de aspecto variables, sirve para extraer información de capturas, formularios o gráficos en un pipeline local sin GPU de servidor.
- Transcripción y comprensión de audio en local: el soporte nativo de audio en E2B permite resumir notas de voz o reuniones en portátiles, sin depender de servicios en la nube.
- Generación de código asistida en IDE: el modelo puede integrarse como backend GGUF en extensiones locales que usan llama.cpp, aprovechando el drafter MTP para reducir la latencia percibida en autocompletado.
- Prototipado de agentes con tool calling: en Unsloth Studio o llama-server, el modelo puede orquestar llamadas a funciones en flujos multi-paso para automatización de tareas domésticas o de escritorio.
- Educación y accesibilidad: la combinación de multimodalidad (imagen, audio, vídeo) y multilingüismo permite tutores locales que explican contenido visual o auditivo en el idioma del estudiante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a los benchmarks de cuantización de Unsloth Dynamic 2.0 GGUFs, pero no incluye cifras concretas para este checkpoint.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 6,6 GB en disco; con cuantización Q4_0 o wNa8o8 el peso en memoria es del orden de 2-3 GB, más KV cache. No se publican cifras exactas de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo está pensado para ejecución en dispositivo (portátiles y móviles) según la propia model card.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4-8 GB de VRAM (RTX 3060, RTX 4060, etc.), aunque no hay confirmación explícita en la información disponible.
- Opciones de despliegue: llama.cpp (`llama-server` con `-hf`), Ollama (formato GGUF), Unsloth Studio; el checkpoint base es compatible con transformers. Para la variante compressed-tensors w4a16 del modelo base se menciona vLLM, pero no para este GGUF.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP (`--spec-type draft-mtp --spec-draft-n-max 4`) está pensada para acelerar la generación, pero no se publican métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B QAT móvil (este repo) | 4.628.569.635 | hasta 256K | texto, imagen, vídeo, audio | apache-2.0 | GGUF en HF (repo de terceros, 0 descargas) |
| Gemma 4 E4B QAT móvil | no disponible | hasta 256K | texto, imagen, vídeo, audio | apache-2.0 | GGUF oficial de Unsloth |
| Gemma 4 12B QAT | no disponible | hasta 256K | texto, imagen, vídeo, audio | apache-2.0 | GGUF, w4a16, Q4_0 |
| Gemma 4 26B A4B / 31B | no disponible | hasta 256K | texto, imagen, vídeo | apache-2.0 | GGUF y Q4_0 |

No se dispone de comparativas con modelos de otras familias (por ejemplo, Llama o Qwen) en la información proporcionada.

## Limitaciones y advertencias

- Repositorio de terceros: `Joshb82978` replica el GGUF de Unsloth; conviene verificar la integridad de los pesos frente al repositorio oficial `unsloth/gemma-4-E2B-it-qat-mobile-GGUF` antes de usarlo en producción.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta cuantización.
- La cuantización a 2 bits en capas de decodificación (esquema wNa8o8) puede degradar tareas sensibles a precisión; la model card afirma calidad cercana a bfloat16, pero no aporta cifras.
- Idiomas: se declaran más de 140, pero no hay lista ni evaluación por idioma; el rendimiento en idiomas minoritarios puede ser desigual.
- Licencia: el tag del Hub indica apache-2.0, pero la model card enlaza a la licencia específica de Gemma 4; conviene revisar los términos de uso comercial de esa licencia antes de desplegar.
- El soporte de audio es nativo en E2B, pero no se detallan limitaciones de duración o formato del audio de entrada.
- No hay datos de latencia ni throughput publicados; las estimaciones de despliegue en móvil son cualitativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Joshb82978/gemma-4-E2B-it-qat-mobile-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Guía de Gemma 4 QAT de Unsloth: https://unsloth.ai/docs/models/gemma-4/qat
- Benchmarks de Unsloth Dynamic 2.0 GGUFs: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guía de MTP (decodificación especulativa): https://unsloth.ai/docs/models/mtp
- Guía de Gemma 4 en Unsloth: https://unsloth.ai/docs/models/gemma-4
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Colección Gemma 4 QAT de Unsloth: https://huggingface.co/collections/unsloth/gemma-4-qat
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Colección Gemma 4 de Google: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
