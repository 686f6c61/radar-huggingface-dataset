# litert-community/olmicro-275m-base

## Resumen

Olmicro 275M Base for LiteRT-LM es una conversión del modelo base `allenai/olmicro-275m-base` de Ai2 a un único fichero LiteRT-LM optimizado para ejecución en CPU en dispositivos móviles y equipos de escritorio. La publica la organización `litert-community`, vinculada al ecosistema LiteRT de Google para inferencia on-device, y su propósito es empaquetar un modelo de 275 millones de parámetros en un formato autocontenido que se ejecuta con el runtime `litert-lm` sin necesidad de GPU.

Se trata de un modelo base, no ajustado para instrucciones ni para chat: su función es continuar texto a partir de un prefijo. El fichero empaquetado ocupa 1.113.505.792 bytes (unos 1,1 GB), expande los 192 tensores originales en BF16 a FP32 y fija la longitud de contexto en 2.048 tokens. Por su tamaño reducido es relevante para desarrolladores que quieren probar inferencia local en Android o en CPU de portátiles con Apple silicon con un modelo libre (Apache-2.0) y sin infraestructura de servidor.

La ficha se actualizó el 24 de diciembre de 2026; el repositorio acumula 133 descargas y 0 "likes" en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base de Ai2, sin chat template) |
| Parametros totales | 275 millones (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (KV cache fijada en `kv2048`), 1.920 tokens de prompt + ~128 de generación según la nomenclatura del fichero |
| Tipos de cuantizacion | No hay cuantización: el fichero es FP32 (los tensores BF16 del original se expandieron a FP32) |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 (heredada de Ai2) |
| Formato de pesos | LiteRT-LM (`.litertlm`), un único fichero con el grafo LiteRT y el `tokenizer.json` embebido |

## Arquitectura y entrenamiento

El modelo subyacente es `allenai/olmicro-275m-base`, un modelo base de 275M parámetros de Ai2 con 192 tensores en BF16 en la revisión `04437a6c`. Esta conversión no introduce cambios arquitectónicos: expande esos tensores a FP32, los exporta a un único grafo LiteRT y empaqueta `tokenizer.json` sin modificar. No se incluye chat template ni token inicial.

La información disponible no describe la composición del dataset de preentrenamiento, el número de tokens vistos, ni si hubo fases de alineación (RLHF, DPO). Tampoco se documentan innovaciones técnicas específicas de esta conversión más allá de la propia exportación a LiteRT y de la fijación de la KV cache en 2.048 tokens. El autor reporta que, con decodificación greedy, esta versión produce exactamente las mismas continuaciones byte a byte que el modelo original en FP32 sobre CPU en cuatro prompts de prueba (en un Mac Apple silicon y en un Pixel 8a).

## Capacidades

- Continuación de texto (modelo base): genera texto a partir de un prefijo, sin instrucciones ni formato de conversación.
- Razonamiento aritmético y de sentido común limitado: en pruebas del autor respondió a una pregunta tipo test sobre la capital de Francia y completó ``17 × 23 = 391``, aunque a continuación clasificó 391 como primo.
- Inferencia on-device en CPU: probado en Pixel 8a con Android 16 (4 hilos, LiteRT-LM v0.20.1) y en Mac Apple silicon.
- Ejecución con runtime `litert-lm` (PyPI v0.20.1) y con los binarios `litert_lm_main` / `litert_lm_advanced_main` de las releases de LiteRT-LM.
- No soporta tool calling ni function calling (no hay chat template ni instrucciones).
- No hay modo "thinking", ni visión, ni audio.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Pruebas de inferencia local en Android: ejecutar el modelo en un Pixel 8a con 4 hilos de CPU para validar el pipeline LiteRT-LM antes de integrar modelos mayores; el fichero está probado en ese escenario.
- Prototipado de autocompletado de texto en editores o apps móviles: el modelo continúa prefijos y su contexto de 2.048 tokens cubre párrafos cortos sin salir del dispositivo.
- Generación de datos sintéticos a pequeña escala: producir continuaciones y variantes de prompts para pruebas de pipelines o para experimentar con técnicas de prompting antes de entrenar o evaluar modelos mayores.
- Educación e investigación sobre modelos de lenguaje: por su tamaño (275M) y su licencia Apache-2.0, sirve para estudiar comportamiento de decodificación greedy, efectos de cuantización o estabilidad de la KV cache.
- Validación de runtimes on-device: comprobar si un nuevo dispositivo o versión del runtime LiteRT-LM reproduce exactamente las salidas del modelo original (el autor reporta comparación byte a byte con FP32 en CPU).
- Base para fine-tuning experimental: al ser un modelo base liviano y con licencia permisiva, se puede adaptar a tareas concretas (clasificación, continuación de dominio) en entornos con recursos limitados.
- Tareas de formateo o extracción de patrones limitadas: en prompts tipo "The capital of France is" el modelo responde con opciones múltiples y etiquetas; útil para demos de Q&A con opciones cerradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente documenta comparaciones cualitativas byte a byte frente al modelo original en FP32 y una salida de ejemplo (pregunta de opción múltiple sobre la capital de Francia).

## Requisitos de hardware

- VRAM: el fichero pesa 1,1 GB (FP32). En CPU no requiere VRAM dedicada; en GPU la memoria necesaria sería aproximadamente la del peso del fichero más la KV cache para 2.048 tokens, sin cifra oficial publicada.
- GPU recomendadas: no hay GPU recomendada; el único backend probado con éxito es CPU.
- Cabe en GPUs de consumo por tamaño (275M parámetros en FP32, ~1,1 GB), pero **el backend GPU no ha funcionado**: en Pixel 8a y en un Galaxy S26 con Snapdragon, el delegado GPU rechazó cinco tipos de operaciones (ADD, EMBEDDING_LOOKUP, EXP, GATHER, RESHAPE) y la ejecución falló antes de generar texto.
- Opciones de despliegue: `litert-lm` (PyPI 0.20.1), `litert_lm_main` y `litert_lm_advanced_main` de LiteRT-LM v0.20.1 (macOS arm64 y Android arm64). No hay). Se documenta explícitamente que no está soportado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible ("Speed still being tuned" según el autor).
- Nota sobre builds Android: LiteRT-LM v0.18.0 y v0.18.1 con sus librerías aceleradoras precompiladas provocan un SIGSEGV al construir el motor GPU para ficheros con pesos en sección TFLiteWeights como este (issue LiteRT-LM #3986). Este fichero no se ha probado en esas builds.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| litert-community/olmicro-275m-base (esta versión) | 275M | 2.048 tokens | Apache-2.0 | `.litertlm` / LiteRT-LM | Probado en CPU (Android, macOS arm64); GPU no funcional |
| allenai/olmicro-275m-base | 275M | No disponible en esta ficha (probablemente el del original) | Apache-2.0 | Pesos HF (BF16) | Original de Ai2; requiere transformers/PyTorch |
| Qwen3-0.6B (referencia citada por el autor) | 600M | No disponible en esta ficha | No disponible en esta ficha | LiteRT-LM en Android | Citado como caso similar; una build concreta de LiteRT-LM falló por SIGSEGV con su fichero |

La comparación directa con otros modelos LiteRT-AI Edge publicados en `litert-community` no está disponible en la información proporcionada, ni tampoco datos de rendimiento numérico para comparar entre ellos.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato de chat; puede generar contenido incorrecto o incoherente tras un prefijo válido (ejemplo del autor: tras `17 × 23 =` escribió 391 y luego lo llamó primo).
- Contexto corto: 2.048 tokens; el fichero está fijado a `kv2048` y no hay variantes con mayor ventana.
- Backend GPU no soportado: falla por operaciones rechazadas por el delegado GPU en Pixel 8a y Snapdragon Galaxy S26.
- Inestabilidad en builds Android antiguas: LiteRT-LM v0.18.0/v0.18.1 con librerías precompiladas pueden provocar SIGSEGV con ficheros de pesos en TFLiteWeights (issue #3986); no probado en esas versiones.
- Descargas truncadas: si la descarga se corta sin error, el fichero parcial permanece en `~/.litert-lm/cache/huggingface/litert-community/olmicro-275m-base/` y se reutiliza; la CLI 0.20.1 no comprueba el tamaño. Borrar `olmicro-275m-fp32-kv2048.litertlm` de esa carpeta si aparecen errores de bus o `too large for file size`.
- Ejecución con stdin en pipe: añadir `< /dev/null` porque `litert-lm run` espera a que se cierre stdin y lo añade al prompt.
- Licencia: Apache-2.0, pero la model card del autor indica que el modelo "is intended for research and educational use in accordance with Ai2's Responsible Use Guidelines"; revisar esas directrices antes de uso comercial o en producción.
- Idiomas y sesgos no documentados.
- Rendimiento en contexto: sin datos de latencia ni throughput publicados; el autor indica que está en ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/olmicro-275m-base
- Modelo base (Ai2): https://huggingface.co/allenai/olmicro-275m-base
- Revisión usada del modelo base: https://huggingface.co/allenai/olmicro-275m-base/tree/04437a6ce781aa9fbd3063f74d372cf7e1999c06
- Model card del autor (sección de uso responsable): https://huggingface.co/allenai/olmicro-275m-base/blob/04437a6ce781aa9fbd3063f74d372cf7e1999c06/README.md#L132-L135
- Guía de uso responsable de Ai2: https://allenai.org/responsible-use
- Issue LiteRT-LM #3986 (SIGSEGV en builds Android): https://github.com/google-ai-edge/LiteRT-LM/issues/3986
