# alpharomercoma/gemma-3-1b-it-q8kv-ExecuTorch

## Resumen

`alpharomercoma/gemma-3-1b-it-q8kv-ExecuTorch` es una exportación experimental a ExecuTorch (`.pte`) del modelo `google/gemma-3-1b-it` de Google, optimizada para inferencia en CPU mediante el backend XNNPACK. Su rasgo distintivo es que la caché KV se almacena en int8 (mediante `quantize_kv_cache` de ExecuTorch) en lugar de fp32, lo que reduce el uso de memoria y acelera la decodificación en profundidades de contexto largas.

El paquete combina pesos cuantizados a 4 bits con GPTQ (grupo 32), activaciones int8 dinámicas y embeddings int8, siguiendo el esquema de otras exportaciones ExecuPack. Está construido exclusivamente para una ventana de 2.048 tokens, que queda fijada en el propio archivo `.pte` sin posibilidad de cambio en tiempo de ejecución.

Es relevante para desarrolladores que despliegan LLM en dispositivos móviles Android sin GPU dedicada: el autor reporta mejoras de velocidad de decodificación de 1,42× a 1,9k de profundidad frente a la caché fp32, con un impacto de calidad no significativo (KL Δ +0,001). No obstante, se trata de un experimento, no de un modelo publicado oficialmente dentro de ExecuPack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-3-1b-it`; detalles internos no disponibles en la ficha) |
| Parametros totales | 1B (según nombre del modelo base; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (fijada en el archivo `.pte`) |
| Tipos de cuantizacion | Pesos 4-bit GPTQ (grupo 32), activaciones int8 dinámicas, embeddings int8, caché KV int8 |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | ExecuTorch `.pte` (con `tokenizer.json` adjunto) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-it`, un transformer de 1.000 millones de parámetros afinado para instrucciones por Google. Esta ficha no documenta la arquitectura interna (número de capas, cabezas de atención, dimensión del modelo) ni los datos de entrenamiento del modelo base (tokens, composición del dataset, uso de RLHF/DPO).

La contribución específica de esta exportación es la cuantización de la caché KV a int8 mediante `quantize_kv_cache` de ExecuTorch, junto con pesos 4-bit GPTQ (grupo 32), activaciones int8 dinámicas y embeddings int8. El archivo se exportó con ExecuTorch 1.5.1 y superó una prueba de humo en host con generación greedy a través del `TextLLMRunner` en C++. El ancho de la caché forma parte del archivo `.pte`, por lo que no existe conmutador en tiempo de ejecución para cambiar entre int8 y fp32.

## Capacidades

- Generación de texto en modo chat/instrucciones (modelo `-it`).
- Razonamiento y respuesta a instrucciones generales heredados del modelo base Gemma 3 1B.
- Ejecución en CPU de dispositivos móviles mediante XNNPACK, sin necesidad de GPU.
- Inferencia con ventana de contexto de hasta 2.048 tokens.
- Carga mediante `LlmModule` de ExecuTorch o mediante ExecuServe (`execuserve --model <folder>`), con `tokenizer.json` junto al `.pte`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales offline en Android: el modelo puede ejecutarse íntegramente en la CPU de un móvil con unos 840 MB de memoria residente tras la carga (según el estudio del autor), lo que permite chatbots locales sin conexión en dispositivos de gama media-alta.
- Resumen y extracción de información en el dispositivo: con una ventana de 2.048 tokens se pueden procesar correos, notas o artículos breves localmente, evitando enviar datos sensibles a la nube.
- Autocompletado y redacción asistida en aplicaciones móviles: la decodificación a ~41 tok/s en un MediaTek Dimensity 9500s permite sugerencias de texto en tiempo casi real.
- Clasificación y etiquetado de texto en pipelines edge: el modelo puede generar etiquetas o respuestas cortas en aplicaciones de análisis local de mensajes.
- Prototipado de inferencia LLM en CPU con ExecuTorch: sirve como referencia para validar el pipeline ExecuTorch + XNNPACK + caché KV int8 antes de portar modelos mayores.
- Evaluación de cuantización de caché KV: útil para investigadores que quieran reproducir o comparar el impacto de la caché int8 frente a fp32 en calidad y velocidad en dispositivos reales.

## Benchmarks y rendimiento

Los datos disponibles provienen de un estudio del autor sobre tres móviles Android, tres libros y 1.9k de profundidad de contexto, comparando caché int8 frente a fp32 (no son mediciones de este archivo concreto en dispositivo):

| Metrica | Cache fp32 | Cache int8 | Mejora |
|---|---|---|---|
| Decodificacion a 1.9k de profundidad | 47,5 tok/s | 67,4 tok/s | 1,42× |
| Prefill primeros 2k tokens | 415 tok/s | 429 tok/s | 1,03× |
| Memoria residente tras carga | 884 MB | 840 MB | −44 MB |
| Calidad a 1.9k (KL Δ) | referencia | +0,001 (IC 95%: −0,008 a +0,010) | sin diferencia significativa |

En dispositivo (MediaTek Dimensity 9500s, Android 16, runtime CPU de ExecuServe 0.1.2), un prompt corto produjo una respuesta coherente a aproximadamente 41 tok/s en decodificación. No hay mediciones de prompt largo ni comparación con fp32 en ese teléfono. El autor advierte que las cifras son provisionales y provienen de una muestra pequeña.

## Requisitos de hardware

- VRAM/RAM estimada: ~840 MB de memoria residente tras la carga con caché int8 (según el estudio del autor en móviles Android); el repositorio ocupa 0,9 GB.
- GPU recomendadas: no aplica; el backend es XNNPACK sobre CPU.
- Cabe en dispositivos consumer: sí, en teléfonos Android con CPU moderna (probado en MediaTek Dimensity 9500s con Android 16); no se han publicado pruebas en GPU de escritorio ni en otros SoC.
- Opciones de despliegue: ExecuTorch (`LlmModule`), ExecuServe 0.1.2 (`execuserve --model <folder>`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.pte`.
- Latencia y throughput: ~41 tok/s de decodificación en dispositivo con prompt corto; 67,4 tok/s a 1.9k de profundidad en el estudio de CPU (cifras del estudio, no de este archivo en dispositivo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `alpharomercoma/gemma-3-1b-it-q8kv-ExecuTorch` (este) | 1B | 2.048 | ExecuTorch `.pte` | Gemma Terms of Use | Caché KV int8, pesos 4-bit GPTQ, experimental |
| `google/gemma-3-1b-it` | 1B | No disponible en la ficha | safetensors (modelo base) | Gemma Terms of Use | Modelo original de Google, sin cuantizar |
| Otras exportaciones ExecuPack de Gemma 3 1B | 1B | Variable | ExecuTorch `.pte` | Gemma Terms of Use | Caché KV en fp32 según la model card; el autor las cita como referencia |

No se dispone de datos comparativos de benchmarks frente a otros modelos de 1B en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: el autor indica explícitamente que no es un modelo publicado de ExecuPack y que las mediciones son provisionales y de muestra pequeña.
- Ventana fija de 2.048 tokens: el ancho de la caché está embebido en el `.pte`; no hay conmutador en tiempo de ejecución para cambiar entre int8 y fp32 ni para ampliar el contexto.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base Gemma 3 1B.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponibles en la ficha.
- Restricciones de licencia: sujeta a Gemma Terms of Use (https://ai.google.dev/gemma/terms); es necesario revisar las condiciones para uso comercial.
- Caveat para producción: las cifras de rendimiento provienen de un único estudio y de un único dispositivo probado; no hay validación en producción ni pruebas de prompt largo en el teléfono.
- No se documentan capacidades de tool calling, agentes, visión o audio para esta exportación.

## Enlaces

- Hugging Face: https://huggingface.co/alpharomercoma/gemma-3-1b-it-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Estudio de caché KV del autor: https://experimentalmachines.org/research/kv-cache/
