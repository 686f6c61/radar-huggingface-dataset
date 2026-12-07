# mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF

## Resumen

El modelo `gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF` es una cuantización GGUF realizada por mradermacher sobre el modelo base `yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat`. Se trata de una variante del Gemma 4 de 12B de Google, afinada mediante SFT (supervised fine-tuning) y sometida a un proceso de "abliteration" o decensurado (etiquetas heretic, uncensored, decensored, abliterated) que elimina parcialmente las restricciones de seguridad del modelo original, orientada a conversación y con soporte declarado de japonés e inglés.

El modelo resuelve el problema de disponibilidad de pesos cuantizados en formato GGUF para despliegue local eficiente, con una amplia gama de niveles de cuantización (desde IQ1_S de 3,1 GB hasta Q6_K), incluyendo cuantizaciones ponderadas con imatrix. Es relevante para quienes necesitan ejecutar un modelo de 12B en hardware de consumo con llama.cpp u Ollama, aunque su naturaleza NSFW/decensurada lo hace inadecuado para la mayoría de aplicaciones de producción convencionales.

El repositorio tiene 140,4 GB de tamaño total (por la suma de todas las variantes de cuantización), 6.823 descargas y 2 likes. El pipeline no está disponible y la licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, según modelo base) |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix/weighted) |
| Idiomas soportados | en, ja (según etiquetas del modelo base) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (cuantizaciones i1) + imatrix |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de 12B (11,9B parámetros) afinado con SFT sobre el checkpoint instructivo de Google. Posteriormente se le aplicó un proceso de "abliteration" o decensurado (etiquetas heretic, uncensored, decensored, abliterated), que típicamente consiste en la modificación selectiva de direcciones de activación para reducir el comportamiento de rechazo del modelo. El resultado es un modelo conversacional sin las salvaguardas habituales.

Esta ficha corresponde exclusivamente a la cuantización GGUF realizada por mradermacher, que emplea cuantizaciones ponderadas con fichero imatrix para mejorar la calidad en niveles bajos de bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de SFT ni si hubo fases de RLHF o DPO. La model card indica que es un modelo de visión ("This is a vision model"), por lo que los ficheros mmproj, si existen, se alojan en el repositorio estático asociado.

## Capacidades

- Generación de texto conversacional multi-turno.
- Conversación en inglés y japonés (según etiquetas del modelo base).
- Capacidad de visión declarada por el autor de la cuantización (ficheros mmproj en el repositorio estático).
- Comportamiento decensurado/abliterado: menor tasa de rechazos ante contenido sensible.
- Generación de contenido NSFW (etiqueta not-for-all-audiences).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto del proceso de abliteration comparando respuestas con el Gemma 4 original, útil para analizar qué comportamientos de rechazo se eliminan y con qué coste en capacidades.
- Generación creativa de ficción para adultos: el modelo puede producir narrativa sin las restricciones del modelo base, en entornos controlados y con las advertencias legales oportunas.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (7,5 GB) e IQ4_XS (6,7 GB) permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM mediante llama.cpp u Ollama, con buena relación calidad/tamaño.
- Procesamiento de conversaciones en japonés: para aplicaciones que requieran un chatbot en japonés con contexto conversacional, aunque la falta de datos de benchmarks impide garantizar su calidad frente a alternativas.
- Prototipado de asistentes conversacionales sin filtros: útil en entornos de test donde el comportamiento de rechazo del modelo base interfiere con la evaluación de la calidad generativa.
- Análisis de contenido multimodal: si se emplean los ficheros mmproj del repositorio estático, podría usarse para tareas de descripción de imágenes, aunque no hay documentación específica sobre su rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): IQ1_S ~3,1 GB; IQ2_M ~4,5 GB; IQ3_M ~5,8 GB; IQ4_XS ~6,7 GB; Q4_K_M ~7,5 GB; Q5_K_M ~8,5 GB (estimado); Q6_K ~10 GB (estimado).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB para cuantizaciones altas; A100/H100 solo si se requiere el modelo sin cuantizar o con contexto muy largo.
- Cabe en GPU de consumo: sí, desde cuantizaciones IQ1/IQ2 en GPUs de 6-8 GB, y Q4_K_M en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI solo con los pesos sin cuantizar del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF | 11,9B | no disponible | apache-2.0 | GGUF (este repo) |
| gemma-4-12B-it-heretic-NSFW-ja-chat (base) | 11,9B | no disponible | apache-2.0 | safetensors (repo yukiworks) |
| gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF (static) | 11,9B | no disponible | apache-2.0 | GGUF estático (repo mradermacher) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo decensurado/abliterado: no incorpora las salvaguardas del Gemma 4 original, por lo que puede generar contenido sensible, ofensivo o inapropiado sin restricciones.
- Contenido NSFW y etiqueta not-for-all-audiences: no apto para aplicaciones de producción orientadas al público general.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el proceso de abliteration puede degradar la coherencia y el razonamiento respecto al modelo base.
- Idiomas: solo inglés y japonés declarados; el castellano no está soportado oficialmente.
- Licencia: aunque se declara apache-2.0, la model card enlaza a la licencia de Gemma 4 de Google, que impone restricciones de uso comercial y de redistribución; conviene revisar los términos antes de cualquier uso comercial.
- Sin datos de benchmarks ni de contexto: no es posible garantizar su calidad ni su ventana de contexto real.
- El proceso de abliteration puede introducir sesgos y degradar la utilidad en tareas de razonamiento y código.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF
- Modelo base: https://huggingface.co/yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
