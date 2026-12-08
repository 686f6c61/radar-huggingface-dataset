# mradermacher/Inkling-2-Mini-crosscurrent-i1-GGUF

## Resumen

Inkling-2-Mini-crosscurrent-i1-GGUF es una cuantización en formato GGUF del modelo Inkling-2-Mini-crosscurrent, publicada por el usuario mradermacher mediante su pipeline habitual de cuantización con imatrix. El modelo base, alojado por el usuario Lambent, cuenta con 26.070.385.152 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos de aproximadamente 26 mil millones de parámetros.

La relevancia de esta publicación radica en que permite ejecutar un modelo de ese tamaño en hardware de consumo mediante cuantizaciones de 1 a 6 bits (desde IQ1_S hasta Q6_K), algo imposible con los pesos originales en precisión completa. El repositorio ocupa 39,9 GB e incluye un conjunto amplio de variantes de cuantización, incluyendo las familias IQ (importancia ponderada) que ofrecen mejor relación calidad/tamaño en bitrates bajos.

No obstante, la información disponible sobre el modelo base es muy limitada: no se especifican arquitectura, contexto, licencia, idiomas ni datos de entrenamiento en la información proporcionada. Esta ficha documenta lo que se puede verificar y marca explícitamente como "no disponible" todo aquello que no consta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 26.070.385.152 (26,07 mil millones) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base usa safetensors |
| Tamaño del repositorio | 39,9 GB |
| Pipeline | no disponible (etiqueta conversational en el repo) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Inkling-2-Mini-crosscurrent en los datos proporcionados. El recuento de parámetros (26,07 mil millones) es el único dato estructural verificable, extraído de los pesos en safetensors. No consta si se trata de un transformer denso, un modelo MoE, híbrido o de otra familia, ni se conocen detalles sobre número de capas, dimensión oculta, cabezas de atención o mecanismo de atención.

Respecto al entrenamiento, no hay información disponible sobre volumen de tokens, composición del dataset, fases de alineación (RLHF, DPO, etc.) ni innovaciones técnicas. Lo único documentado es el proceso de cuantización: mradermacher ha generado cuantizaciones ponderadas con imatrix (importancia calculada a partir de un corpus) a partir del modelo original, lo que típicamente mejora la calidad en bitrates bajos frente a cuantizaciones estándar. La model card indica `convert_type: hf` y `output_tensor_quantised: 1`, lo que confirma la conversión desde formato Hugging Face a GGUF.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational`, lo que sugiere un ajuste orientado a diálogo, aunque no se detallan las capacidades concretas.
- Razonamiento y código: no disponible (no hay información que lo confirme ni lo descarte).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las variantes Q4_K_M e IQ4_XS permiten ejecutar un modelo de 26 mil millones de parámetros en GPUs con 16-24 GB de VRAM, útil para prototipado de asistentes conversacionales sin depender de la nube.
- Experimentación con cuantizaciones de baja precisión: la disponibilidad de variantes desde IQ1_S hasta Q6_K permite estudiar la degradación de calidad frente al tamaño, un caso de uso típico en investigación sobre compresión de modelos.
- Evaluación comparativa de cuantizaciones: investigadores pueden medir la diferencia entre cuantizaciones imatrix y estándar sobre el mismo modelo base para caracterizar el impacto del bitrate en tareas concretas.
- Servicio de chat autoalojado: con la etiqueta `conversational`, el modelo puede desplegarse en llama.cpp u Ollama para asistentes de uso interno donde la privacidad de los datos sea requisito.
- Fine-tuning posterior sobre GGUF: aunque el formato GGUF no es el ideal para entrenamiento, las variantes de mayor precisión (Q6_K) pueden servir como referencia para destilación o evaluación de adaptadores.
- Integración en pipelines de CI/CD para pruebas de regresión de modelos: al ser un artefacto versionado y reproducible, permite fijar una versión concreta de cuantización en pruebas automatizadas de calidad de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,07 mil millones de parámetros, una cuantización Q4_K_M ocupa aproximadamente 15-16 GB, IQ4_XS algo menos (en torno a 14 GB), Q5_K_M alrededor de 18 GB y Q6_K en torno a 20-21 GB. Las variantes IQ1_S e IQ2_XXS pueden situarse por debajo de 10 GB, con degradación de calidad esperable.
- GPU recomendadas: para Q4_K_M o superiores, una RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes; para Q6_K conviene una GPU de 24 GB con margen para el contexto. En entornos profesionales, A100 40 GB o H100 permiten cargar el modelo en precisión mayor y con contexto amplio.
- ¿Cabe en GPU de consumo? Sí: las cuantizaciones de 4 bits caben en GPUs de 16 GB (RTX 4060 Ti, RTX 4080) y las de 5-6 bits en GPUs de 24 GB. Las variantes de 2-3 bits pueden ejecutarse incluso en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no cargan GGUF de forma nativa generalizada, por lo que para esos motores habría que usar los pesos originales en safetensors.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base para establecer una comparativa rigurosa con alternativas de la misma categoría (arquitectura, contexto, licencia y rendimiento son desconocidos). Se indica "no disponible".

## Limitaciones y advertencias

- Licencia desconocida: no se especifica la licencia del modelo base ni de la cuantización, por lo que no se puede confirmar el uso comercial. Es imprescindible verificar la licencia del modelo original antes de cualquier despliegue en producción.
- Idiomas no declarados: no consta qué idiomas soporta el modelo, lo que impide garantizar calidad en castellano u otras lenguas.
- Contexto desconocido: sin datos sobre la ventana de contexto, no se puede planificar su uso en tareas de contexto largo.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks ni model card detallada, no hay evidencia sobre su fiabilidad factual.
- Cuantizaciones agresivas: las variantes IQ1_S, IQ1_M e IQ2_XXS pueden degradar notablemente la coherencia y la calidad del razonamiento; para uso en producción se recomienda Q4_K_M o superior.
- Sesgos: no disponible (no hay información sobre el dataset de entrenamiento).
- Procedencia del modelo base: el repositorio original pertenece a un usuario (Lambent) sin documentación pública en la información proporcionada; conviene auditar el modelo base antes de confiar en él.
- Sin adopción verificable: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/mradermacher/Inkling-2-Mini-crosscurrent-i1-GGUF
- Modelo base: https://huggingface.co/Lambent/Inkling-2-Mini-crosscurrent
