# mradermacher/sabi-noema-1.5-GGUF

## Resumen

sabi-noema-1.5-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo sabi-noema-1.5, publicado por el usuario mradermacher a partir del modelo original de sabicap. Se trata de una conversión estática (static quants) orientada a la inferencia local con motores compatibles con GGUF, como llama.cpp u Ollama, y no de un modelo entrenado de nuevo.

Los metadatos del Hub indican un total de 26.895.998.464 parámetros de pesos completos (aproximadamente 26,9 mil millones), lo que sitúa al modelo en la categoría de modelos densos de gran tamaño. El repositorio ocupa 154,9 GB, coherente con un modelo de ese tamaño distribuido en múltiples archivos de cuantización de distintos niveles de precisión.

La relevancia de esta ficha es limitada pero práctica: permite saber qué niveles de cuantización están disponibles, qué requisitos de hardware implican y qué precauciones tomar, dado que la información publicada sobre arquitectura, entrenamiento, licencia e idiomas es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: sabi-noema-1.5) |
| Parametros totales | 26.895.998.464 (aprox. 26,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, convert_type: hf) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base sabi-noema-1.5 en los datos disponibles. Los metadatos de la conversión indican `convert_type: hf`, lo que sugiere que el modelo original se distribuye en formato Hugging Face (probablemente safetensors) y fue convertido a GGUF mediante el flujo estándar de llama.cpp. El campo `output_tensor_quantised: 1` y `quantize_version: 2` corresponden a parámetros del proceso de cuantización, no a detalles de entrenamiento.

No hay datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas del modelo base. Tampoco se especifica si la arquitectura es transformer densa, MoE o híbrida; el recuento de parámetros totales (26,9 B) es el único dato estructural disponible.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio indica que el modelo está orientado a diálogo.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante infraestructura de inferencia estándar compatible con GGUF.
- Razonamiento, código, matemáticas, visión, tool calling, agentes o modo thinking: no disponible; no hay información publicada que confirme ninguna de estas capacidades.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en estación de trabajo: usar las cuantizaciones Q4_K_M o Q5_K_M con llama.cpp u Ollama para ejecutar un modelo de ~27 B parámetros en una GPU con 24 GB de VRAM o en CPU con suficiente RAM, aprovechando el formato GGUF para reducir el consumo de memoria frente a f16.
- Despliegue en servidor con vLLM o TGI: servir la versión f16 o Q8_0 en GPUs de 80 GB (A100/H100) para aplicaciones conversacionales con requisitos de calidad alta, siempre que se valide primero el comportamiento del modelo base.
- Evaluación comparativa de cuantizaciones: emplear el conjunto de niveles (Q2_K a Q8_0, IQ4_XS) para medir la degradación de calidad frente al modelo original en tareas de generación de texto, un uso típico de los repositorios de mradermacher.
- Prototipado de asistentes conversacionales: integrar el modelo en un chatbot de pruebas mediante la API compatible con OpenAI que ofrecen llama.cpp server u Ollama, aprovechando el tag `conversational`.
- Experimentación académica con modelos de ~27 B: usar las cuantizaciones de menor precisión (Q2_K, Q3_K_S) para estudiar el impacto de la cuantización en modelos de este tamaño en entornos con recursos limitados.
- Distribución en entornos sin acceso a GPUs de datacenter: desplegar Q4_K_S o Q3_K_M en equipos con 16-32 GB de RAM para tareas de generación de texto offline, aceptando la pérdida de calidad asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño de ~27 B parámetros y cuantización):
  - f16: ~54 GB de VRAM o RAM.
  - Q8_0: ~28-29 GB.
  - Q6_K: ~22-23 GB.
  - Q5_K_M / Q5_K_S: ~18-19 GB.
  - Q4_K_M / Q4_K_S / IQ4_XS: ~15-16 GB.
  - Q3_K_L / Q3_K_M / Q3_K_S: ~12-13 GB.
  - Q2_K: ~9-10 GB.
- GPU recomendadas: A100 80 GB o H100 para f16 y Q8_0; RTX 4090 (24 GB) o A6000 para Q4_K_M, Q5_K_M y Q6_K; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para Q4_K_S o Q3_K_M con contexto corto.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB con Q3_K_M o Q2_K, asumiendo degradación de calidad.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, servidores compatibles con GGUF; vLLM y TGI solo si se dispone de la versión f16 o se soporta GGUF en la versión desplegada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre sabi-noema-1.5 (licencia, contexto, benchmarks) para establecer una comparativa rigurosa con alternativas de la misma categoría. Como referencia estructural, un modelo denso de ~27 B parámetros en GGUF es comparable en requisitos de memoria a otros modelos de tamaño similar (por ejemplo, familias de 24-32 B parámetros), pero no se han encontrado datos que permitan comparar rendimiento, contexto o licencia.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| sabi-noema-1.5-GGUF | ~26,9 B | No disponible | No disponible | GGUF |
| Alternativas de ~27 B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Información muy escasa: no se publican arquitectura, contexto, idiomas, licencia ni benchmarks del modelo base; cualquier uso en producción requiere validación previa.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse el repositorio original (sabicap/sabi-noema-1.5) antes de desplegar.
- Riesgo de alucinación: no evaluado; sin benchmarks publicados no hay evidencia de fiabilidad en tareas factuales.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): en modelos de ~27 B parámetros suelen producir degradación notable de calidad; se recomienda Q4_K_M o superior para uso real.
- Idiomas soportados desconocidos: no se puede garantizar un buen rendimiento en castellano ni en otros idiomas.
- Tamaño del repositorio (154,9 GB): requiere espacio en disco considerable si se descargan todas las cuantizaciones; conviene descargar solo el archivo del nivel deseado.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia comunitaria de uso ni de calidad contrastada.
- El modelo es una conversión de terceros (mradermacher), no el modelo original; posibles errores de conversión no están documentados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/sabi-noema-1.5-GGUF
- Modelo original: https://huggingface.co/sabicap/sabi-noema-1.5
