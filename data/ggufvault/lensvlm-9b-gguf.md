# ggufvault/LensVLM-9B-GGUF

## Resumen
LensVLM-9B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal apple/LensVLM-9B, desarrollado por Apple y distribuido en cuantizaciones por el usuario ggufvault. Se trata de un modelo de visión y lenguaje (VLM) de aproximadamente 9.400 millones de parámetros, construido sobre la arquitectura Qwen3_5ForConditionalGeneration (linaje Qwen/Qwen3.5-9B), orientado a tareas de image-text-to-text y conversación con contexto largo.

El modelo resuelve la necesidad de desplegar un VLM de tamaño medio en hardware local mediante cuantizaciones estáticas K-Quant generadas con llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M), compatibles con Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Su relevancia radica en que permite ejecutar un modelo de visión de casi 9.400 millones de parámetros en GPU de consumo con cuantizaciones de 6,44 GB (Q4_K_M), manteniendo soporte de tool calling mediante formato ChatML y etiquetas específicas para llamadas a herramientas.

La ficha se centra en la versión cuantizada; los datos de entrenamiento, benchmarks y detalles internos del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, linaje Qwen3.5) |
| Parametros totales | 9,41B (8.953.803.264 según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecución usan `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento
La arquitectura declarada es Qwen3_5ForConditionalGeneration, correspondiente a la familia Qwen3.5, adaptada por Apple para tareas de visión y lenguaje (pipeline image-text-to-text). El modelo base es apple/LensVLM-9B, con linaje declarado Qwen/Qwen3.5-9B. Los tags indican capacidades de long-context y visual-text-compression, lo que sugiere mecanismos de compresión de tokens visuales para manejar entradas de imagen extensas, aunque no se proporcionan detalles técnicos sobre dichos mecanismos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La cuantización se realizó mediante conversión estática K-Quant con llama.cpp, sin recalibración por importancia (los iQuants ponderados se distribuyen en un repositorio aparte).

## Capacidades
- Generación de texto conversacional en formato ChatML (`<|im_start|>` / `<|im_end|>`).
- Comprensión de imagen y texto (image-text-to-text), con soporte declarado de compresión visual-textual.
- Soporte de tool calling / function calling mediante bloque `<tools>` en el prompt de sistema y etiquetas `<tool_call>`.
- Capacidad de contexto largo (tag long-context), aunque la longitud exacta no está documentada.
- Uso en modo agente y razonamiento multi-paso mediante el formato de herramientas declarado.
- Compatibilidad con runtimes OpenAI-compatible (llama-server con `--jinja` para tool calling nativo).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Asistente local de visión para escritorio: desplegar el modelo en LM Studio u Ollama con cuantización Q4_K_M (6,44 GB) para responder preguntas sobre capturas de pantalla, documentos escaneados o fotografías sin enviar datos a la nube, aprovechando su naturaleza VLM y su licencia apple-amlr.
- Automatización de atención al cliente con imágenes: el modelo puede gestionar conversaciones multi-turno en formato ChatML e interpretar imágenes adjuntas (por ejemplo, capturas de errores o recibos) en un servidor llama-server expuesto como API OpenAI-compatible.
- Extracción estructurada de información de documentos: usar el soporte de tool calling para que el modelo invoque funciones que persistan campos extraídos de imágenes (facturas, formularios) en una base de datos, con el bloque `<tools>` inyectado en el prompt de sistema.
- Agente de automatización con razonamiento multi-paso: integrar el modelo en un pipeline de agentes donde decida qué herramienta invocar a partir de una imagen de entrada y del contexto conversacional, con contexto de hasta 8192 tokens en los ejemplos de despliegue.
- Prototipado de aplicaciones VLM en investigación: evaluar un modelo de 9,41B en tareas de visión-lenguaje en una sola GPU de consumo (RTX 4090 o similar) usando Q5_K_M (7,12 GB) o Q6_K (7,85 GB) para comparar calidad frente a cuantizaciones más agresivas.
- Integración en Open WebUI o Jan para usuarios finales: añadir el endpoint llama-server (`http://127.0.0.1:8080/v1`) como conexión OpenAI-compatible y habilitar `--jinja` para tool calling nativo, ofreciendo un asistente multimodal local sin dependencia de API externas.
- Despliegue en entornos con RAM limitada: usar Q4_K_M (6,44 GB, ~7,8 GB de RAM/VRAM mínima) en equipos con 8-12 GB de VRAM para inferencia offline de un VLM de casi 9.400 millones de parámetros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM mínima por cuantización (según la model card): Q8_0 ~11,6 GB; Q6_K ~9,5 GB; Q5_K_M ~8,7 GB; Q4_K_M ~7,8 GB.
- Tamaño de archivo: Q8_0 9,53 GB; Q6_K 7,85 GB; Q5_K_M 7,12 GB; Q4_K_M 6,44 GB.
- GPU recomendadas: no disponibles explícitamente; por tamaño, Q4_K_M y Q5_K_M caben en GPU de consumo de 8-12 GB (por ejemplo, RTX 4070/4080/4090), y Q8_0 requiere ~12 GB o más.
- Cabe en GPU de consumo: sí, con Q4_K_M y Q5_K_M en tarjetas de 8-12 GB; Q6_K y Q8_0 en tarjetas de 12 GB o superiores.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI (vía endpoint OpenAI-compatible), llama-swap.
- Latencia y throughput: no disponibles. Los ejemplos de la model card usan `-ngl 99` (offload completo a GPU) y `-c 8192` como configuración de contexto.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparativa se limita a los datos estructurales disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LensVLM-9B-GGUF (esta ficha) | 9,41B | no disponible | apple-amlr | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantización de apple/LensVLM-9B; VLM image-text-to-text |
| apple/LensVLM-9B (base) | 9,41B (según metadatos) | no disponible | apple-amlr | safetensors (presumible, no confirmado) | Modelo original de Apple; sin cuantizar |
| Qwen/Qwen3.5-9B (linaje) | no disponible | no disponible | no disponible | no disponible | Modelo de texto del que deriva el linaje declarado |

No hay datos suficientes para comparar rendimiento, contexto o licencia frente a alternativas de la misma categoría.

## Limitaciones y advertencias
- Licencia apple-amlr: es una licencia específica de Apple; deben revisarse sus términos antes de cualquier uso comercial o redistribución, ya que no es una licencia open source estándar.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo VLM de 9,41B, puede generar descripciones incorrectas de imágenes o invocar herramientas con argumentos erróneos.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; los ejemplos usan 8192 tokens. Los idiomas soportados no están disponibles.
- La cuantización Q4_K_M introduce pérdida de precisión frente a BF16; para tareas sensibles se recomienda Q6_K o Q8_0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del proceso de cuantización.
- La model card no documenta el proceso de cuantización con detalle más allá de indicar K-Quants estáticos vía llama.cpp.
- El pipeline declarado en el Hub es text-generation, aunque el modelo es image-text-to-text; verificar la compatibilidad del runtime con entrada de imágenes antes de desplegar.
- El tag long-context no viene acompañado de una cifra verificable de longitud de contexto.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/LensVLM-9B-GGUF
- Modelo base: https://huggingface.co/apple/LensVLM-9B
- Linaje declarado: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio i1-GGUF (iQuants ponderados): https://huggingface.co/ggufvault/LensVLM-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
