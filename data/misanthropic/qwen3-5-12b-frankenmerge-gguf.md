# MisAnthropic/qwen3.5-12b-frankenmerge-gguf

## Resumen

Qwen3.5-12B Frankenmerge GGUF es una colección de pesos cuantizados en formato GGUF (Q4_K_M) generada por el usuario MisAnthropic a partir de dos modelos fusionados de 12B obtenidos mediante técnicas de frankenmerge con replicación de capas (passthrough). El modelo parte de dos bases de 9B (Qwen3.5-9B y variantes derivadas) que se expanden de 32 a 48 capas, dando lugar a dos permutaciones complementarias: `qwythos-nurdich-12b` (contexto de 256K) y `nurdich-qwythos-12b` (contexto de 1M mediante YaRN con factor 4.0).

La relevancia de esta ficha radica en que combina dos innovaciones poco habituales: por un lado, el uso de layer replication para aumentar la profundidad efectiva del modelo sin entrenamiento adicional; por otro, la preservación íntegra del codificador visual original de Qwen3.5-9B, lo que permite inferencia multimodal (texto + imagen) usando el proyector `mmproj-Qwen3.5-9B-BF16.gguf` en llama.cpp, LM Studio y front-ends compatibles. El modelo se distribuye bajo licencia Apache 2.0 y está pensado para experimentación con agentes y contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con replicación de capas (passthrough frankenmerge, 48 capas expandidas desde 32) |
| Parametros totales | 12.413.584.128 (~12,41B texto) / ~12,87B multimodal completo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) en `qwythos-nurdich-12b`; 1.048.576 tokens (1M) en `nurdich-qwythos-12b` vía YaRN (factor 4.0) |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) y safetensors BF16 en los repositorios base |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only basada en Qwen3.5-9B, expandida mediante frankenmerge con replicación de capas en modo passthrough: se toman bloques de capas de dos modelos de 9B y se concatenan para obtener 48 capas en lugar de las 32 originales. El resultado son dos permutaciones: `qwythos-nurdich-12b` (base Nurdich-9B, contexto 256K con RoPE por defecto) y `nurdich-qwythos-12b` (base Qwythos-9B, contexto 1M con YaRN factor 4.0). El codificador visual (`model.visual.blocks`) se conserva intacto del Qwen3.5-9B original, lo que permite reutilizar el proyector `mmproj-Qwen3.5-9B-BF16.gguf` para inferencia multimodal.

No se ha aplicado fine-tuning posterior a la fusión. Los modelos base declarados son `MisAnthropic/qwythos-nurdich-12b` y `MisAnthropic/nurdich-qwythos-12b`, que a su vez derivan de `empero-ai/Qwythos-9B-Claude-Mythos-5-1M` y `nurdich/Qwen3.8-9B-Distill-uncensored-heretic`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en las bases.

## Capacidades

- Generación de texto conversacional en inglés y multilingüe.
- Razonamiento de múltiples pasos y modo de pensamiento (etiquetas think en la plantilla de chat).
- Soporte de tool calling / function calling según la plantilla `chat_template.jinja` (ChatML / Qwen3.5 con soporte de think y tool-call).
- Capacidad multimodal (texto + imagen) mediante el proyector `mmproj-Qwen3.5-9B-BF16.gguf` en llama.cpp y front-ends compatibles.
- Uso como agente: el autor declara que ambos modelos pasaron su "agentic sanity check".
- Ventana de contexto muy extendida (256K y 1M tokens según variante) apta para tareas de contexto largo.
- No se documentan capacidades de audio, vídeo ni generación de imágenes.

## Casos de uso

- **Atención al cliente multi-turno con contexto largo**: la variante de 256K o 1M permite mantener conversaciones extensas con historial completo sin truncar, útil en soporte técnico con documentación adjunta.
- **Agentes autónomos con tool calling**: la plantilla de chat incluye soporte de think y tool-call, lo que permite integrar el modelo en pipelines de agentes que invocan funciones externas (APIs, bases de datos, buscadores).
- **Análisis de documentos extensos**: la ventana de 1M tokens de `nurdich-qwythos-12b` (vía YaRN) permite resumir, extraer información o responder preguntas sobre libros, contratos o repositorios completos en una sola pasada.
- **Descripción y razonamiento sobre imágenes**: con el proyector `mmproj-Qwen3.5-9B-BF16.gguf` se pueden hacer tareas de captioning, VQA o extracción de información de capturas y diagramas en local.
- **Generación de código asistida en local**: el modelo puede ejecutarse en GPUs de consumo con Q4_K_M (~7,27 GiB), lo que permite usarlo como asistente de programación offline en entornos sin acceso a la nube.
- **Experimentación en investigación sobre merges**: al ser un frankenmerge sin fine-tuning posterior, es un banco de pruebas útil para estudiar el efecto de la replicación de capas en calidad, coherencia y degradación con contexto largo.
- **Despliegue en LM Studio o llama.cpp para uso personal**: el formato GGUF Q4_K_M y el tamaño de ~7,27 GiB facilitan la ejecución en estaciones de trabajo con GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las evaluaciones formales, las pruebas needle-in-a-haystack de contexto largo y las pruebas multimodales con el proyector están pendientes y son bienvenidas.

## Requisitos de hardware

- **VRAM estimada para inferencia (Q4_K_M)**: ~7,27 GiB de pesos (7440,39 MiB) para el modelo de texto; añadir ~880 MiB si se usa el proyector visual `mmproj-Qwen3.5-9B-BF16.gguf`. Con overhead de contexto y KV cache, se recomienda al menos 10-12 GiB de VRAM para contexto moderado; para 256K o 1M tokens el KV cache crece de forma significativa y exige GPUs con mucha memoria o técnicas de cuantización del KV cache.
- **GPU recomendadas**: RTX 4090 (24 GB) para contexto medio; A100 40/80 GB o H100 para contexto largo (256K-1M) y despliegue en producción.
- **Consumer GPU**: cabe en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) para contexto corto o medio; en GPUs de 8 GB es ajustado y requeriría contextos muy reducidos.
- **Opciones de despliegue**: llama.cpp (`llama-cli`, `llama-mtmd-cli` para multimodal), LM Studio y front-ends compatibles con GGUF. No se documenta soporte específico para vLLM, TGI u Ollama en la model card, aunque la compatibilidad GGUF suele permitir su uso en Ollama.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-12B Frankenmerge GGUF (este) | ~12,41B texto / ~12,87B multimodal | 256K o 1M (según variante) | Apache 2.0 | GGUF Q4_K_M, safetensors BF16 | Frankenmerge passthrough sin fine-tuning posterior |
| Qwen3.5-9B original (base) | ~9B | 256K (según Qwen3.5-9B) | Apache 2.0 | safetensors, GGUF | Modelo base sin replicación de capas |
| MisAnthropic/qwythos-nurdich-12b | ~12,87B | 256K | Apache 2.0 | safetensors BF16 | Versión completa del merge, sin cuantizar |
| MisAnthropic/nurdich-qwythos-12b | ~12,87B | 1M (YaRN) | Apache 2.0 | safetensors BF16 | Versión completa del merge, sin cuantizar |

No se dispone de comparativas de rendimiento frente a otros modelos de la misma categoría (p. ej. Llama 3.x 8B/13B, Mistral 7B/12B) porque no hay benchmarks publicados.

## Limitaciones y advertencias

- **Sin fine-tuning posterior al merge**: los modelos son fusiones crudas por replicación de capas; es esperable cierta degradación de calidad frente a los modelos base y no hay evaluación formal que la cuantifique.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad; el uso en producción debe acompañarse de validación y, si procede, RAG.
- **Contexto largo no verificado**: las ventanas de 256K y 1M están configuradas (RoPE / YaRN), pero el autor reconoce que no se han ejecutado pruebas needle-in-a-haystack.
- **Multimodal no verificado**: la compatibilidad del proyector Qwen3.5-9B con los merges se afirma por diseño, pero no hay pruebas publicadas de calidad de la inferencia visual.
- **Idiomas**: el modelo está etiquetado como inglés y multilingüe, pero no se especifica la cobertura real por idioma; el castellano no está garantizado.
- **Licencia Apache 2.0**: permite uso comercial, pero los modelos base derivan de fuentes con nombres que sugieren orígenes no oficiales (p. ej. "Claude-Mythos", "uncensored-heretic"); conviene revisar las licencias de los modelos base antes de un uso comercial.
- **Cuantización única**: solo se publica Q4_K_M; no hay Q5, Q6, Q8 ni versiones sin cuantizar en este repositorio (sí en los repositorios safetensors enlazados).
- **Advertencia sobre etiquetas think**: la plantilla de chat incluye etiquetas think; en producción conviene filtrarlas o gestionarlas explícitamente.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/MisAnthropic/qwen3.5-12b-frankenmerge-gguf
- Modelo base safetensors 256K: https://huggingface.co/MisAnthropic/qwythos-nurdich-12b
- Modelo base safetensors 1M: https://huggingface.co/MisAnthropic/nurdich-qwythos-12b
- Modelo base citado: `empero-ai/Qwythos-9B-Claude-Mythos-5-1M` (no se proporciona URL directa en la información)
- Modelo base citado: `nurdich/Qwen3.8-9B-Distill-uncensored-heretic` (no se proporciona URL directa en la información)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
