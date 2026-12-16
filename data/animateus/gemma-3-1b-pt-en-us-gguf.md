# Animateus/gemma-3-1b-pt-en-US-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-en-US-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus (no es una release oficial de Google). La particularidad del repositorio es que se ha recortado el vocabulario del modelo: de los 262.144 tokens originales se conservan 80.203, seleccionados a partir de los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web en inglés estadounidense (FineWeb y FineWeb-2), más los tokens necesarios para construirlos y todos los de control, byte y ASCII imprimible.

El objetivo declarado es la generación de sugerencias de texto en dispositivo para el producto TypeSeer. Al reducir la matriz de embeddings (`token_embd`), el archivo Q6_K pasa de 1,01 GB a 0,78 GB, y el Q5_K_M a 0,62 GB. El modelo base tiene 790.289.920 parámetros y es un checkpoint preentrenado sin ajuste de instrucciones, por lo que se usa con prompts de continuación de texto, no con formato de chat.

La relevancia práctica es doble: por un lado, muestra una técnica de compresión poco habitual (poda de vocabulario con reindexado de IDs) aplicada a un modelo pequeño; por otro, cuantifica explícitamente el coste de esa poda en idiomas distintos del inglés, con degradaciones muy marcadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, checkpoint base preentrenado); detalles de capas y atención no disponibles en la información proporcionada |
| Parametros totales | 790.289.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q6_K (importancia ponderada, 0,78 GB) y Q5_K_M (importancia ponderada, 0,62 GB) |
| Idiomas soportados | Inglés estadounidense como idioma objetivo; otros idiomas funcionan de forma degradada (medido en polaco) |
| Licencia | Gemma Terms of Use (etiqueta `gemma`) |
| Formato de pesos | GGUF (para llama.cpp) |
| Vocabulario | 80.203 tokens (frente a 262.144 del modelo original) |
| Tamaño del repositorio | 1,4 GB |
| Modelo base | google/gemma-3-1b-pt |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint base `google/gemma-3-1b-pt`, una arquitectura transformer decoder-only de la familia Gemma 3 con 790.289.920 parámetros. No se ha realizado ningún entrenamiento adicional ni ajuste de instrucciones: los pesos de las capas son idénticos a los del modelo original. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La modificación introducida es una poda del vocabulario. Se conservaron los tokens que aparecen al menos tres veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens que el tokenizador necesita para construirlos y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas correspondientes de `token_embd` y las entradas del tokenizador (incluidas las fusiones cuando existen), reindexando los IDs y remapeando los IDs de tokens especiales. El proceso se hizo con scripts propios de TypeSeer: conversión a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorte y cuantización a Q6_K y Q5_K_M con la misma matriz de importancia que `Animateus/gemma-3-1b-pt-GGUF`.

## Capacidades

- Generación de texto por continuación de secuencia (modelo base, sin plantilla de chat).
- Sugerencia de texto predictiva en dispositivo, caso de uso para el que fue optimizado (TypeSeer).
- Tokenización eficiente en inglés estadounidense gracias al vocabulario reducido.
- Funcionamiento parcial en otros idiomas: las palabras ausentes del vocabulario se representan con tokens más cortos o bytes.
- No dispone de ajuste de instrucciones, por lo que no se recomienda su uso como asistente conversacional directo.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión y audio: no disponible en esta conversión (el checkpoint base no incluye esas capacidades en la información proporcionada).

## Casos de uso

- Autocompletado y sugerencias de texto en dispositivo: es el caso de uso principal declarado. El modelo se ejecuta con llama.cpp en local y genera continuaciones cortas tras cada pulsación; el recorte de vocabulario reduce el uso de CPU y memoria (120 pulsaciones: 1,7 s totales, 0,3 s de CPU y 253 MB de pico en la versión recortada, frente a 1,9 s, 0,7 s y 335 MB en la completa).
- Teclados predictivos y aplicaciones de escritura para inglés estadounidense: el modelo predice la siguiente palabra o fragmento con una tasa de acierto del primer token del 55,2 % en la prueba de continuación de TypeSeer, prácticamente igual que el modelo completo (55,3 %).
- Prototipado rápido de modelos de lenguaje en portátiles sin GPU: con 0,62 GB en Q5_K_M cabe en memoria RAM convencional y se ejecuta con llama.cpp sin dependencias pesadas.
- Evaluación de técnicas de compresión de vocabulario: el repositorio publica métricas comparativas (tokens idénticos, sugerencias idénticas, caracteres ahorrados) que sirven como referencia para investigar poda de embeddings en modelos pequeños.
- Generación de texto en entornos con restricciones de memoria muy estrictas (dispositivos embebidos, móviles, navegador vía WASM): el tamaño reducido del archivo y del vocabulario facilita el despliegue.
- Filtrado o clasificación ligera de texto en inglés: al ser un modelo base, puede usarse para puntuar continuaciones o completar plantillas en tareas de procesamiento de lenguaje natural sencillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica mediciones propias comparando la versión recortada con el modelo completo `Animateus/gemma-3-1b-pt-GGUF` en una prueba de continuación de texto de TypeSeer (longitud media, temperatura 0):

| Idioma | Recortado para él | Tokens idénticos | Sugerencia idéntica | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| en-US (Q6_K) | sí | 97,6 % | 76,1 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| pl (Q6_K) | no | 0,0 % | 10,8 % | 1,27 → 0,20 | 35,9 % → 8,1 % |
| en-US (Q5_K_M) | sí | 97,6 % | 59,0 % | 2,26 → 2,26 | 55,3 % → 54,8 % |
| pl (Q5_K_M) | no | 0,0 % | 11,0 % | 1,27 → 0,20 | 35,9 % → 7,6 % |

Coste medido en 120 pulsaciones: versión completa 1,9 s, 0,7 s de CPU y 335 MB de pico; versión recortada 1,7 s, 0,3 s de CPU y 253 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,78 GB para Q6_K y 0,62 GB para Q5_K_M solo de pesos, más la sobrecarga de contexto y del runtime de llama.cpp.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con 2 GB o más de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3050, RTX 4060), y también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna y en muchos dispositivos integrados.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Animateus/gemma-3-1b-pt-en-US-GGUF:Q5_K_M`), y cualquier runtime compatible con GGUF (Ollama, llama-cpp-python). vLLM y TGI no están confirmados en la información proporcionada.
- Latencia y throughput: en la prueba del autor, 120 pulsaciones en 1,7 s con 0,3 s de CPU y 253 MB de pico para Q6_K en el entorno de TypeSeer; no se publican tokens por segundo en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-en-US-GGUF (este) | 790.289.920 | no disponible | 80.203 | Gemma Terms of Use | GGUF (Q6_K, Q5_K_M) |
| Animateus/gemma-3-1b-pt-GGUF | 790.289.920 | no disponible | 262.144 | Gemma Terms of Use | GGUF, versión completa sin recortar |
| google/gemma-3-1b-pt | 790.289.920 | no disponible | 262.144 | Gemma Terms of Use | Checkpoint original de Google |

La diferencia principal frente a las otras dos es el vocabulario reducido y el consiguiente menor tamaño de archivo (0,78 GB frente a 1,01 GB en Q6_K), a cambio de una degradación fuerte en idiomas distintos del inglés. No se dispone de datos de benchmarks frente a otros modelos de tamaño similar.

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del inglés: en polaco, la tasa de primera palabra correcta cae del 35,9 % al 8,1 % y los caracteres ahorrados de 1,27 a 0,20. No debe usarse para otros idiomas si se espera calidad.
- Es un modelo base sin ajuste de instrucciones: no responde bien a prompts con formato de chat; requiere continuación de texto.
- Riesgo de alucinación propio de un modelo de 790 millones de parámetros preentrenado, especialmente en tareas de conocimiento factual.
- La licencia Gemma Terms of Use impone restricciones de uso (sección 3.2 y Gemma Prohibited Use Policy); es necesario revisarlas antes de un uso comercial.
- No es una release oficial de Google y no está afiliada ni respaldada por Google; "Gemma" es una marca de Google LLC.
- Los IDs de tokens están renumerados: cualquier código que asuma los IDs del tokenizador original de Gemma 3 fallará.
- La cuantización Q5_K_M reduce la coincidencia de sugerencias idénticas en inglés del 76,1 % al 59,0 % respecto al modelo completo, aunque la tasa de primera palabra correcta se mantiene (54,8 % frente a 55,3 %).
- No se dispone de información sobre la longitud de contexto soportada ni sobre el rendimiento en tareas estándar (MMLU, HumanEval, GSM8K).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-en-US-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión GGUF completa sin recortar: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
