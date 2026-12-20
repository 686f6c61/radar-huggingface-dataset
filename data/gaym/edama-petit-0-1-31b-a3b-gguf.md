# Gaym/edama-petit-0.1-31b-a3b-GGUF

## Resumen

Edama Petit 0.1 31B A3B GGUF es una cuantización mixta en formato GGUF del modelo base third-intelligence/edama-petit-0.1-31b-a3b, publicada por el usuario Gaym. El modelo original es un mixture-of-experts (MoE) de 31,2B parámetros totales y unos 3,2B activos por token, entrenado desde cero por Third Intelligence para razonamiento en japonés e inglés. La arquitectura combina Mamba-2, atención y MoE, y se distribuye como research preview.

Esta release concreta busca reducir el peso del archivo oficial Q4_0 (16,55 GiB) hasta 13,87 GiB mediante una mezcla de cuantizaciones IQ4_NL y Q2_0, manteniendo 357 tensores del Q4_0 oficial sin cambios y recodificando los 44 restantes desde los pesos BF16 originales. Según las mediciones del autor, el pico de memoria en llama.cpp baja de 16,75 GiB a 14,07 GiB en contexto de 8K y de 16,84 GiB a 14,17 GiB en 32K, con una velocidad de generación cercana a 36,1 tokens/s en 8K y 31,9 tokens/s en 32K sobre un Apple M5 de 24 GiB.

Es relevante ahora porque permite ejecutar localmente un MoE de 31B con capacidades de razonamiento y function calling en equipos con presupuesto de memoria ajustado, aunque a costa de una pérdida medible de calidad, especialmente en japonés y en perplejidad sobre texto inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts híbrido Mamba-2 + atención (nemotron_h_moe en llama.cpp) |
| Parametros totales | 31.224.242.496 (31,2B) |
| Parametros activos | ~3,2B por token |
| Longitud de contexto | Medido a 8K y 32K; el autor usa `-c 32768` en el servidor. Contexto máximo no disponible |
| Tipos de cuantizacion | GGUF mixto: IQ4_NL para 28 tensores y Q2_0 para las 16 proyecciones up de expertos enrutados; resto heredado del Q4_0 oficial |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), archivo único de 13,87 GiB (14,89 GB) |

## Arquitectura y entrenamiento

El modelo base Edama Petit 0.1 31B A3B es un MoE entrenado desde cero por Third Intelligence para japonés e inglés, que combina capas Mamba-2 con atención y expertos enrutados. Con 31,2B parámetros totales y aproximadamente 3,2B activos por token, el coste de inferencia se acerca al de un modelo denso de ~3B, aunque requiere cargar en memoria los pesos de todos los expertos. Third Intelligence lo designa explícitamente como research preview para evaluación, sin validación para producción ni decisiones de alto impacto.

Esta cuantización concreta no ha sido entrenada ni ajustada: es un proceso de cuantización post-entrenamiento. El autor conservó 357 tensores del Q4_0 oficial byte a byte y recodificó los otros 44 directamente desde los pesos BF16 originales. De esos 44, 28 usan IQ4_NL con el mismo coste en bytes que Q4_0, y los 16 restantes (proyecciones up de expertos enrutados) se almacenan en Q2_0, lo que produce el ahorro de memoria. Cada bloque de 64 pesos en esas proyecciones usa una escala reajustada. El archivo resultante es un GGUF completo único con tokenizer y plantilla de chat integrados.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Razonamiento con modo de pensamiento activable o desactivable mediante `--reasoning on/off` en llama.cpp (etiquetas think).
- Razonamiento matemático: el autor recomienda mantener el modo thinking activado para matemáticas.
- Function calling y tool calling, con soporte de plantilla Jinja (`--jinja`).
- Razonamiento multi-paso y uso como agente, según las etiquetas del modelo (reasoning, function-calling).
- Capacidad multilingüe limitada a japonés e inglés.
- Compatible con endpoints tipo OpenAI mediante `llama-server` en `http://127.0.0.1:8080/v1`.

## Casos de uso

- Asistente local en japonés e inglés: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32K tokens, útil para usuarios que necesitan privacidad y ejecución en un portátil Apple con 24 GiB de RAM unificada.
- Razonamiento matemático asistido: con el modo thinking activado, el modelo resuelve problemas tipo MGSM (56/64 aciertos en la muestra local del autor), adecuado para herramientas de estudio o validación de cálculos.
- Integración en pipelines de agentes con tool calling: el modelo ejecutó correctamente 48/48 llamadas a herramientas requeridas en las pruebas del autor, lo que permite usarlo como planificador en flujos con APIs externas.
- Servidor local compatible con OpenAI: `llama-server` expone una API en `/v1`, de modo que se puede conectar a clientes y frameworks que esperan el esquema de OpenAI sin modificar el código.
- Evaluación de investigación sobre arquitecturas híbridas Mamba-2 + MoE: al ser un research preview con receta de cuantización documentada (inventario de tensores, checksums SHA-256), sirve para estudiar el impacto de cuantizaciones mixtas en modelos híbridos.
- Despliegue en entornos con memoria restringida: el archivo de 13,87 GiB permite cargar el modelo en máquinas donde el Q4_0 oficial de 16,55 GiB no cabe, con un pico medido de 14,07 GiB a 8K.
- Chat de terminal para desarrolladores: `llama-cli` con contexto de 8K ofrece un asistente local rápido (36,1 tokens/s en M5) para consultas técnicas en inglés o japonés.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización sobre muestras locales (no son los benchmarks oficiales de Third Intelligence):

| Test | Esta release (IQ4_NL + Q2_0) | Q4_0 oficial |
|---|---:|---:|
| Global-MMLU, inglés | 214/256 | 216/256 |
| Global-MMLU, japonés | 195/256 | 205/256 |
| MGSM matemáticas, thinking on | 56/64 | 59/64 |
| MGSM matemáticas, thinking off | 21/64 | 24/64 |
| Llamadas a herramientas requeridas | 48/48 | 48/48 |
| Respuestas directas con herramientas disponibles | 12/12 | 10/12 |
| Perplejidad WikiText-2 (menor es mejor) | 9,80 | 8,67 |

| Métrica de ejecución (Apple M5 24 GiB, llama.cpp, KV cache Q8_0) | Esta release | Q4_0 oficial |
|---|---:|---:|
| Descarga | 13,87 GiB (14,89 GB) | 16,55 GiB (17,77 GB) |
| Pico de memoria a 8K | 14,07 GiB | 16,75 GiB |
| Pico de memoria a 32K | 14,17 GiB | 16,84 GiB |
| Generación cerca de 8K | 36,1 tokens/s | 37,2 tokens/s |
| Generación cerca de 32K | 31,9 tokens/s | 29,9 tokens/s |

La perplejidad en inglés empeora un 13,0 % respecto al Q4_0 oficial, y la mayor parte de la brecha en opción múltiple proviene de las preguntas en japonés.

## Requisitos de hardware

- VRAM/RAM estimada: pico medido de 14,07 GiB a 8K y 14,17 GiB a 32K en Apple M5 de 24 GiB con KV cache Q8_0 y una sola secuencia.
- El nombre del archivo apunta a un objetivo de 16 GiB, pero el autor indica que aún no se ha probado en una GPU CUDA de 16 GiB.
- En un Mac de 16 GiB hay que dejar espacio para macOS y otras aplicaciones, por lo que el margen es ajustado.
- GPU recomendadas: no disponible; las mediciones publicadas son solo sobre Apple M5 con Metal.
- Cabe en GPU de consumo: no confirmado; el autor no ha validado tarjetas CUDA de 16 GiB.
- Opciones de despliegue: llama.cpp (commit probado 7e99755) con soporte de `nemotron_h_moe`, IQ4_NL y Q2_0; `llama-server` con API compatible con OpenAI; `llama-cli`. Ollama y LM Studio requieren un motor que soporte esta arquitectura y ambos formatos de experto; solo se ha probado con llama.cpp.
- Latencia y throughput: 36,1 tokens/s cerca de 8K y 31,9 tokens/s cerca de 32K en M5; la velocidad varió entre ejecuciones según el autor.
- Configuración recomendada por el autor: `-c 32768 -np 1 -ngl 99 -fa on -ctk q8_0 -ctv q8_0 -b 512 -ub 128 --ctx-checkpoints 0 --cache-ram 0 --temp 1.0 --top-p 0.95 --top-k 20`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gaym/edama-petit-0.1-31b-a3b-GGUF (esta release) | 31,2B totales, ~3,2B activos | 8K y 32K medidos | Apache 2.0 | GGUF en Hugging Face | Cuantización mixta IQ4_NL + Q2_0, 13,87 GiB |
| third-intelligence/edama-petit-0.1-31b-a3b-gguf (Q4_0 oficial) | 31,2B totales, ~3,2B activos | 8K y 32K medidos | Apache 2.0 | GGUF en Hugging Face | 16,55 GiB; mejor calidad, sobre todo en japonés |
| third-intelligence/edama-petit-0.1-31b-a3b (BF16) | 31,2B totales, ~3,2B activos | No disponible | Apache 2.0 | Pesos originales en Hugging Face | Referencia de calidad; requiere mucha más memoria |

No se dispone de datos en la información proporcionada para comparar con modelos de otros fabricantes de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- El modelo base es un research preview de Third Intelligence: no está validado para producción ni para decisiones de alto impacto.
- La cuantización mixta degrada la calidad respecto al Q4_0 oficial: perplejidad WikiText-2 un 13,0 % peor en inglés, Global-MMLU en japonés 195/256 frente a 205/256 y MGSM con thinking 56/64 frente a 59/64.
- El autor recomienda el Q4_0 oficial si hay espacio y la calidad de respuesta importa, especialmente en japonés.
- Riesgo de alucinación: no se han publicado tasas de alucinación; el modo thinking activado mejora matemáticas pero no elimina errores.
- Idiomas limitados a japonés e inglés; no hay soporte declarado para castellano.
- Para entrada en japonés, las notas del GGUF oficial recomiendan normalización NFC para que los caracteres descompuestos se tokenicen de forma consistente.
- El objetivo de 16 GiB no se ha probado en GPU CUDA de 16 GiB; en Mac de 16 GiB el margen es muy ajustado.
- Ollama y LM Studio necesitan un motor que soporte la arquitectura `nemotron_h_moe` y los formatos IQ4_NL y Q2_0; solo se ha validado con llama.cpp.
- Los picos de memoria medidos corresponden a una secuencia y KV cache Q8_0; prompts más largos, peticiones paralelas u otras cachés consumen más memoria.
- Licencia Apache 2.0: permite uso comercial, pero el estado de research preview del modelo base desaconseja su uso en producción sin evaluación propia.
- Los resultados de benchmarks publicados son muestras locales del autor de la cuantización, no los benchmarks oficiales del creador del modelo.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Gaym/edama-petit-0.1-31b-a3b-GGUF
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- GGUF oficial Q4_0: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Notas del GGUF oficial: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf#notes
- Revisión exacta del modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b/tree/e36b2e91291a25e1112463ac334718886ca7a9d9
- Benchmarks completos de la cuantización: https://huggingface.co/Gaym/edama-petit-0.1-31b-a3b-GGUF/blob/main/BENCHMARKS.md
- Resultados en bruto: https://huggingface.co/Gaym/edama-petit-0.1-31b-a3b-GGUF/blob/main/evidence/verification.json
- Perfil de peticiones cronometradas: https://huggingface.co/Gaym/edama-petit-0.1-31b-a3b-GGUF/blob/main/evidence/profile-metal.csv
- Receta de cuantización: https://huggingface.co/Gaym/edama-petit-0.1-31b-a3b-GGUF/blob/main/evidence/recipe.md
- Inventario de tensores: https://huggingface.co/Gaym/edama-petit-0.1-31b-a3b-GGUF/blob/main/evidence/inventory.json
- Comprobaciones de compilación: https://huggingface.co/Gaym/edama-petit-0.1-31b-a3b-GGUF/blob/main/evidence/build.json
- Checksums SHA-256: https://huggingface.co/Gaym/edama-petit-0.1-31b-a3b-GGUF/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/Gaym/edama-petit-0.1-31b-a3b-GGUF/blob/main/LICENSE
- Atribución y cambios: https://huggingface.co/Gaym/edama-petit-0.1-31b-a3b-GGUF/blob/main/notices/README.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/tree/7e99755453eb8bde3054c969bc737ae8c5433268
