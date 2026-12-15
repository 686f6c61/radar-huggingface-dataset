# abhinand/Fish-Realtime1-Mini-ATD-INT4-Sparse

## Resumen

Fish-Realtime1-Mini-ATD-INT4-Sparse es una cuantización INT4 con poda de vocabulario del modelo `fishaudio/realtime1-mini-atd`, desarrollada por el usuario abhinand y publicada en Hugging Face. El modelo base es un detector automático de turnos (ATD, *automatic turn detection*) para audio en tiempo real, diseñado por Fish Audio para aplicaciones de voz full-duplex, como asistentes conversacionales que deben decidir cuándo el usuario ha terminado de hablar.

La versión cuantizada reduce el backbone denso de 4B parámetros a pesos W4A16 empaquetados en uint8 (grupo 128, simétrico) y elimina casi por completo el vocabulario de 252k entradas, dejando solo 19 filas activas en `embed_tokens` y 8 filas en `lm_head`. El resultado ocupa 2,93 GiB en disco y entre 4,0 y 4,6 GiB de VRAM en GPU, lo que permite ejecutarlo en una única GPU de 32 GB (NVIDIA CUDA o AMD ROCm) con una paridad de decodificación del 100 % frente al modelo BF16 original.

Su relevancia radica en que hace viable el despliegue de detección de turnos en tiempo real en hardware de consumo o en GPUs de gama media, manteniendo la fidelidad del modelo original y reduciendo el consumo de memoria en más de 1,2 GiB solo por la poda del vocabulario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone denso de 4B parámetros con encoder de audio causal en streaming (0,6B) y capas Gated DeltaNet; cuantización W4A16 con poda de vocabulario |
| Parámetros totales | 4B (backbone) + 0,6B (encoder de audio) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 (W4A16, grupo 128 simétrico, uint8 empaquetado) en 200 capas Linear; BF16 sin tocar en el encoder de audio y en `in_proj_a`/`in_proj_b` de Gated DeltaNet |
| Idiomas soportados | No disponible |
| Licencia | Fish Audio Community License 1.1 |
| Formato de pesos | PyTorch (`atd_int4_sparse.pt`, 2,93 GiB) |

## Arquitectura y entrenamiento

El modelo base `fishaudio/realtime1-mini-atd` combina un backbone denso de 4B parámetros con un encoder de audio causal en streaming de 0,6B y capas Gated DeltaNet, una variante de atención lineal recurrente adecuada para procesamiento de audio en tiempo real. La cuantización aplicada por abhinand convierte las 200 capas Linear del backbone a W4A16 empaquetado en uint8 con grupo 128 simétrico (`PackedInt4Linear`), mientras que el encoder de audio y las proyecciones `in_proj_a`/`in_proj_b` de Gated DeltaNet permanecen en BF16 para preservar la precisión en las partes críticas del flujo de audio.

La poda de vocabulario es una innovación destacable: el modelo original tiene un vocabulario de 252k entradas compartido entre `embed_tokens` y `lm_head`, pero la tarea de detección de turnos solo necesita 19 filas de embedding y 8 filas de head para los tokens de turno. Eliminar el resto ahorra aproximadamente 1,20 GiB de VRAM sin pérdida de precisión, ya que solo se usan esos tokens en la inferencia. Los buffers no persistentes de RoPE (`inv_freq`/`freqs_cis`) se conservan intactos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Detección automática de turnos (*automatic turn detection*) en audio en tiempo real: determina si el usuario ha terminado de hablar en un flujo de audio continuo.
- Procesamiento de audio en streaming con encoder causal, apto para conversaciones full-duplex.
- Extracción de características (*feature-extraction*) como pipeline principal.
- Decodificación de tokens de turno con paridad exacta frente al modelo BF16 original (107/107 en el archivo de prueba `sample_multiturn.wav`).
- Ejecución en GPU única de 32 GB, tanto en NVIDIA CUDA como en AMD ROCm.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento.

## Casos de uso

- Asistentes de voz full-duplex: el modelo decide en tiempo real cuándo el usuario ha terminado de hablar, permitiendo que el asistente responda sin cortar al usuario ni esperar silencios artificiales. Su encoder causal en streaming y su bajo consumo de VRAM lo hacen adecuado para despliegues en servidores con GPU única.
- Atención al cliente telefónica automatizada: integrado en un pipeline de telefonía VoIP, el modelo gestiona la detección de fin de turno en conversaciones multi-turno, reduciendo la latencia percibida por el cliente al no depender de temporizadores fijos de silencio.
- Sistemas de transcripción en tiempo real: como etapa previa a un ASR, el ATD segmenta el audio en turnos limpios, mejorando la precisión de la transcripción en entornos con ruido o pausas naturales del hablante.
- Agentes conversacionales con interrupción: en aplicaciones de voz interactiva donde el usuario puede interrumpir al asistente, el modelo permite gestionar el *barge-in* de forma fiable gracias a su procesamiento causal del audio.
- Despliegue en hardware de gama media: con 4,0–4,6 GiB de VRAM en modo `max_sessions=1`, el modelo cabe en GPUs de consumo como la RTX 4090 o en GPUs de servidor de 32 GB, facilitando prototipos y despliegues en edge con ROCm o CUDA.
- Investigación en interacción humano-máquina: como modelo de referencia para estudiar detección de turnos con arquitecturas híbridas (backbone denso + Gated DeltaNet + encoder causal), con pesos cuantizados que permiten experimentación rápida en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento proporcionado es la paridad de decodificación frente al modelo BF16 original:

| Métrica | Resultado |
|---|---|
| Paridad de turnos decodificados (`sample_multiturn.wav`) | 107/107 (100,0 %) exacta; 106/107 en bruto |
| Huella en disco (`atd_int4_sparse.pt`) | 2,93 GiB |
| VRAM en GPU (`max_sessions=1`) | ~4,0–4,6 GiB |
| Ahorro por poda de vocabulario | ~1,20 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,0–4,6 GiB en GPU con `max_sessions=1`; el archivo de pesos ocupa 2,93 GiB en disco.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el autor indica compatibilidad con NVIDIA CUDA y AMD ROCm, y menciona específicamente configuraciones de GPU única de 32 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 4090 (24 GB) o superiores; también en GPUs de gama media con 8 GB o más.
- Opciones de despliegue: el modelo se distribuye como checkpoint PyTorch (`atd_int4_sparse.pt`) con código personalizado (`custom_code`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish-Realtime1-Mini-ATD-INT4-Sparse | 4B + 0,6B encoder | No disponible | INT4 W4A16 + poda de vocabulario | Fish Audio Community License 1.1 | Hugging Face |
| fishaudio/realtime1-mini-atd (base) | 4B + 0,6B encoder | No disponible | BF16 | Fish Audio Community License 1.1 | Hugging Face |
| Otros detectores de turno (p. ej. modelos VAD/ATD genéricos) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa más relevante es con el modelo base `fishaudio/realtime1-mini-atd`: la versión cuantizada mantiene la paridad de decodificación (107/107) mientras reduce la huella de memoria en más de 1,2 GiB por la poda de vocabulario y permite ejecución en GPUs de 32 GB o de consumo. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de detección de turnos, pero no se han publicado evaluaciones de robustez frente a audio ruidoso o acentos diversos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; el modelo está orientado a audio y no se documenta cobertura multilingüe.
- Restricciones de licencia: la Fish Audio Community License 1.1 es una licencia comunitaria con condiciones específicas; es necesario revisar el archivo `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- Caveats para producción: el modelo requiere código personalizado (`custom_code`) y no se documenta soporte para servidores de inferencia estándar (vLLM, TGI, llama.cpp); la cuantización W4A16 y la poda de vocabulario son específicas de esta tarea y no deben asumirse válidas para otros usos del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/abhinand/Fish-Realtime1-Mini-ATD-INT4-Sparse
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-atd
- Licencia: archivo `LICENSE` en el repositorio de Hugging Face
- Atribuciones: archivo `NOTICE` en el repositorio de Hugging Face
