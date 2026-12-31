# mradermacher/Phos-M3-14B-base-i1-GGUF

## Resumen

Phos-M3-14B-base-i1-GGUF es una colección de cuantizaciones GGUF con calibración imatrix, generada por mradermacher a partir del modelo base PharosAIFactory/Phos-M3-14B-base. El modelo original es un transformer de la familia Mistral con 13.506.073.600 parámetros, orientado a multilingüismo europeo con especial énfasis en griego moderno y griego antiguo, y entrenado mediante continued pretraining sobre un checkpoint Mistral. El repositorio ofrece versiones cuantizadas en múltiples niveles (de i1-IQ1_S a i1-Q6_K) para facilitar la inferencia en hardware con recursos limitados.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de 14B parámetros con soporte para 40 idiomas, incluyendo griego clásico (grc), latín (la) y una amplia cobertura de lenguas europeas de familias eslavas, románicas, germánicas y otras. El repositorio pesa 155,8 GB en total por incluir todas las variantes de cuantización, aunque cada archivo individual oscila entre 3,4 GB y 11,2 GB. Está publicado bajo licencia Apache 2.0 y es compatible con el ecosistema transformers y herramientas GGUF como llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral; etiqueta de la model card) |
| Parametros totales | 13.506.073.600 (~14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | 40 idiomas: en, el, grc, bg, cs, da, de, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, sk, sl, sv, be, ca, eu, gl, hy, hyw, is, la, mk, nb, nn, ru, sq, sr, tr, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); modelo original en safetensors según biblioteca transformers |

## Arquitectura y entrenamiento

El modelo base, PharosAIFactory/Phos-M3-14B-base, emplea una arquitectura transformer de la familia Mistral con 13,5 mil millones de parámetros. Según las etiquetas de la model card, el entrenamiento incluyó continued pretraining sobre un modelo Mistral con el objetivo de reforzar el multilingüismo europeo, con especial atención al griego moderno (el) y al griego antiguo (grc), además de dar cobertura a 40 idiomas. No se dispone de información detallada en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se detallan innovaciones técnicas específicas como atención lineal o decodificación especulativa.

Los archivos GGUF ofrecidos por mradermacher son cuantizaciones i1 calibradas con el método imatrix (proporcionado como archivo `Phos-M3-14B-base.imatrix.gguf` de 0,1 GB). Las cuantizaciones i1 con imatrix tienen como objetivo preservar mejor la calidad del modelo original en niveles de bits bajos, en comparación con cuantizaciones estáticas. El repositorio está separado del repositorio de cuantizaciones estáticas (Phos-M3-14B-base-GGUF). La model card indica además que se trata de un "vision model" y que los archivos mmproj (si los hubiera) estarían en el repositorio estático, aunque el repositorio base no incluye dichos archivos.

## Capacidades

- Generación de texto y finalización de secuencia en 40 idiomas europeos, con énfasis en griego moderno y griego antiguo.
- Capacidad multilingüe amplia: lenguas romances (es, fr, it, pt, ca, gl, ro), germánicas (de, nl, da, sv, nb, nn, is), eslavas (ru, uk, pl, cs, sk, sl, hr, sr, bg, mk, be), bálticas (lt, lv), urálicas (fi, et, hu), celtas (ga), así como eu, sq, mt, hy, hyw y latín clásico (la).
- Procesamiento de griego antiguo (grc) y latín (la), útil para filología clásica y humanidades digitales.
- Al ser un modelo base (no instruct), está orientado a generación autocompletada y fine-tuning posterior, no a conversación directa con seguimiento de instrucciones.
- La model card menciona compatibilidad con endpoints y su uso en el ecosistema transformers.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo thinking ni multimodalidad efectiva en este repositorio.

## Casos de uso

- Filología griega clásica: análisis y generación de texto en griego antiguo (grc) y latin (la), apoyando tareas de normalización, traducción asistida y completado de textos clásicos.
- Traducción multilingüe europea: uso como modelo base para fine-tuning en pipelines de traducción entre las 40 lenguas cubiertas, especialmente combinaciones con griego moderno.
- Atención al cliente en lenguas minoritarias: despliegue en escenarios con usuarios de gaélico (ga), maltés (mt), euskera (eu) o galés/gaélico escocés (gl), donde los modelos habituales tienen poca cobertura.
- Investigación en humanidades digitales: procesamiento por lotes de corpus históricos en griego clásico o latín, aprovechando la cuantización Q4_K_M (8,3 GB) para ejecución en una única GPU consumer.
- Prototipado de modelos europeos: servir como base para fine-tuning supervisado o DPO en idiomas europeos de bajos recursos, gracias a la licencia Apache 2.0 que permite uso comercial.
- Generación de texto local en entornos sin conexión: despliegue mediante llama.cpp u Ollama con las cuantizaciones IQ3/IQ4 para aplicaciones de escritorio o edge con GPU de 8-16 GB.
- Evaluación comparativa de cuantizaciones: el repositorio permite benchmarks directos entre niveles de cuantización (IQ1_S a Q6_K) sobre el mismo modelo base para medir el trade-off calidad/tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según archivo de cuantización):
  - i1-IQ1_S: ~3,4 GB de pesos.
  - i1-Q2_K: ~5,3 GB.
  - i1-IQ3_M/IQ3_S: ~6,2-6,4 GB.
  - i1-Q4_K_S: ~7,9 GB; i1-Q4_K_M: ~8,3 GB (recomendado por el autor de las cuantizaciones).
  - i1-Q5_K_M: ~9,7 GB.
  - i1-Q6_K: ~11,2 GB.
- GPU recomendadas: A100 40GB o H100 para máximo rendimiento en Q4_K_M/Q5_K_M; RTX 4090 (24 GB) puede ejecutar con holgura cuantizaciones Q4_K_M a Q6_K; RTX 3090 (24 GB) equivalente; RTX 4080/4070 Ti (16 GB) suficiente para Q4_K_M con contexto moderado.
- Cabe en GPU consumer: sí, desde GPUs de 8 GB (Q3_K_S/IQ3_M) hasta 12 GB (Q4_K_M con contexto corto) y 16-24 GB (Q5/Q6 con margen).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, llama-cpp-python, LM Studio, text-generation-webui; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia estructural, un modelo 14B en Q4_K_M en RTX 4090 suele quedar limitado por memoria de ancho de banda, pero no hay datos medidos para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas destacados | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|---|
| Phos-M3-14B-base (i1-GGUF) | 14B | No disponible | 40 europeos + griego clásico | Apache 2.0 | Sí, este repositorio |
| Mistral-7B-v0.1 | 7B | 8k (documentado por Mistral) | Principalmente inglés | Apache 2.0 | Sí |
| Llama-3.1-8B | 8B | 128k | Multilingüe amplio | Llama 3.1 Community | Sí |
| Qwen2.5-14B | 14B | 32k+ | Multilingüe (29 idiomas) | Apache 2.0 | Sí |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico de Phos-M3-14B-base con estos modelos en esta ficha. La principal diferencia declarada es la cobertura de griego antiguo y lenguas europeas de bajos recursos, no presente de forma equivalente en Mistral-7B ni en Llama-3.1-8B.

## Limitaciones y advertencias

- Es un modelo base (no instruct): no sigue instrucciones de forma fiable sin fine-tuning adicional; no debe esperarse comportamiento de chat.
- La model card indica que es un vision model, pero los archivos mmproj no están en este repositorio, por lo que la multimodalidad no es utilizable directamente desde aquí.
- No se han publicado benchmarks, por lo que la calidad real frente a modelos comparables no está verificada.
- Longitud de contexto no documentada; no se debe asumir un valor distinto del de la arquitectura Mistral de origen sin confirmación.
- Riesgo de alucinación inherente a los modelos base, especialmente en idiomas de bajos recursos como ga, mt, eu, gl, hy o grc.
- Las cuantizaciones por debajo de Q4 (IQ1/IQ2/Q3) degradan notablemente la calidad; el propio autor desaconseja IQ1_S/IQ1_M ("for the desperate") y marca Q2_K_S como "very low quality".
- Licencia Apache 2.0: permite uso comercial y modificación, pero se deben mantener los avisos de licencia y atribución al autor original.
- No hay información disponible sobre sesgos específicos, datos de entrenamiento o seguridad.
- El repositorio completo ocupa 155,8 GB; descargar selectivamente el archivo GGUF necesario para evitar saturar disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Phos-M3-14B-base-i1-GGUF
- Modelo base original: https://huggingface.co/PharosAIFactory/Phos-M3-14B-base
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Phos-M3-14B-base-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Phos-M3-14B-base-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
