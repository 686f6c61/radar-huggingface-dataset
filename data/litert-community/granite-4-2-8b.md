# litert-community/granite-4.2-8b

## Resumen
`litert-community/granite-4.2-8b` es una conversión cuantizada en int4 del modelo `ibm-granite/granite-4.2-8b` de IBM, empaquetada en el formato `.litertlm` para el runtime LiteRT-LM de Google. Su propósito es ejecutar un modelo de 8.000 millones de parámetros con capacidad de razonamiento en equipos de escritorio (macOS con GPU Apple y Linux x86-64 en CPU), sin depender de infraestructura de servidor. Se publica bajo licencia Apache 2.0 y se distribuye en dos archivos de unos 5,16 GB cada uno.

El modelo está orientado a inferencia en el borde (*on-device*, *edge*) y expone el razonamiento en un canal separado (`thought`) del canal de respuesta. La conversión no altera los pesos del modelo base: los dos archivos contienen los mismos pesos y la misma precisión int4, y solo difieren en cómo resuelven el paso de decodificación (uno toma el embedding del embedder separado y el otro hace una búsqueda interna del token id). La ficha documenta tanto las verificaciones realizadas por el autor como las limitaciones conocidas del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `ibm-granite/granite-4.2-8b`; la model card de esta conversión no detalla la arquitectura) |
| Parametros totales | 8B (según el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (límite del runtime; solicitudes mayores se recortan con aviso en el log) |
| Tipos de cuantizacion | int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos archivos: `granite-4.2-8b_int4.litertlm` (5.155.864.576 bytes) y `granite-4.2-8b_int4_decode-lookup.litertlm` (5.156.896.768 bytes) |

## Arquitectura y entrenamiento
Esta ficha corresponde a una conversión, no a un entrenamiento nuevo. Los pesos provienen de `ibm-granite/granite-4.2-8b` y se han cuantizado a int4 para el runtime LiteRT-LM (librería `litert-lm`, API `litert-lm-api` 0.21.0 en las pruebas). La model card no documenta la arquitectura interna del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos deben consultarse en la ficha del modelo original de IBM.

La diferencia técnica entre los dos artefactos es únicamente el paso de decodificación: `granite-4.2-8b_int4_decode-lookup.litertlm` recibe el token id y resuelve su embedding dentro del propio grafo de decodificación, mientras que `granite-4.2-8b_int4.litertlm` obtiene el embedding del embedder separado. Ambos archivos se verificaron con hashes sha256 publicados en la model card. El modelo expone un canal `thought` para el razonamiento separado del contenido de la respuesta, y el runtime admite la opción `extra_context={"enable_thinking": ...}` en `create_conversation`.

## Capacidades
- Generación de texto en inglés (el ejemplo de la model card es una pregunta aritmética en inglés) y razonamiento explícito en un canal `thought` independiente del texto de respuesta.
- Razonamiento aritmético y de sentido común de nivel básico: en las pruebas del autor respondió correctamente a 9 preguntas fijas en Mac (GPU) y 8 en Linux x86-64 (CPU, 4 hilos).
- Modo de razonamiento activado por defecto: en todas las pruebas del autor el modelo razonó antes de responder; se recomienda un presupuesto de salida de al menos 2.048 tokens.
- Control del modo de razonamiento mediante `enable_thinking` en `create_conversation` (con resultados idénticos en `granite-4.2-8b_int4_decode-lookup.litertlm` y sin efecto observable en `granite-4.2-8b_int4.litertlm` en las pruebas del autor).
- Conversaciones multi-turno mediante `engine.create_conversation()`.
- Soporte de *tool calling*: no verificado; la model card indica explícitamente que ninguno de los dos archivos se probó con llamadas a herramientas.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).

## Casos de uso
- Asistente local de razonamiento en estación de trabajo: ejecutar el modelo con el backend GPU en un Mac con Apple Silicon (M4 Max verificado) para resolver preguntas que requieren varios pasos, aprovechando el canal `thought` para separar el razonamiento de la respuesta final.
- Inferencia en servidor Linux sin GPU: el archivo funciona con el backend CPU en x86-64 (verificado con 4 hilos y 8/8 respuestas correctas), lo que permite desplegar el modelo en máquinas sin acelerador visible.
- Procesamiento por lotes de preguntas cortas con presupuesto de salida amplio: dado que el modelo razona antes de cada respuesta, encaja en tareas donde se puede asignar un límite de 2.048 tokens o más por consulta (clasificación razonada, resolución de problemas aritméticos, explicaciones paso a paso).
- Prototipado de aplicaciones *on-device* con LiteRT-LM: usar la API `litert_lm` en Python para integrar el modelo en aplicaciones de escritorio con `cache_dir=":nocache"` y control explícito del backend (GPU o CPU).
- Evaluación comparativa de cuantización int4: comparar el comportamiento de los dos artefactos (embedder separado frente a búsqueda de embedding en el grafo de decodificación) en el mismo *prompt* para medir diferencias de latencia y de estabilidad en conversaciones multi-turno.
- Escenarios descartados por el propio autor: no es adecuado para móviles Android (cada archivo de 5,16 GB supera el mayor archivo probado con éxito en un Galaxy S26 con Snapdragon SM8850, que fue de 4,54 GB) ni para contextos superiores a 4.096 tokens.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pruebas cualitativas de corrección con preguntas fijas:

| Archivo | Máquina | Backend | Runtime | Resultado |
|---|---|---|---|---|
| `granite-4.2-8b_int4.litertlm` | Mac (Apple M4 Max) | GPU | `litert-lm-api` 0.21.0 | 9/9 preguntas fijas correctas |
| `granite-4.2-8b_int4.litertlm` | x86-64 Linux, 4 hilos | CPU | `litert-lm-api` 0.21.0 | 8/8 preguntas correctas, sin errores de token inválido en el log |
| `granite-4.2-8b_int4_decode-lookup.litertlm` | Mac (Apple M4 Max) | GPU | `litert-lm-api` 0.21.0 | 9/9 preguntas fijas correctas |
| `granite-4.2-8b_int4_decode-lookup.litertlm` | x86-64 Linux, 4 hilos | CPU | `litert-lm-api` 0.21.0 | 8/8 preguntas correctas |

No se reportan métricas de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware
- Tamaño de cada archivo: 5.155.864.576 bytes (`granite-4.2-8b_int4.litertlm`) y 5.156.896.768 bytes (`granite-4.2-8b_int4_decode-lookup.litertlm`), es decir, unos 5,16 GB en disco; esa cifra es también la referencia mínima de memoria para cargar los pesos.
- GPU recomendada: Apple Silicon con Metal (verificado en un Mac con Apple M4 Max, backend GPU).
- CPU: x86-64 Linux con al menos 4 hilos (verificado con el backend CPU).
- No cabe en móviles Android: el mayor archivo probado con éxito en un Galaxy S26 (Snapdragon SM8850) fue de 4,54 GB, por debajo de los 5,16 GB de estos archivos.
- Sin GPU visible o con GPU solo software: en la máquina x86-64 Linux probada, el backend GPU seleccionó el adaptador Vulkan software llvmpipe y la creación del motor falló con `LiteRtLmError`; el log previo indicó "Buffer with size - 205520896 bytes can not be created. Max buffer size for this GPU - 134217728 bytes". En ese caso hay que usar el backend CPU.
- Despliegue: runtime LiteRT-LM (`litert-lm-api` 0.21.0 verificado; librería Python `litert_lm`), con `lm.Engine(ruta, backend=lm.Backend.GPU(), cache_dir=":nocache")`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no se publican cifras).

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de modelos comparables en el mismo formato `.litertlm` ni métricas que permitan una comparación cuantitativa. Como referencia estructural, el modelo base sin cuantizar es `ibm-granite/granite-4.2-8b` (mismos pesos, licencia Apache 2.0, sin conversión a LiteRT-LM), pero no se dispone de sus especificaciones ni de sus resultados en esta ficha.

## Limitaciones y advertencias
- Contexto limitado a 4.096 tokens: una solicitud de `max_num_tokens=838861` se rebajó a 4.096 con un aviso en el log y el motor se abrió sin error, por lo que el recorte es silencioso salvo por el log.
- Presupuesto de salida insuficiente: el modelo razona antes de cada respuesta; con menos de 2.048 tokens de salida es probable que la respuesta quede truncada.
- *Tool calling* no verificado en ninguno de los dos archivos.
- Límite de diez minutos: en otras versiones del runtime (0.18.1, 0.19.0, 0.20.0) un `send_message` bloqueante falló con `DEADLINE_EXCEEDED` si la respuesta seguía generándose a los 10 minutos; no se comprobó con estos archivos.
- Fallo en cadena tras desbordamiento de contexto: en LiteRT-LM 0.18.1, 0.19.1 y 0.19.2, tras un mensaje que no cabía en el contexto, el siguiente mensaje de la misma conversación también falló (`Task failed with state: 7`); abrir una conversación nueva en el mismo motor sí funcionaba. No comprobado con estos archivos.
- Recarga del razonamiento en la caché KV: con el ajuste por defecto `filter_channel_content_from_kv_cache` en LiteRT-LM 0.19.0 y 0.19.1, una respuesta con `thought` provoca un rebobinado de la caché KV y una recarga sin ese razonamiento antes de dar la respuesta por terminada; en 0.20.0 el código fuente notifica el fin de la respuesta al cliente en *streaming* antes de la recarga en segundo plano. Leído en el código (`runtime/conversation/conversation.cc`), no comprobado con estos archivos.
- Turnos posteriores de la conversación: ambos archivos pasan el *prompt* por un embedder separado. Con otros archivos de ese tipo y LiteRT-LM 0.18.1, cuando una respuesta no tenía `thought`, el runtime insertaba el token de parada de la respuesta anterior en la caché KV con un embedding cero a partir del segundo turno; con `thought` y filtrado por defecto, el segundo turno era limpio y desde el tercero se insertaba con embedding cero el token anterior al punto de rollback. En el código de 0.20.0, un token pendiente sin embedding se busca en el embedder antes del *prefill*. No comprobado con estos archivos.
- GPU software: si el sistema solo ofrece un adaptador Vulkan por software (llvmpipe), la creación del motor con backend GPU falla; hay que usar CPU.
- Ruta de modelo inexistente: en Mac, una ruta inválida provoca `LiteRtLmError` con `NOT_FOUND: open() failed: <path>: No such file or directory`.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible.
- Idiomas: no se documenta la cobertura lingüística; las pruebas del autor se hicieron en inglés.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `ibm-granite/granite-4.2-8b` por si añade restricciones adicionales.
- Advertencia de producción: el modelo no está validado para *tool calling*, no se han medido latencia ni throughput, y varias incidencias del runtime están sin comprobar con estos archivos concretos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/litert-community/granite-4.2-8b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
