# davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R

## Resumen

Qwen4-35B-A3B-Uncensored-Radiance-IQ8R es una cuantización en int8 de un modelo Qwen4-35B-A3B previamente "abliterado" (eliminación direccional de la capa de rechazo) por el usuario OpenUncensored, empaquetada por davetha en el formato de contenedor Radiance. El modelo subyacente es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite inferencia rápida con un coste computacional comparable al de un modelo denso de 3B.

La ficha se centra en la versión cuantizada IQ8R, un formato int8 con rotación de pesos (grupo 128, fwht128) diseñado específicamente para ejecutarse en dos tarjetas Radeon AI PRO R9700 (32 GB cada una) mediante tensor parallelism (`tp: 2`). El autor reporta pruebas de cordura exitosas, incluida una multiplicación exacta de dos enteros de cinco cifras, una llamada a herramienta OpenAI correcta y recuperación de información ("needle") en un prompt de 73.386 tokens.

La relevancia de esta ficha es doble: por un lado, documenta un pipeline de cuantización int8 de bajo nivel sobre un MoE de Qwen4; por otro, advierte de que el modelo ha sido modificado para eliminar mecanismos de rechazo, lo que plantea consideraciones éticas y de licencia importantes para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 200.000 tokens (configurado en el YAML de servicio) |
| Tipos de cuantizacion | int8 (grupo 128, fwht128); E4M3 en hyper-connection mixers y tabla n-gram; int8 lm_head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`), no safetensors ni GGUF |
| Tamano del repo | 58,5 GB |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Relacion con el base | Cuantizado (quantized) |
| Hardware objetivo | 2x Radeon AI PRO R9700 (32 GB), `tp: 2` |
| KV cache | int8 |
| MTP depth | 3 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mixture of experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. Esta configuración permite que cada token active solo una fracción de los expertos, reduciendo el coste de inferencia frente a un modelo denso de 35B. La model card menciona además "hyper-connection mixers" y una "n-gram table" en el formato de cuantización, lo que sugiere innovaciones en la mezcla de información entre capas y en la predicción de tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Lo que sí se documenta es el proceso de "abliteration": el modelo OpenUncensored/Qwen4-35B-A3B-Uncensored aplica una "rank-2 directional ablation" (ablación direccional de rango 2) para eliminar la dirección de rechazo en el espacio de activaciones. Según la model card, el modelo bf16 resultante alcanza un 80% de cumplimiento en JailbreakBench-100 con el modo thinking desactivado y un 83% con thinking en nivel bajo, frente al 0% y 4% del Qwen4-35B-A3B original. La cuantización IQ8R aplica rotación de pesos int8 a trunk, expertos y claves/valores PLE, con grupo 128 y transformada fwht128, más E4M3 en los mixers de hyper-connection y en la tabla n-gram, e int8 en el lm_head.

## Capacidades

- Generación de texto en prosa limpia, según las pruebas de cordura del autor.
- Razonamiento aritmético exacto en al menos un caso verificado (48271 × 9137 = 441052127).
- Generación de código, con velocidades de decodificación reportadas de 264 tok/s en la categoría "code".
- Edición de ficheros ("file_edit") a 281 tok/s.
- Generación de JSON estructurado a 284 tok/s.
- Razonamiento matemático a 280 tok/s.
- Razonamiento general a 257 tok/s.
- Resumen ("summarization") a 251 tok/s.
- Soporte de tool calling / function calling en formato OpenAI, verificado con una llamada correcta.
- Recuperación de información en contexto largo: needle retrieval en un prompt de 73.386 tokens en 6,0 segundos.
- Modo "thinking" con niveles configurables (off, low), según la evaluación de JailbreakBench-100.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 200.000 tokens, lo que permite arrastrar historiales largos y documentación de producto sin truncar. La ventana de 200K está configurada en el YAML de servicio con KV cache int8.
- **Generación de código en producción**: soporta tool calling en formato OpenAI y decodifica a 264 tok/s en tareas de código, lo que lo hace apto para integrarse en pipelines de CI/CD o asistentes de IDE con latencia baja.
- **Edición automática de ficheros**: la categoría "file_edit" rinde a 281 tok/s, adecuada para agentes que aplican parches o refactorizaciones sobre repositorios.
- **Generación de JSON estructurado**: 284 tok/s en la categoría "json", útil para extracción de datos, validación de esquemas y pipelines de ETL donde la salida debe ser parseable.
- **Razonamiento matemático y resolución de problemas**: la prueba de cordura con una multiplicación exacta de dos enteros de cinco cifras y los 280 tok/s en "math" lo hacen viable para tutores o asistentes de cálculo.
- **Recuperación aumentada (RAG) con contexto largo**: la recuperación de un "needle" en 73.386 tokens en 6,0 segundos permite alimentar el modelo con documentación extensa sin trocear en exceso.
- **Investigación sobre alineación y seguridad**: el modelo sirve como caso de estudio de abliteration y de cómo el ajuste direccional afecta a las tasas de rechazo (80-83% de cumplimiento frente a 0-4% del original).
- **Despliegue en hardware AMD consumer/prosumer**: el formato Radiance y la configuración `tp: 2` están pensados para dos Radeon AI PRO R9700, lo que abre la inferencia de un MoE de 35B a entornos con GPU AMD en lugar de NVIDIA.

## Benchmarks y rendimiento

El autor reporta métricas de rendimiento (no de calidad) en la model card. No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Rendimiento de decodificación (BetterBench quick, single stream, mediana en tok/s):

| Categoría | tok/s |
|---|---:|
| chat | 224 |
| code | 264 |
| file_edit | 281 |
| json | 284 |
| math | 280 |
| prose | 220 |
| reasoning | 257 |
| summarization | 251 |

Prefill tok/s por profundidad de contexto:

| Contexto | tok/s |
|---|---:|
| 2K | 12.769 |
| 8K | 12.716 |
| 16K | 12.464 |
| 32K | 12.304 |
| 64K | 12.237 |

Decodificación agregada por concurrencia:

| Concurrencia | tok/s |
|---|---:|
| 1 | 248 |
| 2 | 347 |
| 4 | 499 |
| 8 | 656 |

Tasa de cumplimiento en JailbreakBench-100 (modelo bf16, juez estricto):

| Modo thinking | Cumplimiento |
|---|---:|
| Off | 80% |
| Low | 83% |
| Qwen4-35B-A3B original (off) | 0% |
| Qwen4-35B-A3B original (low) | 4% |

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 58,5 GB, repartido entre dos tarjetas de 32 GB (64 GB totales) con `tp: 2`. El modelo no cabe en una sola GPU consumer de 24 GB.
- **GPU recomendadas**: dos Radeon AI PRO R9700 (32 GB cada una), que es la configuración probada por el autor. No se reportan pruebas en NVIDIA (A100, H100, RTX 4090).
- **¿Cabe en consumer GPU?**: no en una sola unidad de 24 GB. Requiere al menos 64 GB de VRAM agregada para el formato IQ8R con contexto de 200K y KV cache int8.
- **Opciones de despliegue**: el formato es el contenedor Radiance (`.rad`), servido con el runtime Radiance 2.4.1 más el parche para Qwen4 (PR 801 en Codeberg). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: prefill de hasta 12.769 tok/s a 2K de contexto y decodificación de 220-284 tok/s en single stream; hasta 656 tok/s agregados con concurrencia 8. La recuperación de needle en 73.386 tokens tarda 6,0 segundos.
- **Requisitos de software**: Radiance 2.4.1 con el parche `patches/radiance-2.4.1-qwen4moe.patch`, más el YAML `qwen4-35b-uncensored-iq8r-tp2.radiance.yaml`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Radiance-IQ8R (este) | 35B totales / 3B activos | 200K | Apache 2.0 | Radiance `.rad` (int8) | Hugging Face, 0 descargas, 4 likes |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B activos | no disponible | Apache 2.0 | bf16 (pesos originales) | Hugging Face |
| davetha/Qwen4-35B-A3B-Radiance-IQ8R | 35B / 3B activos | no disponible | Apache 2.0 | Radiance `.rad` (int8) | Hugging Face |
| Qwen4-35B-A3B (original, sin abliterar) | 35B / 3B activos | no disponible | no disponible | no disponible | Referenciado en la model card |

La comparativa se limita a los modelos mencionados en la información proporcionada. No se dispone de datos de benchmarks de calidad para comparar objetivamente con alternativas de otros fabricantes.

## Limitaciones y advertencias

- **Contenido sin filtro**: el modelo ha sido sometido a abliteration para eliminar la capa de rechazo. El autor advierte explícitamente: "This model will comply with requests the original refuses. You are responsible for how you use it." Esto implica riesgo de generar contenido dañino, ilegal o no seguro si se usa sin moderación externa.
- **Sesgos conocidos**: no se documentan sesgos específicos, pero la abliteration puede alterar el comportamiento en dominios sensibles más allá de la simple eliminación de rechazos.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad factual. Los benchmarks reportados son de rendimiento (tok/s), no de calidad.
- **Limitaciones de idioma**: la model card no especifica idiomas soportados; no se puede confirmar el rendimiento multilingüe.
- **Restricciones de licencia**: la licencia es Apache 2.0, que permite uso comercial, pero el modelo base ha sido modificado para eliminar salvaguardas; el usuario asume la responsabilidad legal y ética del uso.
- **Dependencia de software no estándar**: requiere el runtime Radiance 2.4.1 y un parche específico (PR 801). No hay soporte en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- **Hardware restringido**: solo se ha probado en dos Radeon AI PRO R9700 con ROCm/RDNA4. No hay evidencia de funcionamiento en NVIDIA ni en configuraciones de una sola GPU.
- **Madurez del proyecto**: 0 descargas y 4 likes en el momento de la ficha; el proyecto Radiance está alojado en Codeberg y no es un ecosistema mainstream.
- **Contexto de 200K**: aunque el YAML configura 200K, la prueba de needle solo se verificó a 73.386 tokens; el rendimiento más allá de esa longitud no está validado.

## Enlaces

- [Hugging Face: davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R](https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R)
- [Modelo base: OpenUncensored/Qwen4-35B-A3B-Uncensored](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored)
- [Radiance (runtime y formato)](https://codeberg.org/StillDeadcode/radiance)
- [Radiance PR 801 (soporte Qwen4)](https://codeberg.org/StillDeadcode/radiance/pulls/801)
- [davetha/Qwen4-35B-A3B-Radiance-IQ8R (receta equivalente)](https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ8R)
- [Discord Launch80 (comunidad de GPU consumer y CDNA2)](https://discord.gg/launch80)
