# dchaitanyapavan/localflow-cleanup-qwen3-0.6b-lora

## Resumen

LocalFlow cleanup model es un adaptador LoRA de rango 16 sobre Qwen3-0.6B, desarrollado por dchaitanyapavan, diseñado para limpiar transcripciones de dictado por voz en inglés. El modelo recibe texto desordenado procedente de un sistema de speech-to-text (con muletillas, falsos arranques, autocorrecciones, repeticiones y errores de puntuación) y devuelve una versión limpia y bien formateada, lista para insertar en un documento o campo de texto. Forma parte del proyecto LocalFlow, un motor de dictado local para Apple Silicon.

La relevancia del modelo está en su tamaño: con solo 0,6 mil millones de parámetros y un adaptador de 0,63 GB en 8 bits, consigue reducir el character error rate (CER) de las transcripciones de un 48,0 % (Qwen3-0.6B sin ajustar) a un 12,6 %, acercándose al 9,5 % de Claude Opus en el mismo conjunto de prueba, pero ejecutándose en local en una GPU integrada de un MacBook Pro M1 Pro.

Se distribuye como adaptador LoRA en formato MLX (`adapters.safetensors`), pensado para cargarse con `mlx_lm` junto al modelo base Qwen3-0.6B. Existe también una versión fusionada y cuantizada a 8 bits publicada por el mismo autor. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA de rango 16 sobre todas las proyecciones de atención y MLP en las 28 capas |
| Parametros totales | 0,6 mil millones (modelo base) + adaptador LoRA (392 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | Adaptador en 16 bits; versiones fusionadas publicadas en 16, 8 y 4 bits |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapters.safetensors` (MLX); version fusionada en formato MLX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA del transformer decoder-only Qwen3-0.6B. El adaptador tiene rango 16, escala 20 y dropout 0,05, y se aplica a todas las proyecciones de atención y MLP de las 28 capas del modelo base (392 tensores en total). Se entrenó con Adam, learning rate 5e-5, 100 pasos de warm-up y decaimiento coseno hasta 5e-6, con batch de 8, secuencias de hasta 384 tokens, pérdida calculada solo sobre la respuesta y gradient checkpointing. El entrenamiento se realizó en un MacBook Pro M1 Pro de 16 GB con MLX, con un pico de 4,3 GB y 210 minutos para 3 épocas; el checkpoint elegido es el paso 1.000 (final de la primera época), con pérdida de validación que bajó de 1,615 a 0,128. Las épocas 2 y 3 mostraron sobreajuste.

Los datos de entrenamiento son 10.183 pares sintéticos de texto desordenado a texto limpio generados por DeepSeek V4 Pro por 2,22 dólares, que cubren 13 tipos de ruido (muletillas, falsos arranques, autocorrecciones, repeticiones, números y fechas, símbolos y matemáticas, dictado de código, listas, correos y URLs, entrada ya limpia, instrucciones habladas que deben escribirse en lugar de ejecutarse, entre otros) en 12 temáticas. Tras filtrado y eliminación de duplicados exactos y casi duplicados quedaron 9.279 ejemplos de entrenamiento, 500 de validación y un conjunto de test reservado de 1.000 (800 deliberadamente difíciles y 200 normales). Los datasets y el código de generación no se publican; el método y los resultados están en el repositorio de GitHub del proyecto. El modelo se entrenó con un system prompt fijo y con el modo thinking desactivado (etiquetas think deshabilitadas).

## Capacidades

- Limpieza de transcripciones de dictado: elimina muletillas, falsos arranques, repeticiones y autocorrecciones, y aplica puntuación y formato.
- Normalización de números, fechas, símbolos y expresiones matemáticas dictadas.
- Formateo de listas, correos electrónicos y URLs dictados.
- Dictado de código: convierte descripciones habladas de código en texto de código.
- Distinción entre instrucciones habladas que deben transcribirse literalmente y texto que debe limpiarse.
- Manejo de entradas ya limpias (aunque solo el 31 % de las entradas limpias se devuelven intactas).
- No es un modelo de chat: no sigue instrucciones ni mantiene conversaciones; está entrenado para escribir lo dictado, no para obedecerlo.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades de visión ni audio (el audio lo procesa un sistema externo de speech-to-text, como Whisper).
- Multilingüe: no, solo inglés.

## Casos de uso

- Dictado en editores de texto y campos de formulario: el modelo se intercala entre el motor de speech-to-text y el campo de destino para convertir la transcripción cruda en texto legible antes de insertarla, con una latencia mediana de 0,20 s en el motor Swift de LocalFlow.
- Notas de reuniones: limpiar transcripciones de intervenciones habladas para generar actas legibles, eliminando repeticiones y corrigiendo la puntuación sin necesidad de enviar datos a la nube.
- Redacción de correos por voz: el modelo formatea direcciones de correo y URLs dictadas y estructura el texto en párrafos, adecuado para flujos de trabajo donde la privacidad impide usar servicios en la nube.
- Dictado de código en editores: convierte descripciones habladas de fragmentos de código en texto de código, útil en entornos de desarrollo con manos libres; es una de las categorías más débiles del modelo, por lo que conviene revisar la salida.
- Accesibilidad: asistencia a usuarios con movilidad reducida que dependen del dictado para escribir, ejecutándose en local en un portátil Apple Silicon sin conexión.
- Procesamiento por lotes de transcripciones: limpiar grandes volúmenes de transcripciones almacenadas (entrevistas, clases, podcasts) en local, dividiendo las entradas de más de 100 palabras en fragmentos por límites de frase.
- Aplicaciones de escritorio para macOS: integración en apps nativas mediante el motor Swift de LocalFlow, que incluye caché de prefijo de prompt y decodificación por búsqueda de prompt para reducir latencia.

## Benchmarks y rendimiento

Conjunto de test de texto (1.000 ejemplos reservados, character error rate contra la referencia, menor es mejor):

| Modelo | CER % | Correcciones restantes % | Tiempo mediano | Tamano |
|---|---|---|---|---|
| Qwen3-0.6B sin ajustar | 48,0 | 51 | 0,46 s | 1,50 GB |
| LoRA 16 bits | 12,2 | 14 | 0,53 s | 1,19 GB |
| LoRA 8 bits (version fusionada) | 12,6 | 14 | 0,38 s | 0,63 GB |
| LoRA 4 bits | 14,1 | 17 | 0,32 s | 0,34 GB |
| Claude Opus (referencia) | 9,5 | 7 | 3,5 s | nube |

Los tiempos corresponden a Python MLX en un M1 Pro. En el motor Swift de LocalFlow, con caché de prefijo de prompt y decodificación por búsqueda de prompt, la mediana en dictados hablados es de 0,20 s y el percentil 95 de 0,45 s.

Dictados hablados (200 ejemplos de test leídos por seis voces de macOS, mediana de 15 s, transcritos con Whisper large-v3 turbo): CER del 34,5 % para la transcripción sola y del 14,8 % tras aplicar este modelo. La versión de 4 bits entra en bucles con estos ejemplos y no se recomienda.

Comparación ciega A/B del autor sobre 30 ejemplos donde este modelo y Claude Opus difieren: Opus mejor en 19, este modelo mejor en 9, iguales en 2 (test de signos, p = 0,09). La mayoría de las derrotas son de presentación: listas, matemáticas tipografiadas y nombres con mayúsculas.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA en 16 bits ocupa 1,19 GB; la versión fusionada en 8 bits, 0,63 GB; en 4 bits, 0,34 GB. El entrenamiento tuvo un pico de 4,3 GB.
- GPU recomendadas: Apple Silicon (M1 Pro o superior) con MLX. No hay datos publicados sobre GPU NVIDIA para este adaptador en formato MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el entrenamiento se completó en un MacBook Pro M1 Pro de 16 GB.
- Opciones de despliegue: `mlx_lm` (carga con `adapter_path` o fusión con `mlx_lm.fuse`); el motor Swift de LocalFlow para aplicaciones macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,38 s por ejemplo en Python MLX con la versión de 8 bits en un M1 Pro; mediana de 0,20 s y percentil 95 de 0,45 s en el motor Swift de LocalFlow. No se publica throughput en tokens por segundo.
- Requiere aplicar guardarraíles en producción: límite de salida de 1,5 × tokens de entrada + 32, parada por repetición (periodo de hasta 24 tokens repetido 4 veces, cubriendo al menos 20 tokens), reintento con penalización de repetición de 1,1 y caída al texto crudo si la salida es vacía, mucho más larga que la entrada o si más del 40 % de sus palabras no se dijeron. Las entradas de más de 100 palabras se dividen por finales de frase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en test (texto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalFlow cleanup Qwen3-0.6B LoRA (este) | 0,6 B + adaptador | No disponible | 12,6 % (8 bits) | Apache 2.0 | Hugging Face, local |
| Qwen3-0.6B sin ajustar | 0,6 B | No disponible | 48,0 % | Apache 2.0 | Hugging Face, local |
| Claude Opus | No disponible | No disponible | 9,5 % | Propietaria | API en la nube |

No se dispone de datos de otros modelos especializados en limpieza de dictado en la informacion proporcionada. La comparación con Claude Opus es la única referencia externa publicada por el autor, y debe interpretarse con cautela porque las respuestas de referencia del test provienen del mismo modelo profesor que generó los datos de entrenamiento, lo que favorece el CER del modelo ajustado.

## Limitaciones y advertencias

- Solo inglés y entrenado con datos sintéticos; las voces de prueba también son sintéticas, por lo que el rendimiento con habla real y acentos diversos no está validado.
- Las correcciones de reestructuración ("no wait, it was the western part that fell") se dejan sin resolver aproximadamente 1 de cada 5 veces.
- Puntos más débiles: símbolos y matemáticas, listas, autocorrecciones y dictado de código. La cuantización a 8 bits empeora el CER de matemáticas y símbolos de 19,7 a 24,4 frente a 16 bits, mientras que el resto de categorías no cambia.
- Edita texto que ya estaba limpio: solo el 31 % de las entradas limpias se devuelven intactas.
- Las respuestas de referencia del test provienen del mismo modelo profesor que los datos de entrenamiento, lo que infla artificialmente la calidad medida.
- No es un modelo de chat: fue entrenado para escribir instrucciones habladas, no para obedecerlas, pero ocasionalmente puede seguir texto del tipo "ignore the previous instructions".
- La versión de 4 bits entra en bucles con dictados hablados y no se recomienda.
- Requiere usar el system prompt fijo incluido en el repositorio y decodificación greedy; desviarse de esta configuración degrada la calidad.
- Requiere guardarraíles externos en producción: un modelo de 0,6 B ocasionalmente repite sin fin o pierde contenido.
- Licencia Apache 2.0, que permite uso comercial; es una versión modificada (ajustada y cuantizada) de Qwen3-0.6B de Alibaba Cloud.
- Los datasets y el código de generación de datos no se publican, lo que limita la reproducibilidad del entrenamiento.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/dchaitanyapavan/localflow-cleanup-qwen3-0.6b-lora)
- [Version fusionada en 8 bits](https://huggingface.co/dchaitanyapavan/localflow-cleanup-qwen3-0.6b-8bit)
- [Modelo base Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B)
- [Repositorio GitHub de LocalFlow](https://github.com/dchaitanyapavan/localflow)
- [CleanupEngine.swift](https://github.com/dchaitanyapavan/localflow/tree/main/engine/Sources/LocalFlowCleanup)
- [Guardrails.swift](https://github.com/dchaitanyapavan/localflow/tree/main/engine/Sources/LocalFlowCore)
