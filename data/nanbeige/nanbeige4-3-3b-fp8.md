# Nanbeige/Nanbeige4.3-3B-FP8

## Resumen

Nanbeige4.3-3B-FP8 es la versión cuantizada en FP8 de Nanbeige4.3-3B, un modelo de lenguaje de tipo transformer denso desarrollado por Nanbeige (organización china con presencia en Hugging Face, ModelScope y GitHub). El modelo base cuenta con 3.000 millones de parámetros no de embedding (4.170 millones totales según los pesos en safetensors) y una ventana de contexto de hasta 524.288 tokens (512K), lo que lo sitúa en una categoría poco habitual para su tamaño. Esta variante FP8 aplica cuantización de pesos por bloques finos de 128×128 en formato E4M3 con cuantización dinámica de activaciones, orientada a GPUs NVIDIA con Tensor Cores FP8 nativos (Hopper, Ada Lovelace y Blackwell).

El modelo está diseñado explícitamente para cargas de trabajo agénticas: soporta tool calling (con formatos XML y JSON), modo de razonamiento configurable mediante `enable_thinking` y preservación de trazas de razonamiento entre turnos mediante `preserve_thinking`, pensado para agentes multi-turno y tareas de oficina o programación. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y está disponible en múltiples formatos (BF16, FP8, INT8, INT4, GGUF y DFlash2).

La relevancia de esta ficha radica en que combina un tamaño contenido (apto para una sola GPU) con contexto de 512K y capacidades de agente, todo servible con SGLang y vLLM mediante caché KV en `fp8_e4m3`. El checkpoint FP8 ocupa 4,84 GiB, lo que reduce sustancialmente los requisitos de memoria frente a la versión BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 4.169.800.704 (3B no de embedding según el autor) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 524.288 tokens (512K) |
| Tipos de cuantización | FP8 (E4M3, bloques 128×128 de pesos, activaciones dinámicas), caché KV `fp8_e4m3`; otras variantes del modelo base: BF16, INT8, INT4, GGUF, DFlash2 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint FP8 de 4,84 GiB) |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo base es un transformer de 3B parámetros no de embedding con soporte de contexto largo de hasta 512K tokens. No se detalla en la model card proporcionada la composición interna de la arquitectura (número de capas, dimensiones ocultas, tipo de atención, uso de atención lineal o híbrida) ni los datos de entrenamiento (número de tokens, composición del dataset, si hubo RLHF, DPO u otras etapas de alineación). Estos datos deben consultarse en la model card del modelo base Nanbeige4.3-3B, no incluida en la información proporcionada.

La innovación técnica destacable de esta variante es la cuantización FP8 con granularidad de bloque 128×128 y cuantización dinámica de activaciones, que preserva la precisión numérica mejor que una cuantización por tensor o por canal, y que se combina con caché KV también en FP8. El modelo incluye plantilla de chat con opciones explícitas para modo de razonamiento (`enable_thinking`), preservación de trazas de razonamiento entre turnos (`preserve_thinking`) y tool calling con formato XML o JSON. Los parsers de razonamiento y tool calling están integrados tanto en SGLang (`--reasoning-parser nanbeige`, `--tool-call-parser nanbeige`) como en vLLM (parsers de la familia Qwen3).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento explícito configurable: modo thinking activado por defecto (`enable_thinking=True`) y modo rápido sin razonamiento (`enable_thinking=False`).
- Tool calling / function calling con formato XML (recomendado) o JSON, integrado en SGLang y vLLM mediante parsers dedicados.
- Soporte de agentes multi-turno: la opción `preserve_thinking=True` mantiene las trazas de razonamiento de turnos anteriores, pensada para uso de herramientas encadenado, tareas de oficina y agentes de programación.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- No se mencionan capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Agentes de tool calling en producción: con `preserve_thinking=True`, formato XML y hasta 65.536 tokens de nueva generación, el modelo puede encadenar llamadas a herramientas en conversaciones multi-turno manteniendo el hilo de razonamiento, lo que encaja en asistentes que consultan APIs o bases de datos.
- Análisis de documentos largos: la ventana de 512K tokens permite procesar contratos, informes o expedientes completos en una sola pasada sin fragmentación, con caché KV en FP8 para contener el consumo de memoria.
- Asistencia a programación en pipelines: el soporte de tool calling y los parsers de vLLM (`qwen3_coder`) permiten integrarlo en flujos de CI/CD o entornos de edición para generar y revisar código, aunque su tamaño de 3B limita la profundidad frente a modelos mayores.
- Atención al cliente automatizada en inglés y chino: el modo no-thinking (`enable_thinking=False`) ofrece respuestas rápidas de baja latencia para conversaciones de soporte, mientras que el modo thinking se reserva para consultas complejas.
- Despliegue en una sola GPU con SGLang o vLLM: el checkpoint FP8 de 4,84 GiB y la caché KV `fp8_e4m3` permiten servir el modelo en GPUs como L40S o RTX 4090, útil para prototipos y entornos con presupuesto de hardware ajustado.
- Extracción de información estructurada: el tool calling con formato JSON facilita generar salidas estructuradas (por ejemplo, campos de formularios o registros) a partir de texto libre, con el parser correspondiente en el servidor de inferencia.
- Razonamiento matemático y lógico en modo thinking: la configuración recomendada para tareas de razonamiento (temperatura 0,6, top_p 0,95, top_k 20, hasta 131.072 tokens nuevos) está pensada para problemas que requieren cadenas de razonamiento largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 4,84 GiB; con caché KV en FP8 y margen para activaciones, se recomienda al menos 8-10 GB de VRAM para contexto moderado, y más para contextos cercanos a 512K (no se dispone de cifras exactas de consumo por token de contexto).
- GPUs recomendadas: NVIDIA Hopper (H100, H800, H20), Ada Lovelace (L40S, RTX 4090) y Blackwell (SM89+), al requerir Tensor Cores FP8 nativos.
- Cabe en GPU de consumo: sí, en RTX 4090 (Ada Lovelace) gracias al soporte FP8; no se garantiza en GPUs sin Tensor Cores FP8.
- Opciones de despliegue: SGLang (`--kv-cache-dtype fp8_e4m3`, `--mem-fraction-static 0.8`) y vLLM (`--kv-cache-dtype fp8`, `--gpu-memory-utilization 0.8`), ambos con `--trust-remote-code` y parsers de razonamiento y tool calling. También existe variante GGUF para llama.cpp u Ollama, aunque esta ficha cubre la variante FP8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa de categoría (modelos densos de ~3B con contexto largo y soporte de tool calling), podrían considerarse familias como Qwen2.5-3B o Llama-3.2-3B, pero sus parámetros, contexto, rendimiento y licencia no se detallan aquí y deben verificarse en sus respectivas fichas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-FP8 | 4,17B totales (3B no embedding) | 512K | Apache 2.0 | Hugging Face, ModelScope |
| Alternativas de ~3B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas: solo inglés y chino según la model card; el rendimiento en castellano no está documentado y probablemente sea limitado.
- Alucinación: no se han publicado evaluaciones de fiabilidad ni tasas de alucinación; en un modelo de 3B el riesgo es inherentemente mayor que en modelos de mayor tamaño.
- Sesgos: no se documentan sesgos conocidos ni procesos de mitigación en la información disponible.
- Contexto: aunque se anuncia soporte de 512K tokens, no se detalla la degradación de rendimiento en contextos muy largos ni el consumo de memoria asociado.
- Hardware: la variante FP8 requiere GPUs con Tensor Cores FP8 (Hopper, Ada Lovelace, Blackwell); en GPUs anteriores no funcionará de forma nativa.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de las dependencias (por ejemplo, `trust-remote-code` implica ejecutar código del repositorio).
- Producción: el modelo tiene pocas descargas y likes en el momento de la ficha (0 descargas, 1 like), lo que indica escasa validación comunitaria; se recomienda evaluar exhaustivamente antes de desplegarlo.
- No se dispone de información sobre el proceso de alineación (RLHF/DPO) ni sobre salvaguardas de contenido.

## Enlaces

- Modelo FP8 en Hugging Face: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-FP8
- Modelo base BF16: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Variante INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Variante GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Variante DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Organización en Hugging Face: https://huggingface.co/Nanbeige
- Organización en ModelScope: https://modelscope.cn/organization/nanbeige
- Repositorio GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
