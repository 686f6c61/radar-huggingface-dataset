# mradermacher/DisasterSAGE-7B-GGUF

## Resumen

DisasterSAGE-7B-GGUF es una cuantización estática del modelo base DisasterSAGE-7B, publicada por el usuario mradermacher bajo su pipeline habitual de conversión a formato GGUF. El modelo original lo desarrolla el usuario Ireliya y, por el nombre y la temática, apunta a un ajuste fino orientado a conversación y asistencia en escenarios de gestión de desastres, aunque la model card del repositorio cuantizado no aporta detalles sobre el dataset de entrenamiento ni sobre el proceso de ajuste.

El interés de esta publicación es fundamentalmente práctico: ofrece el modelo de 7.615.616.512 parámetros en múltiples niveles de cuantización GGUF (desde Q2_K hasta F16, incluyendo IQ4_XS), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp u Ollama. Al tratarse de una conversión mecánica del modelo original, no incorpora cambios en los pesos más allá de la reducción de precisión.

La información pública disponible es muy limitada: no se especifica licencia, idiomas soportados, pipeline ni resultados de evaluación. Cualquier decisión de uso en producción debería contrastarse con la model card del modelo base antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, no confirmado) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base DisasterSAGE-7B en la documentación proporcionada. El recuento de parámetros (7.615.616.512) es coherente con un transformer decoder-only de escala 7B con un vocabulario amplio, pero no se confirma en la model card. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Respecto al proceso de cuantización, los metadatos del repositorio indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma una conversión desde pesos Hugging Face con cuantización por tensor de salida. Se ofrecen tanto cuantizaciones K-quant clásicas como una variante IQ4_XS de la familia i-quant, orientada a mantener calidad con menor huella de memoria.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere despliegue vía Inference Endpoints o APIs compatibles con el formato GGUF.
- Ejecución local mediante llama.cpp y derivados (Ollama, LM Studio, koboldcpp).
- Capacidades específicas de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistencia conversacional en gestión de emergencias: el nombre del modelo sugiere un ajuste orientado a este dominio; podría emplearse para responder consultas de protocolos de actuación, aunque sin benchmarks ni model card detallada no es posible validar su fiabilidad en este ámbito crítico.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en CPU con llama.cpp, útil para entornos de campo o prototipado rápido.
- Chatbot local de demostración: al ser un GGUF de 7B, encaja en portátiles con 8-16 GB de RAM para pruebas de concepto conversacionales.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que facilita estudios internos sobre el impacto de la cuantización en la calidad de las respuestas.
- Integración en pipelines de inferencia compatibles con endpoints: la etiqueta `endpoints_compatible` permite servirlo tras una API HTTP para aplicaciones cliente ligeras.
- Filtrado y triaje de mensajes en sistemas de alerta temprana: como componente de un pipeline mayor, podría clasificar o resumir comunicaciones entrantes, siempre con supervisión humana dada la ausencia de métricas publicadas.
- Base para fine-tuning adicional: al derivar de un modelo de 7B en formato HF original, puede servir como punto de partida para ajustes específicos del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: F16 requiere aproximadamente 15,2 GB; Q8_0 en torno a 8,1 GB; Q4_K_M alrededor de 4,7 GB; IQ4_XS cerca de 4,3 GB; Q2_K en torno a 3,0 GB (estimaciones basadas en el recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: para F16, una RTX 4090 (24 GB) o A100/H100; para Q8_0, RTX 3090/4090 o A10G; para Q4_K_M e inferiores, GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones de 8 bits o inferiores; incluso Q2_K podría ejecutarse en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa generalizada.
- Latencia y throughput: no disponibles; dependerán de la cuantización, el hardware y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DisasterSAGE-7B-GGUF | 7,62 B | no disponible | no disponible | GGUF | Cuantización estática de un fine-tune de dominio |
| Mistral-7B-Instruct (GGUF) | 7,24 B | 32k | Apache 2.0 | GGUF | Referencia habitual para 7B conversacional |
| Llama-3.1-8B-Instruct (GGUF) | 8,03 B | 128k | Llama 3.1 Community | GGUF | Mayor contexto y ecosistema maduro |
| Qwen2.5-7B-Instruct (GGUF) | 7,62 B | 128k | Apache 2.0 | GGUF | Multilingüe y con benchmarks publicados |

La comparación se ofrece como referencia de categoría; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card detallada en el repositorio cuantizado: no hay información sobre dataset, alineación ni evaluación.
- Licencia no especificada: no es posible confirmar si se permite uso comercial; debe consultarse el repositorio del modelo base (Ireliya/DisasterSAGE-7B).
- Riesgo elevado de alucinación en un modelo de 7B sin benchmarks publicados, especialmente crítico si se usa en contextos de emergencias.
- Idiomas soportados desconocidos; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto desconocida; no apto para tareas que requieran ventanas largas sin verificación previa.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- El repositorio registra 0 descargas en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No debe emplearse como sistema de decisión autónomo en gestión de desastres sin supervisión humana y validación específica.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/DisasterSAGE-7B-GGUF
- Modelo base: https://huggingface.co/Ireliya/DisasterSAGE-7B
