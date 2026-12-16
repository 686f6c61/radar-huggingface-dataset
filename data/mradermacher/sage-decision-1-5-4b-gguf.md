# mradermacher/Sage-Decision-1.5-4B-GGUF

## Resumen

Sage-Decision-1.5-4B-GGUF es una colección de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base `internlm/Sage-Decision-1.5-4B`, desarrollado por el equipo de InternLM. Se trata, por tanto, de un artefacto de redistribución en cuantizaciones estáticas (no de un modelo entrenado desde cero) destinado a facilitar la inferencia local en hardware con recursos limitados mediante motores compatibles con GGUF, como llama.cpp u Ollama.

El nombre del repositorio indica un modelo de aproximadamente 4.000 millones de parámetros, aunque el recuento de parámetros no está verificado y no se debe inferir el tamaño real de los pesos ni los requisitos de VRAM a partir de esa cifra. La model card del repositorio es mínima: solo documenta los parámetros de conversión y la lista de cuantizaciones disponibles, sin información sobre arquitectura, contexto, idiomas ni licencia.

Su relevancia práctica radica en que ofrece versiones cuantizadas listas para usar del modelo Sage-Decision-1.5-4B, lo que permite desplegarlo en equipos de consumo o servidores modestos sin necesidad de realizar la conversión desde los pesos originales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 4B segun el nombre del repositorio (no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo origen en formato Hugging Face (convert_type: hf) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base en la documentación disponible. El repositorio únicamente indica que se trata de cuantizaciones estáticas (`quantize_version: 2`, `output_tensor_quantised: 1`) generadas mediante conversión desde el modelo `internlm/Sage-Decision-1.5-4B` en formato Hugging Face (`convert_type: hf`).

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, arquitecturas híbridas, etc.). Tampoco se documenta si el modelo incorpora un modo de razonamiento o etiquetas think.

## Capacidades

- Generación de texto: capacidad básica esperable en un modelo de lenguaje, aunque no documentada explícitamente.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Visión: no disponible (no se indica módulo multimodal; el campo `skip_mmproj` aparece vacío).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: al estar disponible en cuantizaciones Q4_K_M, Q5_K_M o Q8_0, el modelo puede ejecutarse con llama.cpp u Ollama en portátiles o estaciones de trabajo con GPU de gama media, sin necesidad de convertir pesos desde el formato original.
- Prototipado rápido de aplicaciones de chat: la variedad de cuantizaciones permite ajustar el equilibrio entre calidad y consumo de memoria según el hardware disponible durante el desarrollo.
- Despliegue en entornos con memoria limitada: las variantes Q2_K y Q3_K permiten ejecutar el modelo en dispositivos con poca VRAM o incluso en CPU, a costa de una mayor pérdida de calidad.
- Evaluación comparativa de cuantizaciones: investigadores pueden medir el impacto de cada nivel de cuantización (de x-f16 a Q2_K) sobre la calidad de las respuestas en sus tareas concretas.
- Integración en pipelines offline: al ser un formato GGUF autocontenido, se puede distribuir junto con aplicaciones de escritorio o entornos sin acceso a red que requieran un modelo de lenguaje local.
- Servicio de generación de texto en servidores modestos: con la variante Q8_0 o x-f16 y un motor como llama.cpp server, se puede exponer una API compatible con OpenAI para tareas de generación sencilla, siempre que se valide previamente la calidad del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa no oficial, un modelo de ~4B parámetros en Q4_K_M suele ocupar del orden de 2,5-3 GB de pesos, y en Q8_0 del orden de 4-4,5 GB, pero estos valores no están confirmados para este repositorio concreto.
- GPU recomendadas: no disponible. Por el tamaño indicado en el nombre, cabría esperar ejecución viable en GPUs de consumo con 6-8 GB de VRAM o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070), pero no hay confirmación oficial.
- Cabe en GPU de consumo: previsiblemente sí en cuantizaciones Q4 y Q5, aunque no está verificado.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, LM Studio o text-generation-webui). No se documenta soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas del modelo base, por lo que no es posible establecer una comparativa rigurosa. Como referencia estructural, este repositorio pertenece a la misma categoría que otras cuantizaciones GGUF de modelos de ~4B publicadas por el mismo autor (mradermacher) a partir de modelos de InternLM y de otras familias.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sage-Decision-1.5-4B-GGUF (este) | ~4B (no verificado) | no disponible | no disponible | GGUF | Hugging Face |
| Modelo base internlm/Sage-Decision-1.5-4B | ~4B (no verificado) | no disponible | no disponible | safetensors (hf) | Hugging Face |
| Alternativas de ~4B en GGUF | no disponible | no disponible | no disponible | GGUF | Hugging Face |

## Limitaciones y advertencias

- La model card del repositorio es mínima: no documenta arquitectura, contexto, idiomas, licencia ni capacidades, lo que impide evaluar su idoneidad para producción sin consultar el repositorio del modelo base.
- La licencia no está indicada en este repositorio; es imprescindible verificar la licencia del modelo original (`internlm/Sage-Decision-1.5-4B`) antes de cualquier uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM necesaria a partir del nombre del repositorio.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) introducen degradación de calidad que puede afectar al razonamiento y a la coherencia; se recomienda validar cada variante en la tarea objetivo.
- Riesgo de alucinación y sesgos: no disponible, al no haber documentación del modelo base.
- No hay información sobre soporte multilingüe; no se debe asumir un buen rendimiento en castellano sin evaluarlo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sage-Decision-1.5-4B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
