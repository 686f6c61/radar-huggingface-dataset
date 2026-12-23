# alpharomercoma/Qwen3-1.7B-q8kv-ExecuTorch

## Resumen

Qwen3-1.7B-q8kv-ExecuTorch es una exportación experimental del modelo Qwen3-1.7B de Qwen (Alibaba) al formato `.pte` de ExecuTorch, preparada por el usuario alpharomercoma para ejecución en CPU mediante el backend XNNPACK. Su particularidad es que la caché KV se almacena en int8 (`quantize_kv_cache`) en lugar de fp32, lo que reduce el consumo de memoria residente y acelera la decodificación en dispositivos móviles. Los pesos se cuantizan a 4 bits con GPTQ (grupo 32), las activaciones a int8 dinámico y los embeddings a int8.

El modelo está pensado exclusivamente para una ventana de contexto de 2.048 tokens, ya que el ancho de la caché forma parte del propio fichero `.pte` y no puede cambiarse en tiempo de ejecución. Se trata de un experimento, no de un modelo publicado dentro de la familia ExecuPack, y su interés radica en demostrar que una caché KV en int8 reduce el uso de memoria (1.743 → 1.412 MB tras la carga) y acelera la decodificación en profundidades largas (14,1 → 27,0 tok/s a 1,9k tokens en un estudio en CPU), a costa de un prefill más lento en ese mismo estudio (220 → 148 tok/s).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), exportado a ExecuTorch con backend XNNPACK |
| Parámetros totales | 1,7 mil millones (modelo base Qwen/Qwen3-1.7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana fija del fichero `.pte`) |
| Tipos de cuantización | Pesos 4-bit GPTQ (grupo 32), activaciones int8 dinámico, embeddings int8, caché KV int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch), con `tokenizer.json` adjunto |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1,7 mil millones de parámetros desarrollado por Qwen (Alibaba). Esta ficha no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO), por lo que esos datos deben consultarse en la model card original de Qwen/Qwen3-1.7B.

La innovación técnica de esta exportación concreta es la cuantización de la caché KV a int8 mediante `quantize_kv_cache` de ExecuTorch, combinada con pesos GPTQ de 4 bits y activaciones int8 dinámicas. El fichero se exportó con ExecuTorch 1.5.1 y pasó una prueba de humo en host (generación greedy con `TextLLMRunner` en C++). La revisión del modelo fuente utilizada es `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, y los ficheros del tokenizador se copiaron de esa misma revisión.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy (la prueba de humo documentada usa generación greedy).
- Razonamiento, código y matemáticas heredados de Qwen3-1.7B (no se documentan evaluaciones específicas en esta ficha).
- Ejecución en CPU de dispositivos móviles Android mediante XNNPACK.
- Gestión de contexto hasta 2.048 tokens con caché KV cuantizada a int8.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia en móviles Android sin GPU: el modelo se ejecuta en CPU con XNNPACK y una caché KV int8 que reduce la memoria residente a 1.412 MB tras la carga, lo que permite desplegarlo en teléfonos con memoria limitada mediante ExecuServe (`execuserve --model <folder>`).
- Asistentes locales con prompts de hasta 2k tokens: la ventana fija de 2.048 tokens cubre conversaciones cortas o consultas de un solo turno con contexto moderado, adecuadas para un asistente embebido en aplicación móvil.
- Procesamiento de documentos breves en el dispositivo: resúmenes, extracción de campos o clasificación de textos de hasta ~2.000 tokens sin salir del teléfono, evitando enviar datos a la nube.
- Prototipado de pipelines ExecuTorch: sirve como referencia para desarrolladores que quieran medir el impacto de una caché KV int8 frente a fp32 en su propio hardware antes de adoptar la técnica en producción.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo, es apto para escenarios donde el texto del usuario no puede salir del terminal (notas personales, mensajes, formularios).
- Evaluación comparativa de cuantizaciones: útil para investigar el compromiso entre calidad (KL Δ −0,004 a 1,9k de profundidad, IC 95 % −0,014 a +0,005) y velocidad de decodificación en CPUs móviles.

## Benchmarks y rendimiento

Los datos disponibles provienen de un estudio en CPU sobre tres teléfonos Android, tres libros y 1,9k tokens de profundidad, comparando caché KV int8 frente a fp32. No son una prueba de este fichero concreto en dispositivo.

| Métrica | Caché fp32 | Caché int8 | Cambio |
|---|---|---|---|
| Decode a 1,9k de profundidad | 14,1 tok/s | 27,0 tok/s | 1,91× |
| Prefill primeros 2k tokens | 220 tok/s | 148 tok/s | 0,67× |
| Memoria residente tras carga | 1.743 MB | 1.412 MB | −331 MB |
| Calidad a 1,9k (KL Δ) | — | −0,004 (IC 95 % −0,014 a +0,005) | sin diferencia significativa |

Medición en un MediaTek Dimensity 9500s (Android 16, ExecuServe 0.1.2), prompt de 2.076 tokens y 80 tokens generados, dos ejecuciones por configuración:

| Métrica | Caché fp32 | Caché int8 |
|---|---|---|
| Prefill | 159–185 tok/s | 190–196 tok/s |
| Decode | 11,7–12,2 tok/s | 19,2–19,7 tok/s |

El propio autor advierte que son mediciones de un único estudio y una muestra pequeña, por lo que deben considerarse provisionales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,4 GB de memoria residente tras la carga con caché int8 (1.743 MB con fp32), según el estudio citado.
- GPU recomendadas: no aplica; el backend es XNNPACK sobre CPU.
- Cabe en GPU de consumo: no aplica (ejecución en CPU). Cabe en teléfonos Android de gama alta como el MediaTek Dimensity 9500s citado.
- Opciones de despliegue: ExecuTorch (`LlmModule`) y ExecuServe (`execuserve --model <folder>`), colocando `tokenizer.json` junto al `.pte`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el Dimensity 9500s, prefill de 190–196 tok/s y decode de 19,2–19,7 tok/s con caché int8; en el estudio en CPU, decode de 27,0 tok/s a 1,9k de profundidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-q8kv-ExecuTorch | 1,7B | 2.048 tokens | `.pte` / ExecuTorch (CPU, XNNPACK) | Apache 2.0 | Hugging Face (15 descargas, 0 likes) |
| Qwen/Qwen3-1.7B (original) | 1,7B | no disponible en esta ficha | safetensors / transformers | Apache 2.0 | Hugging Face |
| Otras exportaciones ExecuPack con caché fp32 | 1,7B | no disponible | `.pte` / ExecuTorch | Apache 2.0 | Hugging Face (según el autor) |

La comparativa con modelos de otros tamaños o familias no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: no es un modelo publicado de ExecuPack y el autor lo etiqueta explícitamente como experimento.
- Ventana fija de 2.048 tokens: el ancho de la caché está grabado en el fichero `.pte` y no hay conmutador en tiempo de ejecución; no puede ampliarse el contexto sin reexportar.
- Prefill más lento en el estudio en CPU (0,67×), aunque en el teléfono medido el prefill fue más rápido; el comportamiento puede variar según el dispositivo.
- Mediciones provisionales: un solo estudio, tres teléfonos y una muestra pequeña; no hay benchmarks estándar publicados.
- Idiomas soportados no documentados en esta ficha; deben verificarse en la model card de Qwen3-1.7B.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; son los propios del modelo base Qwen3-1.7B.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribución al modelo fuente Qwen/Qwen3-1.7B (revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`).
- Solo CPU: no hay soporte documentado para GPU, lo que limita el throughput en servidores.

## Enlaces

- Hugging Face: https://huggingface.co/alpharomercoma/Qwen3-1.7B-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Estudio sobre caché KV: https://experimentalmachines.org/research/kv-cache/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
