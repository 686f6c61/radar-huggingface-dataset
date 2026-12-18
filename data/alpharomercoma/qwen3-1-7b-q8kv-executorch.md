# alpharomercoma/Qwen3-1.7B-q8kv-ExecuTorch

## Resumen

Qwen3-1.7B-q8kv-ExecuTorch es un export experimental del modelo Qwen3-1.7B de Qwen (Alibaba) a formato ExecuTorch (`.pte`) para ejecución en CPU mediante el backend XNNPACK, con la particularidad de que la caché KV se almacena en int8 en lugar de fp32. El objetivo es reducir el uso de memoria y acelerar la decodificación en dispositivos de borde (móviles Android, principalmente), a costa de un prefill más lento.

El modelo base Qwen3-1.7B es un transformer denso de 1.700 millones de parámetros con modo de razonamiento (etiquetas think) y soporte multilingüe. En este export, los pesos están cuantizados a 4 bits mediante GPTQ (grupo 32), las activaciones a int8 dinámico y los embeddings a int8, lo que reduce el repositorio a 1,3 GB.

El autor (alpharomercoma) lo marca explícitamente como experimento, no como modelo publicado de ExecuPack: la ventana de contexto está fijada en 2.048 tokens en el propio archivo (no hay conmutador en tiempo de ejecución) y todavía no se ha probado en dispositivo. Es relevante porque documenta una técnica concreta (cuantización de la caché KV a int8 en ExecuTorch) con mediciones preliminares sobre tres móviles Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B), exportado a ExecuTorch con backend XNNPACK |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (fijada en el archivo `.pte`) |
| Tipos de cuantizacion | Pesos 4-bit GPTQ (grupo 32), activaciones int8 dinámico, embeddings int8, caché KV int8 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (archivo `Qwen3-1.7B-q8kv-8da4w-gptq-2k.pte`) |

## Arquitectura y entrenamiento

El export parte de `Qwen/Qwen3-1.7B` (revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), un transformer denso de 1,7B parámetros. Sobre el modelo base se aplican tres cuantizaciones: GPTQ 4-bit con grupo de 32 para los pesos, int8 dinámico para las activaciones e int8 para los embeddings. La innovación específica de este archivo es el uso de `quantize_kv_cache` de ExecuTorch para almacenar la caché KV en int8 en lugar de fp32.

El export se realizó con ExecuTorch 1.5.1 y pasó una prueba de humo en host (generación greedy mediante el `TextLLMRunner` en C++). Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. Según el autor, las mediciones proceden de un estudio en CPU sobre tres teléfonos Android, tres libros y una profundidad de 1,9k tokens; son datos del estudio, no de una prueba de este archivo en dispositivo.

## Capacidades

- Generación de texto autoregresiva en CPU mediante ExecuTorch y XNNPACK.
- Hereda las capacidades del modelo base Qwen3-1.7B, incluido el modo de razonamiento con etiquetas think (no verificado en este export).
- Ventana de contexto limitada a 2.048 tokens por diseño del archivo.
- Caché KV cuantizada a int8: reduce memoria residente y acelera la decodificación a profundidades altas.
- No hay soporte documentado de tool calling, agentes, visión ni audio en este export.
- Capacidades multilingües del modelo base no confirmadas en la información disponible.

## Casos de uso

- Inferencia en móviles Android: el `.pte` está pensado para ejecutarse en CPU con XNNPACK; la caché KV int8 reduce la memoria residente tras la carga (1.743 → 1.412 MB en el estudio) y acelera la decodificación a 1,9k de profundidad (14,1 → 27,0 tok/s), lo que lo hace adecuado para asistentes locales en dispositivos con RAM limitada.
- Generación de texto en el borde sin GPU: al no requerir acelerador, puede integrarse en aplicaciones Android mediante ExecuTorch `LlmModule` o ExecuServe (`execuserve --model <folder>`), con `tokenizer.json` junto al `.pte`.
- Prototipado de cuantización de caché KV: sirve como referencia reproducible para evaluar el compromiso entre velocidad de decodificación y velocidad de prefill (220 → 148 tok/s, 0,67×) antes de adoptar la técnica en producción.
- Evaluación de calidad bajo cuantización: el estudio reporta KL Δ −0,004 (IC 95 % −0,014 a +0,005) a 1,9k de profundidad, por lo que el archivo es útil para validar que la cuantización int8 de la caché no degrada significativamente la salida en tareas de contexto medio.
- Investigación en eficiencia de memoria: permite medir el ahorro de memoria residente (331 MB en el estudio) en dispositivos con restricciones de RAM.
- Docencia y experimentación con ExecuTorch: ejemplo práctico de exportación `.pte` con GPTQ 4-bit, activaciones int8 y caché KV int8 en un flujo C++ (`TextLLMRunner`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas mediciones son del estudio en CPU sobre tres móviles Android, tres libros y 1,9k de profundidad, comparando caché int8 frente a fp32:

| Metrica | Cache fp32 | Cache int8 | Ratio |
|---|---|---|---|
| Decodificacion a 1,9k de profundidad | 14,1 tok/s | 27,0 tok/s | 1,91x |
| Prefill sobre los primeros 2k tokens | 220 tok/s | 148 tok/s | 0,67x |
| Memoria residente tras carga | 1.743 MB | 1.412 MB | -331 MB |
| Calidad a 1,9k (KL) | referencia | Δ -0,004 (IC 95 % -0,014 a +0,005) | sin diferencia significativa |

El autor advierte que son mediciones de un único estudio con muestra pequeña y deben tratarse como provisionales. No se ha ejecutado este archivo concreto en dispositivo.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,3 GB; la memoria residente tras carga medida en el estudio es de 1.412 MB con caché int8 (1.743 MB con fp32).
- GPU recomendadas: no aplica; el export es para CPU con XNNPACK. No hay datos de ejecución en GPU.
- Cabe en dispositivos de consumo: sí, está orientado a teléfonos Android (tres modelos probados en el estudio, sin especificar cuáles).
- Opciones de despliegue: ExecuTorch `LlmModule` o ExecuServe (`execuserve --model <folder>`), con `tokenizer.json` junto al `.pte`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación 27,0 tok/s y prefill 148 tok/s a 1,9k de profundidad en el estudio (caché int8); no hay mediciones en dispositivo para este archivo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros exports de Qwen3-1.7B ni con modelos de tamaño comparable en ExecuTorch.

## Limitaciones y advertencias

- Estado experimental: no es un modelo publicado de ExecuPack y no se ha probado en dispositivo; las cifras son provisionales y de una sola fuente.
- Contexto fijo de 2.048 tokens: la ventana está codificada en el archivo `.pte` y no hay conmutador en tiempo de ejecución.
- Prefill más lento: la caché int8 reduce la velocidad de prefill a 0,67× respecto a fp32, lo que penaliza cargas de contexto largo.
- Riesgo de alucinación: inherente al modelo base Qwen3-1.7B; no hay evaluación de calidad más allá del KL reportado.
- Idiomas soportados no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el export experimental.
- Sin soporte documentado de tool calling, agentes, visión ni audio en este export.
- Dependencia de la versión de ExecuTorch (1.5.1) y del backend XNNPACK; la compatibilidad con otras versiones no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/alpharomercoma/Qwen3-1.7B-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Detalles del estudio de caché KV: https://experimentalmachines.org/research/kv-cache/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
