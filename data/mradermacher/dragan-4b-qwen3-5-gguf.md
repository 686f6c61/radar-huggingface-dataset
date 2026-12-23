# mradermacher/Dragan-4B-Qwen3.5-GGUF

## Resumen

Dragan-4B-Qwen3.5-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generadas por mradermacher a partir del modelo base xtools-at/Dragan-4B-Qwen3.5. El autor del repositorio actúa como cuantizador, no como desarrollador del modelo original: aplica su pipeline habitual de conversión (convert_type hf, quantize_version 2, output_tensor_quantised 1) para producir una batería de ficheros GGUF listos para su uso en motores de inferencia locales como llama.cpp, Ollama o LM Studio.

El modelo base se denomina Dragan-4B-Qwen3.5, lo que sugiere un modelo de aproximadamente 4.000 millones de parámetros construido sobre la arquitectura Qwen3.5. Sin embargo, la información disponible en este repositorio no incluye la model card del modelo original, por lo que no se pueden confirmar detalles de arquitectura, datos de entrenamiento, licencia ni idiomas.

La relevancia de este repositorio es práctica: ofrece cuantizaciones en múltiples niveles de precisión (desde Q2_K hasta F16, incluyendo IQ4_XS) para ejecutar el modelo en hardware de consumo con distintos compromisos de memoria y calidad. No obstante, la ausencia de descargas, likes y metadatos de licencia o idiomas hace que deba tratarse con cautela antes de un uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere familia Qwen3.5, sin confirmar) |
| Parámetros totales | Aproximadamente 4B (inferido del nombre; no confirmado en la información) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha proporcionado información sobre la arquitectura del modelo base xtools-at/Dragan-4B-Qwen3.5. El nombre indica una base Qwen3.5 de aproximadamente 4.000 millones de parámetros, pero no se dispone de detalles sobre si emplea atención completa, atención lineal, mezcla de expertos ni sobre el número de capas o cabezas.

Tampoco hay datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas. El único dato técnico verificable es el pipeline de cuantización aplicado por mradermacher, que genera cuantizaciones estáticas de los tensores de salida (output_tensor_quantised: 1) con quantize_version 2 y conversión desde formato Hugging Face.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje de 4B, aunque no confirmada en la información disponible.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de aproximadamente 4B en GPUs con 4-6 GB de VRAM o en CPU con llama.cpp, útil para prototipos y pruebas sin conexión a servicios en la nube.
- Despliegue en dispositivos con memoria limitada: las variantes Q2_K y Q3_K_S reducen el peso del modelo por debajo de los 2-3 GB, adecuadas para entornos embebidos o portátiles antiguos donde prima el ahorro de memoria sobre la calidad.
- Evaluación comparativa de cuantizaciones: al ofrecer una escala completa de cuantizaciones (Q2 a F16), el repositorio sirve para medir la degradación de calidad frente al modelo original en tareas concretas del usuario.
- Integración en pipelines con Ollama o LM Studio: los ficheros GGUF son directamente importables en estas herramientas, lo que facilita pruebas rápidas de un modelo Qwen3.5 de 4B en flujos de desarrollo.
- Experimentación académica con modelos pequeños: investigadores que necesiten un modelo de 4B para estudiar técnicas de prompting, fine-tuning ligero o evaluación de sesgos pueden usar estas cuantizaciones como punto de partida.
- Servidores de bajo coste con vLLM o llama.cpp server: para cargas moderadas y sin requisitos de licencia claros (a confirmar con el modelo base), las variantes Q5_K_M y Q6_K ofrecen un equilibrio razonable entre fidelidad y consumo de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para Q2_K y Q3_K_S; 3-4 GB para Q4_K_M; 4-5 GB para Q5_K_M y Q6_K; 8-9 GB para F16 (estimaciones basadas en un modelo de 4B, no confirmadas en la información).
- GPU recomendadas: no disponible en la información; por tamaño, cabría esperar compatibilidad con RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090 y GPUs de datacenter como A100 o H100, aunque no hay datos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y, para las variantes de mayor precisión, servidores compatibles con GGUF como llama.cpp server. vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Dragan-4B-Qwen3.5-GGUF | ~4B (inferido) | No disponible | No disponible | GGUF | Hugging Face |
| Qwen2.5-3B-Instruct-GGUF | 3B | 32K (según model card oficial) | Apache 2.0 (según model card oficial) | GGUF | Hugging Face |
| Llama-3.2-3B-Instruct-GGUF | 3B | 128K (según model card oficial) | Llama 3.2 Community License | GGUF | Hugging Face |
| Phi-3.5-mini-instruct-GGUF | 3.8B | 128K (según model card oficial) | MIT (según model card oficial) | GGUF | Hugging Face |

La comparativa se basa en modelos de tamaño similar ampliamente conocidos; los datos de Dragan-4B-Qwen3.5 no están confirmados en la información proporcionada, por lo que la comparación debe tomarse como orientativa.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica la licencia del modelo base ni de las cuantizaciones, lo que impide confirmar si el uso comercial está permitido.
- Sin información sobre idiomas: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Sin benchmarks ni evaluación: no hay evidencia publicada de calidad, razonamiento o rendimiento frente a modelos comparables.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 4B; sin datos de alineación no se puede estimar su magnitud.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.
- Modelo base poco documentado: la model card del repositorio original xtools-at/Dragan-4B-Qwen3.5 no está incluida, por lo que no se conocen detalles de entrenamiento ni limitaciones específicas.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- Fecha de creación futura (2026-12-23): el metadato de creación indica una fecha posterior a la actual, lo que puede reflejar un error de registro o una publicación programada; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Dragan-4B-Qwen3.5-GGUF
- Modelo base: https://huggingface.co/xtools-at/Dragan-4B-Qwen3.5
