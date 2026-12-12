# mradermacher/Stylus-4B-GGUF

## Resumen

Stylus-4B-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo Stylus-4B, publicada por el usuario mradermacher. El modelo base fue desarrollado por exalandru y se distribuye a través de este repositorio como una serie de ficheros cuantizados pensados para inferencia local con llama.cpp y herramientas compatibles. El pipeline declarado es conversacional, lo que orienta el uso hacia aplicaciones de diálogo.

El nombre comercial indica "4B", pero los metadatos de pesos en safetensors del repositorio reflejan 7.518.069.290 parámetros totales, una discrepancia que conviene tener en cuenta al planificar el despliegue. El repositorio ocupa 75,2 GB e incluye múltiples variantes de cuantización (desde Q2_K hasta Q8_0, además de F16 e IQ4_XS), lo que permite ajustar el consumo de memoria según el hardware disponible.

La relevancia de esta ficha es práctica: se trata de una conversión de pesos a GGUF para facilitar el despliegue en entornos con recursos limitados, sin necesidad de infraestructura de GPU dedicada. No obstante, la información pública disponible es escasa: no se detallan licencia, idiomas, arquitectura ni datos de entrenamiento, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.518.069.290 (según safetensors); el nombre del modelo indica 4B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Stylus-4B en la documentación proporcionada. Los metadatos del repositorio indican una conversión de tipo "hf" con cuantización de tensores de salida (output_tensor_quantised: 1) y versión de cuantización 2, lo que sugiere un proceso de conversión estándar mediante herramientas de cuantización tipo llama.cpp. No se especifican detalles sobre el tipo de transformer, número de capas, dimensiones ocultas, mecanismos de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Tampoco hay datos sobre el corpus de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación. La única pista sobre el propósito es la etiqueta "conversational" del repositorio, que apunta a un ajuste orientado a diálogo, pero sin confirmación en la model card.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del repositorio sugiere uso en diálogo multi-turno, aunque no se detallan capacidades específicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.

## Casos de uso

- Despliegue local de un asistente conversacional: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en equipos de consumo con llama.cpp u Ollama, útil para prototipos de chat sin conexión.
- Pruebas de integración en pipelines de CI: la variante Q2_K o Q3_K_S reduce el tamaño lo suficiente para entornos de integración con memoria limitada, permitiendo validar flujos de inferencia antes de pasar a producción.
- Evaluación comparativa de cuantizaciones: el repositorio incluye hasta doce variantes, lo que facilita medir el impacto de la cuantización en la calidad de las respuestas para un mismo modelo base.
- Investigación sobre degradación por cuantización: al disponer de F16 como referencia y de cuantizaciones agresivas (Q2_K, IQ4_XS), se puede estudiar la pérdida de calidad en tareas conversacionales.
- Chatbot embebido en aplicaciones de escritorio: el formato GGUF es compatible con bindings de llama.cpp en Python, Rust o C++, lo que permite integrar el modelo en aplicaciones nativas sin dependencias de la nube.
- Servicio de inferencia ligero con endpoints compatibles: la etiqueta "endpoints_compatible" sugiere compatibilidad con servidores de inferencia tipo OpenAI API, útil para entornos de desarrollo que requieren un backend local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Para un modelo de ~7.500 millones de parámetros, F16 requiere aproximadamente 15 GB, Q8_0 unos 8 GB, Q4_K_M unos 4,5 GB y Q2_K unos 2,5 GB (estimaciones orientativas basadas en el recuento de parámetros, no en mediciones publicadas).
- GPU recomendadas: no disponibles en la documentación. Por tamaño, una RTX 4090 (24 GB) o A100 (40/80 GB) cubren F16; una RTX 3060 (12 GB) o superior cubre Q8_0; GPUs con 6-8 GB cubren Q4_K_M.
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones Q4 y Q5, siempre que el recuento real de parámetros no supere lo indicado por el nombre.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; la etiqueta "endpoints_compatible" apunta a compatibilidad con APIs tipo OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre el modelo base Stylus-4B ni de benchmarks que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Discrepancia de tamaño: el nombre indica 4B, pero los metadatos de safetensors reflejan 7.518.069.290 parámetros; conviene verificar el recuento real antes de dimensionar hardware.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar el repositorio del modelo base (exalandru/Stylus-4B) antes de usarlo en producción.
- Idiomas no declarados: no hay garantía de calidad en castellano ni en otros idiomas distintos del que se haya usado en el ajuste.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de alineación (RLHF/DPO) no se puede evaluar su mitigación.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia conversacional; se recomienda Q4_K_M o superior para uso real.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria que respalde la calidad de la conversión.
- El contenido de la model card es mínimo y no incluye información sobre sesgos, datos de entrenamiento ni limitaciones declaradas por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Stylus-4B-GGUF
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
