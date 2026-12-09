# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 es la cuantización oficial en INT4 (esquema W4A16, `group_size=32`, formato `compressed-tensors`) del modelo denso multimodal Jumping-Omni-Qwen3.8-27B-Uncensored, publicado por el usuario master-is-six. El modelo base es un transformer denso de 27.781.427.952 parámetros (unos 27,8 mil millones) con pipeline `image-text-to-text`, es decir, acepta entradas de imagen y texto y genera texto. Esta variante cuantizada reduce el checkpoint a 19,18 GiB, lo que permite servir un modelo de 27B en una única GPU de 24 GB (RTX 3090, RTX 4090 o L4) con más de 5 GiB de margen para la caché KV.

El interés principal de esta ficha es práctico: demuestra que es viable desplegar un modelo denso de casi 28B con torre de visión en hardware de consumo, manteniendo en BF16 las capas críticas (`lm_head`, `embed_tokens`, `model.visual.*`, la cabeza especulativa `mtp.*` y las compuertas de estado recurrente `linear_attn.in_proj_{a,b}`). El autor declara una fidelidad de cuantización elevada (similitud coseno media de 0,996050 y mínima de 0,993940 sobre 400 capas lineales) y unos resultados de evaluación propios: 10/10 en tool-call JSON no visto, 93,3% en HumanEval y 0/12 negativas en una prueba de rechazo.

El modelo se distribuye con licencia Apache-2.0, soporta inglés y chino, y está pensado para servir con vLLM o SGLang. La etiqueta "uncensored" indica que el ajuste fino posterior ha relajado los filtros de rechazo del modelo original, lo que tiene implicaciones directas para su uso en producción que se detallan en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), con torre de visión y cabeza de predicción multi-token (MTP) para decodificación especulativa; familia `qwen3_5` |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de despliegue usa `--max-model-len 16384`) |
| Tipos de cuantizacion | W4A16-INT4 con `group_size=32`, simétrico, óptimo en MSE, formato `compressed-tensors`; 400 capas lineales cuantizadas; `lm_head`, `embed_tokens`, `model.visual.*`, `mtp.*` y `linear_attn.in_proj_{a,b}` en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`compressed-tensors`); el autor ofrece además variantes GGUF, FP8 block-128 y BF16 en repositorios separados |

## Arquitectura y entrenamiento

La información disponible describe un transformer denso de 27,8B parámetros con capacidades multimodales (pipeline `image-text-to-text`) y varios componentes que apuntan a una arquitectura híbrida: la presencia de `linear_attn.in_proj_{a,b}` como "compuertas de estado recurrente" sugiere capas de atención lineal o de estado recurrente combinadas con atención estándar, y la existencia de una cabeza `mtp.*` (Multi-Token Prediction) indica soporte de decodificación especulativa para acelerar la generación. La torre de visión (`model.visual.*`) se conserva íntegra en BF16 en esta cuantización.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El autor describe el modelo base como "post-trained" y "uncensored", lo que implica un ajuste fino posterior sobre un modelo previo, pero no se detalla la metodología. La cuantización sí está documentada con rigor: 400 capas lineales cuantizadas con `group_size=32` y verificación bit-exacta del empaquetado `pack_to_int32`, sin NaN ni Inf, con una similitud coseno de dequantización mínima de 0,993940.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes y respuesta en texto (image-text-to-text) mediante la torre de visión conservada en BF16.
- Tool calling / function calling: el autor reporta 10/10 en generación de JSON de llamada a herramienta sobre casos no vistos, y el ejemplo de despliegue activa `--enable-auto-tool-choice` con el parser `qwen3_coder`.
- Generación de código: 93,3% en HumanEval según la evaluación del autor.
- Razonamiento multi-paso y uso como agente, implícito en el soporte de tool calling y en la ventana de contexto configurable.
- Decodificación especulativa mediante la cabeza MTP conservada en BF16, orientada a mejorar el throughput en vLLM/SGLang.
- Modo "uncensored": el ajuste posterior relaja los rechazos del modelo original (0/12 negativas en la prueba del autor).

## Casos de uso

- Asistente conversacional con imágenes: el modelo puede recibir capturas, diagramas o fotos junto con texto y responder en el mismo hilo, gracias a la torre de visión en BF16 y a la ventana de contexto configurable (16K en el ejemplo del autor).
- Agente con tool calling en producción: el soporte nativo de function calling con parser `qwen3_coder` en vLLM permite integrarlo en orquestadores de agentes que necesitan emitir JSON estructurado de forma fiable.
- Generación de código en pipelines de CI/CD: con un 93,3% declarado en HumanEval, puede emplearse para autocompletar, revisar parches o generar tests dentro de flujos automatizados, siempre con revisión humana.
- Servicio en una sola GPU de 24 GB: al ocupar 19,18 GiB, cabe en una RTX 3090 o RTX 4090 con más de 5 GiB para caché KV, lo que permite desplegar un 27B en estaciones de trabajo sin clúster.
- Procesamiento documental multimodal: extracción de información de facturas, formularios o capturas combinando OCR implícito por visión y salida estructurada vía tool calling.
- Atención al cliente bilingüe inglés-chino: conversaciones multi-turno con contexto largo en los dos idiomas soportados, adecuado para mercados con clientela mixta.
- Prototipado de investigación sin restricciones de rechazo: útil para estudiar comportamiento del modelo en dominios sensibles, con las cautelas éticas y legales correspondientes.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor del modelo, sin comparación con terceros ni detalle del protocolo de evaluación:

| Benchmark | Resultado declarado |
|---|---|
| Tool-call JSON (casos no vistos) | 10/10 |
| HumanEval | 93,3% |
| Prueba de rechazo (refusal) | 0/12 |
| Visión preservada | 100% |
| Similitud coseno media de dequantización | 0,996050 |
| Similitud coseno mínima (400 capas) | 0,993940 |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para esta cuantización W4A16: 19,18 GiB de pesos; con `--gpu-memory-utilization 0.92` en una GPU de 24 GB quedan más de 5 GiB para caché KV.
- GPU recomendadas: RTX 3090, RTX 4090 y L4 (24 GB) para esta variante; RTX 5090, H100 o superiores para la variante FP8 (~28,8 GiB); A100 80 GB o H100 para BF16 (~54,8 GiB).
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB. En GPUs de 16 GB no cabe esta variante; habría que recurrir a los GGUF del autor (desde 12,1 GiB con `IQ3_M`).
- Opciones de despliegue: vLLM y SGLang para W4A16; llama.cpp, LM Studio y Ollama para los GGUF; transformers como librería base.
- Latencia y throughput: no disponibles en la información proporcionada. La cabeza MTP sugiere ganancias por decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 | 27,8B denso | No disponible | Sí (visión) | Apache-2.0 | Hugging Face, variantes GGUF/FP8/BF16 |
| Qwen2.5-VL-32B | 32B denso | No disponible en esta ficha | Sí (visión) | Apache-2.0 | Hugging Face, ecosistema amplio |
| Gemma 3 27B | 27B denso | No disponible en esta ficha | Sí (visión) | Términos Gemma | Hugging Face, GGUF oficiales |

La comparación con Qwen2.5-VL-32B y Gemma 3 27B se ofrece solo por categoría (modelo denso multimodal de ~27-32B); no se dispone de datos de benchmarks comparables publicados para este modelo, por lo que no se puede establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- La etiqueta "uncensored" implica que el ajuste fino ha reducido los rechazos; en producción esto puede derivar en respuestas inapropiadas o incumplimiento de políticas de contenido. Requiere filtros externos.
- Riesgo de alucinación estándar en modelos de 27B, sin datos de evaluación que lo cuantifiquen.
- Solo se declaran inglés y chino; el rendimiento en castellano no está verificado.
- La longitud de contexto no está documentada; el ejemplo usa 16K, pero el máximo real es desconocido.
- Los benchmarks son autodeclarados por el autor, sin protocolo detallado ni comparación independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por la comunidad.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo "uncensored" exige revisión legal y de cumplimiento según el sector.
- La cuantización W4A16 puede degradar ligeramente tareas sensibles a precisión; el autor reporta coseno mínimo de 0,993940, pero no hay evaluación de tareas finales comparada con BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Modelo base BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Variante FP8: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8
