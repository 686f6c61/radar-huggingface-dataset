# 321samthakur/Qwen3-0.6B-VEC

## Resumen

Qwen3-0.6B-VEC es una conversión cuantizada del modelo Qwen3-0.6B de Alibaba Qwen, empaquetada en el formato propietario `.vec` para su ejecución en el runtime Vectra sobre Android (Kotlin) o mediante la herramienta `llm_cli` de Vectra. El modelo resuelve el problema de desplegar un LLM de 0,6 mil millones de parámetros completamente en dispositivo (on-device) en teléfonos Android `arm64-v8a` con `minSdk 29`, sin depender de infraestructura en la nube ni de runtimes como Transformers o LiteRT.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: la distribución de modelos pequeños cuantizados en formatos específicos para inferencia local en móvil. El repositorio ofrece dos variantes (INT4 de 323,6 MiB e INT8 de 607,8 MiB), cada una autocontenida con pesos, tokenizador y plantilla de chat. La licencia Apache 2.0 y el tamaño reducido lo hacen atractivo para prototipos de asistentes offline, aunque el formato `.vec` limita su portabilidad fuera del ecosistema Vectra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de API usa `maxCtx = 2048` |
| Tipos de cuantizacion | INT4 (grupos de 32 pesos con escala fp16, embeddings 4-bit) e INT8 (escalas cada 32 valores, pesos y embeddings 8-bit) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vec` (formato propietario de Vectra; no es safetensors, GGUF ni LiteRT) |

## Arquitectura y entrenamiento

El modelo es una conversión directa de Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. La información disponible no detalla la arquitectura interna (número de capas, cabezas de atención, dimensiones ocultas) ni los datos de entrenamiento originales (número de tokens, composición del corpus, uso de RLHF o DPO). Se hereda la arquitectura y el entrenamiento del modelo base publicado por Qwen.

La innovación técnica de esta conversión reside en el formato `.vec` y su runtime: cada archivo empaqueta pesos, tokenizador y plantilla de chat en un único binario que Vectra mapea en memoria (`memory-mapped`). En la variante INT4, cada grupo de 32 pesos comparte una escala en media precisión y se empaquetan cuatro filas juntas para optimizar los productos escalares en CPU con NEON. El runtime soporta backend CPU (NEON en ARM) y Vulkan para GPU, con selección automática mediante `LlmBackend.AUTO`. El modelo conserva el modo de razonamiento de Qwen3, que emite un bloque con etiquetas think antes de la respuesta y puede desactivarse añadiendo el sufijo `/no_think` al mensaje del usuario.

## Capacidades

- Generación de texto autoregresiva con streaming de tokens UTF-8 mediante `generateStream` (Flow de Kotlin).
- Modo de razonamiento (thinking) heredado de Qwen3, controlable con el sufijo `/no_think` en el mensaje de usuario.
- Aplicación automática de la plantilla de chat almacenada dentro del archivo `.vec` (roles `system`, `user`, `assistant`).
- Control de generación mediante parámetros: `maxNewTokens`, `temperature`, `topK`, `topP`, `repetitionPenalty`, `seed` y decodificación greedy con `temperature <= 0`.
- Inferencia en dispositivo Android (`arm64-v8a`, `minSdk 29`) con backend CPU NEON o GPU Vulkan.
- Cancelación de generación en curso (`cancel()`) y liberación de recursos (`close()`).
- Estadísticas de rendimiento en tiempo real: TTFT, prefill tok/s, decode tok/s y RSS (`getStats()`).
- Benchmark sintético integrado (`runBenchmark(prefillTokens, decodeTokens)`).
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso en la información proporcionada.

## Casos de uso

- Asistentes offline en Android: integrar `LlmEngine` en una app Kotlin para ofrecer respuestas generadas localmente sin conexión a red, usando el archivo INT4 de 323,6 MiB para minimizar el tamaño de descarga y el consumo de almacenamiento.
- Autocompletado y sugerencias de texto en teclados o editores móviles: el modelo puede generar continuaciones cortas (`maxNewTokens` bajo) con baja latencia en CPU NEON, apropiado para sugerencias en tiempo real dentro de una app de productividad.
- Chatbots de soporte embebidos en aplicaciones: gestionar conversaciones multi-turno con `ChatMessage` de rol `system`, `user` y `assistant`, aplicando la plantilla de chat incluida en el `.vec` y limitando el contexto a `maxCtx = 2048` tokens.
- Prototipado de agentes con razonamiento en dispositivo: aprovechar el modo thinking de Qwen3 para tareas de razonamiento paso a paso en entornos sin conectividad, desactivándolo con `/no_think` cuando se prioriza latencia sobre profundidad.
- Evaluación comparativa de cuantizaciones en móvil: usar `runBenchmark` y `getStats()` para medir TTFT y throughput entre INT4 e INT8 en distintos dispositivos Android y decidir el compromiso tamaño/calidad.
- Generación de texto en aplicaciones de notas o diarios: resumir o reformular contenido introducido por el usuario localmente, manteniendo los datos en el dispositivo y evitando el envío a servicios externos.
- Integración en pipelines de CI para apps Android: verificar mediante `llm_cli` de Vectra (fuera del dispositivo) que el `.vec` carga correctamente y produce salidas esperadas antes de empaquetarlo en el APK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye una API de benchmark sintético (`runBenchmark(prefillTokens, decodeTokens)`) y métricas en tiempo real (`getStats()` con TTFT, prefill tok/s, decode tok/s y RSS), pero no se proporcionan valores numéricos medidos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo INT4 ocupa 323,6 MiB y el INT8 607,8 MiB; al mapearse en memoria, el consumo de RSS será del orden del tamaño del archivo más overhead del runtime (no se publican cifras exactas de RSS).
- GPU recomendadas: no aplica en el sentido de datacenter; el runtime está orientado a GPU integradas de móviles Android vía Vulkan. No se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el modelo está diseñado para teléfonos Android `arm64-v8a` con `minSdk 29`; no se documenta soporte para GPU de escritorio.
- Opciones de despliegue: runtime Vectra mediante la librería Android `mengine-release.aar` (clase `com.mengine.LlmEngine`, incluye `libllm_jni.so`) o la herramienta `llm_cli` de Vectra. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput estimados: no disponibles; el modelo expone `getStats()` y `runBenchmark()` para medirlos en el dispositivo concreto.
- Backends de ejecución: `LlmBackend.AUTO` (CPU ARM NEON optimizado), `LlmBackend.CPU` y `LlmBackend.VULKAN` (GPU).
- Hilos: `nThreads = 0` selecciona automáticamente el número de núcleos grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-VEC (este) | 0,6B | No disponible (ejemplo con 2048) | `.vec` (Vectra) | Apache 2.0 | Hugging Face, runtime Vectra Android |
| Qwen3-0.6B (base) | 0,6B | No disponible en esta ficha | safetensors (Transformers) | Apache 2.0 | Hugging Face |
| Alternativas cuantizadas en GGUF de modelos ~0,5-1B | 0,5-1B | Variable | GGUF | Variable | Hugging Face, llama.cpp/Ollama |

La comparativa con alternativas concretas (por ejemplo, versiones GGUF de Qwen3-0.6B o modelos similares de 0,5-1B) no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el formato `.vec` y el runtime Vectra, que sacrifican portabilidad (no funciona con Transformers, llama.cpp ni LiteRT) a cambio de un despliegue optimizado en Android.

## Limitaciones y advertencias

- El formato `.vec` es propietario de Vectra: no se puede cargar con Transformers, llama.cpp, Ollama, LiteRT ni vLLM, lo que limita la portabilidad y ata el modelo al runtime `mengine-release.aar` o a `llm_cli`.
- El modelo base tiene solo 0,6 mil millones de parámetros, por lo que su capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas es limitada en comparación con modelos de mayor tamaño; el riesgo de alucinación es alto en tareas que requieren conocimiento específico.
- La cuantización INT4 reduce la resolución de pesos y embeddings (escalas cada 32 valores); el autor advierte explícitamente que INT8 ofrece mayor resolución de pesos pero "no garantiza mejores respuestas".
- El contexto de ejemplo es `maxCtx = 2048`, lo que restringe conversaciones largas y documentos extensos; no se documenta la longitud máxima real soportada.
- Los idiomas soportados no están documentados; no se puede asumir un rendimiento multilingüe fiable sin evaluación previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación comunitaria; conviene evaluar la calidad de las salidas antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el runtime Vectra (`mengine-release.aar`) tenga términos compatibles, ya que su licencia no se documenta en la información proporcionada.
- En Android, el archivo `.vec` debe residir en una ruta real del sistema de archivos (no un `content://` URI) porque Vectra lo mapea en memoria; esto condiciona el almacenamiento y la gestión de permisos.
- `LlmEngine` debe construirse fuera del hilo principal (`Dispatchers.IO`) y cerrarse con `close()` para liberar recursos; un uso incorrecto puede provocar fugas de memoria o bloqueos de la interfaz.
- El modo thinking de Qwen3 puede añadir latencia y tokens extra; si no se necesita, debe usarse `/no_think` y filtrar el bloque con etiquetas think en la interfaz.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/321samthakur/Qwen3-0.6B-VEC
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Descarga directa INT4: https://huggingface.co/321samthakur/Qwen3-0.6B-VEC/resolve/main/qwen3-0.6b-int4.vec
- Librería Android Vectra (`mengine-release.aar`): https://huggingface.co/321samthakur/Qwen3-0.6B-VEC/resolve/main/mengine-release.aar
- Ejemplo de integración (`Example.kt`): https://huggingface.co/321samthakur/Qwen3-0.6B-VEC/blob/main/Example.kt
