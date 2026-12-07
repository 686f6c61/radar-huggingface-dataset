# jayleaton/Qwen4-35B-A3B-EXL3

## Resumen

Qwen4-35B-A3B-EXL3 es una cuantización EXL3 del modelo Qwen4-35B-A3B, publicada por el usuario jayleaton. El modelo original lo desarrolla el equipo Qwen de Alibaba, y esta versión lo adapta para su uso con el runtime exllamav3, empleando cuantización EXL3 de 4,08 bits por peso de media. El resultado es un conjunto de pesos de 20,1 GB en tres shards que cabe en GPUs de consumo alto, frente a los 104 GB del repositorio completo (que incluye la tabla de embeddings n-gram en BF16 y la torre de visión).

La arquitectura es un transformer de tipo mezcla de expertos (MoE) con 256 expertos enrutados por capa y top-8 activos, complementado con una capa MTP (multi-token prediction), una torre de visión y una tabla de embeddings n-gram. El nombre comercial indica 35B de parámetros totales, aunque los safetensors reales suman 10.495.511.024 parámetros (10,5B), lo que supone una discrepancia notable respecto a la nomenclatura del modelo base que conviene tener en cuenta.

Es relevante ahora porque demuestra un flujo de cuantización de un MoE grande con calibración selectiva por experto, manteniendo una fidelidad alta (KL de 0,0192 frente al BF16 de referencia, 95,80% de acuerdo top-1) y reduciendo el peso en GPU a unos 20 GB. No obstante, el runtime exllamav3 v1.6.9 todavía no reconoce el nombre de arquitectura `Qwen4MoeForConditionalGeneration`, por lo que requiere un mapeo manual para cargar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 256 expertos enrutados por capa, top-8, con capa MTP, torre de visión y tabla de embeddings n-gram |
| Parámetros totales | 10.495.511.024 (según safetensors); el nombre del modelo base indica 35B |
| Parámetros activos | No disponible (top-8 de 256 expertos por capa, pero sin cifra oficial de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3: 4,0 bpw en expertos enrutados y capa MTP; 6,0 bpw en atención, Gated DeltaNet y expertos compartidos; 8,0 bpw en `lm_head`; embeddings de tokens en 16 bits; tabla n-gram en BF16 (opcional int8) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), con `quantization_config.json` por tensor |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados por capa y enrutamiento top-8, lo que permite activar solo una fracción de los parámetros en cada token. Incorpora además una capa MTP (multi-token prediction), una torre de visión (config `qwen4_moe_vision`) y una tabla de embeddings n-gram de 41,0 GB en BF16 que se consulta por token y está pensada para residir en RAM del host o en NVMe mapeado en memoria, no en VRAM. La atención y los bloques Gated DeltaNet se cuantizan a 6,0 bpw, mientras que los expertos enrutados bajan a 4,0 bpw.

El proceso de cuantización emplea calibración selectiva: 1.062 filas de hasta 8.192 tokens (1.078.236 tokens en total) extraídas de un pool mezclado de código, razonamiento de código, tool calls, matemáticas, chat, texto multilingüe, texto web, Wikipedia y trazas de razonamiento científico. Los expertos enrutados se calibran solo con los tokens que les corresponden, y solo 2 expertos quedaron sin calibración (frente a 23 en la versión v1). La conversión se hizo con exllamav3 1.6.4 y el comando `convert.py -b 4.0 --hq -hb 8 -mb 4 -ngb 16 -rc -cb mul1 -cr 1062 -cc 8192`. No se documentan datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento general, según la mezcla de calibración (chat, web, Wikipedia, ciencia).
- Razonamiento de código y matemáticas, con datos de calibración específicos de code reasoning y math reasoning.
- Soporte de tool calling y function calling, presente en los datos de calibración.
- Capacidad de visión experimental mediante torre BF16; el autor reporta que describió correctamente dos imágenes de prueba, sin medición de calidad más allá de eso.
- Capacidad de predicción multi-token (capa MTP) para decodificación especulativa.
- Tabla de embeddings n-gram para enriquecer la representación de tokens.
- Capacidades multilingües: no disponible el detalle de idiomas soportados.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo alto: con 20,1 GB de pesos en GPU, el modelo puede ejecutarse en una RTX 4090 (24 GB) o similar, dejando la tabla n-gram en RAM del host, lo que permite desplegar un MoE grande en una sola máquina.
- Generación de código en pipelines de desarrollo: el soporte de tool calling y la calibración con datos de código lo hacen apto para asistentes de programación integrados en editores o CI/CD, siempre que se resuelva el mapeo de arquitectura en el runtime.
- Razonamiento matemático y científico: la calibración incluye trazas de math reasoning y science reasoning, útil para asistentes de análisis técnico o tutoría.
- Atención al cliente multilingüe: la mezcla de calibración incluye chat y texto multilingüe, aunque la longitud de contexto no está documentada y debe verificarse antes de usarlo en conversaciones largas.
- Procesamiento de documentos con imagen: la torre de visión, aunque experimental, permite extraer descripciones de imágenes o capturas en flujos de digitalización, con la advertencia de que la calidad no está medida.
- Decodificación especulativa con MTP: la capa MTP cuantizada a 4,0 bpw permite acelerar la generación en runtimes que la aprovechen, útil en servicios de inferencia con requisitos de latencia.
- Investigación en cuantización de MoE: el repositorio documenta el proceso de calibración por experto y las métricas KL, lo que lo convierte en referencia para estudiar el impacto de la cuantización en modelos de mezcla de expertos.

## Benchmarks y rendimiento

| Modelo | KL medio vs HF BF16 | Acuerdo top-1 |
|---|---|---|
| EXL3 4,08 bpw v2 (este repo) | 0,0192 | 95,80% |
| EXL3 4,08 bpw v1 (versión anterior) | 0,0219 | 95,85% |
| Deriva de referencia: exllamav3 con pesos BF16 sin cuantizar | 0,0134 | 96,85% |

La comparación cubre 16.384 tokens (8 secuencias de 2.048 tokens) y solo la ruta de texto; la torre de visión y la capa MTP no se evaluaron. Parte del KL de 0,0192 corresponde a deriva entre runtimes (0,0134), no a pérdida por cuantización. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 20,1 GB para los shards de pesos en GPU; la tabla n-gram (41,0 GB en BF16 o 21,8 GB en int8) debe residir en RAM del host o en NVMe mapeado en memoria.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) o RTX 3090 (24 GB) para los pesos; la tabla n-gram requiere RAM del sistema adicional.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con 24 GB, siempre que la tabla n-gram se mantenga fuera de VRAM.
- Opciones de despliegue: exllamav3 (runtime nativo, versión 1.6.4 o superior con soporte Qwen4-MoE), con la salvedad de que v1.6.9 no reconoce el nombre de arquitectura y requiere mapeo manual. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3 (este repo) | 10,5B (safetensors); nombre indica 35B | No disponible | EXL3 4,08 bpw | Apache 2.0 | Hugging Face, requiere exllamav3 con mapeo |
| Qwen4-35B-A3B (base) | No disponible | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Versión v1 del mismo repo | 10,5B | No disponible | EXL3 4,08 bpw | Apache 2.0 | Hugging Face (revisión 7905abf6) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El runtime exllamav3 v1.6.9 no reconoce la arquitectura `Qwen4MoeForConditionalGeneration`, por lo que el repositorio no carga tal cual; requiere que el runtime mapee ese nombre al soporte `qwen4_exp` existente.
- La torre de visión es experimental y su calidad no se ha medido más allá de dos imágenes de prueba; además, el runtime debe reconocer `qwen4_moe_vision`.
- Las métricas de fidelidad cubren solo la ruta de texto; no hay evaluación de visión ni de la capa MTP.
- Dos expertos enrutados (capa 10, experto 8; capa 11, experto 193) se cuantizaron sin calibración en `down_proj`, lo que puede afectar a su comportamiento en dominios poco representados.
- Discrepancia entre el nombre del modelo (35B) y los parámetros reales en safetensors (10,5B); conviene verificar la configuración antes de dimensionar hardware.
- Longitud de contexto e idiomas soportados no documentados; riesgo de comportamiento degradado en contextos largos o idiomas no representados en la calibración.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el modelo base y su cumplimiento recae en el usuario.
- La tabla n-gram de 41 GB exige planificación de memoria del host; si se usa la versión int8 opcional, hay que dequantizarla o disponer de un runtime que la lea directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jayleaton/Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Revisión v1: https://huggingface.co/jayleaton/Qwen4-35B-A3B-EXL3/tree/7905abf6584937037450b8e42b690a86a9898421
- Perfil del autor en X: https://x.com/jayleaton
