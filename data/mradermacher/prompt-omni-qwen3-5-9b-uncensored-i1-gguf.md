# mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored. Se trata de un modelo de 9B parámetros (8.953.803.264 exactos) construido sobre una arquitectura derivada de la familia Qwen3.5, orientado a ingeniería de prompts y con capacidades multimodales (visión) según los tags del repositorio. El autor del modelo base lo presenta como un modelo post-entrenado mediante SFT y con un enfoque "uncensored".

La relevancia de esta ficha reside en que el repositorio de mradermacher ofrece cuantizaciones con imatrix (etiquetadas i1) en un rango muy amplio de tipos, desde IQ1_S hasta Q6_K, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo modestas hasta estaciones de trabajo. El repositorio ocupa 112 GB e incluye 24 variantes de cuantización distintas más el fichero imatrix.

El modelo está publicado bajo licencia Apache 2.0 y declara soporte para inglés y chino. Los tags mencionan integración con herramientas y servicios como moss-image, novelai-v5, anima y krea-2, así como compatibilidad con endpoints. No se dispone de información sobre la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (detalles no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (ademas de fichero imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es Prompt-Omni-Qwen3.5-9B-Uncensored, desarrollado por master-is-six, y que está construido sobre una arquitectura de la familia Qwen3.5 con aproximadamente 9B parámetros. Los tags del repositorio señalan que se trata de un modelo multimodal ("multimodal", "vision model") post-entrenado mediante SFT ("post-trained", "sft") y afinado para ingeniería de prompts ("prompt-engineering", "enhanced-reference"). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

Las cuantizaciones de este repositorio se han generado con imatrix (importancia matricial) y se etiquetan como i1, lo que según el autor suele ofrecer mejor calidad que cuantizaciones estáticas de tamaño similar. El repositorio incluye un fichero imatrix de 0,1 GB para que otros usuarios puedan generar sus propias cuantizaciones. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Capacidades multimodales de visión: el autor indica que es un modelo de visión y que los ficheros mmproj, si existen, se encuentran en el repositorio estático asociado.
- Ingeniería de prompts: los tags sugieren un entrenamiento orientado a la generación y refinamiento de prompts.
- Integración con herramientas y servicios de generación de imágenes (moss-image, novelai-v5, anima, krea-2) según los tags.
- Compatibilidad con endpoints ("endpoints_compatible").
- Modelo "uncensored": el autor indica que se ha reducido el filtrado de contenido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Generación y refinamiento de prompts para modelos de imagen: el modelo está entrenado explícitamente para ingeniería de prompts y sus tags mencionan servicios como novelai-v5, anima o krea-2, por lo que puede usarse para transformar descripciones vagas en prompts detallados y estructurados para generadores de imágenes.
- Asistencia creativa multimodal: al ser un modelo de visión, puede analizar una imagen de referencia y generar descripciones textuales o prompts derivados, útil en flujos de trabajo de diseño.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (5,8 GB) e i1-Q4_K_S (5,5 GB) permiten ejecutar el modelo en GPUs de consumo con 8 GB de VRAM mediante llama.cpp u Ollama, lo que facilita prototipado local sin infraestructura cloud.
- Experimentación en investigación sobre alineación y censura: al ser un modelo "uncensored", sirve para estudiar el comportamiento de modelos sin filtrado y comparar respuestas frente a versiones alineadas.
- Procesamiento de texto bilingüe inglés-chino: para aplicaciones que requieran generación de contenido en ambos idiomas, como localización de documentación o atención al cliente en mercados asiáticos.
- Generación de cuantizaciones propias: el fichero imatrix incluido permite a otros desarrolladores crear cuantizaciones personalizadas con sus propios criterios de importancia, útil en pipelines de optimización de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: i1-IQ1_S en torno a 3,0 GB; i1-Q2_K alrededor de 4,0 GB; i1-IQ3_M unos 4,6 GB; i1-Q4_K_M aproximadamente 5,8 GB; i1-Q5_K_M en torno a 6,5 GB (estimado a partir de los tamaños de fichero listados); i1-Q6_K no disponible en el fragmento proporcionado.
- GPU recomendadas: para cuantizaciones Q4, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente; para Q5/Q6 se recomienda RTX 4070 Ti Super de 16 GB o superior. En entornos profesionales, A100 o H100 permiten ejecutar el modelo en precisión completa junto con el proyector multimodal.
- Cabe en GPU de consumo: sí, las cuantizaciones de 3 a 6 GB caben en GPUs con 8 GB o más de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers. Para el componente de visión se requiere el fichero mmproj del repositorio estático.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored (este) | 9B | no disponible | Apache 2.0 | GGUF i1 + safetensors | Multimodal, uncensored, orientado a prompts |
| Qwen2.5-7B-Instruct | 7B | 32K (tipico en la familia) | Apache 2.0 | safetensors, GGUF | Modelo generalista de referencia, sin componente uncensored |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | Amplia adopción, tool calling nativo |
| Mistral 7B Instruct | 7B | 32K | Apache 2.0 | safetensors, GGUF | Referencia en eficiencia para 7B |

Nota: los datos de los modelos comparativos corresponden a sus especificaciones públicas habituales; no se dispone de comparaciones de rendimiento directas con este modelo.

## Limitaciones y advertencias

- El modelo es "uncensored": puede generar contenido que otros modelos rechazarían, lo que implica riesgos de seguridad y de cumplimiento en entornos productivos.
- No se han publicado benchmarks, por lo que no hay evidencia objetiva de su calidad frente a alternativas.
- La longitud de contexto no está documentada; no se debe asumir una ventana amplia sin verificación.
- Solo se declaran inglés y chino; el rendimiento en castellano no está garantizado.
- El componente de visión requiere ficheros mmproj del repositorio estático, no incluidos en este repositorio de cuantizaciones.
- Las cuantizaciones de baja precisión (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Aunque la licencia es Apache 2.0, el modelo base podría tener condiciones adicionales no reflejadas; conviene revisar el repositorio original antes de uso comercial.
- El repositorio ocupa 112 GB; descargar todas las variantes no es práctico para la mayoría de usuarios.
- Riesgo de alucinación inherente a modelos de 9B sin datos de evaluación publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
