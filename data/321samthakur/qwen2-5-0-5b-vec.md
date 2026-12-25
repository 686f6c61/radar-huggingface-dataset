# 321samthakur/Qwen2.5-0.5B-VEC

## Resumen

Qwen2.5-0.5B-VEC es una conversion cuantizada del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicada por el usuario 321samthakur el 22 de diciembre de 2026. No es un modelo nuevo, sino un empaquetado en formato propietario `.vec` disenado para ejecutarse con el runtime Vectra en Android (Kotlin) o mediante la herramienta `llm_cli` de Vectra. El modelo conserva la arquitectura y los pesos del Qwen2.5-0.5B-Instruct original con distintos niveles de cuantizacion (INT4, mixed precision y FP16).

El problema que resuelve es la inferencia LLM completamente offline en dispositivos Android arm64-v8a, con `minSdk 29` y ficheros que van desde 268,9 MiB (INT4-fast) hasta 946,1 MiB (FP16). Resulta relevante porque permite desplegar generacion de texto en movil sin conectividad y sin depender de stacks como llama.cpp, LiteRT o Transformers: cada fichero `.vec` incluye pesos, tokenizador y plantilla de chat, y se carga con la API `com.mengine.LlmEngine` del AAR `mengine-release.aar`.

El contexto operativo documentado en el ejemplo de la model card es de 2048 tokens (`maxCtx = 2048`), con backend CPU NEON por defecto o Vulkan para GPU. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) heredada de Qwen2.5-0.5B-Instruct |
| Parametros totales | ~0.5B (heredados del modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en el ejemplo de la model card (maxCtx configurable) |
| Tipos de cuantizacion | INT4 (grupos de 32 con escala, embeddings INT4 o INT8), mixed precision INT4/INT8 (q4hq), FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.vec` (formato propietario del runtime Vectra; no es safetensors ni GGUF ni LiteRT) |

Tamano del repositorio: 2,1 GB. Tamanos de los ficheros individuales documentados: `qwen2.5-0.5b-int4-fast.vec` (268,9 MiB), `qwen2.5-0.5b-int4.vec` (333,8 MiB), `qwen2.5-0.5b-q4hq.vec` (454,6 MiB) y `qwen2.5-0.5b-fp16.vec` (946,1 MiB).

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-0.5B-Instruct original (transformer decoder-only de la familia Qwen2), sin cambios estructurales. El autor solo reporta el proceso de conversion y cuantizacion: para las variantes INT4, los pesos se agrupan en bloques de 32 que comparten una escala, y el conversor prueba varios umbrales de clipping y ajusta las escalas para minimizar el error cuadratico de reconstruccion de pesos. La variante `q4hq` es de precision mixta y mantiene en INT8 las proyecciones de atencion y las proyecciones gate y down del feed-forward; el autor advierte explicitamente de que el nombre del perfil no es una medida de precision. No hay entrenamiento adicional, ajuste fino, RLHF ni DPO en este repositorio: la informacion disponible solo describe la conversion desde el checkpoint base.

Cada fichero `.vec` empaqueta pesos, tokenizador y plantilla de chat, y el runtime aplica la plantilla automaticamente. El ejemplo de integracion usa `maxCtx = 2048`, `nThreads = 0` (auto, usando el numero de nucleos big), backend `LlmBackend.AUTO` (CPU NEON optimizado) o `LlmBackend.VULKAN` para GPU, con parametros de muestreo `maxNewTokens`, `temperature`, `topK`, `topP`, `repetitionPenalty` y `seed` (con `temperature <= 0` para decodificacion greedy). No se mencionan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato chat, con roles `system`, `user` y `assistant` y plantilla de chat embebida en el `.vec`.
- Streaming de tokens mediante `generateStream`, que devuelve un `Flow<String>` frio con fragmentos de texto UTF-8.
- Decodificacion configurable: greedy (`temperature <= 0`) o muestreo con `topK`, `topP`, `repetitionPenalty` y `seed`.
- Metricas de ejecucion via `getStats()`: TTFT en milisegundos, `prefillTokPerSec`, `decodeTokPerSec` y RSS en MiB.
- Cancelacion de generacion desde el hilo de UI con `engine.cancel()` o cancelando la corrutina recolectora.
- Ejecucion offline en Android `arm64-v8a` con `minSdk 29`, con backend CPU NEON o Vulkan.
- No se documentan tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion del repositorio.

## Casos de uso

- Asistente conversacional offline en aplicaciones Android: el modelo se carga desde `getExternalFilesDir(null)` y responde con streaming en movil sin conexion, usando la variante INT4-fast (268,9 MiB) para minimizar el peso de la aplicacion. Es adecuado porque el fichero incluye tokenizador y plantilla de chat y el AAR expone una API corrutina directa.
- Autocompletado y generacion de texto en apps de notas o mensajeria: con `maxCtx = 2048` y decodificacion greedy se pueden generar continuaciones deterministas y cortas en el dispositivo, sin enviar datos del usuario a la nube.
- Dictado offline asistido o transcripcion posterior anotada: si la app ya dispone de un motor ASR en movil, este modelo puede reformatear, resumir o responder preguntas sobre el texto transcrito localmente, manteniendo la privacidad.
- Chat de soporte dentro de una app sin red: la variante `q4hq` (454,6 MiB) ofrece mayor precision que INT4 a cambio de peso, adecuada para respuestas mas estables en conversaciones multi-turno de hasta 2048 tokens.
- Evaluacion comparativa de cuantizaciones en movil: el repositorio ofrece INT4, mixed y FP16 para el mismo modelo base, de modo que un equipo puede medir TTFT, `prefillTokPerSec` y `decodeTokPerSec` con `getStats()` y elegir el fichero con mejor relacion precision/peso.
- Integracion en pipelines de pruebas Android: el ejemplo `Example.kt` y la API `LlmEngine` permiten automatizar pruebas de inferencia en emuladores `arm64-v8a` con `adb push` del `.vec`, util para validar regresiones de calidad de conversion.
- Prototipos de produccion con GPU movil mediante `LlmBackend.VULKAN`: en dispositivos compatibles se puede delegar el calculo a la GPU y contrastar latencia frente al backend CPU NEON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta cifras de MMLU, HumanEval, GSM8K ni de ningun otro benchmark, y advierte que el nombre del perfil `q4hq` no constituye una medida de precision. Las unicas metricas descritas son las que el runtime expone en tiempo de ejecucion (`ttftMs`, `prefillTokPerSec`, `decodeTokPerSec`, `rssMb`) mediante `getStats()`, sin valores concretos publicados.

## Requisitos de hardware

- Dispositivo Android `arm64-v8a` (telefono o emulador) con `minSdk 29`; el runtime Vectra esta distribuido como AAR (`mengine-release.aar`) con `libllm_jni.so`.
- Almacenamiento: 268,9 MiB (INT4-fast), 333,8 MiB (INT4), 454,6 MiB (q4hq) o 946,1 MiB (FP16) por fichero `.vec`, mas memoria de trabajo del proceso.
- Memoria: el runtime mapea en memoria (`mmap`) el `.vec`; la RSS se puede consultar con `getStats().rssMb`. No se publican cifras de RAM recomendada.
- Backend de ejecucion: CPU NEON optimizada (`LlmBackend.CPU` o `AUTO`) o GPU Vulkan (`LlmBackend.VULKAN`).
- GPU de escritorio (A100, H100, RTX 4090): no aplica en la informacion disponible, ya que el runtime documentado es el de Android; no hay soporte descrito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores medidos; el runtime reporta TTFT, tokens/s de prefill y de decode en cada ejecucion.
- Hilos: `nThreads = 0` selecciona automaticamente el numero de nucleos big del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B-VEC (este) | ~0.5B | 2048 en el ejemplo | `.vec` (INT4, mixed, FP16) | Vectra (Android Kotlin / `llm_cli`) | Apache-2.0 | Repositorio HF, 0 descargas, 0 likes |
| Qwen2.5-0.5B-Instruct | 0.5B | no disponible en la informacion | safetensors/Transformers | Transformers, runtimes compatibles | Apache-2.0 | Repositorio oficial de Qwen, referencia del modelo base |
| Otras conversiones cuantizadas de Qwen2.5-0.5B (GGUF, LiteRT) | ~0.5B | depende del runtime | GGUF / LiteRT | llama.cpp, LiteRT, Ollama | Apache-2.0 | No verificado en la informacion proporcionada |

La diferencia principal frente al modelo base es el formato y el runtime: este repositorio no es un checkpoint de Transformers ni de LiteRT, y solo se ejecuta con Vectra. No hay datos de rendimiento comparado en la informacion disponible.

## Limitaciones y advertencias

- El modelo es una conversion cuantizada de Qwen2.5-0.5B-Instruct; los errores de cuantizacion, especialmente en INT4 con embeddings INT4, pueden degradar la calidad frente al FP16 de referencia que ofrece el propio repositorio.
- No funciona con Transformers, llama.cpp ni LiteRT: los ficheros `.vec` solo son compatibles con el runtime Vectra, lo que introduce dependencia de una libreria de terceros con escasa traccion (0 descargas, 0 likes en el momento de la ficha).
- El modelo base tiene 0,5B de parametros: el riesgo de alucinacion y la profundidad de razonamiento son propios de modelos pequenos, y no se publican evaluaciones que acoten su calidad.
- Contexto operativo reducido: el ejemplo documenta `maxCtx = 2048`; no se indica si el runtime soporta ventanas mayores.
- Idiomas soportados: no disponibles en la informacion del repositorio; no se puede asumir un buen rendimiento en castellano.
- No se documentan tool calling, agentes ni capacidades multimodales, por lo que no es apto para esas tareas sin trabajo adicional.
- La variante `q4hq` no es una garantia de precision superior: el propio autor indica que el nombre del perfil no es una medida de precision.
- La API exige una ruta de fichero real en disco (`getExternalFilesDir`), no un URI `content://`, por el mapeo en memoria del `.vec`.
- Licencia Apache-2.0: no hay restricciones conocidas para uso comercial, pero conviene verificar los terminos del runtime Vectra (`mengine-release.aar`), cuya licencia no se detalla en la informacion disponible.
- Repositorio reciente (creado el 22 de diciembre de 2026) y sin comunidad documentada: no hay historial de mantenimiento ni de correcciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/321samthakur/Qwen2.5-0.5B-VEC
- Fichero INT4-fast: https://huggingface.co/321samthakur/Qwen2.5-0.5B-VEC/resolve/main/qwen2.5-0.5b-int4-fast.vec
- Fichero INT4: https://huggingface.co/321samthakur/Qwen2.5-0.5B-VEC/resolve/main/qwen2.5-0.5b-int4.vec
- Fichero q4hq: https://huggingface.co/321samthakur/Qwen2.5-0.5B-VEC/resolve/main/qwen2.5-0.5b-q4hq.vec
- Fichero FP16: https://huggingface.co/321samthakur/Qwen2.5-0.5B-VEC/resolve/main/qwen2.5-0.5b-fp16.vec
- Libreria Android Vectra: https://huggingface.co/321samthakur/Qwen2.5-0.5B-VEC/resolve/main/mengine-release.aar
- Ejemplo de integracion Kotlin: https://huggingface.co/321samthakur/Qwen2.5-0.5B-VEC/blob/main/Example.kt
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
