# mradermacher/ngo-nepali-edge-1.7b-GGUF

## Resumen

ngo-nepali-edge-1.7b-GGUF es la distribución en formato GGUF del modelo nepalgetonline/ngo-nepali-edge-1.7b, un modelo de lenguaje de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) especializado en nepalí y en inglés, con énfasis en terminología de negocios, honoríficos y despliegue en dispositivos de borde (edge). La cuantización la realiza mradermacher, un conocido publicador de cuantizaciones GGUF, que ofrece un abanico de 12 variantes que van desde Q2_K (0,9 GB) hasta f16 (3,5 GB).

El modelo base está construido sobre la arquitectura Qwen3, según las etiquetas de la model card, y se ha afinado mediante LoRA a partir de un modelo base de la familia Qwen3. Incluye soporte declarado para MLX además de GGUF, lo que lo hace apto para despliegue tanto en llama.cpp como en entornos Apple Silicon. Su enfoque en honoríficos nepalíes y contextos empresariales lo diferencia de los modelos multilingües generalistas.

La relevancia actual reside en su orientación a inferencia en dispositivo: con cuantizaciones de 1,1-1,4 GB puede ejecutarse en teléfonos Android y hardware de borde, un nicho poco cubierto para el nepalí. La licencia Apache 2.0 facilita su uso comercial. No obstante, la información pública disponible es escasa: no hay datos de benchmarks, contexto declarado ni detalles del entrenamiento en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | nepalí (ne), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también MLX según etiquetas) |

## Arquitectura y entrenamiento

El modelo base nepalgetonline/ngo-nepali-edge-1.7b se construye sobre la arquitectura de la familia Qwen3, según las etiquetas de la model card, y se ha afinado mediante LoRA (Low-Rank Adaptation) sobre un modelo base de esa familia. Los conjuntos de datos declarados son CohereLabs/aya_dataset y Saugatkafley/Nepali-Roman-Transliteration, lo que sugiere un entrenamiento orientado a conversación multilingüe y a transliteración entre nepalí (devanagari) y romanización.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Las etiquetas indican enfoque en honoríficos nepalíes, negocios y despliegue en dispositivo (on-device, android, edge). La cuantización realizada por mradermacher es de tipo estático (quantize_version 2, output_tensor_quantised 1, convert_type hf); no hay cuantizaciones ponderadas o imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en nepalí e inglés.
- Manejo de honoríficos nepalíes, un aspecto gramatical y pragmático relevante en contextos formales y de negocios.
- Transliteración entre nepalí (devanagari) y romanización, según el dataset declarado.
- Terminología orientada a negocios y contextos empresariales.
- Inferencia en dispositivo de borde (edge, Android) gracias a las cuantizaciones pequeñas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistencia conversacional en nepalí para atención al cliente: el modelo puede gestionar diálogos multi-turno en nepalí con registro formal, empleando honoríficos adecuados, en aplicaciones móviles o web ligeras.
- Traducción y transliteración nepalí-romanización: útil para normalizar texto escrito en caracteres latinos a devanagari o viceversa en sistemas de entrada y buscadores.
- Asistentes de negocio en dispositivo: con cuantizaciones Q4_K_M (1,2 GB) puede ejecutarse en teléfonos Android para tareas de redacción de correos, resúmenes y respuestas comerciales sin conexión.
- Chatbot embebido en aplicaciones de borde: su tamaño reducido permite integrarlo en dispositivos con poca memoria (Raspberry Pi, móviles) mediante llama.cpp u Ollama.
- Procesamiento de documentos empresariales en nepalí: extracción y reformulación de textos con terminología de negocios, con la salvedad de que la longitud de contexto no está documentada.
- Prototipado rápido de aplicaciones bilingües nepalí-inglés: la licencia Apache 2.0 y el formato GGUF facilitan experimentación y despliegue sin coste de licencia.
- Filtrado y moderación de contenido en nepalí: clasificación y reescritura de textos en contextos de soporte, sujeto a validación empírica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con cuantizaciones Q3-Q5; unos 2 GB con Q8_0; unos 3,5-4 GB con f16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060); en servidor, A100/H100 no son necesarias y resultan sobredimensionadas.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más; también en CPU y en dispositivos móviles.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, así como MLX en Apple Silicon (según etiquetas); vLLM y TGI no se documentan para este formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ngo-nepali-edge-1.7b | 1,72 B | no disponible | ne, en | Apache 2.0 | GGUF, MLX |
| Qwen3-1.7B (base) | 1,7 B | no disponible | multilingüe | Apache 2.0 | safetensors, GGUF |
| Modelos nepalíes especializados de 1-2 B | no disponible | no disponible | ne | variable | variable |

La comparación con alternativas específicas para nepalí no está disponible en la información proporcionada; el modelo base Qwen3-1.7B es el referente arquitectónico más directo.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de calidad; el rendimiento real es desconocido.
- La longitud de contexto no está documentada, lo que limita la planificación de aplicaciones con documentos largos.
- Sesgos conocidos: no disponibles; al entrenarse con aya_dataset y un corpus de transliteración, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: propio de modelos de 1,7 B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Cobertura lingüística limitada a nepalí e inglés; no se garantiza calidad en otros idiomas.
- Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (aya_dataset y Nepali-Roman-Transliteration) antes de un despliegue comercial.
- No hay información sobre tool calling ni capacidades de agente, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/ngo-nepali-edge-1.7b-GGUF
- Modelo base: https://huggingface.co/nepalgetonline/ngo-nepali-edge-1.7b
- Página de descargas del cuantizador: https://hf.tst.eu/model#ngo-nepali-edge-1.7b-GGUF
- Dataset aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Nepali-Roman-Transliteration: https://huggingface.co/datasets/Saugatkafley/Nepali-Roman-Transliteration
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
