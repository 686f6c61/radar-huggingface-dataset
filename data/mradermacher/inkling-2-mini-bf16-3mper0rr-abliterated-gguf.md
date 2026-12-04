# mradermacher/Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF

## Resumen

Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF es una recuantización en formato GGUF del modelo base Inkling-2-mini-BF16-3MPER0RR-Abliterated, publicada por el usuario mradermacher. Se trata de un transformer con arquitectura de bucle (looped transformer) y mezcla de expertos (MoE), con aproximadamente 26.070 millones de parámetros totales según los pesos en safetensors del repositorio. El modelo base procede del usuario 3MPER0RR y la variante "Abliterated" sugiere un ajuste orientado a eliminar restricciones de rechazo o alineamiento, aunque la model card no detalla ese proceso.

La relevancia de esta ficha radica en que ofrece los pesos en múltiples cuantizaciones estáticas (desde Q2_K hasta Q8_0) listas para usar con llama.cpp y herramientas compatibles, además de un suplemento multimodal (mmproj) que indica capacidades de visión. El repositorio ocupa 190,5 GB e incluye tanto los ficheros GGUF como los pesos originales en BF16 y float32, lo que facilita la inspección y el despliegue en distintos entornos.

La licencia es Apache 2.0, lo que permite uso comercial, y el modelo declara compatibilidad con endpoints. No obstante, la información pública es escasa: no se especifican la longitud de contexto, los idiomas soportados (más allá del inglés en los tags), los datos de entrenamiento ni resultados de benchmarks, por lo que muchos apartados de esta ficha quedan marcados como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos (MoE) |
| Parámetros totales | 26.070.385.152 (~26,07 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; además mmproj en Q8_0 y f16 |
| Idiomas soportados | inglés (según el tag `language: en`); no se detallan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado), BF16 y float32 (originales en el repo) |

## Arquitectura y entrenamiento

La arquitectura declarada combina un transformer con bucles (looped transformer) y mezcla de expertos (MoE). Un looped transformer reutiliza bloques de capas varias veces, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros; la componente MoE, por su parte, activa solo un subconjunto de expertos por token, lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamaño. No obstante, la model card no especifica el número de expertos, el número de parámetros activos ni la topología exacta del enrutamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El sufijo "Abliterated" indica que el modelo base ha sido sometido a algún tipo de ajuste para eliminar comportamientos de rechazo, pero el proceso concreto no está documentado en la información proporcionada. Esta publicación es únicamente una conversión y cuantización del checkpoint original, no un entrenamiento nuevo.

## Capacidades

- Generación de texto conversacional: los tags incluyen `conversational`, lo que indica que el modelo está orientado a diálogo multi-turno.
- Capacidades multimodales: la presencia de ficheros `mmproj` (proyección multimodal) en Q8_0 y f16 sugiere soporte de entrada de imágenes, aunque no se detalla el alcance.
- Razonamiento y código: no confirmado explícitamente en la información disponible; la model card no lista tareas específicas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el tag de idioma solo declara inglés; no se confirman otros idiomas.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Asistente conversacional local: al estar disponible en GGUF con cuantizaciones desde Q2_K (11 GB) hasta Q8_0 (27,9 GB), puede desplegarse en estaciones de trabajo con GPU de consumo para mantener conversaciones multi-turno sin depender de la nube.
- Procesamiento de documentos con imágenes: el suplemento `mmproj` permite potencialmente tareas de descripción de imágenes o extracción de información visual combinada con texto, útil en digitalización de documentos.
- Prototipado e investigación sobre arquitecturas MoE con bucles: al incluir pesos en BF16 y float32 además de GGUF, sirve para estudiar el comportamiento de un looped transformer MoE en entornos de investigación.
- Despliegue en entornos con restricciones de memoria: las variantes Q3_K_S (12,7 GB) y IQ4_XS (14,9 GB) permiten ejecutar el modelo en GPUs de 16 GB, ampliando el acceso a hardware modesto.
- Generación de texto creativo y role-play: el ajuste "Abliterated" sugiere menor tendencia al rechazo, lo que puede encajar en aplicaciones de escritura creativa o simulación de personajes, siempre con las cautelas éticas correspondientes.
- Integración en pipelines de CI/CD o herramientas de desarrollo: la compatibilidad declarada con endpoints y el formato GGUF facilitan su incorporación en servidores de inferencia como llama.cpp u Ollama para tareas de generación de texto automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~11 GB (Q2_K) hasta ~28 GB (Q8_0), pasando por ~16-18 GB (Q4_K_S / Q4_K_M) y ~24 GB (Q6_K).
- GPU recomendadas: para Q8_0 se requiere una GPU de 32 GB o superior (A100 40 GB, H100, RTX A6000); para Q4_K_M basta una RTX 4090 (24 GB) o RTX 3090; para Q2_K/Q3_K_S puede caber en una RTX 4080 (16 GB).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio también incluye pesos BF16/float32 para transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-mini-BF16-3MPER0RR-Abliterated | ~26,07 B (MoE, looped) | no disponible | Apache 2.0 | GGUF, BF16, float32 | Esta ficha |
| Modelos MoE de ~20-30 B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de alternativas directas en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría; los datos de parámetros activos, contexto y rendimiento de alternativas no están confirmados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un ajuste "Abliterated", puede presentar una menor alineación de seguridad y mayor propensión a generar contenido sensible.
- Riesgo de alucinación: no cuantificado; sin benchmarks ni evaluaciones publicadas, no es posible estimar su fiabilidad factual.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada y el único idioma declarado es el inglés; el rendimiento en castellano es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el proceso de "abliteration" pueden conllevar implicaciones éticas y legales que conviene revisar antes de producción.
- Caveats para producción: la información pública es muy escasa (sin benchmarks, sin detalles de entrenamiento, sin parámetros activos), lo que dificulta evaluar su idoneidad; además, el repositorio es una recuantización de terceros, no la publicación oficial del autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Inkling-2-mini-BF16-3MPER0RR-Abliterated-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
