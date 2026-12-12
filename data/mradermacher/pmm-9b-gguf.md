# mradermacher/PMM-9B-GGUF

## Resumen

PMM-9B-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo PMM-9B, publicado originalmente por el usuario Shadow-Weave en Hugging Face y convertido a GGUF por mradermacher, un perfil conocido por producir versiones cuantizadas de modelos para su uso con llama.cpp y herramientas compatibles. El repositorio contiene únicamente los pesos cuantizados, no el modelo base ni documentación técnica propia, por lo que la información disponible sobre arquitectura, entrenamiento y capacidades es muy limitada.

El modelo cuenta con 9.197.093.888 parámetros totales según los datos de safetensors, lo que lo sitúa en la categoría de modelos de aproximadamente 9.000 millones de parámetros. El repositorio tiene un tamaño de 85,6 GB, coherente con un conjunto amplio de cuantizaciones que van desde Q2_K hasta F16. La etiqueta "conversational" sugiere un uso orientado a diálogo, aunque no se especifica el pipeline ni los idiomas soportados.

La relevancia de esta ficha es limitada: se trata de una conversión de cuantización, no de un modelo original con documentación técnica. No se dispone de información sobre la arquitectura del modelo base, los datos de entrenamiento, la licencia ni los resultados de benchmarks. Cualquier evaluación rigurosa requeriría consultar el repositorio del modelo original (Shadow-Weave/PMM-9B), que no forma parte de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base PMM-9B. El repositorio es una conversión de cuantización generada con herramientas de llama.cpp (los metadatos indican `convert_type: hf` y `quantize_version: 2`), lo que implica que el modelo original estaba en formato Hugging Face y fue convertido a GGUF y posteriormente cuantizado. No se especifica si se trata de un transformer denso, un modelo MoE, híbrido o de otro tipo.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de RLHF, DPO u otras optimizaciones, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta información debería consultarse en el repositorio del modelo original, que no está incluido en la documentación disponible.

## Capacidades

- Generación de texto y conversación: la etiqueta "conversational" del repositorio indica que el modelo está orientado a diálogo multi-turno, aunque no se detallan capacidades específicas.
- Razonamiento, código, matemáticas o visión: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue local en entornos con recursos limitados: al ofrecer cuantizaciones desde Q2_K hasta F16, el modelo puede ejecutarse en estaciones de trabajo con GPU de consumo mediante llama.cpp u Ollama, aunque se desconoce su calidad real en cada nivel de cuantización.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" sugiere su uso en chatbots de propósito general, pero sin benchmarks ni documentación no es posible garantizar su idoneidad para producción.
- Evaluación comparativa de cuantizaciones: el repositorio permite estudiar la degradación de calidad entre Q2_K, Q4_K_M, Q8_0 y F16 sobre un mismo modelo base de 9B, útil para investigación sobre técnicas de cuantización.
- Integración en pipelines con llama.cpp: al ser GGUF, puede cargarse en herramientas compatibles como llama.cpp, Ollama o servidores con endpoints compatibles, según indica la etiqueta `endpoints_compatible`.
- Experimentación académica: investigadores que necesiten un modelo de ~9B en formato GGUF para pruebas de inferencia local pueden usar este repositorio, siempre que verifiquen la licencia del modelo original.
- Fine-tuning posterior sobre cuantizaciones: no recomendado en general para GGUF; para ajuste fino sería necesario el modelo base en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~9,2B parámetros, las cuantizaciones Q4_K_M ocupan aproximadamente 5-6 GB, Q8_0 alrededor de 9-10 GB y F16 en torno a 18-19 GB (estimaciones basadas en el tamaño de parámetros, no en datos publicados del repositorio).
- GPU recomendadas: no disponible en la documentación. Por tamaño, una RTX 4090 (24 GB) podría ejecutar F16 con holgura y una RTX 3060 (12 GB) las cuantizaciones Q4 y Q5.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más para cuantizaciones Q4/Q5, aunque no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con endpoints (según la etiqueta `endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre el modelo base PMM-9B ni sobre alternativas comparables en la documentación proporcionada, por lo que no es posible establecer una comparativa rigurosa con otros modelos de ~9B parámetros.

## Limitaciones y advertencias

- Licencia desconocida: no se indica la licencia del modelo original ni de la conversión, lo que impide confirmar si el uso comercial está permitido. Es imprescindible consultar el repositorio Shadow-Weave/PMM-9B antes de cualquier uso en producción.
- Falta de documentación técnica: no hay información sobre arquitectura, entrenamiento, idiomas o sesgos, lo que dificulta evaluar su calidad y adecuación.
- Riesgo de alucinación: desconocido, al no haber benchmarks ni evaluaciones publicadas.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Calidad de cuantizaciones bajas: las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad en modelos de este tamaño; se recomienda Q4_K_M o superior para uso real.
- Repositorio sin descargas ni likes: el modelo no tiene tracción ni validación comunitaria en el momento de la consulta, lo que añade incertidumbre sobre su calidad.
- Fecha de creación futura: el repositorio figura creado el 2026-12-12, lo que puede indicar un error en los metadatos o una fecha programada; conviene verificar la integridad de los archivos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PMM-9B-GGUF
- Modelo base: https://huggingface.co/Shadow-Weave/PMM-9B
