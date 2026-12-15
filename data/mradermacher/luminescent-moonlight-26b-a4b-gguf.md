# mradermacher/Luminescent-Moonlight-26B-A4B-GGUF

## Resumen

Luminescent-Moonlight-26B-A4B-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo base Luminescent-Moonlight-26B-A4B, publicado por el usuario Sorihon y convertido por mradermacher. El identificador del modelo indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token, lo que permite una inferencia notablemente más barata que un modelo denso del mismo tamaño.

El repositorio contiene únicamente los pesos cuantizados en GGUF, pensados para su uso con motores de inferencia locales como llama.cpp, Ollama o LM Studio. El tamaño total del repositorio es de 54,3 GB, coherente con la inclusión de múltiples niveles de cuantización (desde Q2_K hasta F16) para distintos presupuestos de memoria.

La relevancia de esta publicación radica en que facilita el despliegue local de un modelo MoE de ~26B en hardware de consumo, algo inviable con los pesos originales en precisión completa. No obstante, la información disponible sobre el modelo base es mínima: no se especifican licencia, idiomas soportados, longitud de contexto ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el identificador A4B; detalles internos no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas, quantize_version 2) |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura interna del modelo base. El identificador "26B-A4B" sugiere un transformer con mezcla de expertos de ~26.000 millones de parámetros totales y ~4.000 millones activos por token, pero no se dispone de confirmación oficial en la información proporcionada. Tampoco se especifican el número de capas, la dimensión de atención, el número de expertos ni el mecanismo de enrutamiento.

No hay datos sobre el conjunto de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO. La model card únicamente indica que se trata de cuantizaciones estáticas del modelo Sorihon/Luminescent-Moonlight-26B-A4B, generadas con convert_type hf y quantize_version 2.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje de este tamaño, aunque no documentada en la información disponible.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: el repositorio incluye el tag endpoints_compatible, lo que indica que puede servirse mediante la infraestructura de endpoints de Hugging Face.

## Casos de uso

- Inferencia local en estaciones de trabajo: al ser un MoE con ~4B parámetros activos, el modelo puede ejecutarse en GPU de consumo con cuantizaciones Q4_K_M o Q5_K_M, manteniendo un coste computacional por token cercano al de un modelo de 4B.
- Despliegue en portátiles con GPU de 8-12 GB: las cuantizaciones Q2_K y Q3_K permiten cargar el modelo en memorias reducidas, a costa de pérdida de calidad.
- Servidores de bajo coste con llama.cpp: el formato GGUF es directamente compatible con llama.cpp, lo que facilita el despliegue en CPU o en GPU modestas sin necesidad de infraestructura de datacenter.
- Experimentación e investigación: útil para estudiar el comportamiento de arquitecturas MoE en entornos con recursos limitados, comparando niveles de cuantización sobre el mismo modelo base.
- Integración en aplicaciones de escritorio: motores como Ollama o LM Studio consumen GGUF de forma nativa, lo que permite incrustar el modelo en herramientas locales de productividad.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización, lo que permite medir el impacto de la compresión en calidad y latencia sobre un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño del modelo y cuantización):
  - F16: ~52 GB
  - Q8_0: ~28 GB
  - Q6_K: ~22 GB
  - Q5_K_M: ~18-19 GB
  - Q4_K_M: ~15-16 GB
  - Q3_K_M: ~12-13 GB
  - Q2_K: ~9-10 GB
- GPU recomendadas: A100 80 GB o H100 para F16/Q8_0; RTX 4090 (24 GB) para Q6_K o Q5_K_M; RTX 3090/4080 (16-24 GB) para Q4_K_M; GPUs de 12 GB para Q3_K_M.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M o inferiores en tarjetas de 16 GB o más; Q3_K_M y Q2_K en tarjetas de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; también compatible con endpoints de Hugging Face según el tag endpoints_compatible.
- Latencia y throughput estimados: no disponibles. Al tratarse de un MoE con ~4B activos, el throughput esperado es superior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables en la documentación proporcionada. Los modelos MoE de tamaño similar (por ejemplo, familias como Mixtral 8x7B o Qwen MoE) no pueden compararse con datos verificables en esta ficha, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base Sorihon/Luminescent-Moonlight-26B-A4B antes de usarlo en producción.
- Idiomas no documentados: se desconoce si el modelo tiene buen rendimiento en castellano u otros idiomas distintos del inglés.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos de evaluación que permitan cuantificarlo.
- Sesgos: no documentados.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar notablemente la calidad; se recomienda validar en la tarea concreta antes de desplegar.
- Modelo recién publicado (creado el 15 de diciembre de 2026) con 0 descargas y 0 likes: no existe validación comunitaria ni evidencia de uso en producción.
- La model card no incluye información sobre entrenamiento, datos ni alineamiento, lo que dificulta evaluar su fiabilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Luminescent-Moonlight-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Luminescent-Moonlight-26B-A4B
