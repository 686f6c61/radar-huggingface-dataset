# experimentalmachines/gemma-3-1b-it-q8kv-ExecuTorch

## Resumen

`experimentalmachines/gemma-3-1b-it-q8kv-ExecuTorch` es una exportación cuantizada del modelo de texto `google/gemma-3-1b-it` de Google, empaquetada en formato ExecuTorch (`.pte`) para ejecución en CPU de dispositivos Android mediante el backend XNNPACK. El autor, experimentalmachines, la publica como material reproducible del estudio "The 8-bit KV cache in two Android apps", con ficheros verificados por SHA-256 contra los usados en un teléfono real.

La particularidad técnica es el uso de una caché KV de 8 bits (int8) junto con pesos cuantizados a 4 bits (esquema 8da4w con GPTQ), lo que reduce el consumo de memoria y acelera la generación en ventanas de contexto largas. Se ofrecen cinco variantes con ventana de 2.048, 4.096, 8.192, 16.384 y 32.768 tokens, con tamaños de entre 0,88 GB y 1,14 GB.

Es relevante para desarrolladores que despliegan LLM en móvil sin GPU ni servidor: demuestra ganancias de hasta 1,70x en velocidad de escritura a 32k de contexto respecto a la variante con caché FP32. No obstante, el propio autor advierte de que estos ficheros no superan su prueba de tool calling y no los recomienda como opción de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 3 1B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 1B (según el identificador del modelo base `gemma-3-1b-it`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (variantes de 2.048, 4.096, 8.192, 16.384 y 32.768) |
| Tipos de cuantizacion | Pesos 4 bits con GPTQ (esquema 8da4w); caché KV en int8 (8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (términos de la licencia de Google; ver `LICENSE` y `NOTICE` en el repo) |
| Formato de pesos | ExecuTorch `.pte` (backend XNNPACK, CPU) |
| Runtime | ExecuTorch 1.5.1 (requiere custom ops de LLM y kernels cuantizados) |
| Revision del modelo base | `dcc83ea841ab` de `google/gemma-3-1b-it` |
| Tamano del repositorio | 4,9 GB |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de `google/gemma-3-1b-it`, un transformer de 1.000 millones de parámetros de la familia Gemma 3 de Google. No se dispone de información sobre la arquitectura interna detallada, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, más allá de lo que documenta la model card del modelo base.

La innovación de esta exportación es el pipeline de cuantización y empaquetado: pesos en 4 bits con GPTQ bajo el esquema 8da4w y caché KV en int8, compilados a ExecuTorch para ejecutarse en CPU con XNNPACK. El autor publica una variante paralela con caché FP32 (`gemma-3-1b-it-f32kv-ExecuTorch`) construida a partir de los mismos pesos de 4 bits, lo que permite aislar el efecto de la caché KV de 8 bits. Los ficheros se generaron con ExecuTorch 1.5.1 y se verificaron por SHA-256 contra los ejecutados en un POCO X8 Pro Max (Dimensity 9500s, 12 GB de RAM).

## Capacidades

- Generación de texto en modo chat (variante `-it`, instruction-tuned) del modelo base Gemma 3 1B.
- Procesamiento de contexto largo: hasta 32.768 tokens según la variante seleccionada.
- Ejecución totalmente en dispositivo (on-device) en CPU de Android, sin conexión a red.
- Tool calling: el modelo base lo soporta, pero esta exportación falla la comprobación del autor (ver limitaciones).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio y modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de texto en dispositivo Android: el modelo puede ejecutarse en CPU con XNNPACK en un teléfono de gama alta, gestionando conversaciones locales sin enviar datos a la nube, con ventanas de hasta 32k tokens.
- Resumen de documentos largos en móvil: la variante de 32k permite condensar informes o hilos extensos en un dispositivo con 12 GB de RAM, donde la caché int8 mantiene el consumo en torno a 1.048 MB.
- Autocompletado y redacción en aplicaciones de notas: con 33,2 tok/s a 2k de contexto en el dispositivo de referencia, es viable para sugerencias interactivas de texto.
- Clasificación y extracción de información offline: útil en entornos sin conectividad (campo, aviación, zonas rurales) para etiquetar o extraer campos de formularios localmente.
- Estudio y reproducción de investigación sobre cuantización de caché KV: los ficheros permiten reproducir las mediciones del autor comparando las variantes int8 y FP32 con idénticos pesos.
- Prototipado de pipelines ExecuTorch: sirve como referencia de integración con ExecuServe y OpenWeights para equipos que quieran compilar sus propios modelos a `.pte`.
- Filtrado y moderación local de texto: un modelo de 1B con baja latencia puede actuar como primera capa de clasificación en el dispositivo antes de escalar a un servidor.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en un POCO X8 Pro Max (Dimensity 9500s, 12 GB), ExecuServe 0.1.2, solo CPU, con la ventana casi llena. Velocidad de escritura: mediana de cuatro prompts emparejados. Recuerdo (recall): seis prompts. 2k–8k en Android 16; 16k y 32k en Android 17.

| Ventana | Escritura (tok/s), 32-bit / 8-bit | Ganancia escritura | Ganancia lectura | Recuerdo de 6, 32-bit / 8-bit | Memoria (MB), 32-bit / 8-bit |
|---|---|---|---|---|---|
| 2k | 24,8 / 33,2 | 1,34x | 1,01x | 2 / 1 | no registrado |
| 4k | 23,1 / 31,5 | 1,38x | 0,97x | 0 / 0 | 886 / 835 |
| 8k | 19,2 / 27,6 | 1,46x | 1,02x | 0 / 0 | 932 / 884 |
| 16k | 14,5 / 23,1 | 1,60x | 1,07x | 0 / 0 | 1.038 / 915 |
| 32k | 9,7 / 16,5 | 1,70x | 1,11x | 1 / 1 | 1.274 / 1.048 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: no requiere GPU; el modelo corre en CPU. Memoria del proceso medida entre 835 MB (4k, 8 bits) y 1.048 MB (32k, 8 bits) en el dispositivo de referencia.
- Tamaño en disco: entre 0,88 GB (2k) y 1,14 GB (32k) por fichero `.pte`.
- GPU recomendadas: no aplica; el backend es XNNPACK sobre CPU.
- Dispositivo de referencia: POCO X8 Pro Max con Dimensity 9500s y 12 GB de RAM. No se han publicado pruebas en otros SoC.
- Despliegue: ExecuServe 0.1.2 y OpenWeights (repositorio del autor). Fuera de esas herramientas, el runtime debe soportar las custom ops de LLM de ExecuTorch y los kernels cuantizados; compilado con ExecuTorch 1.5.1.
- Latencia y throughput: 33,2 tok/s de escritura a 2k y 16,5 tok/s a 32k con caché int8 en el dispositivo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `experimentalmachines/gemma-3-1b-it-q8kv-ExecuTorch` (este) | 1B | hasta 32.768 | `.pte` / ExecuTorch (CPU, Android) | Gemma | Caché KV int8; falla la prueba de tool calling del autor |
| `experimentalmachines/gemma-3-1b-it-f32kv-ExecuTorch` | 1B | hasta 32.768 | `.pte` / ExecuTorch (CPU, Android) | Gemma | Mismos pesos 4 bits, caché KV FP32; 1,34x–1,70x más lento que la variante int8 |
| `google/gemma-3-1b-it` | 1B | no disponible en la información proporcionada | Safetensors / PyTorch | Gemma | Modelo base sin cuantizar; no apto para móvil sin cuantización adicional |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Tool calling deficiente: el autor indica que estos ficheros fallan su comprobación de tool calling con ambas cachés. Con caché int8, el modelo mantuvo la elección correcta en 8 de 11 prompts; con FP32, en 7 de 11. El umbral exigido es del 90 %.
- No recomendado para producción: el autor publica los ficheros por reproducibilidad del estudio, no como opción recomendada.
- Recuerdo muy bajo en contexto largo: 0 de 6 prompts recordados a 4k, 8k y 16k, y 1 de 6 a 32k, tanto en int8 como en FP32. La ventana nominal de 32k no equivale a uso fiable de esa información.
- Dependencia de runtime específico: requiere ExecuTorch 1.5.1 con custom ops de LLM y kernels cuantizados; no es portable a llama.cpp, vLLM ni Ollama en su formato actual.
- Licencia Gemma: uso comercial sujeto a los términos de Google; se debe respetar `LICENSE` y la atribución de `NOTICE`.
- Idiomas soportados no documentados en esta exportación.
- Riesgo de alucinación propio de un modelo de 1B cuantizado a 4 bits; no se han publicado evaluaciones de calidad más allá de la prueba de tool calling y el recuerdo descrito.
- Mediciones limitadas a un único dispositivo (POCO X8 Pro Max); el rendimiento en otros SoC no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/gemma-3-1b-it-q8kv-ExecuTorch
- Variante con caché FP32: https://huggingface.co/experimentalmachines/gemma-3-1b-it-f32kv-ExecuTorch
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Estudio del autor: https://experimentalmachines.org/experiments/kv-cache-apps/
- OpenWeights (repositorio): https://github.com/ExperimentalMachines/openweights
