# mradermacher/gatita-z1-GGUF

## Resumen

gatita-z1-GGUF es la colección de cuantizaciones estáticas en formato GGUF del modelo gatita-z1, publicado por el usuario mradermacher a partir de los pesos originales del repositorio gatitolabs/gatita-z1. Se trata de una conversión orientada a inferencia local eficiente mediante llama.cpp y herramientas compatibles con GGUF, no de un modelo entrenado desde cero por el autor del repositorio de cuantizaciones.

El modelo base cuenta con 7.298.011.136 parámetros (aproximadamente 7.300 millones), lo que lo sitúa en la categoría de modelos de tamaño 7B, un rango habitual para despliegue en hardware de consumo y en entornos de servidor con una sola GPU. El repositorio incluye múltiples niveles de cuantización que van desde Q2_K hasta Q8_0 y F16, además de variantes IQ4_XS, lo que permite ajustar el equilibrio entre calidad y consumo de memoria.

La relevancia de esta ficha radica en que documenta una conversión reciente (diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, y con información muy limitada sobre el modelo original: no se dispone de licencia declarada, idiomas soportados ni resultados de benchmarks en la información proporcionada. Por tanto, esta ficha debe leerse como una descripción técnica de la conversión y de sus parámetros conocidos, no como una evaluación de capacidades del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.298.011.136 (aprox. 7,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas con quantize_version 2, output_tensor_quantised 1) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base gatita-z1 en la documentación proporcionada. El repositorio de cuantizaciones no incluye detalles sobre si se trata de un transformer denso, un modelo de mezcla de expertos (MoE), una arquitectura híbrida o cualquier otra variante. El recuento de parámetros (7.298.011.136) es el único dato estructural confirmado, y corresponde a los pesos en formato safetensors del modelo original.

Tampoco se documentan los datos de entrenamiento: número de tokens, composición del corpus, uso de RLHF, DPO u otras técnicas de alineación. La model card del repositorio de cuantizaciones se limita a indicar que son cuantizaciones estáticas del modelo gatitolabs/gatita-z1 y a listar los formatos generados. Cualquier afirmación sobre innovaciones técnicas (decodificación especulativa, atención lineal, etc.) sería especulativa y no se incluye.

## Capacidades

- Generación de texto conversacional: el tag "conversational" del repositorio sugiere un uso orientado a diálogo, aunque no se detallan capacidades específicas.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que el formato GGUF puede servirse mediante infraestructuras compatibles con endpoints de inferencia.
- Inferencia local: al estar en formato GGUF, es compatible con llama.cpp, Ollama y otros runners que aceptan este formato.
- Razonamiento, código, matemáticas, visión, audio, tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local en estación de trabajo: con 7,3B parámetros, las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en una GPU de consumo con 8-12 GB de VRAM, adecuado para prototipado y pruebas de conversación.
- Servicio de inferencia en CPU: las variantes Q2_K y Q3_K_S reducen el tamaño lo suficiente para ejecución en CPU con llama.cpp, útil en entornos sin GPU dedicada.
- Integración en pipelines compatibles con endpoints: el tag "endpoints_compatible" facilita su exposición mediante servidores de inferencia que aceptan GGUF, para pruebas de integración.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles distintos, lo que permite medir la degradación de calidad entre Q2_K y F16 en una misma tarea conversacional.
- Experimentación académica con modelos de 7B: útil como base para estudiar el efecto de la cuantización en tareas de diálogo, sin necesidad de infraestructura de gran escala.
- Despliegue en dispositivos con memoria limitada: IQ4_XS y Q4_K_S permiten ajustar el modelo en GPUs de 6-8 GB, a costa de cierta pérdida de fidelidad respecto a F16.
- Pruebas de conversación multi-turno: si el modelo base soporta contexto extendido (no confirmado), podría emplearse en asistentes conversacionales; sin datos de contexto, este uso queda condicionado a verificación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (7,3B parámetros, aproximada según cuantización):
  - F16: ~14,6 GB solo para pesos, más overhead de contexto y KV cache.
  - Q8_0: ~7,8 GB.
  - Q6_K: ~6,0 GB.
  - Q5_K_M: ~5,1 GB.
  - Q4_K_M: ~4,4 GB.
  - Q3_K_M: ~3,6 GB.
  - Q2_K: ~2,7 GB.
  - IQ4_XS: ~4,0 GB.
- GPU recomendadas: para F16 y Q8_0, GPU de 16-24 GB (RTX 4090, A100 40 GB, H100); para Q4_K_M y Q5_K_M, GPU de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones Q4 y Q5, en tarjetas con 8 GB o más de VRAM; las variantes Q2_K y Q3 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints de inferencia que acepten este formato. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que su uso requeriría conversión a otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base gatita-z1 (arquitectura, contexto, benchmarks, licencia) para establecer una comparativa rigurosa con alternativas de la misma categoría. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo original gatitolabs/gatita-z1 antes de cualquier despliegue en producción.
- Idiomas no declarados: se desconoce si el modelo soporta castellano u otros idiomas con calidad suficiente.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- Riesgo de alucinación: inherente a los modelos generativos de 7B; no hay datos específicos sobre su tasa de alucinación.
- Sesgos conocidos: no documentados en la información disponible.
- Contexto máximo desconocido: limita la planificación de casos de uso con conversaciones largas o documentos extensos.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la validación comunitaria y el soporte disponible.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad respecto a F16; se recomienda validar la tarea concreta antes de usar niveles bajos en producción.
- El autor del repositorio es un tercero (mradermacher) respecto al modelo original; la trazabilidad de la conversión depende de la reproducibilidad de su pipeline.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/gatita-z1-GGUF
- Modelo original: https://huggingface.co/gatitolabs/gatita-z1
