# mradermacher/titan-nano-appsec-3b-GGUF

## Resumen

`mradermacher/titan-nano-appsec-3b-GGUF` es una republicación en formato GGUF de cuantizaciones estáticas del modelo base `AIQResearch/titan-nano-appsec-3b`, un modelo de 3 000 millones de parámetros orientado a ciberseguridad aplicada (appsec, según el nombre). El repositorio lo mantiene el usuario mradermacher, conocido por generar y publicar cuantizaciones GGUF de terceros listas para su uso con llama.cpp, Ollama y otros runtimes basados en GGUF.

La relevancia de este repositorio es práctica: ofrece los pesos del modelo original en 12 variantes de cuantización (desde Q2_K hasta F16) para permitir su despliegue en hardware modesto. El repositorio no aporta información sobre la arquitectura interna, el entrenamiento, los datos de evaluación ni la licencia del modelo original; toda la documentación técnica adicional debe consultarse en el repositorio fuente de AIQResearch.

No se dispone de pipeline declarado, idiomas soportados ni licencia en los metadatos del repositorio. El número de descargas y likes es 0 en el momento de la consulta y el repositorio se creó y actualizó el 1 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probable transformer decoder-only por el tamaño y el formato GGUF, no confirmado) |
| Parametros totales | 3 000 millones (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, quantize_version 2, output_tensor_quantised 1) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base `AIQResearch/titan-nano-appsec-3b` en la documentación proporcionada: ni tipo de atención, ni número de capas, ni vocabulario, ni si emplea decodificación especulativa u otras optimizaciones. El único dato técnico explícito es el proceso de conversión: los cuantizados se generaron con `convert_type: hf`, `quantize_version: 2` y `output_tensor_quantised: 1`, lo que indica que parten de pesos en formato Hugging Face convertidos a GGUF con cuantización estática por tensión.

Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineamiento. Dado el nombre (`appsec`), es plausible que el modelo esté especializado o ajustado en tareas de seguridad de aplicaciones, pero no hay confirmación documental en la información disponible.

## Capacidades

- Generación de texto en general: no confirmado en la documentación, pero esperable en un modelo de 3B en formato GGUF.
- Especialización aparente en seguridad de aplicaciones (appsec) por el nombre del modelo; sin documentación que detalle qué tareas concretas cubre.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Cuantizaciones listas para ejecución local en CPU/GPU con llama.cpp, Ollama, LM Studio y runtimes compatibles con GGUF.

## Casos de uso

- Análisis estático asistido de código: si el modelo está efectivamente ajustado en appsec, podría emplearse para revisar fragmentos de código y señalar patrones de vulnerabilidad (inyección SQL, XSS, deserialización insegura). La disponibilidad de cuantizaciones Q4_K_M y Q5_K_M permite ejecutarlo en estaciones de trabajo sin GPU dedicada.
- Revisión de pull requests en pipelines de CI: integrado vía llama.cpp o un servidor compatible con OpenAI, el modelo podría analizar diffs y generar comentarios de seguridad. La cuantización Q8_0 o F16 reduciría la pérdida de precisión en tareas de clasificación fina.
- Formación y concienciación en seguridad: generación de explicaciones sobre vulnerabilidades comunes (OWASP Top 10) en entornos con requisitos de privacidad, ejecutando el modelo en local sin enviar código a servicios externos.
- Asistente de triaje de alertas SAST/DAST: clasificación y resumen de hallazgos de herramientas de análisis, aprovechando el despliegue local para no exponer informes confidenciales.
- Prototipado en entornos con recursos limitados: las variantes Q2_K y Q3_K_S permiten probar el modelo en portátiles con 4-8 GB de RAM, útil para evaluar si merece la pena desplegar la versión completa.
- Generación de reglas y expresiones regulares para detección de patrones maliciosos: tarea típica de appsec donde un modelo de 3B puede ser suficiente si el ajuste es específico.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 variantes, lo que permite medir el impacto de la cuantización en tareas de seguridad antes de fijar una versión para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni de tareas específicas de seguridad (por ejemplo, CyberSecEval), ni comparaciones con modelos de tamaño similar.

## Requisitos de hardware

- VRAM estimada para inferencia (3B parámetros, aproximada según cuantización):
  - F16: ~6-7 GB.
  - Q8_0: ~3,5-4 GB.
  - Q6_K: ~2,7-3 GB.
  - Q5_K_M: ~2,3-2,6 GB.
  - Q4_K_M: ~2-2,3 GB.
  - Q3_K_M: ~1,7-1,9 GB.
  - Q2_K: ~1,3-1,5 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070) para Q8_0 o F16; A100/H100 no son necesarias para un modelo de 3B salvo para serving de alto throughput con muchas réplicas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más usando Q4_K_M o inferior; también en CPU con llama.cpp usando RAM del sistema.
- Opciones de despliegue: llama.cpp (nativo para GGUF), Ollama (importando el GGUF con un Modelfile), LM Studio, text-generation-webui, y servidores compatibles con la API de llama.cpp. vLLM y TGI tienen soporte GGUF limitado o experimental, por lo que para producción a gran escala sería preferible convertir a safetensors y usar el formato nativo de esos motores.
- Latencia y throughput estimados: no disponibles. En un modelo de 3B con Q4_K_M en una RTX 4090 es razonable esperar decenas de tokens por segundo, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mradermacher/titan-nano-appsec-3b-GGUF | 3B | no disponible | no disponible | GGUF en HF | Cuantizaciones estáticas del modelo AIQResearch/titan-nano-appsec-3b |
| Modelo base AIQResearch/titan-nano-appsec-3b | 3B | no disponible | no disponible | HF (referenciado) | Fuente de las cuantizaciones; sin datos públicos en la información disponible |
| Alternativas de 3B de propósito general (por ejemplo, familias Llama 3.2 3B, Qwen2.5 3B, Phi-3.5-mini) | ~3-4B | 32K-128K típicamente | varía (Llama Community, Apache 2.0, MIT) | safetensors y GGUF | No directamente comparables en tarea appsec sin benchmarks; se citan solo como referencia de categoría |

No se dispone de benchmarks del modelo que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de documentación técnica en el repositorio: no hay model card propia, ni datos de entrenamiento, ni evaluación. Es imprescindible consultar el repositorio fuente `AIQResearch/titan-nano-appsec-3b` antes de usarlo en producción.
- Licencia no especificada: no puede asumirse uso comercial permitido; la licencia del modelo base podría ser restrictiva o requerir atribución.
- Riesgo de alucinación en tareas de seguridad: un modelo de 3B sin benchmarks verificados puede generar falsos positivos o falsos negativos en detección de vulnerabilidades, con impacto directo en la seguridad si se usa como única fuente de decisión.
- Idiomas no declarados: no puede confirmarse el soporte de castellano ni de otros idiomas distintos del inglés.
- Longitud de contexto desconocida: no puede planificarse su uso en análisis de ficheros grandes o conversaciones multi-turno largas sin verificar el límite real.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la precisión en tareas de clasificación fina, críticas en appsec.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo día de la consulta: no hay validación comunitaria de la integridad ni del comportamiento de los pesos.
- No se proporciona información sobre sesgos del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/titan-nano-appsec-3b-GGUF
- Modelo base: https://huggingface.co/AIQResearch/titan-nano-appsec-3b
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
