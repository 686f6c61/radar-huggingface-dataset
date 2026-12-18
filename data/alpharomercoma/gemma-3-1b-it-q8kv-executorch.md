# alpharomercoma/gemma-3-1b-it-q8kv-ExecuTorch

## Resumen

`alpharomercoma/gemma-3-1b-it-q8kv-ExecuTorch` es un export en formato ExecuTorch (`.pte`) del modelo `google/gemma-3-1b-it` de Google, orientado a inferencia en CPU mediante el backend XNNPACK. Su rasgo diferencial es que la caché KV se almacena en int8 (mediante `quantize_kv_cache` de ExecuTorch) en lugar de fp32, lo que reduce el uso de memoria y acelera la decodificación en contextos largos. Los pesos están cuantizados a 4 bits con GPTQ (grupo 32), las activaciones a int8 dinámico y los embeddings a int8, siguiendo el esquema de otros exports de ExecuPack.

El modelo está etiquetado por su autor como **experimento** y no como un modelo publicado oficialmente de ExecuPack. Está construido exclusivamente para una ventana de 2.048 tokens, y el ancho de la caché forma parte del propio fichero, por lo que no existe un interruptor en tiempo de ejecución para cambiar entre caché int8 y fp32. La relevancia actual radica en que demuestra una técnica de cuantización de caché KV aplicable a modelos pequeños de 1B parámetros para despliegue en dispositivos móviles y CPU, un escenario donde la memoria residente y el throughput de decodificación son limitantes críticos.

El repositorio ocupa 0,9 GB e incluye el fichero `gemma-3-1b-it-q8kv-8da4w-gptq-2k.pte` junto con los ficheros del tokenizer copiados de la revisión `dcc83ea841ab6100d6b47a070329e1ba4cf78752` del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-3-1b-it; no se detalla en la informacion disponible) |
| Parametros totales | 1B (modelo base google/gemma-3-1b-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana fija del export) |
| Tipos de cuantizacion | Pesos 4-bit GPTQ (grupo 32), activaciones int8 dinamico, embeddings int8, cache KV int8 |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | ExecuTorch `.pte` (con `tokenizer.json` adjunto) |

## Arquitectura y entrenamiento

El export se basa en `google/gemma-3-1b-it`, un modelo transformer de 1.000 millones de parámetros de la familia Gemma 3 de Google. La model card de este repositorio no aporta detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada.

La innovación técnica de este export concreto reside en la cuantización de la caché KV a int8 mediante `quantize_kv_cache` de ExecuTorch 1.5.1. Según las mediciones citadas en la model card (procedentes de un estudio en CPU sobre tres teléfonos Android, tres libros y 1,9k tokens de profundidad), la decodificación a 1,9k de profundidad pasa de 47,5 a 67,4 tok/s (1,42×), el prefill sobre los primeros 2k tokens pasa de 415 a 429 tok/s (1,03×), y la memoria residente tras la carga baja de 884 a 840 MB. La calidad a 1,9k de profundidad no muestra diferencias significativas (KL Δ +0,001, IC 95 % de −0,008 a +0,010). El autor advierte que estas cifras provienen de un único estudio con muestra pequeña y deben tratarse como provisionales, y que este fichero concreto aún no se ha ejecutado en dispositivo.

## Capacidades

- Generación de texto autoregresiva en CPU mediante el runner C++ `TextLLMRunner` de ExecuTorch (probado con generación greedy en host).
- Razonamiento y conversación multi-turno dentro de la ventana fija de 2.048 tokens.
- Capacidades heredadas de Gemma 3 1B instruct (código, matemáticas, comprensión lectora), aunque la model card no las detalla ni las verifica para este export.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en dispositivos Android de gama media: el export está pensado para CPU con XNNPACK y una caché KV int8 que reduce la memoria residente a unos 840 MB tras la carga, lo que permite ejecutar un modelo de 1B en teléfonos con RAM limitada sin GPU dedicada.
- Asistentes conversacionales embebidos con contexto de hasta 2.048 tokens: adecuado para chats de atención al cliente o asistentes de producto donde las conversaciones no superan esa ventana y se prioriza la velocidad de decodificación (67,4 tok/s a 1,9k de profundidad según el estudio citado).
- Procesamiento de documentos cortos en el borde: resumen o extracción de información de correos, notas o fichas de menos de 2k tokens, ejecutado localmente sin conexión a la nube.
- Prototipado de pipelines ExecuTorch / ExecuServe: sirve como referencia para validar la integración de `LlmModule` o `execuserve --model <folder>` con `tokenizer.json` junto al `.pte`, antes de construir exports propios.
- Investigación sobre cuantización de caché KV: el repositorio documenta una comparativa int8 frente a fp32 con métricas de latencia, memoria y KL, útil como punto de partida para reproducir o extender el estudio.
- Autocompletado y generación de texto en aplicaciones de escritorio o servidores sin GPU: al ejecutarse sobre CPU con XNNPACK, puede integrarse en entornos donde no hay acelerador disponible y el throughput de decodificación es el cuello de botella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas aportadas son las del estudio de cuantización de caché KV citado en la model card:

| Metrica | Cache KV fp32 | Cache KV int8 | Cambio |
|---|---|---|---|
| Decodificacion a 1,9k de profundidad | 47,5 tok/s | 67,4 tok/s | 1,42× |
| Prefill sobre primeros 2k tokens | 415 tok/s | 429 tok/s | 1,03× |
| Memoria residente tras carga | 884 MB | 840 MB | −44 MB |
| Calidad a 1,9k de profundidad (KL) | referencia | Δ +0,001 (IC 95 % −0,008 a +0,010) | sin diferencia significativa |

Estas cifras proceden de un estudio en CPU sobre tres teléfonos Android y tres libros, no de una prueba de este fichero concreto en dispositivo. El autor las califica de provisionales.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 840 MB de memoria residente tras la carga con caché KV int8, según el estudio citado (884 MB con caché fp32). El repositorio ocupa 0,9 GB en disco.
- GPU recomendadas: no aplica; el export está orientado a CPU con el backend XNNPACK.
- Cabe en GPU de consumo: no está diseñado para GPU; para CPU, cabe en teléfonos Android de gama media y en equipos de escritorio con al menos ~1 GB de RAM libre.
- Opciones de despliegue: ExecuTorch 1.5.1 con `LlmModule`, o ExecuServe (`execuserve --model <folder>`) colocando `tokenizer.json` junto al `.pte`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: 67,4 tok/s de decodificación a 1,9k de profundidad y 429 tok/s de prefill sobre 2k tokens, según el estudio en CPU citado (no medido en este fichero en dispositivo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| alpharomercoma/gemma-3-1b-it-q8kv-ExecuTorch | 1B | 2.048 tokens | ExecuTorch `.pte` | Gemma Terms of Use | Cache KV int8, pesos 4-bit GPTQ, orientado a CPU/XNNPACK, estado experimental |
| google/gemma-3-1b-it | 1B | no disponible en esta ficha | safetensors (modelo base) | Gemma Terms of Use | Modelo original de Google; sin cuantización de caché KV |
| Otros exports ExecuPack de gemma-3-1b-it | 1B | variable según export | ExecuTorch `.pte` | Gemma Terms of Use | Mencionados en la model card como referencia; sin caché KV int8 |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Estado experimental: el autor indica explícitamente que es un experimento y no un modelo publicado de ExecuPack; no debe tratarse como listo para producción sin validación propia.
- Ventana fija de 2.048 tokens: el ancho de la caché forma parte del fichero `.pte` y no hay interruptor en tiempo de ejecución; no se puede ampliar el contexto sin reexportar.
- No probado en dispositivo: las métricas de rendimiento provienen de un estudio en CPU sobre tres teléfonos Android y tres libros, con muestra pequeña; este fichero concreto aún no se ha ejecutado en dispositivo.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base `google/gemma-3-1b-it`.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales de un modelo de 1B parámetros.
- Idiomas soportados: no disponibles en la información proporcionada.
- Restricciones de licencia: sujeto a los Gemma Terms of Use (https://ai.google.dev/gemma/terms), que imponen condiciones de uso, atribución y restricciones de uso prohibido; revisar antes de uso comercial.
- Caveat de producción: al ser un export de un solo fichero con cuantización agresiva (pesos 4-bit GPTQ, activaciones y embeddings int8, caché KV int8), la degradación de calidad acumulada debe evaluarse en la tarea concreta antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/alpharomercoma/gemma-3-1b-it-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Estudio sobre caché KV citado en la model card: https://experimentalmachines.org/research/kv-cache/
