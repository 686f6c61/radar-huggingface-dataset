# mradermacher/sarashina2-8x70b-GGUF

## Resumen

sarashina2-8x70b es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por SB Intuitions, el brazo de investigación en IA de SoftBank. El modelo está diseñado principalmente para el idioma japonés, aunque también declara soporte para inglés, y forma parte de la familia Sarashina, orientada a ofrecer modelos abiertos de alta calidad para la comunidad japonesa. La variante aquí descrita es una cuantización GGUF estática del modelo original, publicada por el usuario mradermacher en Hugging Face.

El modelo base emplea una arquitectura de mezcla de expertos con 8 expertos y un tamaño nominal de 70B por bloque de parámetros, lo que da lugar a un modelo de gran tamaño total pero con activación parcial por token. Esta cuantización GGUF está pensada para facilitar el despliegue en entornos con llama.cpp y herramientas compatibles, reduciendo los requisitos de memoria respecto a los pesos originales en precisión completa.

La relevancia de esta ficha radica en que permite a desarrolladores e investigadores hispanohablantes evaluar rápidamente un modelo japonés de gran escala con licencia restrictiva y un conjunto de cuantizaciones estáticas disponibles. No obstante, la información pública sobre arquitectura detallada, entrenamiento y benchmarks es limitada, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el nombre del modelo (8 expertos); detalles no disponibles |
| Parametros totales | No disponible (el nombre indica 8x70B, interpretable como 8 expertos de 70B, pero sin confirmacion oficial) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S (y superiores segun la model card) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Other (ver LICENSE del modelo base) |
| Formato de pesos | GGUF (cuantizaciones estaticas, divididas en multiples partes) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es sbintuitions/sarashina2-8x70b, una mezcla de expertos con 8 expertos y un tamaño nominal de 70B. Sin embargo, la model card de la cuantización no detalla la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención, estrategia de enrutamiento de expertos) ni los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

La cuantización ha sido realizada por mradermacher mediante cuantizaciones estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han publicado cuantizaciones ponderadas o imatrix para este modelo en el momento de la ficha, según indica el propio autor. Los archivos GGUF están divididos en varias partes para facilitar la descarga y el uso en llama.cpp.

## Capacidades

- Generación de texto en japonés e inglés, según los idiomas declarados en la model card.
- Razonamiento y conversación multi-turno, asumiendo las capacidades típicas de un modelo de gran escala, aunque no se detallan en la información disponible.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se dispone de información sobre capacidades de visión, audio o modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües limitadas a japonés e inglés según los metadatos.

## Casos de uso

- Atención al cliente en japonés: el modelo puede gestionar conversaciones multi-turno en japonés gracias a su entrenamiento orientado a ese idioma, aunque se desconoce la longitud de contexto exacta y conviene validar el rendimiento en dominios específicos.
- Generación de contenido editorial en japonés: redacción de artículos, resúmenes y textos marketing para el mercado japonés, aprovechando el soporte nativo del idioma.
- Traducción japonés-inglés: al declarar ambos idiomas, puede emplearse en tareas de traducción, aunque sin benchmarks publicados que confirmen su calidad frente a modelos especializados.
- Asistencia en programación: si el modelo base conserva capacidades de código, podría integrarse en entornos de desarrollo para autocompletado o explicación de código, pero no hay evidencia publicada en la información disponible.
- Investigación lingüística: útil para estudiar el comportamiento de modelos MoE de gran escala en japonés, comparando cuantizaciones GGUF frente a pesos originales.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K a Q5_K permiten ejecutar el modelo en configuraciones de memoria reducidas mediante llama.cpp, aunque con degradación de calidad en las cuantizaciones más agresivas.
- Prototipado de chatbots en japonés: gracias a los archivos GGUF multi-parte, se puede desplegar localmente con llama.cpp u Ollama para pruebas de concepto sin necesidad de infraestructura de GPU de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: según los tamaños de las cuantizaciones publicadas, desde aproximadamente 171 GB (Q2_K) hasta 282 GB (Q4_K_M) y superiores para Q5_K_S. Estas cifras corresponden al tamaño de los archivos, por lo que la memoria necesaria para inferencia será similar o algo mayor.
- GPU recomendadas: para cuantizaciones Q4 o superiores se requieren múltiples GPU de datacenter (A100 80GB, H100 80GB) o configuraciones con memoria unificada. Las cuantizaciones Q2_K y Q3_K podrían caber en configuraciones de 4x A100 80GB o 2x H100 80GB, dependiendo de la longitud de contexto.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU consumer, dado el tamaño mínimo de 171 GB.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, koboldcpp). Los archivos están divididos en partes, por lo que es necesario concatenarlas antes de su uso.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sarashina2-8x70b (este) | 8x70B (MoE) | No disponible | Other | GGUF en Hugging Face |
| Modelos Sarashina anteriores (sbintuitions) | No disponible | No disponible | Other | Hugging Face |
| Otros MoE japoneses (p. ej., variantes de Swallow o Japanese Stable LM) | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La licencia es "other", lo que implica restricciones que deben consultarse en el archivo LICENSE del modelo base antes de cualquier uso comercial.
- El modelo está orientado principalmente al japonés; su rendimiento en castellano no está garantizado y probablemente sea limitado.
- No se dispone de información sobre sesgos conocidos, pero al ser un modelo entrenado principalmente con datos japoneses e ingleses, es probable que presente sesgos culturales y lingüísticos de esas regiones.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala, sin datos específicos publicados.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en producción.
- El tamaño del repositorio (3161.5 GB) y de los archivos individuales exige infraestructura de almacenamiento y memoria considerable.
- No se han publicado cuantizaciones ponderadas o imatrix, lo que puede afectar a la calidad relativa frente a otras cuantizaciones del mismo tamaño.
- La información sobre arquitectura, contexto y entrenamiento es muy limitada, lo que dificulta una evaluación rigurosa.

## Enlaces

- [Hugging Face: mradermacher/sarashina2-8x70b-GGUF](https://huggingface.co/mradermacher/sarashina2-8x70b-GGUF)
- [Modelo base: sbintuitions/sarashina2-8x70b](https://huggingface.co/sbintuitions/sarashina2-8x70b)
- [Página de resumen de cuantizaciones del autor](https://hf.tst.eu/model#sarashina2-8x70b-GGUF)
- [README de referencia para uso de GGUF (TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
