# barozp/Qwen3.8-27B-Opus-Distill-GGUF

## Resumen

Qwen3.8-27B-Opus-Distill-GGUF es la versión cuantizada en formato GGUF del fine-tune barozp/Qwen3.8-27B-Opus-Distill, un ajuste de Qwen/Qwen3.8-27B entrenado sobre trazas de razonamiento de Claude Opus. El autor, barozp, publica esta v1 con cuantizaciones que van desde BF16 (54,66 GB) hasta IQ1_M (7,87 GB), manteniendo el bloque MTP (multi-token prediction) en el archivo y separando la torre de visión en un fichero `mmproj` opcional. Está pensada para su uso con llama.cpp y cubre el pipeline image-text-to-text, por lo que conserva capacidades multimodales.

El modelo parte de una arquitectura Qwen3.8 de 27.320.697.856 parámetros (unos 27,3 mil millones), con licencia Apache 2.0 y etiquetas que indican razonamiento, visión y MTP. El repositorio ocupa 184,9 GB e incluye la matriz de importancia `imatrix.dat` empleada para calibrar las cuantizaciones IQ. Es relevante porque permite ejecutar un fine-tune multimodal de razonamiento en hardware de consumo mediante llama.cpp, aunque el propio autor advierte que esta v1 contiene un bug de bucle de razonamiento corregido en la v2.

La ficha se centra en los datos publicados en la model card: no hay mediciones de calidad de las cuantizaciones frente al BF16, y los benchmarks presentados corresponden al modelo fuente en BF16, no a estos ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (config con `text_config` anidado y `vision_config`), con bloque MTP (`blk.64`, `nextn.*`) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_XXS, IQ2_XXS, IQ1_M; torre de visión en `mmproj-f16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` separado para visión |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer multimodal con configuración que separa `text_config` y `vision_config`. El fine-tune de barozp se entrenó sobre trazas de razonamiento de Claude Opus; el conjunto de calibración asociado, barozp/opus-reasoning-distill-train, se usó para calcular la matriz de importancia (512 muestras, contexto 512) que alimenta las cuantizaciones IQ. El bloque MTP se conserva en los ficheros GGUF, lo que permite decodificación multi-token si el runtime lo soporta.

La conversión se realizó con `convert_hf_to_gguf.py` de llama.cpp desde el config multimodal. Las cuantizaciones Q8_0 a Q3_K_M se generaron con `llama-quantize` sin imatrix; las IQ3_XXS, IQ2_XXS e IQ1_M usaron `--imatrix imatrix.dat`. Todas parten directamente del GGUF BF16, no de otra cuantización. En las variantes IQ, el bloque MTP no dispone de datos de imatrix (no interviene en un forward normal), por lo que `llama-quantize` lo deja en `q4_K`; de ahí que IQ1_M quede en 2,3 bits por peso en lugar de ~1,8.

## Capacidades

- Generación de texto y razonamiento potenciado por destilación de trazas de Claude Opus.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de visión en `mmproj-f16.gguf`.
- Decodificación multi-token (MTP) incluida en el archivo GGUF, sujeta al soporte del runtime.
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento asistido en local: con la cuantización Q4_K_M (16,81 GB) se puede desplegar en una GPU de 24 GB y usar el modelo para tareas de análisis y resolución de problemas donde el fine-tune sobre trazas de Opus aporta mejoras en GPQA-Diamond frente al base.
- Análisis de documentos con imágenes: cargando el `mmproj-f16.gguf` junto al GGUF principal en llama.cpp, el modelo puede procesar capturas, diagramas o páginas escaneadas y responder preguntas sobre ellas.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y el formato GGUF permiten integrarlo en aplicaciones de chat local con llama.cpp u Ollama sin infraestructura de GPU de datacenter.
- Evaluación de fine-tunes de razonamiento: investigadores pueden comparar el comportamiento del destilado frente al base Qwen3.8-27B usando las mismas cuantizaciones y el mismo harness, dado que el autor publica los deltas en BF16.
- Despliegue en entornos con memoria limitada: las variantes IQ2_XXS (8,67 GB) e IQ1_M (7,87 GB) permiten ejecutar el modelo en GPUs de 12 GB o en configuraciones con offloading parcial a CPU.
- Re-cuantización y experimentación: el BF16 GGUF (54,66 GB) sirve como fuente de referencia para generar nuevas cuantizaciones o para validar la matriz de importancia incluida en el repositorio.
- Inferencia multimodal en estaciones de trabajo: con Q8_0 (29,05 GB) y una GPU de 40-48 GB se obtiene la variante de mayor fidelidad práctica para tareas de visión y texto.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo fuente en BF16, no a los ficheros GGUF, y se obtuvieron con `lm-evaluation-harness`, 0-shot, loglikelihood, plantilla de chat desactivada y `--limit 500` por tarea. El autor advierte que los valores absolutos no son comparables con otros harnesses.

| Tarea | Metrica | Base | v1 | Delta |
|---|---|---:|---:|---:|
| wikitext | perplejidad de palabra (menor es mejor) | 8,434 | 8,344 | −0,09 |
| mmlu | acc | 0,849 | 0,849 | −0,001 |
| hellaswag | acc_norm | 0,742 | 0,740 | −0,002 |
| arc_challenge | acc_norm | 0,588 | 0,630 | +0,042 |
| gpqa_diamond | acc_norm | 0,232 | 0,495 | +0,263 |

GPQA-Diamond se midió con thinking desactivado y por loglikelihood, por lo que el base queda cerca del azar (25 %) y no debe compararse con la cifra publicada por Qwen. El autor señala que, con 500 muestras, los deltas de ±0,01 en HellaSwag y ARC están dentro del ruido. No se midió KL divergence ni perplejidad por fichero de cuantización.

## Requisitos de hardware

- VRAM estimada según el tamaño de fichero, dejando espacio adicional para la caché KV (no medida por el autor):
  - IQ1_M: 7,87 GB; IQ2_XXS: 8,67 GB; IQ3_XXS: 11,43 GB.
  - Q3_K_M: 13,50 GB; Q4_K_M: 16,81 GB; Q5_K_M: 19,54 GB.
  - Q6_K: 22,43 GB; Q8_0: 29,05 GB; BF16: 54,66 GB.
  - Torre de visión: 0,93 GB adicionales si se usa `mmproj-f16.gguf`.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q8_0 y BF16; GPUs de 12 GB para IQ2_XXS e IQ1_M.
- Cabe en GPU de consumo: sí, desde IQ1_M hasta Q5_K_M en tarjetas de 12-24 GB; Q6_K y Q8_0 requieren 24 GB o más con margen para la caché KV.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros runtimes compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere integración con servidores de endpoints.
- Latencia y throughput: no disponibles; el autor no publicó mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| barozp/Qwen3.8-27B-Opus-Distill-GGUF (v1) | 27,3 B | no disponible | Apache 2.0 | GGUF en Hub | v1 con bug de bucle de razonamiento; v2 lo corrige |
| barozp/Qwen3.8-27B-Opus-Distill-v2-GGUF | 27,3 B (mismo base) | no disponible | Apache 2.0 | GGUF en Hub | Recomendado por el autor frente a v1 |
| barozp/Qwen3.8-27B-Opus-Distill (BF16) | 27,3 B | no disponible | Apache 2.0 | safetensors en Hub | Fuente de referencia para re-cuantizar |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | no disponible en la información | Hub | Sin destilación de Opus; sirve de comparación en benchmarks |

El autor indica que no encontró otras builds GGUF de este fine-tune en el Hub a 14 de diciembre de 2026, ni comparó estos ficheros con GGUF de otros fine-tunes de Qwen3.8-27B.

## Limitaciones y advertencias

- La v1 contiene un bug de bucle de razonamiento; el autor publica una v2 que lo corrige y la recomienda.
- No se midió la calidad de las cuantizaciones frente al BF16 (sin KL divergence ni perplejidad por fichero); la elección debe hacerse por tamaño.
- El bloque MTP se cuantiza a `q4_K` en las variantes IQ por falta de datos de imatrix, lo que afecta al tamaño final de IQ1_M.
- Los benchmarks publicados son del modelo fuente en BF16 y con un harness concreto; no son comparables con cifras de otros harnesses ni con los resultados oficiales de Qwen.
- GPQA-Diamond se midió con thinking desactivado, lo que infravalora el modelo frente a configuraciones con razonamiento activado.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible; debe verificarse en el config del modelo base antes de usarlo en producción.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.8-27B y de un fine-tune sobre trazas de Claude Opus; conviene revisar las condiciones del modelo base y del destilado.
- El repositorio ocupa 184,9 GB; la descarga completa de todas las cuantizaciones no es necesaria, basta con el fichero elegido y, si se usa visión, el `mmproj`.

## Enlaces

- Repositorio GGUF v1: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-GGUF
- Repositorio GGUF v2 (recomendado): https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-GGUF
- Modelo fuente BF16: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de calibración: https://huggingface.co/datasets/barozp/opus-reasoning-distill-train
- Fichero BF16 GGUF: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-GGUF/blob/main/Qwen3.8-27B-Opus-Distill-BF16.gguf
- Fichero Q4_K_M: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-GGUF/blob/main/Qwen3.8-27B-Opus-Distill-Q4_K_M.gguf
- Torre de visión: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-GGUF/blob/main/Qwen3.8-27B-Opus-Distill-mmproj-f16.gguf
