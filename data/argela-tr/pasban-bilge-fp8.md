# argela-tr/Pasban-Bilge-FP8

## Resumen

Pasban-Bilge-FP8 es la versión cuantizada en FP8 del asistente Pasban-Bilge, desarrollado por Argela a partir del modelo base Bilge-9B-Base de TÜBİTAK BİLGEM. Se trata de un modelo de lenguaje denso de aproximadamente 9.000 millones de parámetros con arquitectura Qwen3 (decoder transformer con Grouped Query Attention), orientado prioritariamente al turco y con capacidad de razonamiento híbrido: puede responder de forma directa o generar una cadena de razonamiento antes de contestar.

La innovación principal es el control del "esfuerzo de pensamiento" en tres niveles (low, medium y high) activable por petición mediante `enable_thinking` y `reasoning_effort`, además de una ventana de contexto de 163.840 tokens gracias a la extensión YaRN con factor 4 sobre los 40.960 nativos. Esta variante FP8 cuantiza los pesos de las capas lineales a `float8_e4m3fn` con escalas de bloque 128×128, manteniendo embeddings, normas y `lm_head` en bf16, lo que reduce el peso del repositorio a unos 10,2 GB.

Es relevante ahora porque ofrece un asistente de razonamiento de tamaño medio (9B) eficiente en memoria para despliegue en producción con vLLM, con soporte nativo de plantilla de chat multi-turno que descarta automáticamente el razonamiento de turnos anteriores, y porque representa un caso de fine-tuning soberano sobre un modelo base de un organismo público turco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (decoder transformer denso, GQA) |
| Parámetros totales | ~9B (9.031.693.312 según metadatos del Hub) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 163.840 tokens (YaRN ×4 sobre 40.960 nativos) |
| Tipos de cuantización | FP8 e4m3 con escalas de bloque 128×128; embeddings, normas y lm_head en bf16 |
| Idiomas soportados | Turco (principal), inglés |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | safetensors |

Datos adicionales de la model card: 36 capas, 32 cabezas de atención Q y 8 de KV, tamaño oculto 4096, vocabulario de 144.000 tokens.

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de la familia Qwen3 con Grouped Query Attention (32 cabezas de query y 8 de key/value), 36 capas y dimensión oculta de 4096. No emplea mezcla de expertos: los 9B parámetros se activan en cada paso. La variante FP8 cuantiza únicamente las capas lineales con cuantización por bloques de 128×128 (mismo formato que las publicaciones oficiales FP8 de Qwen), mientras que las activaciones se cuantizan de forma dinámica; requiere GPU con soporte FP8 (Hopper/Ada o posterior) para aprovechar la aceleración.

El modelo parte de Bilge-9B-Base de TÜBİTAK BİLGEM y fue afinado por Argela para comportamiento de asistente con razonamiento híbrido. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible. La extensión de contexto se logra mediante YaRN con factor 4, y el control de esfuerzo de razonamiento se implementa inyectando una línea `Düşünme eforu: <nivel>` en el turno de sistema, lo que sugiere un entrenamiento específico para responder a esa instrucción.

## Capacidades

- Generación de texto conversacional en turco e inglés, con respuesta directa o razonamiento previo.
- Razonamiento híbrido con conmutación por petición mediante `enable_thinking` (verdadero/falso).
- Tres niveles de esfuerzo de razonamiento (`low`, `medium`, `high`) que modulan la longitud y profundidad de la cadena de pensamiento.
- Conversación multi-turno con descarte automático del razonamiento de turnos anteriores por parte de la plantilla de chat.
- Capacidad de razonamiento matemático y lógico (la model card muestra un ejemplo de explicación geométrica).
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).
- Integración con text-generation-inference y endpoints compatibles con la API de OpenAI vía vLLM.

## Casos de uso

- Asistencia al cliente en turco: el modelo gestiona conversaciones multi-turno con contexto de hasta 163.840 tokens, lo que permite mantener historiales largos de atención sin truncar, y el descarte automático del razonamiento previo reduce el coste de tokens en cada turno.
- Razonamiento matemático y educativo: con `reasoning_effort=high` puede generar explicaciones paso a paso de problemas geométricos o algebraicos, útil en plataformas de tutoría en turco.
- Generación de documentación técnica bilingüe: su vocabulario de 144.000 tokens y el bilingüismo tr/en permiten redactar y traducir documentación manteniendo terminología técnica.
- Análisis de documentos largos: la ventana de 160K tokens posibilita resumir contratos, informes o expedientes completos en una sola pasada sin fragmentación.
- Despliegue en producción con vLLM: la cuantización FP8 reduce el peso a ~10 GB, permitiendo servir el modelo con `vllm serve argela-tr/Pasban-Bilge-FP8 --reasoning-parser qwen3` y separar automáticamente razonamiento y respuesta final en la API.
- Chatbot interno para administración pública turca: al derivar de un modelo base de TÜBİTAK BİLGEM y estar bajo licencia comunitaria Bilge, encaja en entornos institucionales turcos con requisitos de soberanía tecnológica (sujeto a revisión de la licencia).
- Moderación o clasificación con razonamiento: el modo no-thinking (`enable_thinking=False`) con temperatura 0,7 y top_p 0,8 ofrece respuestas directas de baja latencia para tareas de etiquetado o extracción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa ~10,2 GB en FP8; en la práctica se necesitan aproximadamente 11-12 GB de VRAM solo para los pesos, más memoria para caché KV y activaciones.
- Caché KV: con 36 capas, 8 cabezas KV y dimensión de cabeza de 128 (hidden 4096 / 32 cabezas Q), el contexto completo de 163.840 tokens exige una cantidad considerable de memoria; conviene planificar GPUs de 40-80 GB para contextos máximos.
- GPU recomendadas: H100, H200, L40S, A100 (con soporte FP8 en Hopper/Ada para máximo rendimiento); en Ampere el FP8 se emula, perdiendo la ventaja de velocidad.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 4080 (16 GB) para contextos moderados; en GPUs sin FP8 nativo puede ser preferible la versión bf16 original.
- Opciones de despliegue: vLLM (recomendado, con `--reasoning-parser qwen3`), text-generation-inference, Transformers con `device_map="auto"`. No se documenta soporte GGUF/llama.cpp/Ollama para esta variante FP8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pasban-Bilge-FP8 | ~9B densos | 163.840 (YaRN ×4) | bilge-community-1.0 | Hugging Face (argela-tr) |
| Bilge-9B-Base | ~9B densos | no disponible | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| Pasban-Bilge (bf16) | ~9B densos | 163.840 | bilge-community-1.0 | Hugging Face (argela-tr) |
| Qwen3-8B | ~8B densos | 32.768 nativo (extensible) | Apache 2.0 | Hugging Face (Qwen) |

La comparación con Qwen3-8B es pertinente por compartir arquitectura y tamaño, pero la model card no proporciona métricas comparativas de rendimiento; no se dispone de datos de benchmarks para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado prioritariamente en turco, puede reflejar sesgos culturales y lingüísticos de ese corpus.
- Riesgo de alucinación: inherente a los modelos de 9B; el modo de razonamiento puede producir cadenas de pensamiento plausibles pero incorrectas, especialmente en `high` effort.
- El modo thinking con decodificación greedy puede provocar repeticiones; la model card recomienda muestreo con temperatura 0,6, top_p 0,95 y top_k 20.
- Limitaciones de idioma: aunque responde en inglés cuando se le pregunta en inglés, su rendimiento fuera de turco e inglés no está documentado y probablemente sea inferior.
- Restricciones de licencia: la Bilge Community License (bilge-community-1.0) no es una licencia de código abierto estándar; es imprescindible revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de cualquier uso comercial.
- Marcas: "Tübitak Bilge" es marca registrada de TÜBİTAK BİLGEM; Pasban-Bilge-FP8 no es una publicación oficial de BİLGEM ni está respaldada por él.
- Requiere GPU con soporte FP8 (Hopper/Ada o posterior) para obtener la ventaja de velocidad; en hardware anterior el rendimiento puede degradarse.
- El razonamiento de turnos anteriores se descarta en la plantilla de chat: al construir el historial manualmente hay que enviar solo las respuestas finales, no las cadenas de pensamiento.
- El modelo es solo de texto; no admite visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/argela-tr/Pasban-Bilge-FP8
- Modelo base (bf16): https://huggingface.co/argela-tr/Pasban-Bilge
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
