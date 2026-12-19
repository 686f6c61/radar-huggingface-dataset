# Akahsizrr/Muse-Glimmer-1.5-30B-KLDQ-v4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-KLDQ-v4-GGUF es una colección de cuantizaciones GGUF de 3 y 4 bits del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario Akahsizrr. El repositorio no contiene un modelo nuevo, sino una recompresión del modelo base de Meta mediante KLDQ v4, un motor de cuantización propio escrito en CUDA C++ y Rust que optimiza la asignación de bits para minimizar la divergencia KL respecto a los pesos BF16 originales.

La propuesta técnica es relevante porque todas las variantes son compatibles con `llama.cpp` sin modificaciones en el runtime: se cargan directamente en `llama-cli`, `llama-server`, `llama-bench` y `llama-perplexity`. El modelo base tiene 27.854.794.240 parámetros (unos 27,85 mil millones, comercializado como 30B) y pipeline `image-text-to-text`, con soporte de visión y vídeo mediante un proyector multimodal separado en F16.

Los resultados publicados por el autor muestran reducciones de la KLD media frente a las cuantizaciones estándar de `llama.cpp` con imatrix de entre el 20 % y el 54 % según el nivel de cuantización, manteniendo el mismo tamaño de fichero en las variantes de diseño idéntico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal de tipo transformer, detalle no especificado en la información) |
| Parámetros totales | 27.854.794.240 (27,85 B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M, Q3_K_M, IQ3_S, IQ3_XXS (3 y 4 bits, precisión mixta MCKP) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp), más proyector multimodal `mmproj` en F16 |

## Arquitectura y entrenamiento

El repositorio es una cuantización, no un entrenamiento. El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, con pipeline declarado `image-text-to-text` y etiquetas de visión, vídeo, conversacional y generación de texto. No se han publicado en la información disponible detalles sobre la arquitectura interna del modelo base (tipo de atención, número de capas, datos de entrenamiento, uso de RLHF o DPO, ni innovaciones como decodificación especulativa).

La innovación del repositorio reside en el proceso de cuantización: KLDQ v4 combina un optimizador Hessiano implementado en CUDA con un asignador de bits exacto basado en MCKP (multiple-choice knapsack problem), de modo que la asignación de precisión por tensor minimiza la divergencia KL frente a BF16. El autor reporta dos series de resultados: variantes "same-layout", con tipos de tensor y tamaño de fichero idénticos a los de `llama.cpp` estándar, y variantes MCKP, con asignación de bits optimizada. Todas las variantes se construyen directamente desde los pesos BF16 oficiales de Meta, sin mezclar pesos cuantizados de terceros.

## Capacidades

- Generación de texto conversacional y multirrol (`conversational`, `text-generation`).
- Comprensión de imagen y texto (`image-text-to-text`) mediante el proyector `mmproj-muse-glimmer-1.5-30b-f16.gguf`.
- Soporte de entrada de vídeo según las etiquetas del repositorio.
- Ejecución con soporte CUDA en `llama.cpp`.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- **Despliegue en GPU de consumo con 16 GB de VRAM**: las variantes Q3_K_M (13,681 GB) e IQ3_S (12,524 GB) permiten ejecutar un modelo multimodal de 27,85 B parámetros en tarjetas de 16 GB, con una KLD media de 0,0309 y 0,0493 respectivamente frente a BF16.
- **Inferencia multimodal en servidor local**: usando `llama-server` con el fichero GGUF y el proyector `mmproj` en F16, se puede montar un endpoint compatible con la API de OpenAI para tareas de descripción de imágenes o preguntas sobre imágenes sin infraestructura adicional.
- **Evaluación de cuantizaciones en pipelines de investigación**: el repositorio publica métricas reproducibles de KLD, P99 KLD, acuerdo Top-1 y ratio de perplejidad, lo que permite comparar variantes de cuantización con un protocolo común sobre WikiText-2.
- **Prototipado de asistentes visuales en estaciones de trabajo**: con la variante Q4_K_M (16,935 GB) y 24 GB o más de VRAM se obtiene el mejor equilibrio de calidad del repositorio (95,699 % de acuerdo Top-1 con BF16), adecuado para prototipos de asistencia sobre documentos escaneados o capturas.
- **Benchmarking de rendimiento en A100**: el autor publica cifras de `pp512` y `tg128` (1535,82 y 52,49 t/s para Q4_K_M; 1435,23 y 52,32 t/s para Q3_K_M), útiles para planificar capacidad de servicio.
- **Integración en aplicaciones de escritorio o edge con llama.cpp**: al no requerir runtime personalizado, las variantes pueden incrustarse en aplicaciones que ya usan `llama.cpp` sin cambios en el código de carga.
- **Investigación sobre cuantización de precisión mixta**: las variantes "same-layout" permiten aislar el efecto del optimizador Hessiano del de la asignación MCKP, al mantener tipos de tensor y tamaño idénticos a los de `llama.cpp` estándar.

## Benchmarks y rendimiento

Evaluación sobre el split de test de `Salesforce/wikitext` (`wikitext-2-raw-v1`), 32.768 tokens, con `llama-perplexity -ngl 99 -c 512 --chunks 64 --kl-divergence`. Línea base BF16: PPL = 6,8189 ± 0,13855.

| Modelo | Tamaño (GB) | KLD media ± EE | ΔKLD vs stock | P99 KLD | Acuerdo Top-1 | PPL(Q)/PPL(BF16) |
|---|---:|---:|---:|---:|---:|---:|
| stock-IQ3_XXS (+ imatrix) | 11,142 | 0,112099 ± 0,001822 | 0,00 % | 1,147999 | 86,495 % | 1,071396 |
| KLDQ-v4-MCKP-IQ3_XXS | 11,186 | 0,089625 ± 0,001872 | -20,05 % | 1,063571 | 88,370 % | 1,059084 |
| stock-IQ3_S (+ imatrix) | 12,524 | 0,069012 ± 0,001214 | 0,00 % | 0,680073 | 89,571 % | 1,036954 |
| KLDQ-v4-MCKP-IQ3_S | 12,524 | 0,049293 ± 0,001218 | -28,57 % | 0,559934 | 91,232 % | 1,024393 |
| stock-Q3_K_M (+ imatrix) | 13,681 | 0,067871 ± 0,001173 | 0,00 % | 0,707147 | 89,553 % | 1,068942 |
| KLDQ-v4-MCKP-Q3_K_M | 13,681 | 0,030925 ± 0,000830 | -54,44 % | 0,347845 | 92,984 % | 1,017048 |
| unsloth-UD-Q4_K_XL | 15,686 | 0,052858 ± 0,000950 | 0,00 % | 0,511410 | 90,852 % | 1,024610 |
| KLDQ-v4-MCKP-UD-Q4_K_XL | 15,686 | 0,021610 ± 0,000540 | -59,12 % | 0,232960 | 94,228 % | 1,021280 |
| stock-Q4_K_M (+ imatrix) | 16,935 | 0,018376 ± 0,000411 | 0,00 % | 0,194246 | 94,400 % | 1,010737 |
| KLDQ-v4-MCKP-Q4_K_M | 16,935 | 0,011865 ± 0,000343 | -35,43 % | no disponible | 95,699 % | 1,011626 |

Rendimiento en A100 (tokens/s):

| Variante | pp512 | tg128 |
|---|---:|---:|
| Q4_K_M | 1535,82 | 52,49 |
| Q3_K_M | 1435,23 | 52,32 |
| IQ3_S | 1428,05 | 52,71 |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- **VRAM estimada**: unos 12 GB para IQ3_XXS, 16 GB para IQ3_S y Q3_K_M, y 24 GB o más para Q4_K_M, según las recomendaciones del autor. Hay que sumar unos 3,849 GB si se carga el proyector multimodal F16.
- **GPU recomendadas**: el autor reporta cifras de rendimiento en A100. No se especifican otras GPU en la información disponible.
- **GPU de consumo**: las variantes IQ3_S y Q3_K_M caben en tarjetas de 16 GB; IQ3_XXS en torno a 12 GB. Q4_K_M requiere 24 GB o más.
- **Opciones de despliegue**: `llama-cli`, `llama-server`, `llama-bench` y `llama-perplexity` de `llama.cpp` sin modificaciones; también es compatible con endpoints.
- **Latencia y throughput**: en A100, `pp512` entre 1428 y 1536 t/s y `tg128` en torno a 52 t/s para las variantes medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño fichero | KLD media vs BF16 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-KLDQ-v4-MCKP-Q4_K_M | 27,85 B | 16,935 GB | 0,011865 | Apache 2.0 | GGUF en este repo |
| stock-Q4_K_M (+ imatrix) del mismo base | 27,85 B | 16,935 GB | 0,018376 | Apache 2.0 | GGUF estándar |
| unsloth-UD-Q4_K_XL del mismo base | 27,85 B | 15,686 GB | 0,052858 | Apache 2.0 | GGUF de Unsloth |
| Muse-Glimmer-1.5-30B-KLDQ-v4-MCKP-Q3_K_M | 27,85 B | 13,681 GB | 0,030925 | Apache 2.0 | GGUF en este repo |
| stock-Q3_K_M (+ imatrix) del mismo base | 27,85 B | 13,681 GB | 0,067871 | Apache 2.0 | GGUF estándar |

La comparativa se limita a variantes de cuantización del mismo modelo base, ya que la información disponible no incluye modelos de otros fabricantes con los que contrastar.

## Limitaciones y advertencias

- **Datos del modelo base ausentes**: no se dispone de información sobre contexto máximo, idiomas soportados, composición del dataset de entrenamiento ni sesgos conocidos del modelo base.
- **Riesgo de alucinación**: no evaluado en la información disponible; las métricas publicadas son de divergencia KL y perplejidad, no de fidelidad factual.
- **Evaluación limitada a WikiText-2**: los benchmarks de cuantización se han medido sobre un único conjunto de 32.768 tokens; no hay evidencia publicada sobre tareas de razonamiento, código o visión.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base de Meta por si añade restricciones adicionales.
- **Repositorio con muy poca tracción**: 0 descargas y 1 like en el momento de la consulta; no hay validación comunitaria independiente de las cifras publicadas.
- **Proyector multimodal separado**: el soporte de visión requiere descargar y cargar `mmproj-muse-glimmer-1.5-30b-f16.gguf` (3,849 GB adicionales), lo que incrementa el consumo de VRAM.
- **Variante IQ3_XXS sin datos de rendimiento**: no se publican cifras de `pp512`/`tg128` para esa cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Akahsizrr/Muse-Glimmer-1.5-30B-KLDQ-v4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de evaluación: `Salesforce/wikitext` (`wikitext-2-raw-v1`)
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
