# ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF

## Resumen

Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF es un conjunto de cuantizaciones GGUF del modelo ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP, publicado por el usuario ajgazin. Se trata de un derivado "abliterated" (sin censura) del Swift 1.5 Qwen3.8-27B de UkisAI, que a su vez es un fine-tune de razonamiento eficiente sobre Qwen3.8-27B de Qwen. El modelo resuelve el problema de disponer de una variante local, cuantizada y con visión, de una familia de modelos de 27B con capacidad de razonamiento y rechazo reducido.

La relevancia actual del repositorio reside en su doble estrategia de cuantización: los ficheros `UD-*` siguen la asignación dinámica por tensor de Unsloth Dynamic 3.0, mientras que los `RCO-*` aplican la asignación GSQ-RCO de ISTA-DASLab (más experimental). Además, incorpora la cabeza MTP (multi-token prediction) en cada GGUF principal para decodificación autoespeculativa en llama.cpp, y un proyector de visión (`mmproj-BF16.gguf`) que habilita entrada de imagen y vídeo.

El pipeline declarado es image-text-to-text y la licencia es swift-open-license-1.0. El repositorio acumula 37.991 descargas y 64 likes, con un tamaño total de 284,8 GB repartido entre las distintas cuantizaciones y ficheros auxiliares. El dato de parámetros totales en safetensors (460.730.096) corresponde al fichero de safetensors publicado y no al modelo completo de 27B, por lo que no debe interpretarse como el tamaño real del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8), con cabeza MTP para decodificación especulativa y proyector de visión |
| Parametros totales | 27B (según denominación del modelo base); el safetensors del repo declara 460.730.096 parámetros, dato no representativo del modelo completo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso de llama.cpp emplea `-c 32768`) |
| Tipos de cuantizacion | BF16, UD-Q8_K_XL, UD-Q6_K_XL, UD-Q5_K_M, UD-Q5_K_S, UD-Q4_K_XL, UD-Q4_K_S, UD-IQ4_XS, UD-Q3_K_XL, RCO-IQ3_S, UD-IQ3_S, UD-IQ3_XXS, RCO-IQ3_XXS, UD-Q2_K_XL, RCO-IQ2_S, RCO-IQ2_XS |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp); también existe una variante NVFP4 para vLLM/SGLang |
| Tamano del repo | 284,8 GB |
| Pipeline | image-text-to-text |
| Modelo base | ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP |

## Arquitectura y entrenamiento

La arquitectura es un transformer de la familia Qwen3.8 con 27B parámetros, sobre el que UkisAI aplicó un fine-tune orientado a eficiencia de razonamiento (Swift 1.5). Posteriormente se aplicó un proceso de "abliteration" para reducir los rechazos: según la model card, el modelo pasa de 98/100 rechazos en Swift 1.5 a 23/100 en esta variante, con una divergencia KL de 0,0884 respecto a Swift 1.5. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable es la inclusión de la cabeza MTP en cada GGUF principal, que permite decodificación autoespeculativa en llama.cpp mediante `--spec-type draft-mtp` sin fichero draft separado. Además, el modelo incorpora un proyector de visión (`mmproj-BF16.gguf`, 0,9 GiB) para entrada de imagen y vídeo. Las cuantizaciones `UD-*` siguen la asignación dinámica por tensor de Unsloth Dynamic 3.0, con tipos por tensor documentados en `tensor_types.tsv`; las `RCO-*` siguen la asignación GSQ-RCO de ISTA-DASLab, documentadas en `rco_types.tsv`, y son más experimentales.

## Capacidades

- Generación de texto y razonamiento: el modelo "piensa antes de responder" por defecto, según la model card.
- Entrada multimodal: imagen y vídeo a través del proyector de visión incluido.
- Decodificación autoespeculativa mediante la cabeza MTP integrada en el GGUF principal.
- Modo sin censura: reducción de rechazos de 98/100 a 23/100 respecto a Swift 1.5.
- Cuantizaciones de alta fidelidad: UD-Q8_K_XL con KLD medio de 0,0068 y 98,8 % de coincidencia top-1 frente a BF16.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: con cuantizaciones desde 8,2 GiB (RCO-IQ2_XS) hasta 29,3 GiB (UD-Q8_K_XL), el modelo puede ejecutarse en tarjetas consumer con suficiente VRAM, usando llama.cpp con `-ngl 99` para descargar todas las capas en GPU.
- Análisis de imágenes y vídeo en local: el proyector `mmproj-BF16.gguf` permite pasar entradas visuales a `llama-server` mediante `--mmproj`, adecuado para tareas de descripción, extracción de información o moderación visual sin depender de APIs externas.
- Inferencia acelerada con decodificación especulativa: activando `--spec-type draft-mtp` se aprovecha la cabeza MTP incluida en el GGUF para generar tokens candidatos y validarlos, reduciendo la latencia en comparación con la decodificación autoregresiva pura.
- Investigación sobre alineación y censura: la variante abliterated con 23/100 rechazos y KL de 0,0884 frente a Swift 1.5 permite estudiar el comportamiento de modelos sin censura manteniendo una divergencia controlada respecto al original.
- Evaluación comparativa de esquemas de cuantización: los ficheros `UD-*` y `RCO-*` con métricas de KLD y top-1 publicadas en `kld_results.csv` permiten reproducir y comparar asignaciones por tensor en cargas de trabajo reales.
- Prototipado de asistentes con razonamiento en estaciones de trabajo: el modo de pensamiento previo a la respuesta y el contexto de 32.768 tokens usado en los ejemplos lo hacen apto para tareas de análisis multi-turno en entornos con GPU única.
- Fine-tuning y destilación sobre el modelo base: al existir BF16 (50,9 GiB) y variantes de alta fidelidad, se puede usar como profesor o base para ajustes posteriores en pipelines de investigación.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de calidad de cuantización frente al BF16 de origen, medidas sobre wikitext-2 (36 × 8192 tokens, caché KV en f16, llama.cpp `94659b076`):

| Cuantizacion | Tamano | KLD medio | Coincidencia top-1 |
|---|---|---|---|
| BF16 | 50,9 GiB | — | — |
| UD-Q8_K_XL | 29,3 GiB | 0,0068 | 98,8 % |
| UD-Q6_K_XL | 23,6 GiB | 0,0138 | 98,2 % |
| UD-Q5_K_M | 18,4 GiB | 0,0238 | 96,8 % |
| UD-Q5_K_S | 17,4 GiB | 0,0279 | 96,4 % |
| UD-Q4_K_XL | 16,4 GiB | 0,0369 | 95,6 % |
| UD-Q4_K_S | 14,3 GiB | 0,0575 | 94,0 % |
| UD-IQ4_XS | 13,3 GiB | 0,0691 | 92,9 % |
| UD-Q3_K_XL | 12,2 GiB | 0,0789 | 91,7 % |
| RCO-IQ3_S | 11,3 GiB | 0,1084 | 89,5 % |
| UD-IQ3_S | 11,2 GiB | 0,1074 | 89,9 % |
| UD-IQ3_XXS | 10,2 GiB | 0,1353 | 87,8 % |
| RCO-IQ3_XXS | 9,7 GiB | 0,1774 | 86,4 % |
| UD-Q2_K_XL | 9,2 GiB | 0,1902 | 85,1 % |
| RCO-IQ2_S | 8,9 GiB | 0,2349 | 83,8 % |
| RCO-IQ2_XS | 8,2 GiB | 0,3018 | 81,2 % |

Estas cifras son relativas a este BF16 y a este corpus, por lo que solo permiten ordenar los ficheros entre sí y no son comparables con métricas de otros repositorios ni con el KL de 0,0884 del proceso de abliteration, que se mide frente a Swift 1.5. La model card indica que en las cuantizaciones UD la calidad sigue al tamaño del fichero sin excepciones: por encima de UD-Q5_K_M cada GiB aporta poco, y por debajo cada GiB ahorrado cuesta aproximadamente el doble.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 8,2 GiB (RCO-IQ2_XS) hasta 29,3 GiB (UD-Q8_K_XL); el BF16 completo requiere 50,9 GiB. Añadir 0,9 GiB si se usa el proyector de visión.
- GPU recomendadas: no se especifican en la información disponible. Para el BF16 se necesita una GPU de 80 GB (A100/H100) o varias; las cuantizaciones Q4-Q5 caben en tarjetas de 24 GB.
- GPU consumer: sí, en función de la cuantización. UD-Q4_K_S (14,3 GiB) y UD-IQ4_XS (13,3 GiB) caben en GPUs de 16-24 GB; RCO-IQ2_XS (8,2 GiB) cabe en tarjetas de 12 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `-ngl`, `--mmproj` y `--spec-type draft-mtp`. Para GPUs Blackwell existe una variante NVFP4 para vLLM/SGLang. No se mencionan Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP está pensada para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF (este) | 27B | no disponible | swift-open-license-1.0 | GGUF, NVFP4 | Variante sin censura con visión y MTP; 23/100 rechazos |
| Swift 1.5 Qwen3.8-27B (ukisai) | 27B | no disponible | swift-open-license-1.0 | safetensors (presumible) | Modelo original con censura; 98/100 rechazos |
| Qwen3.8-27B (Qwen) | 27B | no disponible | no disponible | no disponible | Modelo base de la familia |
| ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP | 27B | no disponible | no disponible | safetensors | Versión sin cuantizar del que derivan estos GGUF |

No se dispone de datos de benchmarks estándar que permitan comparar el rendimiento de estos modelos entre sí.

## Limitaciones y advertencias

- Modelo sin censura: la reducción de rechazos a 23/100 implica que puede generar contenido que los modelos alineados rechazarían; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede producir información incorrecta con apariencia de veracidad.
- Idiomas soportados no documentados: no se especifica la cobertura multilingüe, por lo que el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada: los ejemplos usan 32.768 tokens, pero no se confirma el máximo oficial.
- Licencia swift-open-license-1.0: es una licencia personalizada; deben revisarse sus términos antes de cualquier uso comercial. La model card enlaza el texto en el repositorio de UkisAI.
- Cuantizaciones RCO experimentales: los ficheros RCO omiten el refinamiento GSQ y, en los tres tamaños más pequeños, se alejan más del BF16 que los UD de tamaño comparable.
- Dato de parámetros engañoso: los 460.730.096 parámetros del safetensors no reflejan el tamaño real del modelo de 27B; conviene no usarlos para estimar requisitos.
- Dependencia de compilaciones específicas de llama.cpp: `--spec-type draft-mtp` requiere una build con soporte MTP para `qwen35`.
- Repositorio de gran tamaño (284,8 GB): la descarga completa es costosa; conviene seleccionar solo la cuantización necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF
- Modelo base sin cuantizar: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP
- Modelo Swift 1.5 Qwen3.8-27B de UkisAI: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante NVFP4 para vLLM/SGLang: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4
- Licencia swift-open-license-1.0: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Paper referenciado (arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arxiv:2605.00649): https://arxiv.org/abs/2605.00649
- Paper referenciado (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
