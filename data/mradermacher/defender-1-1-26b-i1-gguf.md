# mradermacher/defender-1.1-26b-i1-GGUF

## Resumen

`mradermacher/defender-1.1-26b-i1-GGUF` es un conjunto de cuantizaciones GGUF en formato imatrix del modelo `blackboxai-org/defender-1.1-26b`, orientado a generación de código y ciberseguridad y etiquetado para inglés en la model card. No es un modelo entrenado por mradermacher, sino una redistribución cuantizada de un modelo base de la organización blackboxai-org, con pesos de aproximadamente 26.070.385.152 parámetros según los metadatos del Hub (2,607×10¹⁰, es decir, unos 26 B).

El interés práctico del repositorio está en que ofrece variantes desde i1-IQ1_S (8,7 GB) hasta i1-Q6_K (23,6 GB), además del fichero imatrix para generar cuantizaciones propias, lo que permite desplegar un modelo de 26 B en GPUs de consumo mediante llama.cpp u Ollama. La model card indica que el modelo base es multimodal de visión, aunque los ficheros mmproj se alojan en el repositorio estático y no en este repositorio.

El modelo se publicó el 24 de diciembre de 2026 y registra 6719 descargas en el momento de la consulta. La ficha del repositorio no documenta licencia, arquitectura interna, contexto, idiomas oficiales ni resultados de benchmarks, por lo que todos esos datos figuran como no disponibles salvo donde los metadatos o la model card aportan información explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer cuantizado a GGUF; la model card no detalla la arquitectura del base) |
| Parametros totales | 26.070.385.152 (26 B, según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | inglés según la model card; resto no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base se publica en formato transformers |
| Modelo base | blackboxai-org/defender-1.1-26b |
| Tamano del repositorio | 311,6 GB (todas las cuantizaciones) |
| Tipo de cuantizacion | weighted/imatrix (generadas con imatrix, marcadas como i1) |
| Multimedia | modelo de visión; los ficheros mmproj se encuentran en el repositorio estático de mradermacher |

## Arquitectura y entrenamiento

La model card del repositorio de cuantizaciones no describe la arquitectura interna del modelo base. Los metadatos y la propia card permiten confirmar que se trata de un modelo de 26.070.385.152 parámetros (aproximadamente 26 B), con etiquetas de código y ciberseguridad, y que la cuantizadora lo identifica como modelo de visión. Los ficheros cuantizados se han generado con el método imatrix de llama.cpp (versión de cuantización 2, conversión desde formato HF), que usa un fichero `.imatrix` calculado sobre datos de calibración para mejorar la calidad de las cuantizaciones de baja precisión y las variantes IQ. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas.

Las variantes se ofrecen en tres escalones de tamaño (baja, media y alta precisión): desde 8,7 GB en i1-IQ1_S, considerada por el autor como "para desesperados", hasta 23,6 GB en i1-Q6_K, descrita como prácticamente equivalente a una Q6_K estática. El autor recomienda i1-Q4_K_S como óptima relación tamaño/velocidad/calidad (16,2 GB) e i1-Q4_K_M como rápida y recomendada (17,6 GB). Existe además un repositorio paralelo de cuantizaciones estáticas en `mradermacher/defender-1.1-26b-GGUF`, que incluye los ficheros mmproj para la parte de visión.

## Capacidades

- Generación de texto y conversación (la model card incluye la etiqueta conversational).
- Generación asistida y análisis de código (etiqueta code).
- Temáticas y aplicaciones de ciberseguridad (etiqueta cybersecurity).
- Capacidad de visión según la indicación del cuantizador, quedando la parte mmproj en el repositorio estático.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la única lengua declarada en la model card es inglés.
- Modo de razonamiento extendido o etiquetas think: no disponible.
- Otras capacidades especiales (audio, código de visión estructurado): no disponibles.

## Casos de uso

- Asistente de revisión de código en pipelines de integración continua: el modelo puede integrarse mediante llama.cpp o un servidor compatible con la API de OpenAI para comentar pull requests, detectar malas prácticas y generar sugerencias de parche, con i1-Q4_K_M como equilibrio razonable de calidad y velocidad en una GPU de 24 GB.
- Análisis de vulnerabilidades a partir de fragmentos de código: el modelo puede desplegarse en local mediante llama.cpp o Ollama y usarse para revisar funciones C/C++ o scripts, señalar entradas no validadas y proponer mitigaciones, aprovechando la etiqueta cybersecurity del base.
- Explicación de trazas y logs de seguridad: la cuantización Q4_K_S (16,2 GB) permite ejecutar el modelo en una GPU de consumo para resumir alertas SIEM, clasificar eventos y redactar informes preliminares.
- Generación de documentación técnica y comentarios de código: el modelo puede servir en un servidor de inferencia con la API OpenAI-compatible para completar docstrings y explicar funciones en inglés.
- Tutor o apoyo en aprendizaje de programación y seguridad ofensiva/defensiva: el modelo puede desplegarse en una estación de trabajo con 24 GB de VRAM, con el fichero i1-Q4_K_S para consultas interactivas y ejemplos de código.
- Evaluación de código en entornos sin red: al ser GGUF y ejecutarse con llama.cpp u Ollama, el modelo funciona completamente en local, algo útil en auditorías de seguridad donde no es posible enviar código a servicios externos.
- Análisis de capturas o documentación técnica con imágenes: si se descargan los ficheros mmproj del repositorio estático, el modelo puede procesar imágenes junto con texto para revisar interfaces o diagramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo completo: entre 9 y 12 GB en cuantizaciones muy bajas (i1-IQ1_S a i1-IQ2_M) y hasta 24-26 GB para i1-Q6_K cuando se carga en GPU; hay que añadir la memoria del contexto KV, que depende de la longitud de contexto del modelo base, dato no disponible.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede ejecutar cómodamente i1-Q4_K_S, i1-Q4_K_M e i1-Q5_K_M, y arrimarse a i1-Q6_K con contexto reducido. Para cuantizaciones bajas (i1-IQ2_M, i1-Q3_M) una GPU de 12-16 GB puede ser suficiente.
- En GPUs de consumo de 8 GB no cabe el modelo completo salvo en cuantizaciones i1-IQ1_S/i1-IQ1_M parcialmente (8,7-9,1 GB) y con muy posible offload a CPU; en tarjetas de 16 GB (RTX 4070 Ti Super, RTX 4060 Ti 16 GB) pueden cargarse cuantizaciones Q3_K_L y IQ4_XS con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API OpenAI (los tags del repositorio incluyen `endpoints_compatible`), vLLM (si se dispone del formato HF), TGI (con el modelo base en transformers).
- Latencia y throughput: no disponible; no se han publicado cifras.
- Para la parte de visión hace falta, además, descargar los ficheros mmproj del repositorio `mradermacher/defender-1.1-26b-GGUF`.

## Comparativa con modelos similares

No hay información suficiente para elaborar una comparativa fiable con alternativas concretas de tamaño o tarea equivalentes. La model card solo identifica el modelo base original.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/defender-1.1-26b-i1-GGUF | 26 B | no disponible | no disponible | GGUF en HF |
| blackboxai-org/defender-1.1-26b | 26 B | no disponible | no disponible | transformers en HF |
| mradermacher/defender-1.1-26b-GGUF | 26 B | no disponible | no disponible | GGUF estáticas en HF |
| Alternativas de ciberseguridad/código de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia del modelo base no está publicada en el repositorio de cuantizaciones; antes de cualquier uso comercial debe verificarse la licencia de `blackboxai-org/defender-1.1-26b`y la normativa aplicable a modelos de ciberseguridad.
- Las cuantizaciones de muy baja precisión (i1-IQ1_S, i1-IQ1_M, i1-Q2_K_S) tienen degradaciones severas de calidad, según las propias notas del autor; no son adecuadas para producción.
- No hay datos objetivos de evaluación de benchmarks, por lo que no se puede justificar su exactitud frente a otros modelos de su categoría.
- La model card solo declara inglés como idioma, sin datos de multilingüismo.
- Riesgo de alucinación y de respuestas plausibles pero incorrectas en código y seguridad, como en cualquier modelo de lenguajes; el uso en auditorías reales debe combinarse con herramientas deterministas (analizadores estáticos, SAST).
- Al tratarse de un modelo de visión, sin los ficheros mmproj no funciona la parte multimodal; el repositorio de cuantizaciones no los incluye en la lista principal.
- No se conocen las restricciones de uso para código malicioso, con lo que hay que establecer controles propios si se despliega para aplicaciones de seguridad ofensiva.
- El repositorio tiene 311,6 GB en total: descargar todos los cuantizados es inviable sin una planificación de almacenamiento (conviene descargar solo una variante).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/defender-1.1-26b-i1-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/defender-1.1-26b
- Cuantizaciones estáticas (con ficheros mmproj): https://huggingface.co/mradermacher/defender-1.1-26b-GGUF
- Página de descarga de cuantizaciones: https://hf.tst.eu/model#defender-1.1-26b-i1-GGUF
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
