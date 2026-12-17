# Coeloyannisairesearch/Qwen4-35B-A3B-192E-11G-GGUF

## Resumen
Qwen4-35B-A3B-192E-11G-GGUF es una derivación cuantizada en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario Coeloyannisairesearch. Se trata de una modificación del modelo base en la que se retienen 192 de los 256 expertos enrutados originales, junto con la capa de borrador MTP (multi-token prediction) integrada, todo empaquetado en un único archivo GGUF de 20,9 GB.

El interés principal de esta variante reside en su optimización extrema para inferencia local: según la model card, alcanza un pico de memoria total de 11.030 MiB (10,8 GiB) con una ventana de contexto de 65.536 tokens usando caché KV en `q8_0` y manteniendo la tabla de embeddings por capa (`per_layer_token_embd`) en CPU. Esto permite ejecutar un modelo MoE de gran tamaño en hardware de consumo, como un Apple Silicon de 24 GB.

El modelo está orientado a generación de texto conversacional y razonamiento, con soporte multilingüe declarado, y se distribuye bajo licencia Apache-2.0. Su relevancia actual radica en demostrar que es posible comprimir y podar modelos MoE de frontera para llevarlos a equipos personales sin renunciar por completo a la ventana de contexto larga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con 192 de 256 expertos enrutados retenidos y capa MTP integrada |
| Parametros totales | 48.116.926.336 (según metadatos del Hub) |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | 65.536 tokens (medido con caché KV `q8_0`) |
| Tipos de cuantizacion | GGUF (archivo único `Qwen4-35B-A3B-192E-11G-YC.gguf`, 20,9 GB); se menciona también `UD-IQ1_S` como comparación |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (912 tensores en un único archivo, incluye tabla PLE y capa MTP) |

## Arquitectura y entrenamiento
El modelo es una derivación cuantizada y podada del Qwen4-35B-A3B original. La arquitectura subyacente es un transformer de tipo Mixture of Experts con 256 expertos enrutados en el modelo base, de los cuales esta versión conserva 192. Adicionalmente, el archivo GGUF incluye la capa de borrador MTP (multi-token prediction), que permite decodificación especulativa, y la tabla de embeddings por capa (`per_layer_token_embd` / PLE), que puede mantenerse en CPU para ahorrar VRAM.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La model card únicamente documenta el proceso de modificación y empaquetado: la combinación del núcleo modificado de 192 expertos con el tensor de embeddings por capa sin modificar procedente de `unsloth/Qwen4-35B-A3B-GGUF`, ambos bajo Apache-2.0.

La innovación técnica destacable es el empaquetado en un único archivo GGUF sin necesidad de shard `-00002` ni flag `--ple`, junto con la posibilidad de offload de la tabla PLE a CPU, lo que reduce significativamente el uso de VRAM. También se documenta el uso de decodificación especulativa mediante la capa MTP integrada, con una mejora de aproximadamente el 16% en velocidad de generación a cambio de unos 638 MiB adicionales de memoria.

## Capacidades
- Generación de texto conversacional con soporte de modo de razonamiento (thinking) configurable mediante `--reasoning on/off` y `--reasoning-budget`.
- Razonamiento multi-paso con presupuesto de tokens de pensamiento ajustable.
- Soporte de tool calling y function calling (se mencionan benchmarks BFCL y una prueba de "tool screen").
- Capacidades multilingües declaradas (inglés y multilingüe).
- Decodificación especulativa mediante capa MTP integrada.
- Capacidad de visión potencial: existen archivos `mmproj` upstream para la arquitectura base, aunque la entrada de imagen no ha sido evaluada en esta build.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso
- Asistente conversacional local en equipos de consumo: el modelo cabe en un Apple Silicon de 24 GB con 65.536 tokens de contexto, lo que permite mantener conversaciones largas con historial extenso sin depender de la nube.
- Generación de código asistida en IDE local: el soporte de tool calling y el modo de razonamiento con presupuesto configurable permiten integrarlo en flujos de autocompletado y refactorización, ajustando el esfuerzo de pensamiento según la tarea.
- Agentes autónomos multi-paso: la ventana de 65k tokens y el soporte de function calling lo hacen adecuado para tareas que requieren mantener estado y llamar a herramientas externas durante varias iteraciones.
- Procesamiento de documentos largos: con 65.536 tokens de contexto se pueden analizar contratos, informes o artículos extensos en una sola pasada, manteniendo la tabla PLE en CPU para no agotar la VRAM.
- Servidor de inferencia privado para desarrollo: mediante `llama-server` con `--jinja` y modo de razonamiento, se puede desplegar una API compatible con endpoints en hardware local para prototipado sin costes de API externa.
- Evaluación y benchmarking de técnicas de poda MoE: al ser una derivación con 192 de 256 expertos, sirve como caso de estudio reproducible para investigar el impacto de la poda de expertos en calidad y velocidad.
- Traducción y generación multilingüe: el soporte multilingüe declarado permite tareas de traducción y generación en varios idiomas, aunque sin benchmarks específicos publicados en la información disponible.

## Benchmarks y rendimiento
Los datos disponibles provienen de mediciones locales del autor con `llama.cpp b13002` en Apple Silicon (24 GB), con modo de razonamiento activado (`--reasoning-budget 2048`), caché KV `q8_0`, `-ot per_layer_token_embd=CPU`, muestreo con semilla (`temperature 1.0`, `top_p 0.95`, `top_k 20`, `min_p 0`, sin penalizaciones), límite de respuesta de 8.192 tokens y contexto de 32.768 tokens para precisión; memoria y velocidad medidas a 65.536 tokens.

| Metrica | Valor |
|---|---|
| Memoria pico @ 65k (archivo único, PLE en CPU) | 11.030 MiB (10,8 GiB) |
| Velocidad de generación (8k / 32k) | 40,9 / 39,1 tok/s |
| Memoria pico (split de 2 partes) | 10.999 MiB |
| Velocidad (split de 2 partes) | 41,1 / 39,3 tok/s |
| Hard coding A (dos semillas) | 43/80 y 29/80 intentos |
| BFCL non-live parallel | 341 / 339 |
| Decodificación especulativa MTP | ~16% más rápida, +638 MiB, 34/80 vs 43/80 (diferencia no estadísticamente separada) |

La model card menciona también una prueba de "tool screen" con 150 casos y una ejecución, y comparaciones con `UD-IQ1_S` (43/80 vs 29/80 en hard coding A), pero los datos completos de esas tablas no están íntegramente disponibles en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: 11.030 MiB (10,8 GiB) de memoria total pico con contexto de 65.536 tokens, caché KV `q8_0` y tabla PLE en CPU. Con la tabla PLE en GPU el consumo sería mayor.
- GPU recomendadas: el autor ha verificado el funcionamiento en Apple Silicon de 24 GB con Metal. No se han documentado mediciones en GPU NVIDIA o AMD en la información disponible.
- Cabe en GPU de consumo: sí, en Apple Silicon de 24 GB (verificado). Para GPUs NVIDIA de consumo (RTX 4090 de 24 GB, por ejemplo) no hay datos publicados en la información disponible.
- Opciones de despliegue: `llama.cpp` versión b13002 o superior (requerido para soporte Qwen4 MoE), con `llama-server` y `llama-cli`. Se menciona compatibilidad con endpoints. No se documenta soporte para vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: 40,9 tok/s a 8k de contexto y 39,1 tok/s a 32k en Apple Silicon de 24 GB con Metal. La decodificación especulativa MTP ofrece aproximadamente un 16% más de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-192E-11G-GGUF (este) | 48,1B totales (192/256 expertos) | 65.536 | Apache-2.0 | GGUF, archivo único | Pico de 11.030 MiB @ 65k, 40,9/39,1 tok/s |
| Qwen/Qwen4-35B-A3B (base) | 48,1B totales (256 expertos) | No disponible en la información | Apache-2.0 | Pesos originales | Modelo base sin poda; mayor tamaño y consumo |
| unsloth/Qwen4-35B-A3B-GGUF | No disponible | No disponible | Apache-2.0 | GGUF | Fuente del tensor PLE sin modificar usado en esta derivación |
| UD-IQ1_S (mencionado) | No disponible | No disponible | No disponible | GGUF | Comparado en hard coding A: 29/80 vs 43/80 |

No se dispone de datos suficientes para comparar con modelos de otras familias (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias
- La poda de 256 a 192 expertos puede degradar la calidad respecto al modelo base; no se publican comparativas de calidad frente al Qwen4-35B-A3B completo en la información disponible.
- La decodificación especulativa MTP mostró una diferencia de precisión (34/80 vs 43/80) que el autor califica como no estadísticamente separada, pero que indica cierta variabilidad.
- La entrada de imagen (`--mmproj`) no ha sido evaluada en esta build, por lo que las capacidades de visión no están verificadas.
- Los benchmarks se han ejecutado en un único entorno (Apple Silicon, `llama.cpp b13002`) con un harness concreto; la generalización a otras plataformas no está documentada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación en la información disponible.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de cambios (sección 4(b) aplicada a la derivación). Es necesario conservar los avisos de licencia del modelo base y de la fuente del tensor PLE.
- El modelo requiere `llama.cpp b13002` o superior; versiones anteriores pueden no cargar correctamente la arquitectura Qwen4 MoE.
- La model card advierte de que los valores por defecto de `llama-server` difieren de los recomendados por el autor si no se pasan explícitamente los parámetros de muestreo.

## Enlaces
- Hugging Face: https://huggingface.co/Coeloyannisairesearch/Qwen4-35B-A3B-192E-11G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente del tensor PLE: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp (referencia al motor b13002 mencionado en la model card)
