# nbKPS/gpt-oss-20b-Loomed-GGUF

## Resumen

`gpt-oss-20b-Loomed-GGUF` es una derivación independiente de `openai/gpt-oss-20b` publicada por nbKPS (Kith Precision Services) en formato GGUF, bajo licencia Apache 2.0. No es un modelo entrenado desde cero: sobre los pesos originales de OpenAI se han horneado dos adaptadores de salida de atención en `blk.16–23.attn_output` (precisión F32) y se ha entrenado un sidecar de bucle con compuerta (`loop-gated-10-14.gguf`, 45,18 MiB) que repite las capas 10–13 dos o tres veces por token, de modo que el modelo "piensa" algo más antes de emitir cada token.

Se distribuye en dos variantes: una completa en MXFP4 (11,536 GiB) y una compacta en IQ2_XS/IQ3_XXS (8,724 GiB, un 24,4 % menor) que mantiene las capas recurrentes 10–13 en MXFP4 y comprime los expertos enrutados de las otras 20 capas. El modelo base es un transformer disperso (MoE) de unos 21.976.440.384 parámetros de pesos completos según los metadatos del Hub, orientado a código, razonamiento matemático, tool calling y flujos agénticos en inglés.

Su relevancia actual es práctica: permite ejecutar un modelo de la familia gpt-oss en GPUs de consumo y en equipos con menos VRAM gracias a la cuantización agresiva, a cambio de requerir un parche específico de `llama.cpp` (etiqueta `b13042`) o el servidor Annul para cargar los expertos con relleno de ceros y el sidecar de bucle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt-oss) con bucle con compuerta en capas 10–13 (loop-transformer) |
| Parametros totales | 21.976.440.384 (pesos completos, metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131K en la arquitectura base; probado hasta 32K por el autor |
| Tipos de cuantizacion | MXFP4 (variante completa); IQ2_XS / IQ3_XXS para expertos enrutados + Q8_0 en atención/embeddings y F32 en `attn_output` (variante compacta) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer con mezcla de expertos (144 tensores de expertos enrutados repartidos en 24 capas, más routers, normas, embeddings y cabeza de salida). La modificación de nbKPS consiste en hornear dos adaptadores de salida de atención a precisión F32 completa (escala 1,0): uno de código/razonamiento general sobre `blk.20–23.attn_output` y otro de alineación de registros sobre `blk.16–19.attn_output`. Después se entrena un sidecar con compuerta que contiene las capas 10–13 y se ejecuta dos o tres veces por token (`--passes 3` por defecto, `--passes 2` para mayor rendimiento).

Todos los tensores de expertos enrutados (pesos y sesgos en las 24 capas), la cabeza de salida, los embeddings, los routers, las normas y el vocabulario son idénticos byte a byte a los de `openai/gpt-oss-20b` en la variante MXFP4. La variante compacta se construye desde la MXFP4 con una matriz de importancia de dos caras (turnos Harmony multinivel generados por el modelo mezclados con texto amplio): las capas 10–13 conservan sus expertos en MXFP4 para que el sidecar encaje sin reentrenamiento, y las otras 20 capas comprimen los expertos a IQ2_XS (gate/up) e IQ3_XXS (down) con filas de entrada rellenadas de ceros de 2880 a 3072. No se realizó ablación de rechazos ni des censurado: el comportamiento de seguridad original se mantiene (5/5 rechazos en prompts de daño grave, 3/3 respuestas limpias en prompts benignos).

## Capacidades

- Generación de texto en inglés con modo de razonamiento (etiquetas think del formato Harmony).
- Programación y ingeniería de software: el autor indica que es el uso principal previsto.
- Matemáticas y razonamiento multi-paso.
- Tool calling y function calling con esquemas JSON estándar; la plantilla de chat renderiza las salidas de herramientas como cadenas sin JSON doblemente escapado.
- Flujos agénticos con instrucciones `system` y `developer` separadas y preservadas a mitad de conversación.
- Capacidad multilingüe: limitada al inglés según la model card.
- Capacidad de "pensar más" por token mediante el sidecar de bucle con compuerta (2 o 3 pasadas sobre capas 10–13).
- Identidad configurable por petición mediante `chat_template_kwargs.model_identity` (por defecto se presenta como ChatGPT).

## Casos de uso

- Asistencia en programación en local: el modelo puede generar y revisar código en inglés sobre una estación de trabajo con GPU de consumo, usando la variante compacta (8,724 GiB) y `--passes 2` cuando la latencia importa más que la calidad.
- Agentes con tool calling en pipelines internos: la plantilla Harmony corregida permite encadenar llamadas a funciones con esquemas JSON sin perder instrucciones `developer` intermedias, útil en orquestadores de tareas.
- Razonamiento matemático asistido: el modo de razonamiento con etiquetas think y las pasadas extra del sidecar favorecen problemas de varios pasos, siempre que el contexto se mantenga por debajo de 32K.
- Despliegue en equipos con VRAM limitada: la variante IQ2_XS/IQ3_XXS reduce el peso a 8,724 GiB, lo que permite cargar el modelo en GPUs de 12–16 GB con KV en FP16.
- Evaluación e investigación de arquitecturas con bucle: el sidecar `loop-gated-10-14.gguf` y el parche para `llama.cpp` permiten experimentar con repetición de capas sin reentrenar el modelo base.
- Servicio de chat autoalojado en inglés: con Annul v6 o `llama.cpp` parcheado se puede exponer un endpoint compatible con la API de chat para uso interno, con KV en FP16 para evitar regresiones de calidad en código.
- Integración en flujos de CI/CD para revisión de código: al ser Apache 2.0 y ejecutable en local, encaja en entornos con requisitos de confidencialidad donde no se puede enviar código a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones cualitativas de seguridad (5/5 rechazos en prompts de daño grave y 3/3 respuestas limpias en prompts benignos, tanto en MXFP4 como en la variante compacta con 3 pasadas).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 11,5 GiB de pesos en la variante MXFP4 y 8,7 GiB en la compacta, más el sidecar de 45,18 MiB y la caché KV. El autor recomienda KV en FP16 para modelos de 20B; advierte de que la cuantización de KV a 4 bits degrada la calidad en código.
- GPU recomendadas: el autor menciona soporte nativo en GPU para Annul sobre AMD Strix Halo (`catalyst_hearth_gfx1151.hsaco`); el parche de `llama.cpp` habilita ejecución multi-pasada en Metal, CUDA, Vulkan, ROCm y CPU.
- Cabe en GPU de consumo: la variante compacta (8,7 GiB) es apta para GPUs de 12–16 GB; la MXFP4 (11,5 GiB) requiere al menos 16 GB para dejar margen a la caché KV.
- Opciones de despliegue: Annul v6 (`main @ b4e42ab`, Apache 2.0) con `--loop-sidecar` y `--kv-quant fp16`; `llama.cpp` etiqueta `b13042` con el parche incluido `patches/gpt-oss-pad-loop-b13042.patch`; `llama.cpp` upstream solo carga la variante MXFP4 en una pasada (sin bucle) y no carga los expertos con relleno de ceros de la variante compacta.
- Latencia y throughput: no disponible. El autor indica que `--passes 2` se usa por rendimiento frente a `--passes 3` por calidad, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nbKPS/gpt-oss-20b-Loomed-GGUF | 21.976.440.384 | 131K (probado 32K) | Apache 2.0 | GGUF (MXFP4 o IQ2_XS/IQ3_XXS) | Derivado con sidecar de bucle y plantilla Harmony corregida |
| openai/gpt-oss-20b | 21.976.440.384 | 131K | Apache 2.0 | safetensors / MXFP4 | Modelo base original de OpenAI; sin bucle ni adaptadores |
| Alternativas de ~20B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la información proporcionada |

La comparación directa más fiable es con el propio `openai/gpt-oss-20b`: los expertos enrutados, embeddings, routers y vocabulario son byte idénticos, y las diferencias se limitan a los adaptadores de `attn_output` en capas 16–23, el sidecar de bucle y la plantilla de chat.

## Limitaciones y advertencias

- Solo texto: no hay capacidades de visión ni audio.
- Idioma: únicamente inglés según la model card.
- Contexto: la arquitectura soporta 131K, pero el autor solo ha probado hasta 32K; no hay garantías por encima de ese valor.
- Cuantización de KV: la cuantización a 4 bits degrada la calidad en código para un modelo de 20B; usar FP16 en Annul o Q8_0/FP16 en `llama.cpp`.
- Compatibilidad: la variante compacta IQ2_XS/IQ3_XXS no carga en `llama.cpp` upstream por el relleno de ceros de 2880 a 3072; requiere la etiqueta `b13042` con el parche incluido o Annul.
- Identidad: el modelo se presenta como ChatGPT salvo que se sobrescriba `model_identity`; conviene configurarlo en producción para evitar confusión con el modelo de OpenAI.
- Sesgos y alucinaciones: no se han publicado evaluaciones de sesgo ni tasas de alucinación; al ser una derivación de un modelo base con adaptadores horneados, los sesgos del original persisten.
- Licencia: Apache 2.0 permite uso comercial, pero el proyecto no está respaldado ni fabricado por OpenAI; el parche de `llama.cpp` se ofrece bajo MIT para alinearse con upstream.
- Seguridad: no se aplicó ablación de rechazos, por lo que el comportamiento de seguridad es el de stock; no obstante, no hay auditoría independiente publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nbKPS/gpt-oss-20b-Loomed-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Servidor Annul (Kith Precision Services): https://github.com/Kith-Precision-Services/annul
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
