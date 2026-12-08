# empero-ai/Quark-150M-1M-RL-GGUF

## Resumen

Quark-150M-1M-RL es un modelo de lenguaje de 165 millones de parámetros desarrollado por empero-ai, diseñado específicamente para trabajar con contextos extremadamente largos: hasta 1.048.576 tokens. Se trata de un modelo de investigación que combina un tronco de 16 capas con una arquitectura híbrida poco convencional: 12 capas de atención local con ventana deslizante y convolución corta, más 4 capas de atención global. Esta distribución permite manejar contextos de un millón de tokens con un coste de memoria de caché KV muy contenido, ya que solo las 4 capas globales almacenan el contexto completo.

La versión publicada en este repositorio es la cuantización GGUF del checkpoint RL original, pensada para su uso con llama.cpp. Incluye cuatro archivos con distintos niveles de precisión (F32, BF16, Q8_0 y Q4_K_M) y una matriz de importancia para la cuantización Q4_K_M. El modelo está entrenado principalmente en inglés y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Su relevancia radica en que explora el régimen de contexto ultralargo con un presupuesto de parámetros mínimo (165M), lo que lo convierte en una pieza interesante para investigación sobre atención eficiente, recuperación de información en contextos masivos y evaluación de arquitecturas híbridas local/global. No obstante, su arquitectura `quark` aún no está integrada en las versiones oficiales de llama.cpp, lo que limita su adopción inmediata.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `quark`: 12 capas de atención local (ventana deslizante de 256 tokens + convolución corta de 3 tokens) y 4 capas de atención global |
| Parámetros totales | 165.254.560 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (entrenamiento) |
| Tipos de cuantización | F32, BF16, Q8_0, Q4_K_M |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en Transformers en el repo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura denominada `quark`, que combina atención local con ventana deslizante y convolución corta en 12 de sus 16 capas, reservando 4 capas para atención global completa. Las capas locales solo mantienen una ventana de 256 tokens y un estado de convolución de 3 tokens, independientemente de la longitud del contexto, lo que reduce drásticamente el coste de la caché KV. Las 4 capas globales son las únicas que almacenan el contexto completo; según la model card, con 1M de tokens la caché KV en F16 para esas capas ocupa 4 GiB, más aproximadamente 1 GiB de buffers de cómputo en GPU y 1 GiB en host.

El modelo incorpora varios elementos técnicos destacables: atención con sinks, normalización QK, RoPE con frecuencias YaRN (almacenadas en F32), y tensores de "value residual" (`w_z` / `lam`) que se mantienen en F32 en todas las cuantizaciones. El embedding está atado al lm_head y se conserva en F32 (o BF16 en el archivo BF16). Los detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset y el proceso de RL (tipo de recompensa, algoritmo concreto) no están disponibles en la información proporcionada; la model card solo indica que se trata de una instantánea de un entrenamiento por refuerzo en curso, por lo que pueden aparecer checkpoints posteriores.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat incluida en el GGUF.
- Modo de razonamiento interno: el modelo puede "pensar" en un bloque privado `[MONOLOGUE]` antes de responder; los pensamientos se devuelven en `reasoning_content`. Se puede desactivar con `--reasoning off` o con `chat_template_kwargs: {"enable_thinking": false}`.
- Respuestas directas sin monólogo cuando se desactiva el razonamiento.
- Continuación de texto plano (modo completion).
- Manejo de contextos ultralargos de hasta 1M de tokens, adecuado para tareas de recuperación y resumen sobre documentos masivos.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre atención eficiente: el modelo sirve como banco de pruebas para estudiar cómo se comportan las arquitecturas híbridas local/global con contextos de un millón de tokens, comparando la calidad de recuperación frente a modelos de atención completa.
- Análisis de documentos muy largos: con 1M de tokens de contexto, puede procesar libros completos, expedientes o bases de código extensas en una sola pasada, aunque su tamaño de 165M limita la profundidad del razonamiento.
- Experimentos de recuperación de información (needle-in-a-haystack): útil para evaluar la degradación de la atención a medida que crece el contexto en un modelo pequeño.
- Generación de texto creativo y continuaciones: el modo completion permite generar texto a partir de un prompt sin formato conversacional, adecuado para poesía, relatos cortos o generación de código simple.
- Prototipado de asistentes conversacionales ligeros: su reducido tamaño (182 MiB en Q4_K_M, 244 MiB en Q8_0) permite desplegarlo en entornos con recursos muy limitados, como Raspberry Pi o contenedores pequeños, para pruebas de concepto.
- Evaluación de cuantizaciones: los cuatro archivos permiten medir el impacto de la cuantización en perplejidad y en la divergencia de salidas greedy, con datos concretos en la model card (Q8_0 dentro del 0,2% de F32; Q4_K_M con +3,9% de perplejidad).
- Docencia y experimentación con llama.cpp: sirve para ilustrar el flujo de conversión a GGUF, generación de matriz de importancia y cuantización con una arquitectura no estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente proporciona datos de perplejidad relativos a la cuantización: Q8_0 queda dentro del 0,2% de perplejidad respecto a F32 y es 2,6 veces más pequeño; Q4_K_M pierde un 3,9% de perplejidad y sus salidas greedy divergen tempranamente de F32. No hay cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de contexto largo.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 244 MiB en disco; con `-ngl 99` cabe holgadamente en cualquier GPU consumer. Para contexto completo de 1M de tokens, la caché KV en F16 de las 4 capas globales requiere 4 GiB, más aproximadamente 1 GiB de buffers de GPU y 1 GiB de host.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM para contexto corto; para contexto de 1M se necesitan al menos 5-6 GB de VRAM. Funciona en CPU, y la model card menciona compilación con CUDA, HIP (AMD), Vulkan y Metal (macOS).
- Cabe en GPU consumer: sí, en cualquier RTX 3060 o superior, e incluso en iGPU y CPU para contextos moderados.
- Opciones de despliegue: llama.cpp (rama `quark` del fork de empero-org, ya que la arquitectura no está en upstream), con `llama-cli`, `llama-server` (compatible con OpenAI) y `llama-completion`. No se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles. La model card advierte que en máquinas con muchos núcleos conviene limitar los hilos (`-t 8` a `-t 16`), ya que con 144 vCPU el procesamiento de prompt se ralentizaba unas 40 veces por la parte de CPU del embedding.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quark-150M-1M-RL | 165M | 1.048.576 | Apache 2.0 | GGUF en HF; requiere fork de llama.cpp |
| Modelos pequeños tipo GPT-2 small | ~124M | 1.024 | MIT (GPT-2) | Amplia, en todos los frameworks |
| Modelos tipo Llama 3.2 1B | 1.240M | 131.072 | Llama 3.2 Community License | Amplia, con soporte nativo en llama.cpp |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Quark-150M-1M-RL con alternativas. La comparación se limita a parámetros, contexto y licencia. La principal ventaja diferencial es el contexto de 1M de tokens con solo 165M de parámetros; la principal desventaja es la falta de soporte en llama.cpp upstream y la ausencia de evaluaciones publicadas.

## Limitaciones y advertencias

- El modelo solo está entrenado en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Al ser un modelo de 165M de parámetros, su capacidad de razonamiento, conocimiento factual y coherencia en tareas complejas es limitada; es propenso a alucinaciones, especialmente en contextos largos donde la información relevante puede quedar diluida.
- La arquitectura `quark` no está integrada en llama.cpp upstream: es necesario compilar desde el fork `empero-org/llama.cpp-quark` (rama `quark`) o esperar a que se fusione el PR #34041. Esto supone una barrera importante para producción.
- Es una instantánea de un entrenamiento RL en curso; los checkpoints pueden cambiar y no hay garantía de estabilidad de comportamiento entre versiones.
- La cuantización Q4_K_M degrada la perplejidad un 3,9% y hace divergir las salidas greedy respecto a F32; para resultados fieles al modelo original se recomienda Q8_0 o superior.
- Para reproducir exactamente los resultados de PyTorch en F32 hay que usar `-ctk f32 -ctv f32 -fa off` y `NVIDIA_TF32_OVERRIDE=0`, o ejecutar en CPU.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de benchmarks y de soporte upstream hace desaconsejable su uso en producción sin una evaluación previa exhaustiva.
- El modo de razonamiento (`[MONOLOGUE]`) consume tokens adicionales y puede aumentar la latencia; conviene desactivarlo cuando no sea necesario.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/empero-ai/Quark-150M-1M-RL-GGUF
- Modelo base (pesos Transformers y model card completa): https://huggingface.co/empero-ai/Quark-150M-1M-RL
- Fork de llama.cpp con soporte `quark`: https://github.com/empero-org/llama.cpp-quark/tree/quark
- Pull request de la arquitectura `quark` en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34041
