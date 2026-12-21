# mradermacher/starlight-mini-GGUF

## Resumen

starlight-mini-GGUF es la colección de cuantizaciones en formato GGUF del modelo base Profundal/starlight-mini, publicada por el usuario mradermacher. El modelo original tiene 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), lo que lo sitúa en la categoría de modelos de tamaño medio aptos para inferencia en GPU de consumo. Esta variante GGUF está pensada para su uso con llama.cpp y ecosistemas derivados (Ollama, LM Studio, etc.), permitiendo ejecutar el modelo en hardware más modesto que el requerido por los pesos en precisión completa.

El modelo se distribuye bajo licencia Apache 2.0, está etiquetado como conversacional y solo declara soporte para inglés (`en`). El dataset de entrenamiento o ajuste indicado en los metadatos es HuggingFaceH4/ultrachat_200k, un conjunto de conversaciones multirrunda en inglés. La información pública disponible sobre la arquitectura interna, el contexto máximo o los resultados de benchmarks del modelo base es muy limitada, por lo que esta ficha se limita a los datos verificables en la model card y los metadatos del Hub.

La relevancia de esta publicación radica en que facilita el despliegue local del modelo base en múltiples niveles de cuantización (desde 3,1 GB en Q2_K hasta 15,3 GB en f16), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria según el hardware disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 7.615.616.512 (aproximadamente 7,6 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Profundal/starlight-mini en la documentación proporcionada. Los metadatos indican que el modelo está construido sobre la librería `transformers` y que los pesos originales están en formato safetensors. El tamaño de 7.615.616.512 parámetros es consistente con un transformer de aproximadamente 7,6 B de parámetros, pero no se confirma explícitamente el tipo de arquitectura (transformer denso, MoE, híbrido, etc.).

El único dato de entrenamiento disponible es que el modelo está asociado al dataset HuggingFaceH4/ultrachat_200k, un conjunto de conversaciones multirrunda en inglés utilizado habitualmente para ajuste fino supervisado (SFT) de modelos conversacionales. No se indica el número total de tokens de entrenamiento, la composición completa del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

Las cuantizaciones GGUF de esta publicación son estáticas (no ponderadas por imatrix); el autor indica que las variantes ponderadas/imatrix están disponibles en un repositorio separado (mradermacher/starlight-mini-i1-GGUF).

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos multirrunda según el dataset de ajuste (ultrachat_200k).
- Etiquetas del modelo que sugieren capacidades de código (`code`), aunque no se documentan detalles ni benchmarks que lo confirmen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Chat conversacional local en inglés: el modelo puede gestionarse mediante llama.cpp u Ollama para mantener conversaciones multirrunda en inglés, aprovechando las cuantizaciones Q4_K_M (4,8 GB) o Q5_K_M (5,5 GB) para un equilibrio razonable entre calidad y memoria en GPU de consumo.
- Asistente de código en entornos de desarrollo: la etiqueta `code` sugiere uso para autocompletado o explicación de fragmentos de código en inglés; se recomienda validar la calidad real con pruebas propias antes de integrarlo en flujos de trabajo.
- Prototipado rápido de aplicaciones conversacionales: gracias al formato GGUF y a las múltiples cuantizaciones, es adecuado para experimentar con chatbots en estaciones de trabajo sin GPU de datacenter.
- Despliegue en dispositivos con memoria limitada: la cuantización Q2_K (3,1 GB) o Q3_K_S (3,6 GB) permite ejecutar el modelo en equipos con 4-6 GB de VRAM o RAM, a costa de una calidad inferior.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantización, lo que facilita estudios internos sobre el impacto de la cuantización en la calidad de las respuestas conversacionales.
- Integración en pipelines de inferencia local con endpoints compatibles: la etiqueta `endpoints_compatible` indica que el modelo puede servirse a través de APIs compatibles con el ecosistema de Hugging Face, útil para pruebas de integración en aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: aproximadamente 3,1 GB de pesos.
  - Q3_K_S / Q3_K_M / Q3_K_L: entre 3,6 y 4,2 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: entre 4,4 y 4,8 GB.
  - Q5_K_S / Q5_K_M: entre 5,4 y 5,5 GB.
  - Q6_K: 6,4 GB.
  - Q8_0: 8,2 GB.
  - f16: 15,3 GB.
  - A estas cifras hay que añadir la memoria para el contexto KV cache, que depende de la longitud de contexto configurada (no documentada).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, las cuantizaciones Q4_K_M y Q5_K_M son aptas para GPU de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090); las variantes Q8_0 y f16 requieren GPU con 12-24 GB o más.
- Cabe en GPU de consumo: sí, al menos en las cuantizaciones Q2_K a Q6_K; las variantes Q8_0 y f16 requieren GPUs de gama alta o profesional.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base también puede servirse con transformers y, potencialmente, con vLLM o TGI si se dispone de los pesos safetensors originales (no confirmado en la información).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoría (modelos conversacionales de aproximadamente 7-8 B de parámetros en inglés). La siguiente tabla resume únicamente los datos verificables de este modelo frente a la ausencia de datos comparativos:

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Benchmarks |
|---|---|---|---|---|---|
| starlight-mini (Profundal) | 7,6 B | no disponible | Apache 2.0 | safetensors, GGUF | no disponible |
| Alternativas de ~7 B en inglés | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables concretos con datos suficientes para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar ajustado con ultrachat_200k (dataset en inglés), es previsible que herede sesgos del corpus, pero no hay análisis publicado.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, requiere validación en aplicaciones sensibles.
- Limitaciones de contexto o idioma: solo se declara soporte de inglés; la longitud de contexto no está documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no obstante, conviene revisar la licencia del modelo base Profundal/starlight-mini por si añade condiciones adicionales.
- Caveats para producción: la ausencia de benchmarks publicados y de documentación sobre arquitectura y contexto hace recomendable realizar evaluaciones propias antes de desplegar el modelo en producción. Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S/Q4_K_M como opciones rápidas y Q8_0 como mejor calidad.
- El repositorio ocupa 68,1 GB en total debido a la inclusión de todas las variantes de cuantización; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/starlight-mini-GGUF
- Modelo base: https://huggingface.co/Profundal/starlight-mini
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/starlight-mini-i1-GGUF
- Página de resumen y descargas del autor: https://hf.tst.eu/model#starlight-mini-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de ajuste: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
