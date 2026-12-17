# mradermacher/DVI-MODEL-8B-i1-GGUF

## Resumen

DVI-MODEL-8B-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo DVI-MODEL-8B, publicado por el usuario mradermacher a partir del modelo base Clobax-Creator/DVI-MODEL-8B. El modelo base es un merge de tipo SLERP (interpolación esférica de pesos) de aproximadamente 7.615 millones de parámetros, entrenado o ajustado con el dataset Clobax-Creator/Dvidata y orientado a conversación en inglés. La ficha que nos ocupa no es el modelo original, sino la versión cuantizada con la herramienta de imatrix de llama.cpp, que permite ejecutar el modelo en hardware de consumo con distintos niveles de compresión y calidad.

La relevancia de esta publicación radica en que facilita el despliegue local del modelo en equipos con VRAM limitada: ofrece cuantizaciones desde 2,0 GB (IQ1_S) hasta 6,4 GB (Q6_K), pasando por opciones intermedias como Q4_K_M (4,8 GB) o Q5_K_M (5,5 GB). El repositorio tiene un tamaño total de 89,0 GB porque incluye todas las variantes en un único espacio, pero el usuario solo necesita descargar el archivo GGUF correspondiente a su hardware. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

El modelo está etiquetado como conversacional y compatible con endpoints, lo que sugiere que puede integrarse en servidores de inferencia compatibles con la API de OpenAI. No obstante, la información pública disponible sobre el modelo base es muy escasa: no se documentan la longitud de contexto, los idiomas soportados más allá del inglés, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (merge SLERP de pesos; detalles de la arquitectura base no disponibles) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix) |
| Idiomas soportados | Inglés (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base DVI-MODEL-8B es el resultado de un merge SLERP (Spherical Linear Interpolation) de pesos, una técnica que interpola dos o más checkpoints en el espacio de parámetros para combinar capacidades. La model card del repositorio cuantizado no detalla qué modelos se fusionaron, ni el número de tokens de entrenamiento, ni si hubo fases de RLHF o DPO. El dataset asociado se denomina Clobax-Creator/Dvidata, pero no se describe su composición ni su tamaño.

La versión aquí documentada es una cuantización con imatrix (importance matrix) generada por mradermacher mediante llama.cpp. El uso de imatrix permite asignar bits de forma no uniforme según la importancia de cada peso, lo que mejora la calidad de las cuantizaciones de baja precisión (especialmente IQ2 e IQ3) frente a las cuantizaciones estáticas. El repositorio incluye también el archivo imatrix original (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`), lo que facilita su integración en servidores compatibles con la API de OpenAI.
- Ejecución local mediante llama.cpp y derivados (Ollama, LM Studio, etc.) gracias al formato GGUF.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento (thinking mode).
- No se documenta soporte multilingüe más allá del inglés.
- No se documentan capacidades específicas de código o matemáticas.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede gestionar diálogos multi-turno en un equipo de sobremesa con GPU de consumo, usando la cuantización Q4_K_M (4,8 GB) para un equilibrio razonable entre calidad y velocidad.
- Prototipado de chatbots sin conexión: al ser un GGUF ejecutable con llama.cpp, permite desarrollar y probar flujos conversacionales en entornos aislados o con requisitos de privacidad, sin depender de APIs externas.
- Integración en servidores compatibles con la API de OpenAI: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante herramientas como llama.cpp server o vLLM (con soporte GGUF) y consumirse desde clientes que esperan el esquema de OpenAI.
- Evaluación de técnicas de merge de modelos: al ser un merge SLERP, resulta útil para investigadores que quieran comparar el comportamiento de modelos fusionados frente a sus componentes originales, usando las distintas cuantizaciones para medir el impacto de la compresión.
- Despliegue en entornos con VRAM muy limitada: las cuantizaciones IQ2 e IQ3 (2,4-3,7 GB) permiten ejecutar el modelo en GPUs de 4-6 GB o incluso en CPU con RAM suficiente, a costa de una pérdida de calidad notable.
- Generación de texto en pipelines de procesamiento por lotes: con la cuantización Q5_K_M o Q6_K (5,5-6,4 GB) se obtiene una calidad cercana al modelo original para tareas de generación masiva en inglés, siempre que el contexto requerido no supere lo que el modelo base soporte (dato no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): entre 2,0 GB (IQ1_S) y 6,4 GB (Q6_K). Para Q4_K_M, aproximadamente 4,8 GB; para Q5_K_M, 5,5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5 (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). Para cuantizaciones IQ2/IQ3 basta con 4-6 GB (GTX 1650 4 GB, RTX 3050 6 GB).
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 6 GB o más para cuantizaciones Q4_K_M o superiores; las cuantizaciones IQ2/IQ3 caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y servidores GGUF compatibles con la API de OpenAI (llama.cpp server). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que habría que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles. Dependen de la GPU, la cuantización y la longitud de contexto, que no está documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DVI-MODEL-8B-i1-GGUF | ~7,6 B | No disponible | Apache 2.0 | GGUF (i1 imatrix) | Merge SLERP, solo inglés, cuantizaciones de 2,0 a 6,4 GB |
| Llama 3.1 8B Instruct | 8 B | 128 K | Llama 3.1 Community | GGUF, safetensors | Modelo ampliamente soportado, multilingüe, benchmarks públicos |
| Mistral 7B Instruct | 7,3 B | 32 K | Apache 2.0 | GGUF, safetensors | Referencia en 7B, licencia permisiva, buen soporte de herramientas |
| Qwen 2.5 7B Instruct | 7,6 B | 128 K | Apache 2.0 | GGUF, safetensors | Multilingüe, buen rendimiento en código y matemáticas |

La comparativa se basa en características públicas de modelos de tamaño similar; no se dispone de benchmarks del DVI-MODEL-8B para comparar rendimiento real.

## Limitaciones y advertencias

- Información muy escasa sobre el modelo base: no se documentan contexto, datos de entrenamiento, ni evaluación, lo que dificulta estimar su calidad real.
- Sesgos conocidos: no disponibles; al ser un merge sin documentación, no se puede evaluar qué sesgos hereda de sus componentes.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo de 8B sin benchmarks públicos, el riesgo es relevante y debe validarse en el caso de uso concreto.
- Limitaciones de idioma: solo inglés según la model card; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los modelos fusionados en el merge, que no se detallan.
- Caveats para producción: las cuantizaciones IQ1 e IQ2 tienen calidad muy degradada (la propia model card las describe como "for the desperate" o "mostly desperate"); para producción se recomienda Q4_K_M o superior. La ausencia de documentación sobre contexto y benchmarks supone un riesgo adicional.
- El repositorio ocupa 89 GB en total; descargar solo el archivo GGUF necesario para evitar consumo innecesario de disco y ancho de banda.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/DVI-MODEL-8B-i1-GGUF
- Modelo base: https://huggingface.co/Clobax-Creator/DVI-MODEL-8B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/DVI-MODEL-8B-GGUF
- Página de resumen y descargas: https://hf.tst.eu/model#DVI-MODEL-8B-i1-GGUF
- Dataset asociado: https://huggingface.co/datasets/Clobax-Creator/Dvidata
- FAQ de solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia de TheBloke sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
