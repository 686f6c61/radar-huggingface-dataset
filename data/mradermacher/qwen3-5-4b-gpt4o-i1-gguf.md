# mradermacher/Qwen3.5-4B-gpt4o-i1-GGUF

## Resumen

Qwen3.5-4B-gpt4o-i1-GGUF es una recopilación de cuantizaciones en formato GGUF, generadas con el método imatrix (i1), del modelo wesjos/Qwen3.5-4B-gpt4o, un modelo multimodal de tipo image-text-to-text de aproximadamente 4.326 millones de parámetros (4,3B) basado en la familia Qwen3.5. La cuantización la publica mradermacher, un autor habitual de versiones GGUF de modelos abiertos, y el modelo base procede de wesjos, que lo ha ajustado con un estilo conversacional orientado a asistente y salida estructurada.

El interés práctico de este repositorio es que permite ejecutar un modelo multimodal de 4,3B en hardware de consumo mediante llama.cpp y sus derivados, con un abanico muy amplio de niveles de cuantización (desde IQ1_S de 1,6 GB hasta Q6_K de 3,7 GB). El modelo base está publicado bajo licencia Apache 2.0 y declara soporte para inglés y chino, además de etiquetas de salida estructurada y modo conversacional.

Al tratarse de una cuantización y no de un modelo original, las capacidades reales dependen del modelo base wesjos/Qwen3.5-4B-gpt4o; esta ficha recoge únicamente los datos disponibles en la información proporcionada y marca como no disponible todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de la familia Qwen3.5, multimodal image-text-to-text) |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base está en formato transformers |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base wesjos/Qwen3.5-4B-gpt4o más allá de su pertenencia a la familia Qwen3.5 y de su naturaleza multimodal (pipeline image-text-to-text). Se desconoce si emplea atención estándar, atención lineal u otra variante, así como el número de capas, cabezas o dimensión oculta.

Tampoco se documentan en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Lo único que consta es que el modelo base ha sido ajustado con un estilo conversacional de asistente (etiquetas "style", "conversational", "assistant") y con soporte de salida estructurada ("structured-output"). Las cuantizaciones de este repositorio se han generado con el método imatrix (i1), que utiliza una matriz de importancia calculada sobre un corpus de calibración para reducir la pérdida de calidad en niveles de bits bajos; el archivo imatrix se incluye en el repositorio (0,1 GB).

## Capacidades

- Generación de texto conversacional con estilo de asistente.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text); los archivos mmproj, si existen, se distribuyen en el repositorio estático del autor.
- Salida estructurada (structured-output), útil para respuestas en JSON u otros formatos restringidos.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con cuantizaciones Q4_K_M (2,9 GB) o Q5_K_M (3,3 GB) el modelo cabe en GPU de consumo de 8-12 GB de VRAM y puede atender diálogos multi-turno en inglés o chino sin depender de la nube.
- Descripción y análisis de imágenes en local: al ser un modelo image-text-to-text, puede emplearse para etiquetado automático de imágenes, generación de descripciones o extracción de información de capturas y documentos escaneados, siempre que se use el archivo mmproj correspondiente del repositorio estático.
- Generación de salidas estructuradas para pipelines de datos: la etiqueta structured-output sugiere su uso para producir JSON validable en tareas de extracción de entidades o clasificación, integrándose en scripts de preprocesado.
- Prototipado rápido de aplicaciones de IA en portátiles: las cuantizaciones IQ3_S (2,3 GB) o Q4_K_S (2,7 GB) permiten ejecutar el modelo con llama.cpp u Ollama en equipos con 8 GB de RAM/VRAM, adecuado para pruebas de concepto.
- Evaluación de cuantizaciones en investigación: el repositorio incluye el archivo imatrix y una gradación muy fina de niveles (de IQ1_S a Q6_K), lo que facilita estudios comparativos de calidad frente a tamaño en modelos multimodales pequeños.
- Despliegue en entornos con restricciones de conectividad: al ser un GGUF Apache 2.0 ejecutable con llama.cpp, puede empaquetarse en entornos air-gapped para tareas de asistencia interna en inglés o chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar contexto ni caché KV): entre 1,6 GB (IQ1_S) y 3,7 GB (Q6_K); las cuantizaciones recomendadas Q4_K_M (2,9 GB) y Q5_K_M (3,3 GB) requieren aproximadamente 3-4 GB de VRAM más el espacio de contexto.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en entornos de servidor, A100 o H100 son sobredimensionadas para un modelo de 4,3B y solo tendrían sentido para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más para cuantizaciones Q4/Q5; las cuantizaciones IQ2/IQ3 pueden caber en 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio está marcado como endpoints_compatible. Para el modelo base en formato transformers se usaría la librería transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. A continuación se indica únicamente lo que consta de este modelo frente a alternativas de la misma categoría (multimodales pequeños de ~4B en GGUF), marcando como no disponible lo que no se conoce.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Qwen3.5-4B-gpt4o-i1-GGUF (este) | 4,3B | No disponible | Apache 2.0 | GGUF (i1) | No disponible |
| Modelo base wesjos/Qwen3.5-4B-gpt4o | 4,3B | No disponible | Apache 2.0 | Transformers | No disponible |
| Alternativas multimodales ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al estar ajustado con datos de estilo conversacional, puede heredar los sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinación: no cuantificado; como todo modelo de 4,3B, la probabilidad de errores factuales es mayor que en modelos de mayor tamaño, especialmente en las cuantizaciones de menor precisión (IQ1, IQ2, Q2_K).
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; no hay información sobre el resto de idiomas ni sobre la longitud de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de licencia y el archivo LICENSE del repositorio.
- Caveats para producción: las cuantizaciones por debajo de Q4 (especialmente IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad según las notas del propio autor ("for the desperate", "very low quality"); para uso en producción se recomienda Q4_K_M o superior. Los archivos mmproj para la parte de visión no están en este repositorio, sino en el repositorio estático del autor; sin ellos no funcionará la entrada de imagen. El repositorio ocupa 55,8 GB en total por incluir todas las variantes, por lo que conviene descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-4B-gpt4o-i1-GGUF
- Modelo base: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen3.5-4B-gpt4o-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Qwen3.5-4B-gpt4o-i1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
