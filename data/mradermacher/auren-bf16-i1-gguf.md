# mradermacher/Auren-BF16-i1-GGUF

## Resumen

Auren-BF16-i1-GGUF es la versión cuantizada en formato GGUF del modelo Auren-BF16, publicado por el usuario mradermacher a partir del modelo base Zapdev-Labs/Auren-BF16. Se trata de un modelo de tipo mixture-of-experts (MoE) con aproximadamente 26.070 millones de parámetros totales, orientado a tareas de revisión de seguridad (security-review) y conversación, según las etiquetas de la model card. La cuantización emplea el método imatrix (importance matrix) de llama.cpp, que genera archivos GGUF optimizados para inferencia local con distintos niveles de precisión.

El modelo está etiquetado con los identificadores inkling-2 e inkling2_loop, lo que sugiere una arquitectura de bucle iterativo o razonamiento multi-paso, aunque la model card no detalla su funcionamiento interno. Su relevancia radica en que permite ejecutar un modelo MoE de 26.000 millones de parámetros en hardware de consumo mediante cuantizaciones de 2 a 6 bits, manteniendo la licencia Apache 2.0 del modelo original.

La información disponible es limitada: la model card se centra en el proceso de cuantización y no incluye detalles sobre entrenamiento, benchmarks ni capacidades específicas más allá de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), segun etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (~26,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix (i1); cuantizaciones disponibles listadas en la model card: Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ2_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en BF16 |
| Tamano del repositorio | 131,5 GB |
| Pipeline | no disponible |
| Descargas / likes | 0 descargas, 1 like |

## Arquitectura y entrenamiento

La arquitectura es de tipo mixture-of-experts según las etiquetas del repositorio, con 26.070.385.152 parámetros totales. Las etiquetas inkling-2 e inkling2_loop apuntan a un diseño con mecanismos de bucle o iteración, posiblemente orientado a razonamiento multi-paso, aunque no se proporciona documentación técnica que lo confirme. El modelo base se distribuye en BF16 y esta versión concreta es una cuantización imatrix generada con llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones técnicas específicas más allá de la propia cuantización imatrix, que utiliza una matriz de importancia calculada sobre un corpus de calibración para preservar mejor la calidad en cuantizaciones de baja precisión.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta conversational).
- Revisión de seguridad (etiqueta security-review), posiblemente orientada a análisis de código o contenido.
- Razonamiento iterativo o en bucle, sugerido por las etiquetas inkling-2 e inkling2_loop (sin documentación detallada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; las etiquetas de bucle sugieren capacidad de iteración.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Capacidades especiales (modo thinking, visión, audio): la model card menciona que el modelo base es un "vision model" y que los archivos mmproj, si existen, están en el repositorio estático; no se confirma el soporte de visión en esta cuantización concreta.

## Casos de uso

- Revisión de seguridad de código en pipelines de CI/CD: el modelo puede analizar diffs o fragmentos de código en busca de vulnerabilidades, aprovechando su etiqueta security-review y su capacidad conversacional para explicar hallazgos.
- Asistente de análisis de seguridad en entornos locales: al ejecutarse en GGUF con llama.cpp, permite auditar código sensible sin enviar datos a servicios externos, lo que es relevante para equipos con requisitos de privacidad.
- Chat técnico especializado en inglés: su etiqueta conversational y su ventana de contexto (no documentada) permiten mantener conversaciones multi-turno sobre temas de seguridad y desarrollo.
- Generación de informes de revisión: el modelo puede redactar resúmenes estructurados de hallazgos de seguridad a partir de entradas de código o logs.
- Prototipado de agentes con razonamiento iterativo: las etiquetas inkling2_loop sugieren que el modelo puede encadenar pasos de análisis, útil para tareas que requieren refinar una respuesta en varias iteraciones.
- Evaluación comparativa de cuantizaciones: este repositorio sirve como referencia para medir el impacto de la cuantización imatrix en un MoE de 26.000 millones de parámetros antes de desplegarlo en producción.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en GPUs de gama alta para consumo o en CPU con suficiente RAM, facilitando pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Con 26.070 millones de parámetros, una cuantización Q4_K_M ocuparía aproximadamente 14-16 GB de pesos, más overhead de contexto y KV cache; Q5_K_M rondaría 17-19 GB; Q6_K aproximadamente 20-22 GB; las cuantizaciones de 2-3 bits podrían situarse entre 8 y 12 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados en la model card.
- GPU recomendadas: para cuantizaciones de 4-5 bits, GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) o superiores; para 6 bits, A100 40 GB o H100. Para cuantizaciones de 2-3 bits, GPUs de 12-16 GB podrían ser suficientes.
- Cabe en GPU de consumo: sí, en cuantizaciones bajas y medias en GPUs de 16-24 GB; las cuantizaciones altas requieren GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (si se añade el modelo al catálogo), y servidores compatibles con la API de OpenAI mediante endpoints_compatible (etiqueta del repositorio). vLLM y TGI no son compatibles directamente con GGUF sin conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|
| Auren-BF16-i1-GGUF (este) | ~26,1 mil millones (MoE) | no disponible | Apache 2.0 | GGUF (imatrix) | Orientado a security-review y conversación |
| Mixtral 8x7B | ~46,7 mil millones (MoE) | 32.000 tokens | Apache 2.0 | safetensors, GGUF | Referencia MoE de código abierto; más parámetros |
| Qwen2.5-32B | ~32,5 mil millones (denso) | 128.000 tokens | Apache 2.0 | safetensors, GGUF | Modelo denso comparable en tamaño; contexto amplio |
| DeepSeek-Coder-V2-Lite | ~15,7 mil millones (MoE) | 128.000 tokens | MIT | safetensors, GGUF | MoE más pequeño orientado a código |

La comparativa se basa en modelos conocidos de categoría similar; no se dispone de datos de rendimiento de Auren para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: no evaluado en la información proporcionada; como todo modelo generativo, existe riesgo, especialmente en tareas de seguridad donde los falsos positivos y negativos tienen impacto.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada, lo que dificulta planificar despliegues con entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft, pero conviene verificar la licencia del modelo base Zapdev-Labs/Auren-BF16, que es la misma según los metadatos.
- Caveats para producción: el repositorio tiene 0 descargas y 1 like, lo que indica que es una publicación reciente y sin validación comunitaria; no hay benchmarks ni documentación de entrenamiento. La cuantización imatrix requiere archivos de calibración y su calidad depende de ellos. Además, el modelo se etiqueta como vision model pero los archivos mmproj están en otro repositorio, por lo que el soporte multimodal en esta cuantización no está garantizado.
- El tamaño del repositorio (131,5 GB) incluye múltiples cuantizaciones; descargar solo el archivo deseado es esencial para evitar consumo innecesario de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Auren-BF16-i1-GGUF
- Modelo base: https://huggingface.co/Zapdev-Labs/Auren-BF16
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Auren-BF16-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Auren-BF16-i1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
