# needmorevramog/Swift-Qwen4-35B-A3B-FITQ-4.00bpw

## Resumen

Swift-Qwen4-35B-A3B-FITQ-4.00bpw es una cuantización de 4 bits por peso (4.00 bpw) del modelo ukisai/Swift-Qwen4-35B-A3B, un modelo de arquitectura MoE (mixture of experts) de 35.000 millones de parámetros totales y 3.000 millones de parámetros activos, derivado a su vez de Qwen/Qwen4-35B-A3B. La cuantización la publica el usuario needmorevramog mediante el formato FITQ 1.0, desarrollado por Morrowmake, y está pensada para reducir el peso en disco y en VRAM manteniendo la fidelidad respecto al checkpoint BF16 original.

El modelo base es multimodal (pipeline image-text-to-text) y conversacional, con una ventana de contexto de 131.072 tokens según el ejemplo de despliegue incluido en la model card. La cuantización preserva las capacidades del modelo original, incluida la cabeza MTP (multi-token prediction) que se usa para decodificación especulativa, y aplica activaciones INT8 en el momento del servicio.

La relevancia de esta ficha radica en que el formato FITQ introduce una tabla n-gram en RAM de host (20,80 GB) que nunca ocupa VRAM, lo que permite servir un modelo MoE de 35B con solo 17,07 GiB de pesos en GPU con tensor-parallel 1. La licencia Apache 2.0 facilita su uso comercial, aunque la información pública sobre el modelo base es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 131.072 tokens (según ejemplo de `serve --context 131072`) |
| Tipos de cuantizacion | FITQ 1.0 a 4.00 bpw, activaciones INT8 (A8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (fichero único `.fitq`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE: 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. Incorpora una cabeza MTP (multi-token prediction) que la cuantización conserva y utiliza para decodificación especulativa (drafting). El modelo es multimodal (image-text-to-text) y conversacional, según los tags de Hugging Face.

La cuantización FITQ 1.0 se aplica sobre el checkpoint BF16 original de ukisai/Swift-Qwen4-35B-A3B con un objetivo de tronco de 4.00 bpw y activaciones INT8 rotadas (A8). El formato incluye una tabla n-gram `int8row` de 20,80 GB que reside en RAM de host y nunca se carga en VRAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), por lo que acepta entradas multimodales.
- Razonamiento y matemáticas (dominios `stem` y `code` evaluados en la model card).
- Generación de código, con el mejor rendimiento relativo de la cuantización en el dominio `code` (KL 0.00869, top-1 97,86%).
- Capacidades agénticas y de razonamiento multi-paso (dominio `agentic` evaluado).
- Manejo de contexto largo (hasta 131.072 tokens; dominio `long_context` evaluado).
- Capacidades multilingües (dominio `multilingual` evaluado, con el mayor degradado respecto a BF16).
- Decodificación especulativa mediante la cabeza MTP integrada.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Despliegue de un MoE de 35B en una sola GPU: con 17,07 GiB de pesos en VRAM (TP=1) y la tabla n-gram en RAM de host, se puede servir el modelo en GPUs de 24 GB o superiores sin tensor-parallel.
- Asistentes conversacionales de contexto largo: la ventana de 131.072 tokens permite mantener conversaciones o documentos extensos en memoria; el dominio `chat` muestra un top-1 del 93,89% respecto a BF16.
- Generación de código en pipelines: el dominio `code` es el que mejor fidelidad conserva (top-1 97,86%), adecuado para autocompletado y generación en producción.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto.
- Razonamiento matemático y STEM: el dominio `stem` mantiene un top-1 del 96,51% frente a BF16, útil para tutoría o resolución de problemas.
- Flujos agénticos multi-paso: el dominio `agentic` conserva un top-1 del 96,37%, adecuado para orquestación de tareas con contexto largo.
- Evaluación de fidelidad de cuantizaciones: el propio formato FITQ incluye herramientas (`fitq verify`, `fitq eval`) para reproducir las métricas publicadas.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a BF16 sobre un conjunto held-out de 84 documentos (72 × 4096 + 12 × 13629 tokens), con 201.036 predicciones puntuadas:

| Métrica | FITQ 4.00 bpw | Suelo de ruido BF16 |
|---|---|---|
| Forward KL (media) | 0.021179 nats/tok (p95 0.0829, p99 0.2839) | 0.010867 (1,95× el suelo) |
| Reverse KL (media) | 0.021237 nats/tok | — |
| Mismo top-1 que BF16 | 95,34% | 97,10% |
| Acuerdo top-5 | 99,91% | — |
| Flips de alta confianza (p ≥ 0,90) | 0,0394% (43 / 109.245) | — |
| Perplejidad (BF16: 2.9637) | 2.9703 (+0,22%) | +0,14% |

Desglose por dominio (Forward KL / top-1): `code` 0.00869 / 97,86% · `stem` 0.01290 / 96,51% · `structured` 0.01458 / 98,00% · `agentic` 0.01694 / 96,37% · `long_context` 0.02176 / 95,16% · `chat` 0.02457 / 93,89% · `multilingual` 0.04214 / 91,91%. Por posición: 0.02392 (0–2K) → 0.01906 (2K–8K) → 0.01810 (8K–16K).

No se publican resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 17,07 GiB de pesos de texto en GPU con TP=1; el tamaño en disco del fichero `.fitq` es de 40,030 GB.
- RAM de host: 20,80 GB para la tabla n-gram `int8row`, que nunca se carga en VRAM.
- GPU recomendadas: cualquier GPU con al menos 24 GB de VRAM (RTX 4090, A100 40/80 GB, H100) para servir los pesos con margen para KV cache y activaciones.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y modelos superiores; en GPUs de 16 GB no cabe con TP=1.
- Opciones de despliegue: `tensorfold-native serve` (formato nativo FITQ); no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-FITQ-4.00bpw | 35B | 3B | 131.072 | FITQ 4.00 bpw | Apache 2.0 | Hugging Face (0 descargas) |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B | 3B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (origen) | 35B | 3B | no disponible | BF16 y otras | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa más allá de parámetros, contexto y licencia.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: 1,95× el suelo de ruido BF16 en Forward KL y un 4,66% de discrepancias en top-1.
- El dominio `multilingual` es el más afectado (KL 0.04214, top-1 91,91%), por lo que el rendimiento en idiomas distintos del inglés puede resentirse más.
- El dominio `chat` muestra el segundo peor top-1 (93,89%), relevante para asistentes conversacionales.
- La tabla n-gram de 20,80 GB en RAM de host añade un requisito de memoria del sistema que debe considerarse en el dimensionamiento.
- El formato FITQ 1.0 es propietario y requiere el runtime `tensorfold-native`; no hay soporte documentado en ecosistemas estándar (GGUF, safetensors, vLLM, llama.cpp).
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y del origen Qwen4.
- El modelo tiene 0 descargas y 0 likes, sin validación de la comunidad; la información pública sobre el modelo base es muy escasa.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/needmorevramog/Swift-Qwen4-35B-A3B-FITQ-4.00bpw
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio del formato FITQ: https://github.com/Morrowmake/fitq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
