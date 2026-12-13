# mradermacher/luna-v2-GGUF

## Resumen

luna-v2-GGUF es la versión cuantizada del modelo luna-v2, publicada por el usuario mradermacher a partir de los pesos originales del modelo luna-v2 de thetemirbolatov. Se distribuye en formato GGUF, el formato de facto para inferencia eficiente en CPU y GPU de consumo mediante llama.cpp y sus derivados (Ollama, LM Studio, etc.). El modelo cuenta con 7.615.616.512 parámetros totales según los datos de safetensors, lo que lo sitúa en la categoría de modelos de aproximadamente 7.600 millones de parámetros, un tamaño habitual para despliegues en hardware de consumo.

El repositorio se limita a ofrecer los pesos cuantizados en múltiples precisiones (desde Q2_K hasta x-f16, pasando por Q3, Q4, Q5, Q6, Q8 e IQ4_XS), sin incluir información sobre arquitectura, datos de entrenamiento, licencia ni idiomas. La model card original de la que se extrae esta información es extremadamente escasa y no aporta detalles técnicos más allá de la lista de cuantizaciones disponibles.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de una conversión de pesos de un modelo del que no se dispone de documentación sustancial. El valor práctico reside en que permite ejecutar luna-v2 en entornos con recursos limitados mediante GGUF, pero cualquier evaluación de capacidades, rendimiento o idoneidad para producción queda condicionada por la ausencia de datos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); pesos originales probablemente safetensors en el repo base |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base luna-v2. Los metadatos de la conversión (quantize_version: 2, convert_type: hf, output_tensor_quantised: 1) indican únicamente que la cuantización se realizó a partir de pesos en formato Hugging Face mediante la herramienta de conversión de llama.cpp, sin aportar detalles sobre el tipo de transformer, número de capas, dimensión de atención o mecanismos de atención utilizados.

Tampoco se documenta el proceso de entrenamiento: no hay datos sobre número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación, ni innovaciones técnicas destacables. La etiqueta "conversational" sugiere que el modelo está orientado a diálogo, pero no se especifica si dispone de plantilla de chat propia ni cómo se formatean los turnos.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints, indicada por la etiqueta "endpoints_compatible".
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades especiales (modo thinking, visión, audio, etc.).
- No se documenta longitud de contexto ni capacidad de manejo de conversaciones largas.

## Casos de uso

- Prototipado local de asistentes conversacionales: al estar en formato GGUF, puede ejecutarse con llama.cpp u Ollama en un portátil o estación de trabajo para experimentar con un modelo de ~7.600 millones de parámetros sin necesidad de GPU dedicada, usando cuantizaciones Q4_K_M o Q5_K_M.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes de cuantización, lo que permite medir el impacto de la precisión (de Q2_K a x-f16) en la calidad de las respuestas y en el uso de memoria dentro de un mismo modelo.
- Despliegue en entornos con VRAM limitada: con cuantizaciones Q3 o Q4 el modelo puede caber en GPUs de consumo de 6-8 GB, lo que lo hace apto para pruebas en hardware asequible.
- Integración en aplicaciones de escritorio: mediante LM Studio o Ollama, se puede incorporar como motor de generación de texto en herramientas locales sin conexión a la nube.
- Fines educativos y de investigación sobre cuantización: sirve como caso de estudio de cómo mradermacher genera estáticamente múltiples cuantizaciones a partir de un modelo base de Hugging Face.
- Filtrado y generación de texto en pipelines offline: para tareas de procesamiento por lotes donde no se requiere baja latencia ni contexto largo, el formato GGUF facilita la ejecución en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB para Q4_K_M, 5-6 GB para Q5_K_M, 7-8 GB para Q8_0 y en torno a 15 GB para x-f16 (estimaciones basadas en el número de parámetros; no confirmadas por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 para cuantizaciones Q4-Q8; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más usando cuantizaciones Q4 o Q5; en 6 GB con Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| luna-v2-GGUF | 7.615.616.512 | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Mistral 7B Instruct | ~7.240 millones | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Llama 3.1 8B Instruct | ~8.030 millones | 131.072 tokens | Llama 3.1 Community License | safetensors, GGUF | Hugging Face, Ollama |
| Qwen2.5 7B Instruct | ~7.620 millones | 131.072 tokens | Apache 2.0 (mayoría de variantes) | safetensors, GGUF | Hugging Face, Ollama |

La comparación se ofrece a efectos de categoría (modelos densos de ~7-8 mil millones de parámetros); no se dispone de datos de rendimiento de luna-v2 que permitan una comparación cuantitativa real.

## Limitaciones y advertencias

- Ausencia total de documentación: no se conocen arquitectura, datos de entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para uso comercial o producción.
- Licencia no disponible: no se puede asumir permiso de uso comercial; es imprescindible contactar con el autor original (thetemirbolatov) antes de cualquier despliegue.
- Riesgo de alucinación: sin información sobre alineación (RLHF/DPO) ni evaluaciones, no hay garantías sobre la fiabilidad factual del modelo.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible anticipar sesgos de género, idioma, cultura o dominio.
- Contexto desconocido: se desconoce la ventana de contexto, lo que impide planificar aplicaciones con conversaciones largas o documentos extensos.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que exista una comunidad que haya validado el modelo.
- Cuantizaciones muy agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso práctico.
- Fecha de creación futura en los metadatos (2026-12-13): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/luna-v2-GGUF
- Modelo base original: https://huggingface.co/thetemirbolatov/luna-v2
- Herramienta de cuantización de llama.cpp: https://github.com/ggerganov/llama.cpp
- Perfil del autor de la cuantización: https://huggingface.co/mradermacher
