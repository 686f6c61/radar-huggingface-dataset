# LinaTea/Qwen3.5-0.8B-Base-Native1M-GGUF

## Resumen

Qwen3.5-0.8B-Base-Native1M-GGUF es una conversión a formato GGUF del modelo base Qwen3.5-0.8B de Alibaba Qwen, publicada por el usuario LinaTea. Se trata de un modelo transformer denso de aproximadamente 752 millones de parámetros (0,8B nominales) que destaca por incorporar una ventana de contexto nativa de 1.048.576 tokens (1M), configurada mediante RoPE con `rope_theta = 1e7` y `partial_rotary_factor = 0.25`, sin escalado YaRN añadido.

El paquete incluye tres artefactos: el modelo de texto en F16 (~1,5 GB), una cuantización Q4_0 (~479 MB, 5,2 bits por peso) y un proyector multimodal `mmproj` en F16 (~198 MB) que habilita la torre de visión original del modelo base. La relevancia de esta ficha radica en que permite ejecutar un modelo de contexto extremo en hardware muy modesto, incluyendo GPUs de 4 GB o incluso CPU, gracias al uso de KV cache cuantizada (q4_0) y a la opción de mantener la caché en RAM del host.

Es importante subrayar que se trata de un modelo **base sin post-entrenamiento**: no ha pasado por RLHF, DPO ni ajuste de instrucciones, y el autor indica explícitamente que el uso de herramientas (tool calling) no está soportado. Por tanto, es adecuado para fine-tuning, experimentación con contexto largo y evaluación de arquitecturas, no como asistente listo para producción conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), con torre de visión multimodal opcional vía `mmproj` |
| Parametros totales | 752.393.024 (~0,75B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`), RoPE nativo con `rope_theta = 1e7`, `partial_rotary_factor = 0.25`, sin YaRN |
| Tipos de cuantizacion | F16 y Q4_0 (5,2 BPW, activaciones Q8_0 en runtime); KV cache cuantizable a q4_0 |
| Idiomas soportados | no disponible (el modelo base Qwen suele ser multilingüe, pero no se documenta en esta ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16, Q4_0) + mmproj GGUF (F16) |
| Tamano del repo | 2,2 GB |
| Descargas | 663 |
| Fecha de publicacion | 2026-12-05 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3.5, con 752 millones de parámetros y atención con RoPE parcial (`partial_rotary_factor = 0.25`), lo que implica que solo una fracción de las dimensiones de cada cabeza recibe codificación posicional rotatoria. Esta configuración, junto con un `rope_theta` elevado de 1e7, es la que permite sostener un contexto nativo de 1M tokens sin recurrir a técnicas de extensión como YaRN. El modelo incorpora además una torre de visión multimodal que se activa cargando el fichero `mmproj` junto con los pesos de texto.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si hubo fases de RLHF, DPO o ajuste de instrucciones. El autor indica de forma explícita que **no se ha aplicado post-entrenamiento** al modelo base, por lo que se trata de un checkpoint puro de pre-entrenamiento. La conversión a GGUF preserva la configuración RoPE original y no introduce escalado YaRN, lo que garantiza que el comportamiento en contexto largo sea el nativo del modelo base.

## Capacidades

- Generación de texto autoregresiva en modo base (completado, no instrucciones).
- Razonamiento y modelado de lenguaje general heredado del pre-entrenamiento de Qwen3.5.
- Capacidad de visión artificial al cargar el proyector `mmproj` (descripción de imágenes, respuesta a preguntas visuales).
- Manejo de contexto extremadamente largo (hasta 1M tokens) con KV cache cuantizada.
- Soporte de cuantización agresiva (Q4_0 con activaciones Q8_0) manteniendo coherencia en llama.cpp.
- Ejecución en CPU pura o en GPU de gama baja mediante `llama.cpp`.
- No soporta tool calling ni function calling (indicado por el autor).
- No soporta modo "thinking" ni etiquetas think (es modelo base).
- Capacidades multilingües: no documentadas en esta ficha; dependen del modelo base Qwen3.5.

## Casos de uso

- **Procesamiento de documentos largos en local**: cargar contratos, libros técnicos o expedientes de cientos de miles de tokens en una sola pasada de 1M de contexto, usando Q4_0 con KV cache en RAM del host para no agotar la VRAM.
- **Fine-tuning y research sobre contexto largo**: al ser un modelo base sin post-entrenamiento, sirve como punto de partida para experimentos de adaptación (LoRA, SFT) en tareas que requieran ventanas de contexto muy grandes.
- **Prototipado de pipelines RAG con ventanas masivas**: en lugar de trocear documentos en fragmentos pequeños, se puede alimentar el corpus completo y evaluar la calidad de recuperación implícita del modelo.
- **Análisis de imágenes con modelo pequeño**: usando `llama-mtmd-cli` con el `mmproj`, se pueden hacer tareas de captioning, VQA o clasificación visual en hardware de 4 GB.
- **Despliegue en entornos con recursos limitados**: el Q4_0 de 479 MB cabe en cualquier portátil y permite ejecutar inferencia en CPU con `-ngl 0`, útil para demos, docencia o entornos air-gapped.
- **Evaluación comparativa de cuantizaciones**: el paquete incluye F16 y Q4_0 del mismo checkpoint, lo que facilita estudios de degradación por cuantización en tareas de contexto largo.
- **Generación de código asistida en local (experimental)**: aunque no es un modelo instruct, puede usarse para completado de código en editores con integración llama.cpp, siempre que se asuma la falta de alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**:
  - F16: ~1,5 GB de pesos + KV cache (depende del contexto; a 1M tokens con q4_0 la KV es de varios GB).
  - Q4_0: ~479 MB de pesos + KV cache.
- **GPU recomendadas**:
  - RTX 4090 / A100 / H100: pueden alojar contexto completo en VRAM con KV q4_0.
  - GPUs de 4 GB (p. ej. GTX 1650, RTX 3050 laptop): el autor documenta 262K tokens completamente en GPU con `-ngl 99`.
  - Para 512K–1M tokens en 4 GB: usar `-nkvo` para mantener la KV cache en RAM del host.
- **CPU**: ejecución viable con `-ngl 0 -t 16`; el ejemplo del autor usa `-c 1048575 -ctk q4_0 -ctv q4_0 -fa on`.
- **Opciones de despliegue**: `llama.cpp` (`llama-cli`, `llama-mtmd-cli`), y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, text-generation-webui) siempre que soporte la configuración RoPE y la KV cuantizada.
- **Latencia y throughput**: no disponibles en la información proporcionada. Dependerán fuertemente del hardware y del contexto utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LinaTea/Qwen3.5-0.8B-Base-Native1M-GGUF | 752M | 1.048.576 | Apache-2.0 | GGUF (F16, Q4_0) + mmproj | Base sin post-entrenamiento, multimodal opcional |
| Qwen/Qwen3.5-0.8B (base original) | ~0,8B | no disponible en esta ficha | Apache-2.0 (presumible) | safetensors | Checkpoint original del que deriva esta conversión |
| LinaTea/Qwen3.5-0.8B-Base-Native1M | ~0,8B | 1M | Apache-2.0 | safetensors | Versión no cuantizada del mismo modelo |
| Alternativas de ~1B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- **Modelo base sin alineación**: no ha pasado por RLHF/DPO/SFT, por lo que no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes o no deseadas en formato conversacional.
- **Sin soporte de tool calling**: el autor lo indica explícitamente; no usar en pipelines de agentes que dependan de function calling.
- **Riesgo de alucinación**: al no estar alineado, la tasa de afirmaciones inventadas puede ser alta, especialmente en tareas factuales.
- **Contexto de 1M sin YaRN**: el rendimiento efectivo en la parte más alta de la ventana puede degradarse; el modelo no incorpora técnicas de extensión que mitiguen la pérdida de atención en posiciones lejanas.
- **Idiomas no documentados**: no se especifica la cobertura lingüística en esta ficha; asumir la del modelo base Qwen3.5 sin garantías.
- **Licencia Apache-2.0**: permite uso comercial, pero al ser un modelo base sin alineación, el despliegue en producción requeriría post-entrenamiento propio y evaluación de sesgos.
- **Sesgos**: no documentados en la información disponible; heredables del corpus de pre-entrenamiento de Qwen3.5.
- **Cuantización Q4_0**: puede introducir degradación adicional en tareas sensibles; el paquete incluye F16 para comparación.
- **KV cache en RAM**: para contextos >262K en GPUs de 4 GB hay que usar `-nkvo`, lo que reduce el throughput.
- **Fecha de publicación futura (2026-12-05)**: verificar la vigencia y posibles actualizaciones del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/LinaTea/Qwen3.5-0.8B-Base-Native1M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Versión no cuantizada: https://huggingface.co/LinaTea/Qwen3.5-0.8B-Base-Native1M
- llama.cpp (repositorio de referencia para ejecución): https://github.com/ggerganov/llama.cpp
- Papers, blogs, demos o repos adicionales: no disponibles en la información proporcionada.
