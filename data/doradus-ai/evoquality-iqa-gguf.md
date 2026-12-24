# Doradus-AI/EvoQuality-IQA-GGUF

## Resumen

EvoQuality-IQA-GGUF es la distribucion en formato GGUF de EvoQuality, un modelo de evaluacion de calidad de imagen sin referencia (NR-IQA, *no-reference image quality assessment*) desarrollado por ByteDance y reconvertido y cuantizado por Doradus-AI para su uso local con llama.cpp. El modelo puntua una imagen individual en una escala perceptual de 1 a 5 (1 = severamente degradada, 5 = limpia, nitida y sin artefactos) y admite comparaciones por pares A-vs-B.

Se trata de un modelo de 7,6 mil millones de parametros construido sobre Qwen2.5-VL-7B, por lo que hereda la arquitectura vision-language de ese modelo base: un codificador visual acoplado a un transformer de lenguaje. La contribucion de EvoQuality es el ajuste especifico para calidad perceptual, con mejoras declaradas por el autor original de +25 % en PLCC y +27 % en SRCC frente al Qwen2.5-VL-7B sin ajustar.

La relevancia practica de esta release es que es la primera publicacion GGUF comunitaria de EvoQuality. Incluye seis variantes cuantizadas (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS) validadas sobre 99 imagenes de AGIQA-3K, lo que permite ejecutar el modelo desde GPUs de consumo de 6-8 GB de VRAM con perdidas de calidad acotadas y medidas. El repo ocupa 81,2 GB en total al alojar todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen2.5-VL-7B) con codificador visual dedicado (mmproj) |
| Parametros totales | 7.615.616.512 (7,62 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens en la configuracion de referencia; no se especifica contexto nativo maximo del base |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS; codificador visual en f16 (mmproj compartido, 1,35 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

EvoQuality se construye sobre Qwen2.5-VL-7B, un modelo vision-language que combina una torre visual con un transformer de lenguaje. La evaluacion se realiza en modo conversacional: se envia la imagen junto a una instruccion de puntuacion y el modelo devuelve una nota entera de 1 a 5 acompanada de una justificacion breve. El pipeline de la release GGUF mantiene el codificador visual en f16 (sidecar `mmproj`) y cuantiza unicamente la torre de lenguaje; segun el autor de la cuantizacion, cuantizar la torre visual degrada la calidad de forma sustancialmente mayor que cuantizar la de lenguaje.

No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. El autor original reporta mejoras de +25 % en PLCC y +27 % en SRCC frente al baseline Qwen2.5-VL-7B. La release GGUF ha sido convertida con `llama.cpp/convert_hf_to_gguf.py` y cuantizada con `llama-quantize`; la revision de llama.cpp verificada es `b9010-d05fe1d7d` (junio de 2026), y se advierte de que revisiones anteriores pueden manejar incorrectamente el mmproj de Qwen2.5-VL.

## Capacidades

- Evaluacion de calidad perceptual sin referencia de una imagen en escala 1-5, con justificacion textual.
- Comparacion por pares A frente a B.
- Evaluacion de calidad de imagenes generadas por IA (AIGC quality) y contenido natural.
- Justificacion breve en texto de la puntuacion otorgada (deteccion de ruido, artefactos de compresion, desenfoque, etc.).
- Soporte de inferencia conversacional via API compatible con OpenAI en llama-server.
- Procesamiento de lotes y batching continuo (`--parallel`, `--cont-batching`) para puntuar imagenes en volumen.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de datos de entrenamiento: puntuar automaticamente miles de imagenes de un pipeline de preparacion de datasets para descartar las que queden por debajo de un umbral de calidad, evitando que contaminen el entrenamiento de modelos generativos.
- Control de calidad en generacion de imagenes por IA: integrar el modelo como paso de validacion tras un generador de imagenes para detectar artefactos y rechazar o regenerar las salidas con nota inferior a un umbral configurable.
- Curacion de galerias y catalogos de producto: puntuar imagenes de e-commerce o de archivo fotografico para ordenar por calidad perceptual y priorizar las que requieren retoque.
- Monitorizacion de calidad en pipelines de transcodificacion: comparar el resultado de una compresion con el original mediante comparacion por pares A-vs-B para decidir si la perdida es aceptable.
- Evaluacion de modelos de restauracion o superresolucion: usar las puntuaciones como metrica perceptiva complementaria a PSNR/SSIM en la validacion de sistemas de mejora de imagen.
- Despliegue local y privado: ejecutar la evaluacion en una estacion de trabajo con una GPU de 8-12 GB sin enviar imagenes a servicios en la nube, adecuado para material sujeto a confidencialidad.
- Automatizacion de revision de contenido: combinacion de calidad y chequeos de contenido en un servidor llama.cpp con `--parallel 4` para procesar colas de imagenes en paralelo.

## Benchmarks y rendimiento

Evaluacion sobre 99 imagenes efectivas del test split de AGIQA-3K (598 imagenes), muestreadas de forma estratificada en todo el rango de MOS (0,00 a 4,37), `temperature=0`, `max_tokens=64`, prompt identico de 1-5 en todas las variantes.

| Variante | Tamano de fichero | PLCC vs MOS | SRCC vs MOS | Delta PLCC vs BF16 | Recomendacion |
|---|---|---|---|---|---|
| BF16 | 14,19 GB | 0,8033 | 0,7177 | referencia | Maxima fidelidad |
| Q8_0 | 7,54 GB | 0,8037 | 0,7183 | +0,05 % | Usar con 12 GB o mas de VRAM |
| Q6_K | 5,82 GB | 0,7924 | 0,7124 | -1,35 % | Q5_K_M es mejor punto de Pareto |
| Q5_K_M | 5,07 GB | 0,7999 | 0,7158 | -0,43 % | Punto de equilibrio recomendado |
| Q4_K_M | 4,36 GB | 0,7940 | 0,7138 | -1,16 % | Compacta; cabe en ~8 GB de VRAM |
| IQ4_XS | 3,96 GB | 0,7738 | 0,7029 | -3,68 % | La mas pequena; perdida medible pero acotada |

Referencia adicional: todas las variantes superan el baseline Qwen2.5-VL-7B, con un PLCC aproximado de 0,615.

## Requisitos de hardware

- VRAM residente estimada (pesos + mmproj + KV a 8K con 4 hilos): ~18 GB en BF16, ~10-12 GB en Q8_0, ~8 GB en Q5_K_M, ~6,5 GB en Q4_K_M y ~6 GB en IQ4_XS (ajustado).
- El sidecar de vision `mmproj-f16` ocupa 1,35 GB y es compartido por todas las variantes.
- Cabe en GPU de consumo: si, desde 6 GB en IQ4_XS y 8 GB en Q4_K_M. Q5_K_M encaja en tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070, etc.) y Q8_0 en tarjetas de 16 GB o mas (RTX 4080, RTX 4090, A100 40 GB, H100).
- Despliegue: llama.cpp con `llama-server` (verificado con la revision `b9010-d05fe1d7d`), golang `--parallel 4 --cont-batching --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0`. No se documentan despliegues especificos con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles numericamente. El uso de batching continuo con 4 hilos en paralelo esta soportado por la configuracion recomendada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Doradus-AI/EvoQuality-IQA-GGUF (Q5_K_M) | 7,62 B | 8192 tokens configurados | PLCC 0,7999 / SRCC 0,7158 en AGIQA-3K (n=99) | Apache 2.0 | GGUF en Hugging Face, llama.cpp |
| ByteDance/EvoQuality (original) | ~8 B (Qwen2.5-VL-7B) | no disponible | PLCC +25 % y SRCC +27 % frente al baseline | Apache 2.0 (heredada) | Pesos originales en Hugging Face |
| Qwen2.5-VL-7B (baseline sin ajustar) | 7 B | no disponible | PLCC ~0,615 en la misma evaluacion | Apache 2.0 | Amplia disponibilidad |

No se dispone de datos de otros modelos NR-IQA comparables en la informacion suministrada.

## Limitaciones y advertencias

- El unico idioma declarado es el ingles; el prompt y las justificaciones se esperan en esa lengua.
- La evaluacion se ha realizado sobre 99 imagenes de AGIQA-3K; los numeros de PLCC/SRCC son sensibles al dominio y a la muestras, y no garantizan el mismo rendimiento en otros tipos de imagen (medica, satelital, documento, etc.).
- La salida es una puntuacion entera de 1 a 5 con texto libre; para uso automatico conviene parsear la primera linea y validar el rango, ya que el modelo puede devolver formato no estandar.
- La cuantizacion del codificador visual degrada mucho mas que la cuantizacion del lenguaje; por eso se ha mantenido en f16, con el coste de VRAM asociado (1,35 GB adicionales).
- IQ4_XS presenta una perdida de 3,68 % en PLCC frente a BF16; si la aplicacion exige comparabilidad con resultados de referencia, usar Q8_0 o Q5_K_M.
- Requiere una revision reciente de llama.cpp (`b9010-d05fe1d7d` o posterior); versiones antiguas pueden manejar mal el mmproj de Qwen2.5-VL.
- No hay datos publicados sobre sesgos del modelo, riesgo de alucinacion en las justificaciones ni rendimiento fuera de AGIQA-3K.
- Aunque la licencia es Apache 2.0, no se documentan restricciones adicionales del modelo base ByteDance/EvoQuality que convenga revisar antes de un despliegue comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Doradus-AI/EvoQuality-IQA-GGUF
- Modelo base: https://huggingface.co/ByteDance/EvoQuality
- Repositorio de conversion y harness: https://github.com/DoradusResearch/EvoQuality-IQA-GGUF
- Blog de la release: https://doradusresearch.ai/blog/evoquality-iqa-gguf-release/
- Dataset de evaluacion: https://huggingface.co/datasets/strawhat/agiqa-3k
- Referencia en el arXiv: arxiv:2306.04717
