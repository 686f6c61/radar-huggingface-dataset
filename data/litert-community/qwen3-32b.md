# litert-community/Qwen3-32B

## Resumen

Este repositorio aloja dos conversiones a LiteRT-LM del modelo Qwen/Qwen3-32B, un transformer denso de 32.800 millones de parámetros desarrollado por Alibaba (Qwen). Las conversiones, realizadas por la comunidad litert-community, están pensadas para ejecutarse en el backend GPU de LiteRT-LM en hardware Apple (GPU Metal/WebGPU), lo que permite llevar un modelo de 32B a un Mac con memoria unificada sin necesidad de GPUs dedicadas de centro de datos.

El problema que resuelve es el de la inferencia local de modelos de gran tamaño en equipos de consumo: el archivo int4 (19,6 GB) cabe cómodamente en un M4 Max de 128 GB y alcanza 15,88 tokens/s de decodificación y 159,58 tokens/s de prefill. El archivo int8 (32,9 GB) prioriza precisión sobre velocidad (13,23 tokens/s de decodificación). Ambos usan una ventana de contexto configurada de 4096 tokens, reduciendo sustancialmente el contexto nativo de 32.768 tokens del modelo original.

La relevancia actual radica en que Qwen3 incluye modo de razonamiento (etiquetas think) y es un referente open source en razonamiento y generación de código, y estas conversiones demuestran que LiteRT-LM puede ejecutar modelos de 32B en GPUs de Apple con precisión aceptable frente al checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (64 capas, 64 cabezas query, 8 cabezas key-value) |
| Parametros totales | 32.800 millones (32,8B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-32B; 4096 tokens configurados en estas conversiones LiteRT-LM |
| Tipos de cuantizacion | int4 blockwise (bloques de 32 con búsqueda de clip) e int8 per-channel; lm_head y tabla de tokens en int8 |
| Idiomas soportados | en (inglés; el modelo base Qwen3-32B es multilingüe, pero la model card solo declara inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | .litertlm (LiteRT-LM, con sección TFLiteWeights de pesos externos) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-32B, un transformer denso de 32,8B parámetros con 64 capas, 64 cabezas de atención query y 8 de key-value (atención GQA) y 32.768 tokens de contexto nativo. Qwen3 incorpora un modo de razonamiento que emite etiquetas think antes de responder, y que puede desactivarse mediante la plantilla de chat (`enable_thinking`).

Las conversiones de este repositorio se exportaron desde el checkpoint bf16 (revisión `9216db57`) con litert-torch 0.10.0 y se cuantizaron con ai-edge-quantizer 0.10.1. El archivo int4 usa cuantización blockwise en bloques de 32 con búsqueda de escala por clip (11 candidatas) seguida de tres refinamientos por mínimos cuadrados; el archivo int8 usa cuantización per-channel. Tras cuantizar, los pesos de las capas lineales del decodificador se movieron a una sección TFLiteWeights externa al grafo para LiteRT-LM 0.19.1. En el archivo int8, el uso de activaciones fp16 en lugar de fp32 aumentó la mediana de decodificación un 1,2 %, dentro del margen entre ejecuciones.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), activable o desactivable por la plantilla de chat.
- Generación de código y tareas técnicas afines, heredadas de Qwen3-32B.
- Capacitación multilingüe en el modelo base (Qwen3), aunque la model card solo declara inglés.
- Ejecución local en dispositivos con GPU Apple mediante LiteRT-LM (backend GPU), sin servidores externos.
- Streaming de tokens con sampler configurado (top-k 20, top-p 0,95, temperatura 0,6).
- No se documenta tool calling, function calling, visión, audio ni capacidades agénticas nativas en la información disponible para esta conversión.

## Casos de uso

- Inferencia local en estaciones de trabajo Mac: ejecutar Qwen3-32B en un M4 Max sin GPU dedicada, usando el archivo int4 (19,6 GB) para caber en memoria unificada y mantener 15,88 tokens/s de decodificación.
- Asistente de desarrollo en local: integrar el modelo como autocompletado o chat técnico en editores y scripts personales, aprovechando el modo de razonamiento para tareas de depuración.
- Prototipado de razonamiento de cadena (chain-of-thought) sin nube: experimentar con el comportamiento con etiquetas think activadas y desactivadas en problemas matemáticos o lógicos, comparando el impacto en calidad frente al coste de tokens.
- Evaluación comparativa de formatos de cuantización: usar los dos archivos (int4 e int8) para medir el trade-off de precisión frente a velocidad (comparación con la conversión MLX 4-bit y el checkpoint bf16) en tareas de generación.
- Privacidad en datos sensibles: ejecutar el modelo en local para documentos internos que no pueden enviarse a APIs externas, aprovechando la ventana de 4096 tokens.
- Enseñanza y demostración de LLM en vivo: mostrar en un portátil Apple la ejecución de un modelo de 32B con LiteRT-LM y su comando `litert_lm_advanced_main` para benchmark y sampler.
- Integración en pipelines offline de generación: generar resúmenes, clasificaciones o textos en lotes sobre una Mac como servidor local, sin dependencia de infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. La model card solo recoge medidas de rendimiento y precisión de la conversión:

| Medida | Archivo int4 | Archivo int8 |
|---|---:|---:|
| Prefill (tokens/s) | 159,58 | 157,80 |
| Decodificación (tokens/s) | 15,88 | 13,23 |
| Coincidencias de siguiente token con el original (de 5.100 posiciones) | 4.571 | no disponible |
| Tamaño del archivo | 19,6 GB | 32,9 GB |
| Contexto configurado | 4096 | 4096 |

Las medidas se hicieron en un Apple M4 Max (128 GB, macOS 27.0) con LiteRT-LM v0.19.1, 1024 tokens de prefill y 256 tokens de decodificación con caché KV de 2048 tokens. La cifra de coincidencia de 4.571/5.100 se compara con 4.548/5.100 de la conversión 4-bit de la comunidad MLX.

## Requisitos de hardware

- VRAM/memoria unificada: al menos ~20 GB para el archivo int4 y ~33 GB para el int8, más memoria para el caché KV y activaciones (el ejemplo de benchmark usó 2048 tokens de KV en 128 GB).
- GPU recomendada: Apple M4 Max con 128 GB de memoria unificada (entorno medido); se espera funcionamiento en otros chips Apple con WebGPU/Metal compatibles, aunque no hay datos publicados de otros modelos.
- ¿Cabe en GPU de consumo? En GPUs Apple con memoria unificada sí; no hay datos de ejecución en GPUs NVIDIA consumer en la información disponible.
- Backend: solo backend GPU de LiteRT-LM. La model card advierte de deriva en la precisión del backend CPU para el archivo int8 (y no se probó el int4 en CPU).
- Runtime: LiteRT-LM 0.19.1 o 0.19.2 desde PyPI; el benchmark usó v0.19.1 compilado desde tag con `litert_lm_advanced_main`.
- Latencia y throughput estimados: 159,58 tokens/s de prefill y 15,88 tokens/s de decodificación (int4) en M4 Max 128 GB.
- No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI para estos archivos, ya que el formato es .litertlm.

## Comparativa con modelos similares

| Modelo / conversión | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/Qwen3-32B int4 (este) | 32,8B | 4096 (LiteRT) | 15,88 tok/s decod. en M4 Max | Apache-2.0 | Hugging Face, 459 descargas |
| litert-community/Qwen3-32B int8 (este) | 32,8B | 4096 (LiteRT) | 13,23 tok/s decod. en M4 Max | Apache-2.0 | Hugging Face |
| MLX community 4-bit de Qwen3-32B | 32,8B | no disponible en la información | 4.548/5.100 coincidencias con el original (referencia de la model card) | Apache-2.0 (hereda del base) | Comunidad MLX (referenciada) |
| Qwen/Qwen3-32B (bf16 original) | 32,8B | 32.768 | no disponible | Apache-2.0 | Hugging Face oficial |

No hay otros datos de rendimiento ni benchmarks comparativos publicados en la información disponible.

## Limitaciones y advertencias

- La ventana de contexto efectiva en estas conversiones es de 4096 tokens, muy inferior al contexto nativo de 32.768 tokens de Qwen3-32B; para tareas de contexto largo hay que usar el checkpoint original u otra conversión.
- El backend CPU de LiteRT-LM presenta deriva en la precisión del archivo int8; el int4 no se probó en CPU. Solo se recomienda el backend GPU.
- La model card solo declara inglés como idioma soportado, aunque el modelo base Qwen3 es multilingüe; conviene validar el comportamiento en otros idiomas antes de producción.
- Riesgo de alucinación inherente a modelos de 32B y de cuantización int4; la model card reporta fallos de checks de precisión con configuraciones de cuantización menos cuidadosas (min-max sin búsqueda de escala).
- Con bloques de 128 y escalas min-max, el archivo falló el chequeo de precisión en GPU (3 de 12 preguntas y 1 de 3 turnos alcanzaron el límite de 2048 tokens); la conversión publicada usa bloques de 32 para mitigarlo.
- No se documentan capacidades de tool calling ni agentes en esta conversión.
- La licencia Apache-2.0 permite uso comercial, pero sujeta a las condiciones de la licencia del modelo base Qwen3-32B.
- La model card indica que la velocidad todavía está en ajuste y que hay actualizaciones previstas; el estado de rendimiento puede cambiar.
- La precisión de coincidencia con el original (~89,6 % de posiciones en int4) implica diferencias respecto al checkpoint bf16 en tareas sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Qwen3-32B
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Licencia del base: https://huggingface.co/Qwen/Qwen3-32B/blob/main/LICENSE
- Archivo int4: https://huggingface.co/litert-community/Qwen3-32B/blob/main/qwen3_32b_mixed_int4_ekv4096.litertlm
- Herramienta de externalización de pesos: https://github.com/john-rocky/hf-to-litertlm/tree/2c2de3a5f35c831b015fd7fc18da130903b6e3b4/tools/externalize
- Script de conversión int8: https://github.com/john-rocky/hf-to-litertlm/tree/main/qwen3_32b_work
- Artículo de referencia citado: https://arxiv.org/abs/2505.09388
