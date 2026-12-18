# mradermacher/Bayaan-3B-GGUF

## Resumen

Bayaan-3B-GGUF es una conversión a formato GGUF del modelo Bayaan-3B, publicada por el usuario mradermacher en Hugging Face. El modelo original (Asadbuilds/Bayaan-3B) tiene 3.000 millones de parámetros según se deduce de su denominación, y esta versión GGUF está pensada para su ejecución en entornos con llama.cpp y derivados (Ollama, LM Studio, etc.), incluyendo equipos de consumo.

La model card de esta conversión es mínima: únicamente indica que se trata de cuantizaciones estáticas del modelo original y enumera los formatos disponibles (F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K e IQ4_XS). No se proporciona información sobre arquitectura, datos de entrenamiento, licencia, idiomas ni benchmarks.

Su relevancia radica en que facilita el despliegue local del modelo Bayaan-3B en hardware modesto mediante cuantización, aunque la ausencia de documentación técnica en esta ficha limita la evaluación rigurosa del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 3B (según denominación del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas con quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo original Bayaan-3B en la documentación disponible. La model card de esta conversión GGUF únicamente documenta metadatos del proceso de cuantización: versión de cuantización 2, tensores de salida cuantizados y tipo de conversión desde formato Hugging Face (safetensors). No se detallan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

La única innovación técnica documentada en esta ficha es la propia cuantización estática a múltiples niveles de precisión (desde F16 hasta Q2_K), que permite reducir el peso del modelo para su ejecución en memoria limitada manteniendo distintos compromisos entre calidad y tamaño.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje de 3B parámetros, aunque no documentada explícitamente.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Ejecución local en equipos de consumo: las cuantizaciones Q4_K_M o Q4_K_S permiten cargar un modelo de 3B parámetros en GPUs con 4-6 GB de VRAM o en CPU con llama.cpp, facilitando pruebas y desarrollo sin infraestructura en la nube.
- Prototipado de aplicaciones de texto en portátiles: usar la versión Q5_K_M o Q6_K para obtener mayor fidelidad que Q4 en tareas de generación de texto general, siempre que el equipo disponga de 6-8 GB de VRAM.
- Despliegue en dispositivos edge: la cuantización Q3_K_M o Q2_K reduce el tamaño a aproximadamente 1,5-2 GB, adecuada para entornos con memoria muy restringida donde la calidad es secundaria.
- Integración con Ollama o LM Studio: al estar en formato GGUF, el modelo puede importarse directamente en estas herramientas para pruebas interactivas de chat.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización, lo que permite medir el impacto de la precisión en la calidad de salida para un mismo modelo base.
- Servido con llama.cpp server: para aplicaciones que requieran una API compatible con OpenAI en local, usando llama.cpp en modo servidor con la cuantización elegida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 3B parámetros):
  - F16: ~6-7 GB
  - Q8_0: ~3,5-4 GB
  - Q6_K: ~2,8-3,2 GB
  - Q5_K_M: ~2,4-2,8 GB
  - Q4_K_M: ~2-2,4 GB
  - Q3_K_M: ~1,6-2 GB
  - Q2_K: ~1,2-1,6 GB
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para cuantizaciones Q4/Q5 (GTX 1650, RTX 3050, RTX 4060); 6-8 GB o más para Q6/Q8 (RTX 3060, RTX 4070); A100/H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más usando cuantizaciones Q4 o inferiores; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa (requerirían el modelo original en safetensors).
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo Bayaan-3B (licencia, contexto, benchmarks) para establecer una comparativa rigurosa con alternativas de la misma categoría. La comparación con otros modelos de 3B parámetros (como Llama 3.2 3B, Qwen2.5 3B o Phi-3.5-mini) requeriría datos de rendimiento del modelo base que no están disponibles en la documentación proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se especifican arquitectura, datos de entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse el repositorio del modelo original (Asadbuilds/Bayaan-3B) antes de cualquier despliegue.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 3B parámetros, agravado por la falta de información sobre el proceso de alineación.
- Sesgos conocidos: no documentados; se recomienda auditoría propia si se usa en aplicaciones sensibles.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar notablemente la calidad de salida respecto al modelo en F16; no se recomienda su uso en producción sin validación previa.
- Modelo sin tracción en la plataforma: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.
- Fecha de creación futura (2026-12-18): metadato anómalo que puede indicar un repositorio recién subido o con fechas inconsistentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Bayaan-3B-GGUF
- Modelo original: https://huggingface.co/Asadbuilds/Bayaan-3B
