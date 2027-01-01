# Faadred/Subloc-Gemma4-E4B

## Resumen

Subloc-Gemma4-E4B es un modelo de traducción de subtítulos ajustado por Faadred sobre `google/gemma-4-E4B-it`, pensado para funcionar en local con llama.cpp dentro de la aplicación Subloc. Su tarea principal es traducir diálogos de series, películas y animación desde ocho idiomas de origen (inglés, japonés, coreano, turco, italiano, español, francés y alemán) a árabe estándar moderno, respetando un esquema JSON estricto (`v3`) con identificadores de línea, integridad de cláusulas y convenciones de tratamiento femenino.

El modelo emplea una arquitectura Gemma 4 con Per-Layer Embeddings, con unos 4,5B de parámetros efectivos y 7.463.013.674 parámetros totales según los metadatos del Hub. Se distribuye únicamente en formato GGUF cuantizado (Q4_K_M y Q6_K) con una importance matrix multilingüe y embeddings/cabeza de salida en `q8_0`.

Su relevancia radica en dos decisiones técnicas concretas: la optimización previa al SFT con `p-e-w/heretic` para reducir rechazos en diálogos maduros o violentos (de 100/100 a 8/100), y un parche en la plantilla de chat que cierra el canal de razonamiento cuando `enable_thinking=false`, reduciendo la latencia media de lote de 14,53 s a 4,78 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con Per-Layer Embeddings (según model card) |
| Parametros totales | 7.463.013.674 (metadatos Hub); ~8B según model card |
| Parametros activos | ~4,5B efectivos (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (imatrix, q8_0 emb/out) y Q6_K (imatrix, q8_0 emb/out) |
| Idiomas soportados | ar, en, ja, ko, tr, it, es, fr, de |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (Apache 2.0) y se construye en cuatro fases documentadas por el autor. Primero, una optimización de rechazos con `p-e-w/heretic`: 60 ensayos TPE sobre los pesos base, seleccionando el Trial 31 (100/100 a 8/100 rechazos, KL = 0,0914) antes del SFT para que el ajuste posterior absorba la deriva de KL. Segundo, destilación local con `google/gemma-4-26B-A4B-it` sobre 2.000 lotes multilingües de diálogo con licencias abiertas (JESC, OPUS Tatoeba, TED2020 y OpenSubtitles), de los que quedaron 1.885 lotes validados estrictamente (44.203 líneas de subtítulo), con un 90 % de destino árabe y un 10 % de retención multilingüe no árabe.

Tercero, ajuste LoRA en BF16 con Unsloth y TRL: r = 32, alpha = 64, dos épocas, máscara de etiquetas solo en la respuesta (`train_on_responses_only` sobre las etiquetas de turno de usuario y de modelo de Gemma, con cero bloques de razonamiento en las etiquetas). Convergió con `train_loss = 0,1312` y `eval_loss = 0,1326`. Cuarto, parche de la plantilla de chat para cerrar el canal de razonamiento cuando `enable_thinking=false` o `reasoning_effort="none"`, y cuantización con imatrix multilingüe (40 % árabe, 25 % inglés, 15 % japonés, 10 % coreano+turco+lenguas europeas, 10 % JSON v3 de Subloc). Como innovación destacable, el parche elimina los 104.313 caracteres de cadena de pensamiento oculta y reduce la latencia media de lote 3,04 veces (de 14,53 s a 4,78 s), manteniendo intacto `enable_thinking=true` cuando se solicita.

## Capacidades

- Traducción de subtítulos de ocho idiomas de origen a árabe estándar moderno con registro de plataforma de streaming.
- Generación de salida estructurada en JSON conforme al esquema `v3` de Subloc, con identificadores de línea y cláusulas completas.
- Traducción general multilingüe retenida en un 10 % de los datos de entrenamiento.
- Arabización de nombres propios, lugares y títulos extranjeros.
- Convenciones de tratamiento femenino y evitación de caracteres persas en árabe.
- Modo sin razonamiento (`reasoning_effort="none"`), que suprime las etiquetas think y arranca directamente la traducción.
- Modo con razonamiento disponible si se activa `enable_thinking=true`.
- Soporte de `json_schema` estricto en `llama-server`.
- Conversacional, con plantilla de chat Gemma 4 modificada.

## Casos de uso

- Traducción de subtítulos en local sin conexión: integrado en Subloc con llama.cpp, el modelo procesa lotes JSON `v3` y devuelve el texto traducido sin llamadas a servicios externos, lo que encaja con escenarios de privacidad o de conectividad limitada.
- Localización de animación y series japonesas y coreanas: el entrenamiento cubre japonés y coreano entre los idiomas de origen y aplica arabización de nombres propios, útil para publicadores que necesitan subtítulos en árabe con continuidad terminológica.
- Gestión de diálogos maduros o violentos: la optimización con heretic reduce los rechazos, por lo que el modelo traduce thriller, terror o drama adulto sin rechazos innecesarios.
- Pipelines de subtitulado por lotes: el modo sin razonamiento y el `json_schema` estricto permiten procesar 20 lotes con 450 líneas en pruebas reales, con una latencia media de 4,78 s por lote en RTX 4090.
- Integración en herramientas de escritorio con GPU de gama media: la variante Q4_K_M de 6,15 GB (5,73 GiB) cabe en tarjetas de 6 GB o más, lo que habilita despliegue en equipos de usuario final.
- Traducción multilingüe secundaria: el 10 % de retención multilingüe permite usarlo como traductor de apoyo entre los idiomas europeos presentes en el entrenamiento, aunque con menor especialización que en la dirección a árabe.
- Evaluación de cuantizaciones con imatrix: el repositorio incluye dos cuantizaciones con hashes SHA-256 verificables, útil para equipos que comparan Q4_K_M frente a Q6_K en calidad de traducción.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación del autor con 450 líneas de subtítulo retenidas de licencia abierta, empaquetadas en 20 lotes `v3` de Subloc, con `--jinja`, `reasoning_effort="none"`, `json_schema` estricto y `temperature=0.2` sobre RTX 4090 con CUDA.

| Metrica | Subloc-Gemma4-E4B (Q4_K_M) | Baseline (HauhauCS Q4_K_M) | Delta |
|---|---:|---:|---:|
| Aprobacion de esquema JSON y completitud | 20/20 (100,0 %) | 20/20 (100,0 %) | 0,0 % |
| Aprobacion de validador de estilo estricto | 19/20 (95,0 %) | 20/20 (100,0 %) | -5,0 % |

La model card no incluye resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales. Tampoco está disponible en la información proporcionada el resto de métricas del benchmark (líneas faltantes sobre líneas perdidas, velocidad de generación o calidad de traducción por idioma).

## Requisitos de hardware

- VRAM estimada: 6 GB o más para `Subloc-Gemma4-E4B-Q4_K_M.gguf` (6,15 GB / 5,73 GiB); 8 GB o más para `Subloc-Gemma4-E4B-Q6_K.gguf` (7,02 GB / 6,54 GiB).
- GPU recomendada para el benchmark publicado: RTX 4090 con CUDA.
- Cabe en GPU de consumo con 6 GB o más en la cuantización Q4_K_M y desde 8 GB en Q6_K; no se especifican modelos concretos adicionales.
- Despliegue: llama.cpp (`llama-server --jinja`) y la aplicación Subloc con `BuiltinEngine`. No se mencionan vLLM, Ollama, TGI ni otros motores.
- Latencia observada: latencia media de lote de 4,78 s con el parche sin razonamiento, frente a 14,53 s del modelo estándar (mejora de 3,04 veces), en lotes de 450 líneas repartidas en 20 lotes sobre RTX 4090 CUDA.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Subloc-Gemma4-E4B | 7.463.013.674 totales (~4,5B efectivos) | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q6_K) | Hugging Face, repo 13,2 GB |
| google/gemma-4-E4B-it (base) | ~8B totales / ~4,5B efectivos | no disponible | Apache 2.0 | no disponible | Hugging Face |
| google/gemma-4-26B-A4B-it (profesor) | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face |
| Baseline HauhauCS Q4_K_M | no disponible | no disponible | no disponible | GGUF Q4_K_M | no disponible |

El baseline HauhauCS Q4_K_M aparece únicamente en el benchmark del autor como comparador, sin que la información proporcione su identidad completa ni sus especificaciones. No hay datos de contexto de ninguno de los modelos listados.

## Limitaciones y advertencias

- El modelo está especializado en traducción a árabe desde ocho idiomas; la capacidad multilingüe en otras direcciones solo se retiene en un 10 % del entrenamiento.
- El validador de estilo estricto obtuvo un 95,0 % frente al 100 % del baseline, por lo que un 5 % de lotes no pasó la validación de estilo en la evaluación publicada.
- Riesgo de alucinación y de omisión de cláusulas no cuantificado más allá de las métricas de completitud del esquema JSON.
- Sesgos no documentados; la model card no describe sesgos conocidos.
- La optimización con heretic reduce deliberadamente los rechazos, lo que implica que el modelo puede traducir contenido sensible sin filtrarlo; el operador debe aplicar sus propias salvaguardas si lo requiere.
- No se especifica la longitud de contexto, lo que limita la planificación de lotes de subtítulos extensos.
- La ficha del modelo está incompleta en la fuente: el texto de la model card se corta en la sección del benchmark, por lo que faltan métricas adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de los metadatos; es una publicación inicial (`v0.1`) sin validación externa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el profesor son de Google y conviene verificar sus términos asociados.

## Enlaces

- Hugging Face: https://huggingface.co/Faadred/Subloc-Gemma4-E4B
- Repositorio Subloc: https://github.com/Faadred/Subloc
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo profesor: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantización Q4_K_M: https://huggingface.co/Faadred/Subloc-Gemma4-E4B/resolve/main/Subloc-Gemma4-E4B-Q4_K_M.gguf
- Cuantización Q6_K: https://huggingface.co/Faadred/Subloc-Gemma4-E4B/resolve/main/Subloc-Gemma4-E4B-Q6_K.gguf
