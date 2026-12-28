# MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF

## Resumen

MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario MouseWurX bajo el método propio "WickTrim". El modelo base es un transformer MoE (Mixture of Experts) de 56.376.690.560 parámetros totales, de los cuales el sufijo "A3B" indica aproximadamente 3.000 millones de parámetros activos por token. El repositorio contiene múltiples archivos GGUF con cuantizaciones mixtas de precisión (mixed-precision) optimizadas con matrices de importancia (imatrix) para llama.cpp.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en hardware de consumo (GPU de 12-25 GB de VRAM), manteniendo una fidelidad al modelo original superior a las recetas estándar de cuantización de llama.cpp en los dos benchmarks internos reportados (Wikipedia y código). Incluye además una extensión de visión mediante un archivo adicional. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parámetros totales | 56.376.690.560 (≈56,4B) |
| Parámetros activos | ≈3B (según sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M (mixed-precision con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), con 56,4B parámetros totales y aproximadamente 3B activos por token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La innovación principal de esta publicación es el método de cuantización "WickTrim", que utiliza cuantización mixta de precisión guiada por matrices de importancia (imatrix) y un ajuste fino adicional aplicado a los archivos. Según la model card, cada archivo producido por WickTrim se mantiene más cerca del modelo original que la receta estándar de llama.cpp al mismo tamaño, medido como la tasa de coincidencia del siguiente token predicho. Los archivos GGUF están diseñados para ejecutarse con llama.cpp y son compatibles con endpoints de inferencia.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generación de código: los benchmarks internos evalúan la fidelidad en texto de Wikipedia y en código C/C++.
- Capacidad de visión: la model card indica que el modelo "maneja imágenes con un archivo adicional" (sección "Can it see pictures?").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados en los metadatos).
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Ejecución local en GPU de consumo: con archivos de 24-34 GB de descarga y 12-21 GB de VRAM para el modelo, es adecuado para ejecutar un MoE de 35B en tarjetas como RTX 4090 (24 GB) o RTX 3090, usando llama.cpp con descarga parcial de la tabla de embeddings (11,5 GB) a memoria RAM del sistema.
- Asistente de código en estación de trabajo: la cuantización Q4_K_M (33,7 GB de descarga, 21 GB de VRAM) mantiene un 96,2% de coincidencia de siguiente token con el modelo original en código C/C++, lo que la hace adecuada para autocompletado y generación de código en entornos locales sin conexión.
- Despliegue en servidores con GPU de 16-24 GB: las variantes IQ3_S (15 GB de VRAM) e IQ4_XS (19 GB de VRAM) permiten servir el modelo en GPUs como A10G, L4 o RTX A5000 con margen para el contexto de chat.
- Procesamiento de documentos e imágenes: la capacidad de visión mediante archivo adicional permite tareas de descripción de imágenes y extracción de información visual en pipelines locales.
- Evaluación y experimentación con cuantización: el repositorio incluye gráficas comparativas de error frente a otras recetas (Xylolabs GSQ-RCO, ISTA DASLab, Unsloth, receta de llama.cpp), lo que lo convierte en un recurso para investigar el impacto de la cuantización mixta en modelos MoE.
- Chat conversacional multi-turno: la etiqueta "conversational" y el formato GGUF compatible con llama.cpp permiten integrarlo en interfaces de chat locales (por ejemplo, mediante servidores compatibles con endpoints).

## Benchmarks y rendimiento

La model card reporta métricas internas de fidelidad al modelo original (tasa de coincidencia del siguiente token, donde 100% es copia perfecta), no benchmarks estándar como MMLU o HumanEval. Se presentan a continuación los datos disponibles:

| Archivo | Descarga | VRAM (modelo) | Wikipedia (WickTrim) | Wikipedia (llama.cpp) | Código (WickTrim) | Código (llama.cpp) |
|---|---|---|---|---|---|---|
| 24.1GB-IQ2_M | 24 GB | 12 GB | 83,3% | 75,3% | 91,6% | 88,6% |
| 25.1GB-Q2_K | 25 GB | 13 GB | 85,6% | 76,4% | 92,5% | 88,9% |
| 26.1GB-IQ3_XXS | 26 GB | 14 GB | 86,9% | 80,8% | 93,4% | 90,4% |
| 27.2GB-IQ3_S | 27 GB | 15 GB | 88,3% | 83,3% | 94,0% | 92,2% |
| 29.4GB-Q3_K_M | 29 GB | 17 GB | 90,4% | 84,6% | 95,1% | 92,8% |
| 31.1GB-IQ4_XS | 31 GB | 19 GB | 91,3% | 87,9% | 95,5% | 94,5% |
| 33.7GB-Q4_K_M | 34 GB | 21 GB | 92,1% | 88,9% | 96,2% | 94,8% |
| 37.0GB-Q5_K_M | 37 GB | 25 GB | 92,9% | 91,4% | 96,6% | 96,1% |

Los datos de error (distancia al modelo original, menor es mejor) en las gráficas de la model card muestran, por ejemplo, que en Wikipedia a 12 GB WickTrim obtiene 0,181 frente a 0,374 de la receta de llama.cpp; a 19 GB, 0,046 frente a 0,087. En código a 12 GB, WickTrim obtiene 0,201 frente a 0,325 de llama.cpp. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo modelo): entre 12 GB (IQ2_M) y 25 GB (Q5_K_M), según la tabla de la model card. La tabla indica que 11,5 GB de cada archivo corresponden a la tabla de embeddings, que puede residir en memoria RAM del sistema, reduciendo la VRAM necesaria.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o inferiores; RTX 3090 (24 GB) para Q4_K_M; GPUs de 16 GB (RTX 4080, A10G, L4) para IQ3_S o IQ3_XXS; GPUs de 12-14 GB (RTX 3060 12 GB, RTX 4070) para IQ2_M o Q2_K.
- Cabe en GPU de consumo: sí, desde 12 GB de VRAM con las cuantizaciones más agresivas (IQ2_M, Q2_K), siempre que se disponga de RAM suficiente para la tabla de embeddings.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), servidores compatibles con endpoints de inferencia; no se mencionan vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF | 56,4B totales, ≈3B activos | no disponible | Fidelidad al original: 83,3-92,9% (Wikipedia), 91,6-96,6% (código) según cuantización | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales, ≈3B activos | no disponible | Referencia (100% fidelidad) | Apache 2.0 | Hugging Face |
| Cuantizaciones de llama.cpp (receta estándar) | 56,4B totales, ≈3B activos | no disponible | 75,3-91,4% (Wikipedia), 88,6-96,1% (código) | Apache 2.0 | llama.cpp |
| Unsloth (cuantizaciones Qwen4-35B-A3B) | 56,4B totales, ≈3B activos | no disponible | Error en Wikipedia 0,034-0,189; en código 0,035-0,159 (según tamaño) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de cuantización del mismo modelo base, ya que no se dispone de información sobre modelos alternativos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser una cuantización, hereda los sesgos del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: inherente al modelo base; la cuantización agresiva (IQ2_M, Q2_K) reduce la fidelidad al original (83,3% y 85,6% en Wikipedia), lo que puede aumentar la deriva en las respuestas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en los metadatos.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; sin embargo, la model card aclara que no es una publicación oficial de Alibaba y que Alibaba no respalda esta versión.
- Caveats para producción: los archivos son cuantizaciones de terceros (MouseWurX), no oficiales de Qwen; el rendimiento real puede variar según la implementación de llama.cpp y el hardware; la tabla de embeddings de 11,5 GB requiere RAM del sistema si no se carga en VRAM; la capacidad de visión requiere un archivo adicional no detallado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Paper técnico (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Código (GitHub): https://github.com/MouseWurX/WickTrim
- Perfil del autor: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Gráfica de error en Wikipedia: https://mousewurx-wicktrim-paper.static.hf.space/graphs/qwen4-makers-wiki.svg
- Gráfica de error en código: https://mousewurx-wicktrim-paper.static.hf.space/graphs/qwen4-makers-code.svg
