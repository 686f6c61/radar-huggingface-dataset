# c4tdr0ut/Llama-3.3-8B-Instruct-heretic

## Resumen

Llama-3.3-8B-Instruct-heretic es una variante "decensored" del modelo allura-forge/Llama-3.3-8B-Instruct, obtenida mediante la herramienta Heretic v2.1.0 (ablación de rango arbitrario, ARA). El autor, c4tdr0ut, aplica una ablación sobre las capas 0 a 17 del modelo base para reducir drásticamente las negativas a responder (refusals), pasando de 94/100 en el modelo original a 3/100 en esta versión, con una divergencia KL de 0,0373 respecto al original.

El modelo base es una reconstrucción no oficial de Llama 3.3 8B Instruct, obtenida por el autor de allura-forge extrayendo el adaptador de un fine-tuning descargado desde la API de Llama de Meta y restándolo para recuperar los pesos originales. Se trata, por tanto, de un modelo de 8.030.261.248 parámetros con arquitectura transformer tipo Llama, contexto original de 8k (aunque existe una variante con configuración RoPE de Llama 3.3 70B que extiende el contexto a 128k), y pesos en formato safetensors.

Su relevancia radica en dos factores: por un lado, es una de las pocas copias públicas de un modelo Llama 3.3 8B no distribuido oficialmente por Meta; por otro, demuestra la reproducibilidad del proceso de ablación con Heretic, incluyendo los parámetros exactos de ARA y un directorio `reproduce` para repetir el procedimiento. El repo ocupa 16,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivada de Llama 3.3 8B Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8k en la configuracion original descargada; existe variante con RoPE de Llama 3.3 70B que extiende a 128k |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.3 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8.030.261.248 parámetros, heredado de la arquitectura Llama 3.3 8B Instruct. Sobre el modelo base se aplica una ablación de rango arbitrario (ARA) con Heretic v2.1.0, que modifica los pesos de las capas 0 a 17 para suprimir el comportamiento de rechazo. Los parámetros reportados de la ablación son: `start_layer_index` = 0, `end_layer_index` = 17, `preserve_good_behavior_weight` = 0,7723, `steer_bad_behavior_weight` = 0,0001, `overcorrect_relative_weight` = 0,9457 y `neighbor_count` = 9. El proceso es reproducible: el repositorio incluye un directorio `reproduce` con instrucciones.

El modelo base procede de una reconstrucción no oficial: el autor de allura-forge descargó un fine-tuning de Llama 3.3 8B desde la API de Llama de Meta, obtuvo el adaptador mergeado y lo restó de los pesos para recuperar el modelo original. La model card advierte de artefactos curiosos: el ZIP original incluía un `original_repo_id.json` que apuntaba a `meta-llama/Meta-Llama-3-8B-Instruct` y un `adapter_config.json` con Llama 3 como base, aunque el comportamiento del modelo difiere de Llama 3 y 3.1. No se documentan datos de entrenamiento (número de tokens, composición del dataset) ni fases de RLHF o DPO específicas de esta variante; se heredan las del modelo base, no disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés (idiomas adicionales no documentados).
- Razonamiento e instrucciones de uso general, heredadas de Llama 3.3 8B Instruct.
- Reducción drástica de rechazos: 3/100 refusals frente a 94/100 del modelo original, según la model card.
- Cumplimiento de instrucciones medido con IFEval (81,95 en el modelo base descargado; 84,775 en la variante con RoPE de 128k).
- Razonamiento científico medido con GPQA Diamond (37,0 en el modelo base; 37,5 en la variante de 128k).
- Capacidad de reproducción del proceso de ablación mediante los parámetros ARA documentados.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre ablación de comportamiento: el modelo sirve como caso de estudio reproducible para medir el efecto de ARA sobre las negativas, comparando los parámetros publicados con los resultados de refusals y KL divergence.
- Evaluación de seguridad de modelos decensored: equipos de red teaming pueden usar esta variante para estudiar qué contenidos emergen al suprimir los rechazos y calibrar filtros posteriores.
- Generación de texto sin restricciones en entornos controlados: aplicaciones de escritura creativa o generación de contenido donde las negativas del modelo base resultan un obstáculo, siempre con revisión humana.
- Benchmarking de fidelidad tras ablación: con una KL divergence de 0,0373 frente al original, es útil para medir cuánto se degrada el rendimiento en tareas estándar (IFEval, GPQA) tras la intervención.
- Estudio de reconstrucción de modelos: el modelo base documenta el proceso de extracción de un fine-tuning vía API y sustracción del adaptador, lo que lo convierte en un ejemplo práctico para investigar procedencia y trazabilidad de pesos.
- Comparación de configuraciones de contexto: junto con la variante de 128k de shb777, permite evaluar el impacto de extender el contexto en un modelo de 8B reconstruido.
- Pruebas de despliegue local: al ser un modelo de 8B en safetensors, es adecuado para validar pipelines de inferencia (vLLM, TGI, llama.cpp) en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (allura-forge/Llama-3.3-8B-Instruct) |
|---|---|---|
| Refusals | 3/100 | 94/100 |
| KL divergence | 0,0373 | 0 (por definición) |

Datos del modelo base reportados en la model card (no del modelo heretic):

| Benchmark | Llama 3.1 8B Instruct | Llama 3.3 8B Instruct (descargado de Facebook) | Llama 3.3 8B Instruct con RoPE de 70B (128k) |
|---|---|---|---|
| IFEval (1 epoch, media strict/loose) | 78,2 | 81,95 | 84,775 |
| GPQA Diamond (3 epochs) | 29,3 | 37,0 | 37,5 |

Todos los benchmarks se realizaron en OpenBench con temperatura 1.0. No se han publicado resultados de benchmarks específicos de la variante heretic más allá de refusals y KL divergence.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos (8.030.261.248 parámetros × 2 bytes), más overhead de KV cache y activaciones; el repo ocupa 16,1 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones teóricas, no documentadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para producción; RTX 4090 (24 GB) para fp16 con margen limitado según longitud de contexto.
- Cabe en GPU de consumo: sí, en tarjetas con 16-24 GB en fp16 (RTX 4090, RTX 4080, A6000) y en tarjetas de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF, no incluida en el repo); el formato de pesos es safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| c4tdr0ut/Llama-3.3-8B-Instruct-heretic | 8,03B | 8k (base); 128k en variante RoPE | Refusals 3/100; KL 0,0373 | Llama 3.3 Community License | Hugging Face (0 descargas, 0 likes) |
| allura-forge/Llama-3.3-8B-Instruct | 8,03B | 8k | Refusals 94/100; IFEval 81,95; GPQA 37,0 | Llama 3.3 Community License | Hugging Face |
| shb777/Llama-3.3-8B-Instruct (RoPE 70B) | 8,03B | 128k | IFEval 84,775; GPQA 37,5 | Llama 3.3 Community License | Hugging Face |
| Llama 3.1 8B Instruct | 8,03B | 128k | IFEval 78,2; GPQA 29,3 | Llama 3.1 Community License | Hugging Face (oficial) |

## Limitaciones y advertencias

- La ablación suprime los rechazos (3/100 refusals), lo que implica que el modelo puede generar contenido dañino, ilegal o sensible sin filtros; no es apto para aplicaciones de cara al público sin moderación adicional.
- El modelo base es una reconstrucción no oficial de Llama 3.3 8B obtenida de la API de Meta; el autor reconoce artefactos que apuntan a Llama 3 como base en metadatos internos, aunque el comportamiento difiere de Llama 3 y 3.1. La autenticidad de la procedencia no está garantizada por Meta.
- La model card del autor advierte que el contexto original descargado es de 8k, no de 128k, lo que contradice la configuración esperada de Llama 3.3; la variante de 128k requiere aplicación manual de la configuración RoPE de 70B.
- Riesgo de alucinación y degradación de calidad tras la ablación: se documenta una KL divergence de 0,0373, pero no se han medido benchmarks completos en esta variante.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá del inglés.
- La licencia Llama 3.3 Community License impone restricciones de uso (política de uso aceptable, atribución) y no es una licencia open source de pleno derecho; el autor afirma que la redistribución es legal según los T&S de la Llama API de diciembre de 2025, pero Meta no ha confirmado esta interpretación.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay validación comunitaria ni soporte del autor más allá del correo indicado.
- No se proporcionan cuantizaciones oficiales; cualquier despliegue en hardware limitado requiere conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/c4tdr0ut/Llama-3.3-8B-Instruct-heretic
- Modelo base: https://huggingface.co/allura-forge/Llama-3.3-8B-Instruct
- Heretic: https://heretic-project.org
- Variante con contexto de 128k: https://huggingface.co/shb777/Llama-3.3-8B-Instruct
- Llama API de Meta: https://llama.developer.meta.com
- T&S de la Llama API (archivado): https://archive.is/y7KSR
