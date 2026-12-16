# mradermacher/Sage-Decision-1.5-9B-GGUF

## Resumen

Sage-Decision-1.5-9B-GGUF es una colección de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base internlm/Sage-Decision-1.5-9B, desarrollado por el equipo de InternLM. El repositorio no contiene un modelo entrenado desde cero, sino conversiones estáticas del modelo original a distintos niveles de precisión pensadas para su uso con motores de inferencia locales como llama.cpp u Ollama.

El modelo base tiene 9B parámetros según su denominación, y esta versión GGUF incluye 12 cuantizaciones distintas (desde x-f16 hasta Q2_K e IQ4_XS), lo que permite desplegarlo en hardware con distintos presupuestos de memoria. Es relevante para desarrolladores que necesitan ejecutar un modelo de razonamiento y decisión de tamaño medio en GPUs de consumo o en CPU, sin depender de infraestructura en la nube.

La información pública disponible sobre esta ficha es muy limitada: no se han especificado licencia, idiomas soportados, arquitectura detallada ni datos de entrenamiento en el repositorio de cuantizaciones, por lo que muchos campos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base internlm/Sage-Decision-1.5-9B) |
| Parametros totales | 9B (según denominación del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, convert_type: hf) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base internlm/Sage-Decision-1.5-9B en la información proporcionada. La denominación "Sage-Decision" sugiere un modelo orientado a tareas de razonamiento y toma de decisiones, pero no se confirma en la model card.

El repositorio de cuantizaciones indica que las conversiones se han realizado con quantize_version 2 y output_tensor_quantised 1, partiendo de pesos en formato Hugging Face (convert_type: hf). No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en formato GGUF compatible con llama.cpp, Ollama y otros motores locales.
- Ejecución en CPU y GPU con distintos niveles de cuantización para ajustar memoria y calidad.
- Capacidades específicas de razonamiento o decisión: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: usar la cuantización Q4_K_M o Q5_K_M con llama.cpp para ejecutar el modelo en una GPU de consumo (por ejemplo, RTX 4090) sin conexión a la nube, aprovechando el tamaño de 9B parámetros.
- Despliegue en servidores con VRAM limitada: emplear Q3_K_M o IQ4_XS para reducir el uso de memoria a costa de cierta pérdida de calidad, adecuado para entornos con GPUs de 12-16 GB.
- Prototipado de agentes de decisión: integrar el modelo en pipelines de razonamiento multi-paso mediante Ollama, siempre que se validen previamente sus capacidades reales de tool calling.
- Evaluación comparativa de cuantizaciones: usar las 12 variantes del repositorio para medir el impacto de la cuantización en tareas de decisión y razonamiento sobre el mismo modelo base.
- Investigación académica sobre cuantización: analizar diferencias de rendimiento entre x-f16, Q8_0, Q6_K, Q5_K, Q4_K, Q3_K, Q2_K e IQ4_XS en un modelo de 9B.
- Ejecución en CPU para entornos sin GPU: las cuantizaciones Q2_K y Q3_K_S permiten inferencia en CPU con memoria RAM moderada, útil para demos o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo de 9B en GGUF, x-f16 requiere aproximadamente 18 GB, Q8_0 unos 10 GB, Q5_K_M unos 6-7 GB, Q4_K_M unos 5-6 GB y Q2_K unos 3-4 GB; estas cifras son estimaciones generales y no provienen de la model card.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en A100, H100, RTX 4090, RTX 3090 y GPUs con 8-24 GB según cuantización.
- Compatibilidad con GPU de consumo: probable en RTX 4090, RTX 3090, RTX 4080 y similares usando Q4_K_M o inferiores; no confirmado oficialmente.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF (vLLM y TGI no son compatibles de forma nativa con GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes del modelo base (arquitectura, contexto, benchmarks, licencia) para establecer una comparativa rigurosa con alternativas de la misma categoría. Como referencia de categoría, modelos GGUF de ~9B como Llama 3.1 8B, Qwen2.5 7B o Mistral 7B son comparables en tamaño, pero no se han encontrado datos que permitan contrastar rendimiento con Sage-Decision-1.5-9B.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Sage-Decision-1.5-9B-GGUF | 9B (no verificado) | no disponible | no disponible | Sí |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | Sí (comunidad) |
| Qwen2.5 7B Instruct | 7B | 128K | Apache 2.0 | Sí (comunidad) |
| Mistral 7B Instruct | 7B | 32K | Apache 2.0 | Sí (comunidad) |

## Limitaciones y advertencias

- Información muy escasa: no se especifican licencia, idiomas, arquitectura ni contexto, lo que impide evaluar su idoneidad para producción sin consultar la model card del modelo base internlm/Sage-Decision-1.5-9B.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo original antes de desplegarlo.
- Riesgo de alucinación: no evaluado; al no haber benchmarks publicados, no hay evidencia de fiabilidad en tareas de razonamiento o decisión.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en tareas de razonamiento; se recomienda Q4_K_M o superior para uso serio.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.
- El tamaño del repo (1.5 GB) es inferior al que cabría esperar de un modelo de 9B con 12 cuantizaciones; conviene verificar la integridad de los archivos antes de su uso.
- No se ha confirmado soporte de tool calling, agentes ni capacidades multilingües.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sage-Decision-1.5-9B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-9B
- Perfil del autor de cuantizaciones: https://huggingface.co/mradermacher
