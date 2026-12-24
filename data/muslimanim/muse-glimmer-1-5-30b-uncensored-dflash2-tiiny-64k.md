# muslimanim/Muse-Glimmer-1.5-30B-Uncensored-DFlash2-Tiiny-64K

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-DFlash2-Tiiny-64K es un paquete de inferencia vision-lenguaje autocontenido derivado del modelo base Muse-Glimmer-1.5-30B (meta-models/Muse-Glimmer-1.5-30B). Lo publica en Hugging Face el usuario muslimanim y está empaquetado específicamente para el hardware Tiiny Pocket con NPU XH2 de 48 GB, con gráficos compilados de Tiiny Craft, pesos cuantizados y runtime ARM64 incluido en el repositorio (24,1 GB totales).

El modelo combina los 52 niveles de lenguaje y los 50 niveles de visión del modelo base con un adaptador "uncensored" de rango uno (AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF) fusionado en BF16 a fuerza 1.1 antes de la cuantización. Añade decodificación especulativa DFlash-2 emparejando el modelo original de 64K con el asistente de Meta, logrando 10,20 tokens/s en el benchmark de 69 conversaciones en inglés del autor, un 49,2 % más rápido que Adaptive 64K.

Su relevancia actual radica en ser un ejemplo de distribución empaquetada para NPU, con soporte de visión (una imagen fija por conversación), tool calling compatible con OpenAI, modo de razonamiento activable y una ventana de 65.536 tokens compartida entre prompt, razonamiento y respuesta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (52 capas de lenguaje, 50 capas de visión) con drafting especulativo DFlash-2 |
| Parametros totales | 30B (según nomenclatura del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens compartidos entre prompt, razonamiento y respuesta |
| Tipos de cuantizacion | 4-bit SSFP en pesos de lenguaje, embeddings en FP16, encoder de visión en 8-bit |
| Idiomas soportados | El aviso de shortlist de drafting indica optimización para inglés; lista oficial de idiomas no disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors más runtime compilado en `image.tar.zst` (343 MiB, Linux ARM64) |
| Tamaño del repositorio | 24,1 GB |
| Pipeline | image-text-to-text |
| Entrada de imagen | Una imagen fija por conversación, redimensionada y con relleno a 448×448 |
| Vocabulario | 202.048 tokens (modelo principal); shortlist de 49.152 para el asistente |
| Reserva de NPU | 32.768 MB (67 % de la NPU XH2 de 48 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer multimodal hibridado: 52 capas de lenguaje y 50 de visión heredadas del Muse-Glimmer-1.5-30B base, con un encoder de visión cuantizado a 8-bit que acepta imágenes de entrada a 448×448. Los pesos de lenguaje se cuantizan en formato 4-bit SSFP, mientras los embeddings se mantienen en FP16 para preservar calidad de representación léxica.

La innovación destacable es el esquema DFlash-2 de decodificación especulativa. El asistente de Meta (Muse-Glimmer-1.5-30B-assistant) observa las últimas 176 posiciones y propone hasta siete tokens de una shortlist de 49.152 tokens optimizada para inglés. El modelo principal verifica las propuestas conjuntas con sus 52 capas y su vocabulario completo de 202.048 tokens; en el primer desacuerdo, aporta la corrección y la runtime descarta las propuestas restantes. La NPU XH2 se encarga de la verificación y la reparación de caché, mientras los cuatro núcleos Cortex-A720 más rápidos ejecutan el worker de inferencia. La decodificación especulativa está activada por defecto para chat de texto y vuelve a generación token a token al acercarse al límite de 64K.

Antes de la cuantización, el adaptador uncensored de rango uno se fusiona en el checkpoint BF16 a fuerza 1.1. El paquete incluye gráficos compilados de Tiiny Craft, tokenizador y runtime ARM64; no requiere construir Docker aparte. No se detalla el dataset de entrenamiento, el número de tokens consumidos ni técnicas de RLHF/DPO en la información disponible.

## Capacidades
- Generación de texto en chat multimodal, con respuestas en streaming o completa.
- Razonamiento activable y desactivable mediante `enable_thinking` en la API de chat; niveles `reasoning_effort` de `low`, `medium`, `high` y `xhigh`. Las etiquetas think aparecen en `reasoning_content` y la respuesta final en `content`.
- Respuesta directa por defecto (el razonamiento está desactivado inicialmente).
- Comprensión de imagen: hasta una imagen fija por conversación, redimensionada y con relleno a 448×448.
- Tool calling compatible con OpenAI: definiciones de función en `tools`, `tool_choice` con valores `auto`, `required`, `none` o función concreta, calles con streaming y resultados de seguimiento, máximo una llamada por turno.
- Multilingüismo limitado: la shortlist de drafting está optimizada para inglés; la lista oficial de idiomas no está disponible.
- Modo uncensored por fusión de adaptador, orientado a reducir rechazos en dominios sensibles.
- Contexto de 65.536 tokens útil para conversaciones multi-turno extensas.

## Casos de uso
- Chat de texto en inglés de larga duración: la ventana de 65.536 tokens permite mantener el historial completo de conversación y documentación adjunta en el mismo turno, con la decodificación especulativa activada por defecto para acelerar respuestas.
- Asistente de visión para una imagen por consulta: el encoder de 8-bit y la resolución 448×448 sirven para análisis de capturas de pantalla, fotos de producto o gráficos en consultas puntuales, dentro del límite de una imagen fija por conversación.
- Integración en pipelines de automatización con OpenAI API: la compatibilidad con `tools`, `tool_choice` y `finish_reason: tool_calls` permite que el cliente valide y ejecute funciones (búsquedas, cálculos, API internas) encadenando mensajes `role: "tool"`.
- Agentes de un solo paso por turno: el modelo devuelve como máximo una llamada por turno y soporta resultados en streaming, lo que simplifica el orquestador en bucles de razonamiento multi-paso en dispositivos Tiiny Pocket.
- Asistente local en dispositivo Tiiny Pocket: la reserva de 32.768 MB (67 %) en la NPU XH2 de 48 GB deja margen para el sistema operativo y otras cargas, útil para despliegues en el borde sin conexión a servicios en la nube.
- Modo razonamiento consciente de coste: `reasoning_effort` con cuatro niveles permite gastar menos tokens en consultas simples y activar `high` o `xhigh` en tareas de análisis, con control del presupuesto mediante `max_tokens`.
- Ciencia de datos asistida por imagen: análisis de tablas, gráficas o diagramas en un solo shot acompañado de preguntas de cálculo, aprovechando el modo thinking cuando la tarea requiere pasos intermedios.
- Generación de documentación técnica asistida: al combinar contexto largo con respuesta en streaming, se puede usar para resumir manuales extensos fragmento a fragmento dentro de la ventana de 64K.

## Benchmarks y rendimiento
El autor informa de un único resultado propio, no comparable con benchmarks estándar como MMLU, HumanEval o GSM8K (no publicados en la información disponible).

| Benchmark propio del autor | Resultado | Comparación |
|---|---|---|
| Velocidad de decodificación DFlash-2 en Tiiny Pocket 48G XH2 | 10,20 tokens/s | +49,2 % frente a Adaptive 64K en los mismos prompts |
| Conjunto evaluado | 69 conversaciones en inglés | N/D |

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware
- VRAM equivalente en NPU: 32.768 MB reservados (67 % de la NPU XH2 de 48 GB) para pesos 4-bit SSFP, embeddings FP16, encoder de visión 8-bit y overhead de la runtime.
- Hardware objetivo: Tiiny Pocket con NPU XH2 de 48 GB; el paquete está compilado para Linux ARM64 y aprovecha los cuatro núcleos Cortex-A720 más rápidos como worker de inferencia.
- GPU convencionales: no hay datos de despliegue en GPU en la información proporcionada; el formato de pesos (SSFP 4-bit más gráficos compilados de Tiiny Craft) es específico del stack TiinyOS.
- Opciones de despliegue: TiinyOS mediante importación del paquete (`image.tar.zst` + `model/` + `tiiny-model.json`); API de chat compatible con OpenAI en `/v1/chat/completions` en `http://127.0.0.1`; no se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Espacio en disco para la descarga completa: aproximadamente 24,1 GB.
- Latencia y throughput: 10,20 tokens/s de media con DFlash-2 en el benchmark del autor de 69 chats en inglés; latencias por token sin datos.

## Comparativa con modelos similares
| Modelo | Tamaño | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-DFlash2-Tiiny-64K | 30B | 65.536 | 10,20 tok/s en Tiiny Pocket (+49,2 % vs Adaptive 64K) | No disponible | Hugging Face (muslimanim), empaquetado Tiiny |
| Muse-Glimmer-1.5-30B-Uncensored-Tiiny-64K (Original 64K) | 30B | 64K (según nombre) | Referencia base sin DFlash-2 | No disponible | Hugging Face (muslimanim) |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | No disponible | No disponible | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (AtomicChat) | 30B | No disponible | No disponible | No disponible | Hugging Face (AtomicChat) |
| Muse-Glimmer-1.5-30B-assistant | No disponible | Referencia a 176 posiciones de ventana | Used como draft model | No disponible | Hugging Face (meta-models) |

No hay disponibles tablas comparativas con modelos no pertenecientes a la familia Muse-Glimmer en la información proporcionada.

## Limitaciones y advertencias
- Licencia no disponible: no se han especificado términos de uso comercial ni de redistribución; conviene contactar con el autor antes de un despliegue en producción.
- Idiomas: la shortlist de drafting de 49.152 tokens está optimizada para inglés; el rendimiento en otros idiomas puede degradarse y la lista oficial de idiomas no está disponible.
- Modalidad limitada: una sola imagen fija (no vídeo, no multi-imagen) por conversación, redimensionada y con relleno a 448×448.
- Tool calling limitado a una llamada por turno; los clientes deben encadenar mensajes `role: "tool"` para completar flujos multi-llamada.
- Al acercarse al límite de 64K se vuelve a decodificación token a token, con caída de throughput respecto a la cifra de 10,20 tokens/s.
- Adapter uncensored fusionado a fuerza 1.1: el comportamiento puede incluir menos rechazos en dominio sensible, con mayor riesgo de contenido inapropiado en producción sin filtros externos.
- Riesgo de alucinación: no se reportan métricas de fidelidad; como modelo generativo con modo de razonamiento, conviene validar salidas en tareas críticas.
- Despliegue ligado a TiinyOS y NPU XH2: no hay instrucciones ni garantías de funcionamiento en GPU consumer, CUDA o runtimes estándar.
- Sin benchmarks académicos publicados: la única cifra de rendimiento procede del benchmark interno del autor sobre 69 chats en inglés.
- Tamaño del repositorio de 24,1 GB: requiere espacio y transferencia considerables, con pasos de importación por SSH documentados por el autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/muslimanim/Muse-Glimmer-1.5-30B-Uncensored-DFlash2-Tiiny-64K
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente para drafting DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Adaptador uncensored de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Versión Original 64K del autor: https://huggingface.co/muslimanim/Muse-Glimmer-1.5-30B-Uncensored-Tiiny-64K
- Web de Tiiny Pocket: https://tiiny.ai
- Documentación para desarrolladores: https://dev.tiiny.ai
