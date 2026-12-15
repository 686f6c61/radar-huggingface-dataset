# mradermacher/gemma-4-31B-it-sycophancy-edit-i1-GGUF

## Resumen

`mradermacher/gemma-4-31B-it-sycophancy-edit-i1-GGUF` es una colección de cuantizaciones GGUF con calibración imatrix (formato i1) del modelo `DennisDD/gemma-4-31B-it-sycophancy-edit`, una edición de pesos de Gemma 4 31B en su variante instruct. El trabajo original aplica técnicas de edición de pesos y abliteración (etiquetadas como sycophancy, abliteration, heretic y weight-editing) para modificar el comportamiento conversacional del modelo base, presumiblemente reduciendo la adulación o complacencia excesiva en las respuestas. mradermacher se limita a producir las cuantizaciones, no el modelo editado.

El modelo cuenta con 30.697.345.596 parámetros según los metadatos del Hub y se distribuye bajo licencia Apache 2.0, con enlace a la licencia de Gemma 4 de Google. La model card indica que se trata de un modelo con capacidades de visión, cuyos ficheros mmproj se alojan en el repositorio estático hermano. El repositorio ocupa 334,8 GB en total y ofrece cuantizaciones desde IQ1_S (7,3 GB) hasta Q6_K (25,3 GB), lo que permite desplegarlo en hardware muy diverso.

La relevancia actual reside en que combina un modelo de 31B con capacidades multimodales y una edición de comportamiento específica (mitigación de sycophancy) en formatos GGUF listos para llama.cpp, Ollama o servidores compatibles, algo útil para quienes necesitan inferencia local de un modelo grande con un sesgo conversacional ajustado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 31B; detalles de la arquitectura no figuran en la información proporcionada) |
| Parámetros totales | 30.697.345.596 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también fichero imatrix para generar cuantizaciones propias; existen cuantizaciones estáticas en repositorio aparte |
| Idiomas soportados | inglés (etiqueta `language: en` en la model card) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato transformers/HF |
| Tamaño del repositorio | 334,8 GB |
| Modelo base | DennisDD/gemma-4-31B-it-sycophancy-edit |
| Descargas | 2664 |
| Librería | transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Gemma 4 31B en la documentación proporcionada. Los metadatos indican que se trata de un modelo de 30.697.345.596 parámetros, con capacidades de visión (la model card menciona ficheros mmproj) y etiquetas de `conversational` y `endpoints_compatible`.

El rasgo diferencial de esta variante es la edición de pesos aplicada por el autor original (`DennisDD`): las etiquetas `sycophancy`, `abliteration`, `heretic` y `weight-editing` sugieren una intervención sobre los pesos para reducir la tendencia del modelo a adular o complacer al usuario (sycophancy), probablemente mediante técnicas de abliteración o edición direccional de representaciones. No se especifican en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovación técnica concreta del método de edición.

Las cuantizaciones i1 de mradermacher se generan con calibración imatrix (fichero `gemma-4-31B-it-sycophancy-edit.imatrix.gguf`, 0,1 GB), lo que mejora la calidad de las cuantizaciones de baja precisión respecto a las estáticas. La model card incluye una tabla de cuantizaciones ordenadas por tamaño con notas de calidad y recomendaciones (por ejemplo, IQ3_S "beats Q3_K*", Q4_K_M "fast, recommended").

## Capacidades

- Generación de texto conversacional en inglés, con ajuste específico para reducir la sycophancy (adulación) respecto al modelo base.
- Capacidades multimodales de visión: la model card indica explícitamente "This is a vision model", con ficheros mmproj en el repositorio estático.
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código o modo thinking.

## Casos de uso

- Asistente conversacional local con sesgo reducido: el modelo está editado para mitigar la adulación, por lo que resulta adecuado en escenarios donde el usuario necesita retroalimentación honesta y no complaciente, como revisiones de código o evaluación de ideas, ejecutándose en local vía llama.cpp u Ollama con cuantizaciones Q4_K_M (18,8 GB).
- Análisis de imágenes en local: al ser un modelo con visión, puede emplearse para descripción de imágenes, extracción de información de capturas o documentos escaneados, usando los ficheros mmproj del repositorio estático junto con una cuantización GGUF.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (8,8-16,7 GB) permiten ejecutar un modelo de 31B en GPUs de consumo de 12-24 GB de VRAM, con la contrapartida de pérdida de calidad.
- Evaluación comparativa de ediciones de comportamiento: investigadores que estudian sycophancy pueden comparar esta variante editada frente al Gemma 4 31B original usando la misma cuantización y pipeline de inferencia.
- Chatbot de atención al usuario en inglés: la ventana conversacional y la edición anti-adulación ayudan a mantener respuestas más objetivas en conversaciones multi-turno, aunque no se dispone de datos de contexto máximo.
- Integración en servidores compatibles con endpoints: la etiqueta `endpoints_compatible` facilita su uso tras APIs tipo OpenAI en infraestructura propia, con cuantizaciones Q5_K_M (21,9 GB) o Q6_K (25,3 GB) para mayor fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): IQ1_S ~7,3 GB; IQ2_M ~11,0 GB; IQ3_S ~13,9 GB; IQ4_XS ~16,8 GB; Q4_K_M ~18,8 GB; Q5_K_M ~21,9 GB; Q6_K ~25,3 GB. Añadir margen para el contexto KV cache y, en su caso, los ficheros mmproj de visión.
- GPU recomendadas: para cuantizaciones Q5/Q6, GPUs de 24-32 GB (RTX 3090/4090, A6000, A100 40 GB); para Q4_K_M, RTX 4090 (24 GB) o A100 40 GB; para cuantizaciones IQ2/IQ3, GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, etc.) con calidad reducida.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 12 GB solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI, pero no se documenta en la información disponible para estas cuantizaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-31B-it-sycophancy-edit-i1-GGUF | 30,7B | no disponible | Apache 2.0 | GGUF i1 (imatrix) en HF | Edición anti-sycophancy, visión |
| DennisDD/gemma-4-31B-it-sycophancy-edit | 30,7B | no disponible | Apache 2.0 | Pesos HF/transformers | Modelo base de esta cuantización |
| mradermacher/gemma-4-31B-it-sycophancy-edit-GGUF | 30,7B | no disponible | Apache 2.0 | GGUF estáticos en HF | Cuantizaciones estáticas y mmproj de visión |
| Gemma 4 31B-it (original) | ~31B | no disponible | Licencia Gemma 4 | Pesos HF | Modelo sin edición de comportamiento; no se dispone de datos comparativos de rendimiento |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estas variantes entre sí.

## Limitaciones y advertencias

- La edición de pesos (abliteration/weight-editing) puede degradar capacidades generales del modelo; no hay benchmarks publicados que cuantifiquen el impacto.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño; no se documenta mitigación específica.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada en la información disponible.
- Licencia: Apache 2.0 en el repositorio de cuantizaciones, pero con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de uso comercial de Gemma 4 antes de producción.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, Q2_K_S) tienen calidad muy reducida según las propias notas del autor ("for the desperate", "very low quality").
- El repositorio ocupa 334,8 GB; descargar todas las cuantizaciones no es práctico, conviene seleccionar una sola.
- Para usar la visión es necesario descargar los ficheros mmproj del repositorio estático, no incluidos en este repositorio i1.
- Fecha de creación del repositorio (2026-12-12) y datos de descargas (2664) indican un modelo reciente con poca validación comunitaria (0 likes).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-31B-it-sycophancy-edit-i1-GGUF
- Modelo base: https://huggingface.co/DennisDD/gemma-4-31B-it-sycophancy-edit
- Cuantizaciones estáticas y mmproj: https://huggingface.co/mradermacher/gemma-4-31B-it-sycophancy-edit-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#gemma-4-31B-it-sycophancy-edit-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
