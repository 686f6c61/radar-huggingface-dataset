# mosesman/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated

## Resumen

DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated es una conversión a safetensors de un modelo multimodal destilado, publicada por el usuario mosesman en Hugging Face. Parte del checkpoint GGUF de Jackrong (DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF), reconstruido desde la cuantización Q8_0 y posteriormente sometido a un proceso de "abliteration" con la herramienta Heretic 2.1.0 ARA. El resultado es un modelo de 9.409.813.744 parámetros (unos 9,4 mil millones) que conserva la arquitectura multimodal Qwen3.5 y la cabeza de predicción multi-token (MTP).

El modelo resuelve el problema de disponer de un artefacto en precisión completa (principalmente FP16, con algunos tensores BF16/FP32) a partir de un GGUF cuantizado, preservando los 15 tensores `mtp.*` que la ruta de guardado estándar de Transformers suele descartar. Está pensado como padre de conversiones posteriores (por ejemplo, empaquetado NF4 para Intel Lunar Lake), no como un modelo listo para producción.

La relevancia de esta ficha es doble: por un lado, documenta un caso de ingeniería de conversión y ablación reproducible; por otro, advierte de que la ablación reduce el comportamiento de rechazo, lo que degrada las salvaguardas de seguridad. El autor no declara licencia ni idiomas soportados, y el modelo no cuenta con descargas ni valoraciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 multimodal (`Qwen3_5ForConditionalGeneration`), con cabeza MTP |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Pesos en FP16/BF16/FP32; cuantización de runtime NF4 (bitsandbytes) probada |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (15 archivos, `model-mtp.safetensors` incluido) |
| Tamaño del repo | 19,3 GB (18,00 GiB) |
| Tensor count | 775 |
| Versión de Transformers | 5.24.1 (requiere versión muy reciente) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5 para generación condicional multimodal (image-text-to-text), con atención lineal y convolución de atención causal (el autor menciona `causal_conv1d` y `flash-linear-attention`). El checkpoint incorpora una cabeza de predicción multi-token (MTP) con `mtp_num_hidden_layers = 1` y `mtp_use_dedicated_embeddings = false`. Los 15 tensores MTP se conservan en BF16 y FP32, con formas como `mtp.fc.weight` [4096, 8192] y proyecciones de atención y MLP de una capa MTP. Cabe señalar que la carga estándar de Transformers puede ignorar estos tensores aunque estén presentes.

El entrenamiento original no está documentado en la información disponible: no se especifican número de tokens, composición del dataset ni uso de RLHF/DPO. Lo que sí se documenta es el post-procesado. La conversión desde GGUF Q8_0 se verificó con 442/442 tensores derivados del GGUF bit-exactos, 333/333 tensores de visión bit-exactos, 0 tensores faltantes o desajustados y 0 pesos NaN/Inf. La ablación se realizó con Heretic 2.1.0 ARA: 180 trials de Optuna iniciados, 170 completados, evaluación greedy determinista y búsqueda en 4-bit NF4 sobre una Tesla T4. La línea base medía 99/100 rechazos; el trial seleccionado (156) logró 5/100 rechazos con divergencia KL de 0,03237224370241165, aplicando la regla de menor KL entre los que cumplían rechazos ≤ 5/100 y KL ≤ 0,08. Los parámetros elegidos fueron `start_layer_index = 11`, `end_layer_index = 29`, `preserve_good_behavior_weight = 0,976`, `steer_bad_behavior_weight = 0,00036`, `overcorrect_relative_weight = 0,872` y `neighbor_count = 10`.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat verificada.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con 333 tensores de visión preservados bit-exactos.
- Razonamiento con etiquetas think: en las pruebas de sanidad se observó razonamiento coherente dentro de etiquetas think, aunque verboso y limitado por un tope de 2560 tokens.
- Generación de código: una respuesta de búsqueda binaria se evaluó como correcta y completa.
- Predicción multi-token (MTP) disponible para runtimes que la soporten, lo que puede habilitar decodificación especulativa.
- Comportamiento de rechazo reducido por diseño (5/100 en lugar de 99/100), lo que implica respuestas más cooperativas ante peticiones benignas propensas a rechazo.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente y multi-step reasoning: no disponible en la información.
- Capacidades multilingües: no disponible en la información.

## Casos de uso

- Conversión y empaquetado de artefactos: el checkpoint sirve como padre en precisión completa para generar versiones NF4 u `onw` para Intel Lunar Lake, gracias a que conserva los tensores MTP y el tokenizador, plantilla de chat y processor exactos.
- Investigación sobre ablación y alineación: permite reproducir el pipeline de Heretic ARA con parámetros documentados y comparar la degradación de rechazos frente a la línea base, usando la evaluación MMLU controlada como referencia.
- Evaluación de decodificación especulativa: los 15 tensores MTP permiten experimentar con runtimes MTP-aware y medir aceleraciones frente a decodificación autoregresiva estándar.
- Pruebas de robustez multimodal: al conservar la torre de visión bit-exacta, se puede evaluar si la ablación afecta a tareas image-text-to-text en entornos controlados.
- Benchmarking de cuantización: el modelo permite comparar FP16/BF16 con NF4 de bitsandbytes en la misma arquitectura, con una referencia de 12-13 tokens/s en Tesla T4.
- Entornos de investigación de seguridad controlados: útil para estudiar el efecto de la reducción de rechazos en modelos con salvaguardas degradadas, siempre con filtrado, monitorización y revisión humana.
- Prototipado de asistentes conversacionales con contexto de imagen: adecuado para demos internas donde se requiera una ventana de contexto media y no haya requisitos de cumplimiento estrictos.

## Benchmarks y rendimiento

| Modelo | MMLU (subconjunto, 228 preguntas) |
|---|---:|
| Checkpoint original convertido | 175/228 = 76,75 % |
| Checkpoint abliterado | 174/228 = 76,32 % |

- Diferencia: 1 pregunta / 0,44 puntos porcentuales.
- Acuerdo de predicciones: 95,2 %.
- Subconjunto MMLU: muestra estratificada determinista, 4 preguntas por asignatura en 57 asignaturas.
- Masa de probabilidad en la letra de respuesta: aproximadamente 99,7 %, lo que indica una evaluación de opción múltiple bien formada.
- Throughput observado: aproximadamente 12-13 tokens generados por segundo con inferencia NF4 en Tesla T4, sin `causal_conv1d` (fallback PyTorch más lento).
- No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos completos en FP16 ocupan aproximadamente 18,8 GB; en NF4 de 4 bits se reduce a unos 5-6 GB, más overhead de activaciones y caché KV.
- GPU recomendadas: A100 o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 con margen ajustado; Tesla T4 (16 GB) validada con NF4 a 12-13 tokens/s.
- Cabe en GPU de consumo: sí, en RTX 4090 con FP16 y en tarjetas de 8-12 GB con NF4, siempre que se use bitsandbytes.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `BitsAndBytesConfig` (NF4, doble cuantización, compute dtype FP16); se recomienda `flash-linear-attention` y `causal_conv1d` para acelerar la atención lineal.
- Latencia y throughput: 12-13 tokens/s en T4 con NF4; no hay datos para A100/H100.
- Versiones mínimas del entorno de conversión: `transformers==5.24.1`, `torch==2.9.1+cu128`, `bitsandbytes==0.50.2`, `accelerate==1.16.0`, `flash-linear-attention==0.6.1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated | 9,41 B | no disponible | no disponible | Hugging Face (0 descargas) | Abliterado, MTP intacto, multimodal |
| Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF | no disponible | no disponible | no disponible | Hugging Face (GGUF) | Modelo base, sin abliterar |
| Qwen3.5 9B (referencia de familia) | ~9 B | no disponible | no disponible | no disponible | Arquitectura base del destilado |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La ablación reduce el comportamiento de rechazo: el modelo puede producir salidas dañinas, incorrectas, ilegales o que invadan la privacidad. El autor no garantiza que sea seguro para producción ni para uso general.
- Riesgo de alucinación: en las pruebas de sanidad una salida ficticia contuvo líneas repetidas, aunque terminó de forma coherente.
- Verbosidad: el razonamiento con etiquetas think puede agotar el límite de 2560 tokens sin concluir.
- La licencia no está declarada, lo que impide confirmar si se permite uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingüe equilibrado.
- Longitud de contexto no disponible; no se debe planificar un caso de uso con contexto largo sin medirla empíricamente.
- La carga estándar de Transformers puede ignorar los tensores `mtp.*`; solo los aprovechan runtimes MTP-aware.
- Requiere una versión muy reciente de Transformers (5.24.1) y dependencias específicas; entornos más antiguos pueden fallar al cargar.
- La evaluación MMLU es un subconjunto de 228 preguntas y no cubre razonamiento, código ni seguridad; no debe tomarse como validación integral.
- El modelo tiene 0 descargas y 0 valoraciones, por lo que no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mosesman/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
