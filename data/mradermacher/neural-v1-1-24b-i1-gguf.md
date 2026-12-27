# mradermacher/Neural-v1.1-24B-i1-GGUF

## Resumen

Neural-v1.1-24B-i1-GGUF es una cuantización en formato GGUF del modelo base Neural-v1.1-24B, publicada por el usuario mradermacher. Se trata de una conversión de un modelo conversacional de aproximadamente 23.570 millones de parámetros a múltiples niveles de cuantización GGUF generados con el método imatrix (quantization importances matrix), lo que permite ejecutar el modelo en entornos con recursos limitados usando llama.cpp y herramientas compatibles.

El repositorio proporciona un conjunto amplio de variantes de cuantización (desde IQ1_S hasta Q6_K, pasando por Q2_K, Q3_K_M, Q4_K_M, IQ4_XS, Q5_K_M y Q4_0/Q4_1, entre otras), con un tamaño total del repositorio de 19,6 GB. El modelo está pensado para uso conversacional y es compatible con la API de endpoints de Hugging Face.

La relevancia de esta ficha radica en que facilita el acceso a un modelo de ~24B cuantizado en formatos consumibles por hardware de consumo, aunque la información disponible sobre el modelo base (licencia, idiomas, benchmarks, datos de entrenamiento) es muy escasa y debe consultarse en la ficha del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix, convert_type: hf) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base Neural-v1.1-24B. Los metadatos de la model card indican que los cuantizados se han generado con "weighted/imatrix quants", es decir, cuantización guiada por matriz de importancia de pesos, lo cual mejora la fidelidad de las cuantizaciones agresivas (Q2, IQ2, IQ3) frente a la cuantización uniforme. El parámetro `convert_type: hf` indica que la conversión partió de pesos en formato Hugging Face Transformers.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineamiento (RLHF, DPO, SFT) ni innovaciones técnicas del modelo base. El campo `tags: nicoboss` sugiere una posible relación con el ecosistema de herramientas de cuantización de ese usuario, pero no se confirma en la información proporcionada.

## Capacidades

- Generación de texto en modo conversacional (tag `conversational`).
- Compatibilidad con la API de endpoints de Hugging Face (`endpoints_compatible`).
- Inferencia local mediante llama.cpp y derivados (Ollama, LM Studio, etc.) gracias al formato GGUF.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento, visión, audio ni capacidades multilingües específicas.

## Casos de uso

- Despliegue conversacional en local: usar la cuantización Q4_K_M o Q5_K_M para ejecutar un asistente conversacional en una GPU de consumo de 24 GB, aprovechando el formato GGUF y el soporte de llama.cpp.
- Prototipado rápido en entornos sin GPU de datacenter: emplear las variantes IQ2_M o Q3_K_M para probar el modelo en equipos con 8-12 GB de VRAM o incluso en CPU con llama.cpp, sacrificando calidad para evaluar el comportamiento antes de invertir en infraestructura.
- Evaluación comparativa de cuantizaciones: disponer de 24 variantes de cuantización diferentes permite medir el impacto de la compresión en la calidad de las respuestas en tareas concretas de generación de texto.
- Integración en aplicaciones de escritorio: distribuir un binario GGUF con una cuantización Q4_0 o Q4_K_S dentro de una aplicación de escritorio que requiera un modelo conversacional offline.
- Servicio de endpoints compatible con la API de Hugging Face: desplegar el modelo a través de la infraestructura de endpoints de HF que ya acepta este formato, según la etiqueta del repositorio.
- Experimentación académica con cuantización: usar estas variantes como material de estudio para investigar el efecto de la cuantización con imatrix en modelos de ~24B.
- Generación de texto en entornos aislados (air-gapped): ejecutar un modelo conversacional sin conexión a servicios externos, usando llama.cpp con las variantes Q4/Q5 para equilibrios de calidad y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño del archivo que el usuario descargue): una cuantización Q4_K_M de un modelo de 23,57B suele ocupar del orden de 13-15 GB; Q6_K alrededor de 19 GB; IQ1/IQ2 pueden situarse por debajo de 10 GB. El tamaño total del repositorio es de 19,6 GB con todas las variantes.
- GPU recomendadas: para las cuantizaciones de mayor calidad (Q5_K_M, Q6_K), una RTX 3090/4090 (24 GB) o una A6000; para las cuantizaciones intermedias (Q4_K_M, Q5_K_S), RTX 4090 o A100 40GB; para las más agresivas (IQ2/IQ3), GPUs de 8-12 GB.
- Cabe en GPU de consumo: sí, según la cuantización elegida y el tamaño de contexto. Las variantes Q3 y Q4 son las más adecuadas para GPUs de 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Los metadatos indican compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos suficientes para identificar modelos comparables fiables (mismo tamaño exacto y misma tarea) ni sus prestaciones.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la ficha del modelo base (NeuR0mancR/Neural-v1.1-24B) antes de usarlo en producción.
- Idiomas no disponibles: se desconoce qué idiomas cubre; puede degradarse en castellano u otros idiomas distintos del inglés.
- Arquitectura y contexto desconocidos: sin información sobre la ventana de contexto, no se puede planificar el uso para tareas de contexto largo.
- La cuantización introduce pérdida de calidad, especialmente en las variantes IQ1_S, IQ2_S e IQ2_XXS, que no son recomendables para tareas que requieran precisión (código, matemáticas, razonamiento complejo).
- Riesgo de alucinaciones inherente a modelos conversacionales; no se han publicado evaluaciones de fidelidad ni benchmarks.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no existe validación comunitaria que confirme el comportamiento real.
- El tag `tags: nicoboss` en los comentarios de la model card no está documentado; no debe interpretarse como una atribución de autoría del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Neural-v1.1-24B-i1-GGUF
- Modelo base referenciado en la model card: https://huggingface.co/NeuR0mancR/Neural-v1.1-24B
