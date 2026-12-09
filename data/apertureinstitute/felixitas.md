# ApertureInstitute/felixitas

## Resumen

Felixitas es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por ApertureInstitute, publicado en Hugging Face bajo licencia Apache 2.0 y con acceso restringido (gated). Con 18.543.997.568 parámetros totales según los pesos en safetensors, está orientado a tareas de generación de texto, programación y uso como agente, e incluye variantes cuantizadas en GGUF compatibles con llama.cpp. El modelo se distribuye también en formato compatible con endpoints y emplea cuantización con imatrix.

La propuesta del modelo combina la etiqueta "uncensored" con capacidades de coding y agent, lo que lo sitúa en la categoría de modelos afinados para instrucciones sin los filtros de rechazo habituales de los asistentes comerciales. El repositorio ocupa 88,7 GB, un tamaño coherente con pesos en precisión alta más las variantes GGUF incluidas. El idioma declarado es únicamente inglés.

La información pública disponible es escasa: no se detallan la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks. Esta ficha recoge lo que puede verificarse a partir de los metadatos del repositorio e indica explícitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y atención no disponibles |
| Parametros totales | 18.543.997.568 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye variantes con imatrix); niveles concretos no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se presenta como MoE, tal y como indican las etiquetas del repositorio, con 18.543.997.568 parámetros totales confirmados por los safetensors. No se ha publicado información sobre el número de expertos, la proporción de parámetros activos por token, la dimensión oculta, el número de capas ni el mecanismo de atención empleado. Tampoco se detalla si incorpora innovaciones como decodificación especulativa o atención lineal.

Respecto al entrenamiento, no hay datos públicos sobre el volumen de tokens, la composición del dataset, el uso de RLHF o DPO, ni la estrategia de alineación. La etiqueta "uncensored" sugiere un ajuste orientado a reducir rechazos, pero no se especifica la metodología. La presencia de cuantizaciones con imatrix indica que se ha generado una matriz de importancia para optimizar la cuantización GGUF, un proceso habitual en la comunidad llama.cpp para preservar calidad en bits bajos.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat multi-turno.
- Programación y asistencia de código, según la etiqueta "coding".
- Uso como agente y razonamiento multi-paso, según la etiqueta "agent".
- Compatibilidad con tool calling y function calling: la etiqueta "endpoints_compatible" sugiere integración con APIs de inferencia tipo endpoints, aunque no se detalla el esquema exacto.
- Ejecución local mediante llama.cpp y formatos GGUF.
- Modo sin censura ("uncensored"): menor probabilidad de rechazos en peticiones sensibles, sin garantías documentadas.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se ha documentado soporte de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistencia de programación en local: el modelo puede ejecutarse con llama.cpp y variantes GGUF en estaciones de trabajo, generando y explicando código sin depender de APIs externas, lo que encaja con la etiqueta "coding".
- Agentes autónomos de automatización: su etiqueta "agent" y la compatibilidad con endpoints permiten integrarlo en bucles de razonamiento multi-paso para tareas como consulta de APIs, extracción de datos o ejecución de flujos con tool calling.
- Procesamiento por lotes de texto en inglés: generación de resúmenes, reescritura o clasificación de documentos en pipelines offline, aprovechando la licencia Apache 2.0 para uso comercial.
- Prototipado de asistentes conversacionales sin filtros: útil en investigación sobre seguridad, evaluación de sesgos o estudio de comportamiento de modelos "uncensored" en entornos controlados.
- Despliegue en infraestructura propia: al distribuirse en safetensors y GGUF, puede servirse con vLLM, TGI o llama.cpp según el hardware, evitando la dependencia de proveedores cloud.
- Fine-tuning posterior: la licencia permisiva y el formato safetensors facilitan el ajuste fino sobre dominios específicos (legal, técnico, atención al cliente) sin restricciones de uso comercial.
- Evaluación comparativa de MoE: como modelo de 18,5 mil millones de parámetros totales, sirve como referencia en estudios sobre eficiencia de arquitecturas MoE frente a modelos densos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 37 GB solo para pesos (18,5 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; se recomienda 48 GB o más.
- Cuantización GGUF de 8 bits: en torno a 18-20 GB de VRAM; encaja en GPUs de 24 GB como RTX 3090 o RTX 4090.
- Cuantización GGUF de 4 bits: aproximadamente 9-11 GB; viable en RTX 4070 Ti, RTX 4080 o GPUs de 12-16 GB, con posible offload parcial a CPU.
- GPUs recomendadas para producción: A100 40/80 GB, H100, L40S o múltiples RTX 4090 para tensor parallelism.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4-8 bits, especialmente con llama.cpp y offload de capas a CPU si la VRAM es limitada.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors en servidores; endpoints compatibles según la etiqueta del repositorio.
- Latencia y throughput: no disponibles; dependerán del número de parámetros activos, que no se ha publicado, y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ApertureInstitute/felixitas | 18,54 B (MoE) | no disponible | Apache 2.0 | Acceso gated, solo inglés, uncensored |
| Mixtral 8x7B (Mistral AI) | 46,7 B (MoE, 12,9 B activos) | 32k | Apache 2.0 | Referencia MoE abierta, multilingüe |
| Qwen2.5-14B (Alibaba) | 14,7 B (denso) | 128k | Apache 2.0 | Multilingüe, amplio contexto |
| DeepSeek-Coder-V2-Lite | 15,7 B (MoE, 2,4 B activos) | 128k | DeepSeek License | Especializado en código |

La comparación es orientativa: no hay datos de rendimiento de felixitas que permitan contrastar calidad. Frente a Mixtral 8x7B, felixitas tiene menos parámetros totales pero se desconoce cuántos activa; frente a Qwen2.5-14B, la ventaja potencial de MoE es el coste de inferencia, aunque el contexto declarado no está documentado. La licencia Apache 2.0 es más permisiva que la de DeepSeek-Coder-V2.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Contexto desconocido: sin longitud de contexto publicada, no es posible planificar cargas de documentos largos con garantías.
- Etiqueta "uncensored": implica menor filtrado de contenido sensible; requiere moderación propia en producción y revisión legal según el caso de uso.
- Riesgo de alucinación: sin benchmarks ni model card detallada, no hay evidencia sobre fiabilidad factual; deben aplicarse verificaciones en flujos críticos.
- Sesgos: no se ha documentado el dataset ni el proceso de alineación, por lo que no puede evaluarse el sesgo de forma rigurosa.
- Madurez del proyecto: 14 descargas y 1 like en el momento de la consulta; ecosistema y soporte comunitario muy limitados.
- Compatibilidad de tool calling: la etiqueta "endpoints_compatible" no especifica el esquema exacto; conviene validar el formato de llamadas antes de integrarlo en agentes.
- Sin garantías del autor: al ser un modelo reciente y poco documentado, el soporte ante fallos o comportamientos inesperados es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/ApertureInstitute/felixitas
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos asociados al modelo.
