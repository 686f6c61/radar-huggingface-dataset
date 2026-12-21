# eightman999/akebono-27m-chat-coreml-ane

## Resumen

Akebono-27M-chat-coreml-ane es una conversión no oficial de hisakata-ai/akebono-27m-chat a Core ML para su ejecución directa en el Apple Neural Engine (ANE) de los chips Apple Silicon. El desarrollo corre a cargo de eightman999 y no incluye entrenamiento adicional: se limita a convertir los 26.549.760 parámetros originales de FP32 a FP16 manteniendo la arquitectura de transformer recurrente (tres pasadas por capas compartidas), un contexto de 512 tokens y un vocabulario de 8.192 tokens.

El modelo está especializado en japonés (etiqueta de idioma `ja`) y en tareas de chat, con licencia Apache-2.0. Su relevancia radica en que permite inferencia local en Mac sin PyTorch ni los pesos FP32 originales, ofreciendo dos rutas de ejecución: la API pública de Core ML (`CPU_AND_NE`) y una ruta nativa que carga directamente MIL y pesos a través de `ane-native`, con una latencia mediana de 31,5 ms frente a 54,2 ms en la ruta Core ML para respuestas cortas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (8 bloques, capas compartidas en 3 pasadas, RoPE y atención causal) |
| Parámetros totales | 26.549.760 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrada máxima efectiva de 384 tokens con las dos últimas rondas de conversación) |
| Tipos de cuantización | FP16 |
| Idiomas soportados | japonés (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`Akebono.mlpackage`, `weight.bin`), MIL (`Akebono.mil`), `embedding.npy`; el repositorio ocupa 0,1 GB |

## Arquitectura y entrenamiento

Se trata de un transformer recurrente de 8 bloques que reutiliza capas compartidas durante tres pasadas, con RoPE y atención causal. El paquete `apple/Akebono.mlpackage` incluye los 8 bloques, RoPE, la atención causal, la normalización final y la proyección de vocabulario; el cálculo se organiza en bloques de 16 tokens reutilizando las claves y valores ya confirmados (KV cache). El modelo original fue entrenado por hisakata-ai; esta versión no añade entrenamiento, solo conversión de precisión FP32 a FP16 y empaquetado para ANE.

Los detalles sobre datos de entrenamiento, número de tokens, composición del dataset o técnicas de alineación (RLHF/DPO) del modelo base no están disponibles en la información proporcionada. La innovación técnica destacable de esta derivada es el soporte de ejecución nativa en ANE mediante `ane-native`, con gestión de embeddings, máscaras, posiciones, KV cache y decodificación voraz con penalización por repetición implementadas en `chat_apple.py`.

## Capacidades

- Generación de texto conversacional en japonés con formato de preguntas y respuestas.
- Chat multi-turno con gestión de historial (se conservan las dos últimas rondas, hasta 384 tokens de entrada; si se supera el límite se descartan las rondas más antiguas).
- Decodificación voraz con penalización por repetición y control de longitud (`--max-new-tokens` entre 1 y 128).
- Modo interactivo con comandos `/reset` y `/exit`, y estadísticas de inferencia con `--stats`.
- Ejecución en dos backends: Core ML (`CPU_AND_NE` por defecto, `CPU_ONLY` para diagnóstico) y ANE nativo.
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Chat local en Mac: el modelo permite conversaciones en japonés totalmente offline en Apple Silicon, sin dependencias de PyTorch ni de los pesos FP32 originales, usando `chat_apple.py` en modo interactivo.
- Asistentes de voz o texto embebidos en aplicaciones macOS: con latencias medianas de 31,5 ms (ane-native) o 54,2 ms (Core ML) para respuestas cortas, es adecuado para interacciones de baja latencia en local.
- Prototipado de pipelines de generación de texto en japonés: el tamaño reducido (27M parámetros, 0,1 GB) facilita iterar rápidamente sobre prompts y formatos de conversación.
- Evaluación de ejecución en ANE: útil como banco de pruebas para medir el rendimiento de Core ML y `ane-native` en Apple Silicon (el repositorio incluye `verification.json` y `ANE-intervals.csv`).
- Aplicaciones educativas o de demostración de transformers recurrentes: la arquitectura de capas compartidas en tres pasadas y el KV cache por bloques de 16 tokens son un caso de estudio compacto.
- Integración en herramientas de línea de comandos: el script `chat_apple.py` acepta preguntas por argumento y puede invocarse desde scripts o automatizaciones locales.
- Diagnóstico y comparación de backends: la opción `coreml-cpu` permite comparar el comportamiento entre CPU y ANE en el mismo modelo.

## Benchmarks y rendimiento

Los datos disponibles corresponden a verificación de fidelidad y tiempos de inferencia frente al modelo original en PyTorch, no a benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.), que no se han publicado en la información disponible.

| Comparación | Core ML | ane-native |
|---|---:|---:|
| Respuestas idénticas al original PyTorch | 19/20 | 19/20 |
| Coincidencia de token máximo en 512 posiciones en japonés | 503/512 | 503/512 |
| Coincidencia de token máximo en 512 posiciones con secuencia aleatoria | 497/512 | 497/512 |
| Mediana de tiempo de generación para pregunta corta | 54,2 ms | 31,5 ms |
| Intervalos de inferencia ANE confirmados con Instruments | 12/12 | 12/12 |

Ambos backends produjeron salidas idénticas en las 1.024 posiciones de dos secuencias (8.192 tokens de vocabulario). La única conversación con diferencia frente al original fue una consulta sobre madrugar. El plan de cálculo de Core ML mostró 442 operaciones (excluyendo constantes) con preferencia ANE. Las mediciones se realizaron en un M2 Max con macOS 26.7.3 y Xcode 27.2, midiendo 12 inferencias (11 tokens de respuesta más el token de fin) tras calentamiento, excluyendo arranque, carga del modelo y tokenización.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 0,1 GB; los pesos en FP16 son de aproximadamente 53 MB (26,5M parámetros), más las estructuras de Core ML.
- Hardware objetivo: Apple Silicon (verificado en M2 Max con macOS 26.7.3 y Xcode 27.2); otros modelos y sistemas operativos no están verificados.
- Requisitos de software: Python 3.12, macOS 15 o superior y Xcode Command Line Tools para compilar la ruta nativa.
- Despliegue: inferencia mediante `chat_apple.py` con backend `coreml` (API pública, `CPU_AND_NE`), `ane-native` (carga directa de MIL y pesos) o `coreml-cpu` (diagnóstico). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 54,2 ms (Core ML) y 31,5 ms (ane-native) para respuestas cortas de 11 tokens en M2 Max; throughput no disponible.
- Restricción de concurrencia: solo un proceso puede ejecutar el modelo en modo ane-native simultáneamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Akebono-27M-chat-coreml-ane | 26,5M | 512 tokens | japonés | Apache-2.0 | Core ML / ANE (Apple Silicon) |
| hisakata-ai/akebono-27m-chat (original) | 26,5M | 512 tokens | japonés | Apache-2.0 | PyTorch / safetensors |
| Otros modelos japoneses pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único comparable directo documentado es el modelo base original, del que esta versión difiere únicamente en la conversión a FP16 y el empaquetado para ANE.

## Limitaciones y advertencias

- La conversión a FP16 puede alterar el contenido generado respecto al original (19/20 respuestas idénticas en la verificación; una conversación difirió).
- El modelo no ha sido evaluado en calidad de respuestas ni en rendimiento general; la verificación adjunta mide fidelidad frente al original, no corrección.
- Contexto limitado a 512 tokens y entrada efectiva de 384 tokens con las dos últimas rondas; las conversaciones largas pierden historial.
- Solo soporta japonés; no hay capacidades multilingües documentadas.
- La ruta `ane-native` usa el framework privado `AppleNeuralEngine.framework`, por lo que su funcionamiento puede cambiar con actualizaciones del sistema operativo; se recomienda `coreml` para uso con API pública.
- Solo se permite un proceso simultáneo ejecutando el modelo en modo nativo.
- Verificado únicamente en M2 Max con macOS 26.7.3 y Xcode 27.2; el comportamiento en otros chips u OS no está confirmado.
- Licencia Apache-2.0 en el modelo y en el código derivado; `vendor/ane-native` se distribuye bajo BSD-3-Clause.
- Riesgo de alucinación y sesgos: no hay información específica publicada para este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eightman999/akebono-27m-chat-coreml-ane
- Modelo base: https://huggingface.co/hisakata-ai/akebono-27m-chat
- Revisión fija del modelo base: https://huggingface.co/hisakata-ai/akebono-27m-chat/tree/52007de8eb429f343b9f5b034e6628d65c14a162
- Pesos del modelo base (revisión fija): https://huggingface.co/hisakata-ai/akebono-27m-chat/resolve/52007de8eb429f343b9f5b034e6628d65c14a162/model.safetensors
- ane-native (dependencia): https://github.com/paoloanzn/ane-native/tree/8ff632c744197a12e4e049b992ebc81bb02cdd4a
