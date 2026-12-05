# kouzen-neo/KazeGemPT-E2B-it-v2

## Resumen

KazeGemPT-E2B-it-v2 es un ajuste fino de google/gemma-4-E2B-it desarrollado por kouzen-neo, orientado exclusivamente a la traducción de texto OCR de manga desde japonés o inglés hacia indonesio o inglés. El modelo no es un asistente conversacional general: está especializado en producir la estructura JSON exacta que consume el modo OCR del traductor de manga Kazeru (KZRS), incluyendo la emisión de la marca `"SKIP"` para efectos de sonido, cartelas de nombres, créditos y residuos de OCR.

El ajuste se realizó mediante LoRA con rango 64 y alpha 128, fusionado posteriormente en pesos bf16. El modelo base es de tipo image-text-to-text, pero el fine-tuning congela las torres de visión y audio y solo modifica el comportamiento textual, de modo que la variante publicada aquí es efectivamente texto a texto. Cuenta con 5.104.297.539 parámetros totales según los safetensors del repositorio, con un tamaño de repo de 10,2 GB.

La relevancia de esta versión radica en la corrección de los fallos de la v1: la v2 alcanza un 100 % de validez estricta de JSON (98/98) en las tres suites de evaluación, elimina los SKIP incorrectos en bocadillos que solo contienen puntuación y eleva la precisión de SKIP en páginas reales del 89,6 % al 98,2 % sin falsos positivos, con una mejora de +3,7 puntos de chrF en indonesio sobre páginas reales de manga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del linaje Gemma 4, ajustado para texto a texto |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (repositorio GGUF aparte) |
| Idiomas soportados | japones, ingles, indonesio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer multimodal con torres de visión y audio. El ajuste fino se aplicó como LoRA con rango 64, alpha 128, learning rate 1e-4, schedule coseno, precisión bf16 y pérdida calculada únicamente sobre los tokens del asistente; las torres de visión y audio permanecieron congeladas. El adaptador se fusionó en los pesos bf16 finales, por lo que el checkpoint publicado no requiere cargar un adaptador separado.

Los datos de entrenamiento combinan el conjunto de la v1 con aproximadamente 7.300 ejemplos de destilación en formato KZRS y unas 3.600 parejas planas, entrenados durante 2 épocas (1.336 pasos). El profesor utilizado para generar las traducciones y escenas originales en formato KZRS fue Qwen/Qwen3.8-27B-FP8, con filtrado por validez de JSON, reglas de SKIP y retención de honoríficos. Las fuentes de texto son frases en japonés e inglés de Tatoeba (CC-BY 2.0 FR) más escenas sintéticas escritas por el profesor y plantillas de ruido OCR y créditos; no se emplearon páginas ni escaneos de manga con derechos de autor. El dataset de entrenamiento no está publicado.

Las innovaciones destacables de la v2 se centran en los modos de fallo de la v1: cobertura de origen inglés hacia indonesio, preservación de bocadillos con solo puntuación, descarte limpio de residuos de OCR y líneas de crédito, y mantenimiento de `先生`/`先輩` como `Sensei`/`Senpai`. El modelo está pensado para ejecutarse con el modo de razonamiento desactivado (`--reasoning off` o `enable_thinking=False`).

## Capacidades

- Traducción de texto OCR de manga de japonés a indonesio o inglés, y de inglés a indonesio o inglés.
- Emisión de JSON estricto con las mismas claves que la entrada, incluida la marca `"SKIP"` para efectos de sonido, cartelas de nombres, créditos y basura de OCR.
- Preservación de honoríficos japoneses y de glosario opcional de nombres (`_names`).
- Conservación de bocadillos que solo contienen puntuación (`…？`, `!?`) en lugar de descartarlos.
- Descarte controlado de líneas de crédito, licencias y residuos de OCR.
- Capacidad multilingüe limitada a los tres idiomas del ajuste: japonés, inglés e indonesio.
- Compatibilidad con servidores OpenAI-compatible (vLLM) y con llama.cpp mediante GGUF.
- No se ha validado para chat general ni para otras plantillas de prompt distintas de la de KZRS.

## Casos de uso

- Traducción automatizada de manga en producción: el modelo se integra en el pipeline de Kazeru (KZRS) para procesar lotes de texto OCR y devolver JSON listo para renderizar, gracias a su 100 % de validez estricta de JSON en las suites evaluadas.
- Escaneo de páginas japonesas con ruido de OCR: la precisión de SKIP del 98,2 % con precisión 100 % en páginas reales permite filtrar efectos de sonido y cartelas sin intervención manual.
- Traducción de cómics en inglés a indonesio: cubre el caso de origen inglés hacia indonesio que la v1 no resolvía bien, con chrF de 62,6 frente al profesor en Pepper&Carrot.
- Localización de doujinshi y webcomics en pequeños estudios: al ejecutarse con GGUF Q4_K_M en llama.cpp, cabe en hardware modesto y evita costes de API por página.
- Preprocesado de corpus para entrenamiento de traductores: la salida JSON estructurada y la detección de SKIP permiten generar pares alineados limpios a partir de OCR en bruto.
- Despliegue en servidor propio compatible con OpenAI: mediante `vllm serve kouzen-neo/KazeGemPT-E2B-it-v2` se expone un endpoint que el cliente KZRS consume con `--provider custom`.
- Control de calidad de traducciones existentes: el modelo puede reetiquetar qué segmentos deberían omitirse y comparar con la salida previa para detectar créditos o SFX mal traducidos.

## Benchmarks y rendimiento

| Suite / metrica | Gemma 4 E2B-it (base) | KazeGemPT v1 | KazeGemPT v2 | Qwen3.8-27B-FP8 (profesor) |
|---|---:|---:|---:|---:|
| Las 3 suites — JSON valido | — | 96/98 (98,0 %) | 98/98 (100,0 %) | 88/98 (89,8 %) |
| Synthetic — JSON valido | 32/32 | 32/32 | 32/32 | 32/32 |
| Synthetic — SKIP vs GT (ID / EN) | 0/15 / 0/15 | 15/15 / 15/15 (SKIP erroneo 1/1) | 15/15 / 15/15 (SKIP erroneo 0/0) | 11/15 / 8/15 |
| Synthetic — chrF vs GT (ID / EN) | 59,9 / 70,5 | 63,6 / 68,1 | 63,6 / 70,5 | 63,1 / 74,6 |
| Synthetic — SKIP acc / chrF vs profesor | — | 90,3 % / 69,3 | 91,8 % / 68,6 | 100 % / 100 (ref.) |
| Pepper&Carrot (EN) — JSON valido | 35/36 | 34/36 (94,4 %) | 36/36 (100,0 %) | 30/36 |
| Pepper&Carrot — SKIP acc / chrF vs profesor | — | 86,6 % / 63,0 (82 items) | 80,0 % / 62,6 (90 items) | 100 % / 100 (ref.) |
| Paginas reales (JA) — JSON valido | — | 30/30 | 30/30 | 26/30 |
| Paginas reales — SKIP acc vs profesor | — | 89,6 % (P 99,2 / R 82,4) | 98,2 % (P 100,0 / R 96,9) | 100 % (ref.) |
| Paginas reales — chrF vs profesor (All / ID / EN) | — | 64,8 / 66,2 / 63,7 | 65,1 / 70,0 / 61,4 | 100 (ref.) |
| Dev reservado v2 (28 chunks) — chrF / punt. / 先生・先輩 | — | 67,6 / 0/7 / 10/11 | 69,4 / 7/7 / 11/11 | ref. |

El profesor Qwen3.8-27B-FP8 se ejecutó con razonamiento activado y límite de 8192 tokens, agotando el presupuesto en 10 de 66 chunks difíciles de Pepper&Carrot y páginas reales, lo que explica sus fallos de validez JSON.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10,2 GB de pesos, más overhead de activaciones y caché KV; en la práctica, 12-16 GB en GPU.
- Cuantizaciones GGUF: Q8_0 en torno a 5,5 GB, Q4_K_M en torno a 3,2 GB y Q2_K por debajo de 2 GB, aptas para GPU de consumo con 6-8 GB de VRAM.
- GPU recomendadas: A100 o H100 para despliegue concurrente con vLLM; RTX 4090, RTX 3090 o RTX 4070 Ti para inferencia en bf16 o Q8_0; RTX 3060 12 GB o superior para Q4_K_M.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o inferiores en tarjetas de 6-8 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --reasoning off`), vLLM (`vllm serve kouzen-neo/KazeGemPT-E2B-it-v2`), cualquier servidor OpenAI-compatible y transformers con safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KazeGemPT-E2B-it-v2 | 5,10 B | no disponible | Traduccion OCR de manga JA/EN a ID/EN | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo base multimodal general | Gemma (terminos propios) | Hugging Face |
| Qwen3.8-27B-FP8 | 27 B (aproximado) | no disponible | Profesor generalista usado para destilacion | Apache 2.0 | Hugging Face |
| KazeGemPT-E2B-it (v1) | 5,10 B | no disponible | Version anterior, menor cobertura | Apache 2.0 | Hugging Face |

Frente al modelo base, la v2 mejora la validez JSON de 35/36 a 36/36 en Pepper&Carrot y eleva el chrF en indonesio de 59,9 a 63,6 en la suite sintetica. Frente al profesor de 27 B, la v2 obtiene mejor validez JSON global (100 % frente a 89,8 %) a costa de menor chrF en algunos conjuntos.

## Limitaciones y advertencias

- La precision de SKIP en Pepper&Carrot (comics en ingles) es del 80,0 % (P 72,7 % / R 72,7 %), inferior al 86,6 % de la v1, aunque medida sobre un conjunto distinto (90 items frente a 82).
- El chrF de dialogo frente al profesor baja ligeramente respecto a la v1 en la suite sintetica (68,6 frente a 69,3) y en Pepper&Carrot (62,6 frente a 63,0), y el chrF hacia ingles en paginas reales tambien baja (61,4 frente a 63,7).
- Modelo de clase 2B: requiere revision humana en modismos, jerga, bloques largos de creditos y OCR muy degradado.
- El alcance del formato esta limitado al prompt JSON de OCR de KZRS; el chat general y otras plantillas no estan probados.
- Riesgo de alucinacion en segmentos ambiguos o muy ruidosos; la marca SKIP puede aplicarse de forma incorrecta en casos limite no cubiertos por el conjunto de evaluacion.
- Solo cubre japones, ingles e indonesio; no se ha validado para otros idiomas.
- El dataset de entrenamiento no es publico, lo que dificulta la reproducibilidad y la auditoria de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma tiene sus propios terminos que deben respetarse en la cadena de redistribucion.
- El modo de razonamiento debe desactivarse en produccion; con el activado se degrada el formato de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kouzen-neo/KazeGemPT-E2B-it-v2
- Cuantizaciones GGUF: https://huggingface.co/kouzen-neo/KazeGemPT-E2B-it-v2-GGUF
- Version v1: https://huggingface.co/kouzen-neo/KazeGemPT-E2B-it
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Web de Kazeru (KZRS): https://kazeru.kouzen.my.id
- Repositorio GitHub de KZRS: https://github.com/kouzen-neo/kzrs
- Tatoeba (fuente de datos): https://tatoeba.org
