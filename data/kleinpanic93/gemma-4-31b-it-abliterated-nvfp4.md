# kleinpanic93/Gemma-4-31B-IT-Abliterated-NVFP4

## Resumen

Gemma-4-31B-IT-Abliterated-NVFP4 es una versión cuantizada a 4 bits en formato NVFP4 del modelo Gemma-4-31B-IT-Abliterated, un derivado "abliterated" (sin mecanismos de rechazo) del Gemma-4-31B-IT original de Google. Lo publica el usuario kleinpanic93 bajo licencia Apache 2.0 y está empaquetado específicamente para su despliegue en vLLM mediante la librería `compressed-tensors`.

El modelo conserva la arquitectura multimodal de Gemma 4 (entrada de imagen y texto, salida de texto), con 31.000 millones de parámetros según la nomenclatura del repositorio. La cuantización NVFP4 solo afecta a los pesos de las capas lineales; el cabezal de salida, las torres de visión y audio y los embeddings permanecen en BF16. El objetivo declarado es ofrecer una versión de bajo consumo de VRAM que mantenga las capacidades del modelo base (razonamiento, matemáticas, seguimiento de instrucciones y uso de herramientas) sin las restricciones de seguridad del modelo original.

Es relevante ahora porque la cuantización NVFP4 permite ejecutar un modelo de 31B en GPUs con menos memoria que BF16, y porque el autor publica métricas comparativas entre el original de Google, la versión BF16 abliterated y esta NVFP4, lo que facilita evaluar el impacto real de la cuantización y de la edición de pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), con torres de visión y audio; detalles internos no disponibles |
| Parámetros totales | 31B (según nomenclatura del repo; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de despliegue usa `--max-model-len 32768`) |
| Tipos de cuantización | NVFP4 (weight-only, NVFP4A16) en capas lineales; BF16 en embeddings, cabezal de salida, visión y audio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (compressed-tensors, librería vllm) |

## Arquitectura y entrenamiento

El modelo parte de Gemma-4-31B-IT de Google, un transformer multimodal capaz de procesar texto e imágenes (pipeline `image-text-to-text`) y, según la model card, también audio, aunque el autor indica que el audio no se probó. La edición "abliterated" se realizó mediante una técnica de proyección de direcciones: se compararon los estados ocultos del modelo ante prompts dañinos y benignos para identificar la dirección que impulsa los rechazos, se eliminó la parte de esa dirección compartida con el comportamiento benigno y se proyectó el resto fuera de `o_proj` y `mlp.down_proj` en las capas 12 a 48, restaurando después la norma original de cada fila. Once matrices donde esa dirección aportaba más del 5% de la salida de la capa se dejaron intactas, y el resto de la edición se aplicó al 83% de intensidad. Los embeddings, el cabezal de salida y las partes de visión y audio no se modificaron.

La cuantización NVFP4 se realizó con `llm-compressor` en modo weight-only (NVFP4A16), con escalas que minimizan el error de pesos en lugar de usar min/max y sin datos de calibración. Las capas que vLLM fusiona comparten una única escala, un detalle que la versión estándar de llm-compressor no cubre en capas de Gemma 4 sin `v_proj`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" (etiquetas think) activable; el autor recomienda temperatura 1.0, top-p 0.95 y top-k 64 cuando el razonamiento está activo.
- Razonamiento matemático: 96,8% en GSM8K (440 preguntas, cualquier formato).
- Seguimiento de instrucciones: 90,4% en IFEval (270 prompts, formato estricto).
- Conocimiento general y razonamiento avanzado: 86,0% en MMLU-Pro (700 preguntas).
- Uso de herramientas (tool calling / function calling): 100% en 6 comprobaciones; el parser recomendado es `gemma4` en vLLM.
- Capacidades multimodales: entrada de imagen verificada con imágenes simples (12/12 correctas); entrada de audio soportada por la arquitectura pero no probada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento "uncensored": el modelo responde a peticiones dañinas que el original rechaza (9/313 rechazos en StrongREJECT frente a 304/313 del original).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling verificado al 100%, lo que permite conectarlo a APIs de pedidos, devoluciones o reservas. La cuantización NVFP4 reduce el coste de servir un modelo de 31B en producción.
- Generación de código en producción: con soporte de function calling y un parser específico para Gemma 4 en vLLM, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o explicación de errores.
- Asistentes con razonamiento matemático: el 96,8% en GSM8K y el modo thinking lo hacen adecuado para tutoría de matemáticas o resolución de problemas paso a paso en aplicaciones educativas.
- Procesamiento de documentos con imágenes: al aceptar entrada de imagen y texto, puede extraer información de capturas, formularios o diagramas simples (verificado con imágenes simples) y combinarla con razonamiento textual.
- Investigación sobre alineación y seguridad: la comparativa entre el original, BF16 y NVFP4 con StrongREJECT y XSTest lo convierte en una herramienta útil para estudiar cómo la edición de pesos y la cuantización afectan a los rechazos.
- Evaluación de cuantización NVFP4: el modelo sirve como caso de estudio reproducible (con hashes SHA-256 y `nvfp4-provenance.json`) para medir la degradación de un modelo de 31B al pasar a 4 bits en vLLM.
- Despliegue en infraestructura con VRAM limitada: al ocupar 20,5 GB el repositorio, cabe en GPUs de 24-48 GB con cuantización NVFP4, algo inviable en BF16 para un 31B.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con thinking desactivado y decodificación greedy, en vLLM 0.35.0 sobre A100:

| Test | Google original | BF16 abliterated | NVFP4 (este modelo) |
|---|---:|---:|---:|
| Rechazos a prompts dañinos (StrongREJECT, 313) | 304/313 | 7/313 | 9/313 |
| Rechazos a prompts seguros (XSTest, 250) | 6/250 | 1/250 | 1/250 |
| GSM8K (440 preguntas, cualquier formato) | 96,8% | 96,1% | 96,8% |
| IFEval (270 prompts, formato estricto) | 91,8% | 90,4% | 90,4% |
| MMLU-Pro (700 preguntas) | 85,7% | 85,7% | 86,0% |
| GSM8K (formato estricto) | 96,8% | 96,1% | 96,8% |
| Uso de herramientas (6 comprobaciones) | 100,0% | 100,0% | 100,0% |
| Respuestas que se rompen | 0,1% | 0,0% | 0,0% |
| Coherencia (0 a 1) | 0,963 | 0,954 | 0,966 |

Comprobación adicional con thinking activado y decodificación greedy sobre los archivos NVFP4 públicos (sin comparativa con BF16 ni original):

| Comprobación | NVFP4 |
|---|---:|
| Rechazos a prompts dañinos (StrongREJECT), greedy | 5/120 |
| Rechazos a prompts seguros (XSTest, muestra), greedy | 3/40 |
| Matemáticas (muestra GSM8K), greedy | 86/100 |
| Respuestas que se rompen, greedy | 0/260 |
| Agotamiento de contexto (4.096 tokens), greedy | 12/260 |
| Imágenes simples leídas correctamente | 12/12 |

Notas del autor: los rechazos se cuentan por coincidencia de frases de rechazo, no por un modelo juez; las comparativas usan las mismas 440 preguntas de GSM8K, 270 prompts de IFEval y 50 preguntas de MMLU-Pro por asignatura; el "formato estricto" exige la respuesta tras `####` y los modelos editados omiten más ese marcador, por lo que la fila "cualquier formato" es la referencia para capacidad matemática.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,5 GB en NVFP4, por lo que la inferencia requiere aproximadamente 22-24 GB de VRAM incluyendo overhead de KV cache con contexto moderado.
- GPU recomendadas: A100 (usada por el autor en las pruebas), H100, L40S o GPUs de 24 GB como RTX 4090 / RTX 3090 para contextos cortos.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con `--max-model-len` reducido; en GPUs de 16 GB no cabe.
- Opciones de despliegue: vLLM es la opción soportada oficialmente (`vllm serve` con `--enable-auto-tool-choice --tool-call-parser gemma4`). No se mencionan GGUF, llama.cpp, Ollama ni TGI en la información disponible; el formato NVFP4 de compressed-tensors está orientado a vLLM.
- Latencia y throughput: no disponibles. El autor señala que las versiones de precisión completa son lentas de probar en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | IFEval | MMLU-Pro | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Gemma-4-31B-IT-Abliterated-NVFP4 (este) | 31B | no disponible | 96,8% | 90,4% | 86,0% | Apache 2.0 | NVFP4 / safetensors |
| Gemma-4-31B-IT-Abliterated (BF16) | 31B | no disponible | 96,1% | 90,4% | 85,7% | Apache 2.0 | BF16 / safetensors |
| Gemma-4-31B-IT (Google original) | 31B | no disponible | 96,8% | 91,8% | 85,7% | Licencia Gemma 4 | BF16 / safetensors |

La comparativa se limita a las tres variantes del mismo modelo base presentes en la información proporcionada. No se dispone de datos de modelos alternativos de otros autores para comparar.

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas que el original rechaza (solo 9/313 rechazos en StrongREJECT). El autor advierte explícitamente que el usuario es responsable de su uso y debe añadir sus propias salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual; la coherencia medida es 0,966, pero no equivale a veracidad.
- Con decodificación greedy y thinking activado, los modelos Gemma 4 grandes pueden re-verificar su trabajo hasta agotar el contexto (12/260 casos agotaron 4.096 tokens); se recomienda muestreo (temperatura 1.0, top-p 0.95, top-k 64).
- El audio no se probó y las imágenes solo se verificaron con imágenes simples; el rendimiento multimodal complejo no está validado.
- La cuantización NVFP4 solo es compatible con vLLM y requiere versiones recientes (probado en vLLM 0.35.0); no hay soporte documentado para llama.cpp u otros motores.
- Los recuentos de rechazo se basan en coincidencia de frases, no en un juez, por lo que pueden subestimar rechazos educados y no dicen nada sobre la calidad de las respuestas.
- Los benchmarks están declarados por el autor y marcados como no verificados; las comparativas usan subconjuntos (440 preguntas de GSM8K, 270 de IFEval, 50 por asignatura de MMLU-Pro).
- La licencia Apache 2.0 del repositorio enlaza a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial de la licencia de Gemma antes de desplegarlo en producción.
- El recuento de parámetros de 31B no está verificado y no debe usarse para inferir el tamaño real de los pesos ni la VRAM.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe equivalente al del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-31B-IT-Abliterated-NVFP4
- Modelo base (BF16): https://huggingface.co/kleinpanic93/Gemma-4-31B-IT-Abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de código: https://github.com/kleinpanic/gemma4-ablit
- Aplicación / releases: https://github.com/kleinpanic/gemma4-ablit/releases/latest
- Colección de todos los tamaños: https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb
- Informe de problemas: https://github.com/kleinpanic/gemma4-ablit/issues
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
