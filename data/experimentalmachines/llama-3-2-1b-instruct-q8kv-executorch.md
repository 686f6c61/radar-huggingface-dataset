# experimentalmachines/Llama-3.2-1B-Instruct-q8kv-ExecuTorch

## Resumen

Llama-3.2-1B-Instruct-q8kv-ExecuTorch es una exportación a ExecuTorch del modelo meta-llama/Llama-3.2-1B-Instruct (revisión `9213176726f5`), publicada por experimentalmachines. Se trata de una variante cuantizada para ejecución en CPU mediante XNNPACK, pensada para inferencia on-device en Android, en la que la caché KV se almacena en int8 en lugar de fp32. Los pesos, embeddings y activaciones siguen el mismo esquema de cuantización que la build previa del mismo autor (8da4w con GPTQ).

La relevancia de esta ficha radica en que cuantizar la caché KV reduce el consumo de memoria y acelera la decodificación en contextos largos sin cambiar los pesos del modelo. El repositorio incluye cinco ficheros `.pte` con ventanas de contexto fijas de 2k, 4k, 8k, 16k y 32k tokens, todos de tamaño similar (0,96-0,98 GB). El autor publica mediciones en un dispositivo Android concreto (MediaTek MT6991) que muestran mejoras de decodificación de hasta 2,89x a 32k tokens y reducciones de memoria de proceso de hasta 3118 MB a 1612 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), exportado a ExecuTorch con backend XNNPACK |
| Parametros totales | 1B (modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens segun el fichero `.pte` elegido |
| Tipos de cuantizacion | 8da4w con GPTQ en pesos, embeddings y activaciones; caché KV en int8 |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | `.pte` (ExecuTorch), con cinco variantes por ventana de contexto |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.2-1B-Instruct, un transformer decoder-only de 1.000 millones de parámetros desarrollado por Meta. Esta publicación no entrena un modelo nuevo: es una exportación cuantizada del checkpoint oficial. La cuantización aplicada es 8da4w (activaciones int8, pesos int4) con GPTQ, siguiendo el esquema de la build previa `experimentalmachines/Llama-3.2-1B-Instruct-ExecuTorch`. La novedad técnica concreta es que la caché KV se almacena como int8 en lugar de fp32, con el ancho de caché fijado dentro del propio fichero `.pte`.

El runtime requiere un build de ExecuTorch con los custom ops de LLM (`llama::custom_quantized_sdpa` y `llama::update_cache`) y los kernels cuantizados. Las aplicaciones Android openweights y ExecuServe incluyen estos operadores. El autor advierte que las versiones de ExecuServe anteriores a 0.1.4 estiman la memoria como si la caché fuese fp32 y pueden rechazar ventanas largas que sí cabrían.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base (no se detallan en la información disponible).
- Instrucciones conversacionales: es la variante Instruct de Llama 3.2, ajustada para seguir instrucciones.
- Razonamiento y respuesta a preguntas de propósito general, limitado por el tamaño de 1B parámetros.
- Ejecución on-device en Android sobre CPU, sin GPU ni aceleradores dedicados.
- Ventanas de contexto seleccionables de 2k a 32k tokens, con caché KV en int8 para reducir memoria y acelerar decodificación.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Asistentes de texto on-device en Android: el modelo puede ejecutarse íntegramente en CPU con XNNPACK, sin conexión a red, usando el fichero de 2k o 4k para chats cortos con menos de 1 GB de peso.
- Resumen y reescritura local de notas o mensajes: con la ventana de 8k o 16k el modelo procesa documentos medianos en el propio teléfono, aprovechando la caché int8 para mantener el uso de memoria por debajo de 1,3-1,6 GB de proceso según las mediciones del autor.
- Clasificación y extracción de información en aplicaciones móviles: tareas de etiquetado, extracción de entidades o moderación de texto que requieren baja latencia y no justifican una llamada a la nube.
- Autocompletado y generación asistida en editores móviles: la decodificación a 24,5 tok/s en ventana de 2k (según la medición en POCO 2602BPC18G) permite sugerencias interactivas.
- Búsqueda y recuperación sobre contexto largo: la ventana de 32k con caché int8 mantiene la recuperación de 6 de 6 prompts en las pruebas del autor, útil para preguntas sobre documentos extensos embebidos en la app.
- Prototipado de pipelines de IA generativa en Android: sirve como referencia reproducible para desarrolladores que quieran integrar ExecuTorch con cuantización de caché KV en sus propias aplicaciones.

## Benchmarks y rendimiento

El autor publica mediciones en un POCO 2602BPC18G (MediaTek MT6991, 11,3 GB RAM) con ExecuServe 0.1.2, solo CPU, decodificación greedy, comparando la caché int8 frente a la fp32 con los mismos códigos de pesos:

| Ventana | Decode tok/s (fp32 a int8) | Prefill int8/fp32 | Recuperación de 6 (fp32/int8) | Memoria de proceso MB (fp32/int8) |
|---|---|---|---|---|
| 2k | 18,0 a 24,5 (1,36x) | 1,03x | 6 / 6 | no registrado |
| 4k | 12,9 a 20,7 (1,60x) | 1,04x | 5 / 5 | 1322 / 1134 |
| 8k | 7,5 a 13,1 (1,75x) | 1,08x | 3 / 3 | 1577 / 1203 |
| 16k | 3,3 a 7,6 (2,31x) | 1,10x | 2 / 2 | 2070 / 1317 |
| 32k | 1,4 a 4,0 (2,89x) | 1,13x | 6 / 6 | 3118 / 1612 |

Calidad medida en x86 con ExecuTorch 1.5.1 sobre 141 prompts retenidos (primer token) y 1143 tokens a lo largo de las respuestas del modelo fp32:

| Metrica | Cache int8 | Cache fp32 |
|---|---|---|
| Retenidos: primer token de fp32 conservado | 91,5% | 92,9% |
| Retenidos: KL medio | 0,166 | 0,161 |
| A lo largo de respuestas: token de fp32 conservado | 95,2% | 94,9% |
| A lo largo de respuestas: KL medio | 0,091 | 0,095 |

El propio autor advierte que son mediciones de primera elección y distribución sobre un conjunto pequeño, no de precisión en tareas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño de cada fichero `.pte`: 0,96 GB (2k, 4k, 8k), 0,97 GB (16k) y 0,98 GB (32k); el repositorio completo ocupa 4,8 GB.
- Memoria de proceso medida en el dispositivo de referencia: de 1134 MB (4k) a 1612 MB (32k) con caché int8, frente a 1322-3118 MB con caché fp32.
- Diseñado para CPU con XNNPACK; no requiere GPU. Se ha probado en un MediaTek MT6991 con 11,3 GB de RAM.
- No hay datos de VRAM para GPU ni de ejecución en CUDA; el backend es exclusivamente XNNPACK para CPU.
- Opciones de despliegue: runtime de ExecuTorch con los custom ops de LLM y kernels cuantizados; las apps Android openweights y ExecuServe (0.1.4 o superior) los incluyen.
- Throughput de referencia en el dispositivo citado: 24,5 tok/s de decodificación a 2k y 4,0 tok/s a 32k con caché int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-q8kv-ExecuTorch (este) | 1B | 2k-32k (fijo por fichero) | 8da4w GPTQ + caché KV int8 | llama3.2 | Hugging Face, formato `.pte` |
| Llama-3.2-1B-Instruct-ExecuTorch (mismo autor) | 1B | 2k-32k (fijo por fichero) | 8da4w GPTQ + caché KV fp32 | llama3.2 | Hugging Face, formato `.pte` |
| meta-llama/Llama-3.2-1B-Instruct (base) | 1B | 128k segun model card oficial | bf16/fp16 | llama3.2 | Hugging Face, safetensors |

No se dispone de comparativas con otros modelos cuantizados para on-device (Gemma, Phi, Qwen en ExecuTorch) en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización 8da4w con GPTQ: introduce degradación medible (91,5% de conservación del primer token frente al 92,9% de la caché fp32, y KL medio de 0,166).
- La ventana de contexto está fijada dentro de cada fichero `.pte`; no se puede cambiar en tiempo de ejecución sin cargar otro fichero.
- Las mediciones de rendimiento proceden de un único dispositivo Android concreto; no hay datos de otros SoC ni de escritorio.
- El autor indica que ExecuServe anterior a 0.1.4 puede rechazar ventanas largas por estimar la memoria como fp32.
- Requiere un runtime de ExecuTorch con custom ops específicos (`llama::custom_quantized_sdpa`, `llama::update_cache`) y kernels cuantizados; no funciona en runtimes genéricos.
- Licencia Llama 3.2 Community License: se aplican los términos del modelo base, incluidos el uso aceptable y las obligaciones de atribución de `NOTICE`, `LICENSE.txt` y `USE_POLICY.md`. Es necesario revisar restricciones para uso comercial y el umbral de usuarios activos mensuales de la licencia.
- Al ser un modelo de 1B parámetros, el riesgo de alucinación en tareas de conocimiento factual es alto; no se recomienda para aplicaciones que exijan precisión factual sin verificación.
- No se documentan idiomas soportados ni evaluaciones multilingües específicas para esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/Llama-3.2-1B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Build previa con caché fp32: https://huggingface.co/experimentalmachines/Llama-3.2-1B-Instruct-ExecuTorch
- Aplicación openweights: https://github.com/alpharomercoma/openweights
- Licencia: LICENSE.txt y USE_POLICY.md en el repositorio; NOTICE para atribución.
