# mradermacher/OmniDimen-e-31B-i1-GGUF

## Resumen

OmniDimen-e-31B-i1-GGUF es la colección de cuantizaciones GGUF del modelo OmniDimen-e-beta (31B parámetros, 30.697.345.596 pesos) publicada por mradermacher. El modelo base lo desarrolla el usuario OmniDimen y se distribuye bajo licencia MIT, con soporte declarado para chino (zh) e inglés (en). Esta ficha se centra en la versión cuantizada, pensada para ejecución local con llama.cpp y derivados.

La relevancia de esta publicación radica en que ofrece cuantizaciones con imatrix (i1) en un rango muy amplio de tipos, desde IQ1_S (7,3 GB) hasta Q6_K (25,3 GB), lo que permite desplegar un modelo de 31B en hardware de consumo con distintas concesiones de calidad. El repositorio acumula 8.562 descargas y ocupa 334,8 GB en total.

No se dispone de información detallada sobre la arquitectura interna, el contexto o los datos de entrenamiento del modelo base en la documentación proporcionada; los apartados correspondientes se completan con "no disponible" cuando no hay dato.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 30.697.345.596 (≈31B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado con imatrix) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base OmniDimen-e-beta en la documentación disponible: se desconoce si es un transformer denso, un MoE o una arquitectura híbrida, así como el número de capas, dimensiones o mecanismo de atención. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí documenta esta publicación es el proceso de cuantización: mradermacher ha generado cuantizaciones GGUF con imatrix (etiqueta "i1") a partir del modelo base en formato Hugging Face, incluyendo el fichero imatrix (0,1 GB) para que terceros puedan crear sus propias cuantizaciones. Existe además una colección paralela de cuantizaciones estáticas en mradermacher/OmniDimen-e-31B-GGUF.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como "conversational").
- Soporte multilingüe limitado a chino e inglés según los metadatos de la model card.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento en la información disponible.

## Casos de uso

- Asistente conversacional local en chino e inglés: el modelo puede desplegarse con llama.cpp u Ollama en una estación de trabajo con GPU de consumo usando cuantizaciones Q4_K_M (18,8 GB) o Q5_K_M (21,9 GB), ofreciendo respuestas conversacionales sin depender de APIs externas.
- Prototipado de aplicaciones de chat en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Evaluación comparativa de cuantizaciones: la disponibilidad de 23 tipos de cuantización permite medir el impacto de la compresión en calidad y velocidad antes de fijar una configuración de producción.
- Despliegue en servidores con VRAM limitada: las variantes IQ3_M (14,5 GB) o IQ4_XS (16,8 GB) permiten servir el modelo en GPUs de 16-24 GB con pérdida de calidad controlada.
- Investigación sobre cuantización con imatrix: el fichero imatrix incluido y el rango de variantes sirven como material de estudio para analizar el compromiso entre tamaño, perplejidad y latencia.
- Generación de texto en pipelines offline por lotes: con llama.cpp en CPU o GPU mixta, el modelo puede procesar documentos en chino e inglés sin conexión a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF, más overhead de contexto y KV cache):
  - IQ1_S: ~7,3 GB de pesos.
  - IQ2_M: ~11,0 GB.
  - IQ3_M: ~14,5 GB.
  - Q4_K_M: ~18,8 GB.
  - Q5_K_M: ~21,9 GB.
  - Q6_K: ~25,3 GB.
- GPU recomendadas: no hay datos oficiales; por tamaño de pesos, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de 24 GB (RTX 3090, RTX 4090, A10G); las variantes IQ3 encajan en GPUs de 16 GB; las variantes IQ1/IQ2 pueden ejecutarse en GPUs de 8-12 GB.
- Compatibilidad con GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M; en RTX 4080/4070 Ti (16 GB) con IQ3_M o IQ4_XS; en GPUs de 8-12 GB solo con cuantizaciones IQ1/IQ2, con calidad degradada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base también está en formato transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de información suficiente para establecer una comparativa fiable con alternativas de la misma categoría (modelos de ~30B en GGUF). Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks publicados, no puede estimarse su fiabilidad factual.
- Limitaciones de idioma: solo se declaran chino e inglés; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base debe verificarse por si añade condiciones adicionales.
- Caveats para producción: las cuantizaciones por debajo de Q3 (especialmente IQ1 e IQ2) degradan notablemente la calidad; la model card recomienda Q4_K_M como opción rápida y recomendada, y advierte de que IQ1_S es "para desesperados". No hay información sobre longitud de contexto soportada, por lo que debe validarse antes de usarlo en tareas de contexto largo.
- El repositorio tiene 0 likes y no se ha verificado su procedencia más allá de los metadatos; conviene auditar el modelo base antes de adoptarlo en producción.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/OmniDimen-e-31B-i1-GGUF
- Modelo base: https://huggingface.co/OmniDimen/OmniDimen-e-beta
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/OmniDimen-e-31B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#OmniDimen-e-31B-i1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
