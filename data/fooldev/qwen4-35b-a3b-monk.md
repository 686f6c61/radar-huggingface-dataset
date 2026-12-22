# FoolDev/Qwen4-35B-A3B-MONK

## Resumen

Legion-35B-A3B-MONK (publicado en el repositorio `FoolDev/Qwen4-35B-A3B-MONK`) es un fine-tune "abliterado" del modelo multimodal Qwen4-Exp 35B-A3B de Qwen, una arquitectura MoE de tipo vision-language. El autor, FoolDev, aplica una edición de pesos sin entrenamiento (abliteration) para eliminar la dirección de rechazo del decodificador, de modo que el modelo responde a peticiones que el modelo base declinaría.

El modelo conserva la arquitectura híbrida del base: 40 capas con 10 de atención completa y 30 de atención lineal gated-DeltaNet, 256 expertos con 8 enrutados más 1 compartido por token, hyper-connections de 4 flujos y una tabla de embeddings n-gram PLE. El contexto nativo es de 1.048.576 tokens y el checkpoint incluye el tower de visión completo (1.466 tensores, ~113,6 GB en bf16), aunque la abliteración solo se aplicó a los tensores que escriben en el residual del modelo de lenguaje.

Es relevante ahora porque demuestra que es posible modificar el comportamiento de rechazo de un VLM MoE de última generación mediante una edición directa de 121 tensores, sin fine-tuning ni cambios de arquitectura, y porque el autor publica además versiones GGUF (solo del LM) y una plantilla de chat para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-Exp MoE vision-language (`Qwen4MoeForConditionalGeneration`), híbrida: 10 capas de atención completa + 30 de atención lineal gated-DeltaNet, RoPE parcial (0.25) |
| Parametros totales | ~57B (incluye la tabla n-gram PLE); 1.466 tensores, ~113,6 GB en bf16 |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (Q4_K_M disponible en el repo); safetensors en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF |

Otros datos técnicos: hidden 2048, head_dim 256, 16 cabezas de atención / 2 KV, vocabulario 248.320, `hc_count=4`, arquitectura GGUF `qwen4exp`.

## Arquitectura y entrenamiento

El modelo base Qwen4-Exp no es un decoder estándar. Combina atención híbrida (una capa de atención completa cada cuatro, con RoPE parcial de 0.25; las 30 restantes usan gated-DeltaNet lineal, de modo que solo 10 capas mantienen KV cache creciente), un MoE disperso de 256 expertos con 8 enrutados más 1 compartido por token, hyper-connections de 4 flujos de 8192 dimensiones colapsados a 2048 en el mixer final, y una tabla de embedding n-gram PLE que constituye la mayor parte del recuento de ~57B parámetros. El checkpoint incluye además una cabeza auxiliar MTP de 31 tensores.

El proceso de abliteration, realizado con la herramienta `monk` (reimplementación en Rust del flujo de `heretic`), sigue el enfoque de projected-abliteration: se ejecuta el modelo sobre prompts contrastivos dañinos/inocuos, se estima la dirección de rechazo como la diferencia normalizada de activaciones medias en la capa más separadora (capa 20 en esta ejecución) y se ortogonaliza esa dirección en todos los tensores que escriben en el residual: embedding de entrada, `o_proj` de atención completa, `out_proj` de atención lineal, `down_proj` de expertos compartidos y `down_proj` fusionado de cada experto enrutado. En total, 121 tensores de las 40 capas del decodificador. No se añadieron pesos, no hubo fine-tuning y la arquitectura no cambió. El tower de visión y la cabeza MTP quedaron sin abliterar por diseño.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y vídeo (pipeline `image-text-to-text`, tower de visión completo en el checkpoint safetensors).
- Capacidad MoE de alta dispersión: ~3B parámetros activos por token con capacidad de 35B-A3B.
- Contexto muy largo (1.048.576 tokens) con coste de KV reducido por la atención lineal.
- Respuestas a peticiones que el modelo base rechazaría (abliteration del decodificador).
- La model card menciona la plantilla de chat `chat_template.jinja` para uso conversacional.
- Soporte de tool calling / function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con historial extenso aprovechando la ventana de 1.048.576 tokens y el bajo coste de KV de las 30 capas de atención lineal.
- Análisis de documentos con imágenes: extracción y razonamiento sobre capturas, diagramas o páginas escaneadas usando el tower de visión del checkpoint safetensors (requiere emparejarlo con el `AutoProcessor` del modelo base).
- Investigación en seguridad de IA: estudio de los efectos de la abliteration sobre la dirección de rechazo, comparando el comportamiento del modelo base frente a esta variante.
- Evaluación de robustez de filtros: análisis de cómo responde un VLM abliterado a prompts sensibles en entornos controlados de red-teaming.
- Despliegue local en estación de trabajo: mediante GGUF Q4_K_M con Ollama (≥ 0.40.21) u `ogre`, para chat de texto con contexto configurable (por ejemplo, 32.768 tokens).
- Generación de código y asistencia técnica en entornos donde se quiere evitar restricciones de rechazo del modelo base, siempre bajo revisión humana.
- Prototipado de agentes multimodales: el modelo puede servir como núcleo de un pipeline que recibe imagen y texto y produce respuestas largas con contexto extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~113,6 GB solo de pesos (1.466 tensores), más KV cache y activaciones. No cabe en una GPU consumer.
- GGUF Q4_K_M: el repo publica una cuantización Q4_K_M del modelo de lenguaje; el tamaño exacto del archivo no está disponible en la información proporcionada. Con ~57B parámetros totales y cuantización de 4 bits, la estimación orientativa ronda los 30-35 GB, pero el dato no está confirmado en la model card.
- GPU recomendadas: para bf16, configuraciones multi-GPU tipo A100 80GB / H100 80GB. Para GGUF Q4_K_M, GPUs con 48 GB o más (por ejemplo, RTX A6000, L40S, A100) o reparto CPU/GPU con llama.cpp.
- No cabe en GPU consumer de 24 GB ni similares con el modelo completo; el GGUF Q4_K_M tampoco cabe en 24 GB.
- Opciones de despliegue: Ollama (≥ 0.40.21, que incluye llama.cpp b12973 o superior), `llama-server` de llama.cpp con runtime qwen4-capaz, `ogre` (servidor compatible con Ollama), y transformers con `AutoTokenizer` + `apply_chat_template` para texto.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Nota de runtime: versiones antiguas de llama.cpp fallan con `unknown pre-tokenizer type: 'qwen4'`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Notas |
|---|---|---|---|---|---|
| Legion-35B-A3B-MONK (este) | ~57B totales, ~3B activos | 1.048.576 | Sí (safetensors; GGUF solo LM) | Apache 2.0 | Abliterado con `monk` |
| Qwen4-35B-A3B (base) | ~57B totales, ~3B activos | 1.048.576 | Sí | Apache 2.0 | Modelo base sin abliterar |
| Janus-35B-HERETIC (FoolDev) | no disponible | no disponible | no disponible | no disponible | Hermano del mismo autor, abliterado con heretic |
| Thanatos-27B-HERETIC (FoolDev) | no disponible | no disponible | no disponible | no disponible | Hermano del mismo autor, abliterado con heretic |

Los datos de benchmarks comparativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo del decodificador: el modelo puede generar contenido dañino, ilegal o inseguro que el base rechazaría. Requiere filtros externos y supervisión en producción.
- El tower de visión y la cabeza MTP no están abliterados; el comportamiento multimodal puede diferir del comportamiento textual.
- El repo no incluye preprocesador de imagen: para entrada de imagen/vídeo hay que emparejarlo con `AutoProcessor.from_pretrained("Qwen/Qwen4-35B-A3B")`.
- El GGUF publicado es solo del modelo de lenguaje; no incluye el tower de visión.
- Los idiomas soportados no están documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; los modelos abliterados pueden mostrar cambios en la calibración de respuestas.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Requiere runtimes recientes (llama.cpp b12973+ / Ollama ≥ 0.40.21); versiones anteriores fallan al cargar el tokenizador qwen4.
- El recuento de parámetros del repo no está verificado; el tamaño de pesos y la VRAM deben tomarse de la model card (~113,6 GB bf16), no del recuento automático.
- El modelo es un fine-tune no oficial de Qwen4-Exp; no está respaldado por Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/FoolDev/Qwen4-35B-A3B-MONK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta monk: https://github.com/foolish-dev/monk
- Herramienta heretic: https://github.com/p-e-w/heretic
- Servidor ogre: https://github.com/foolish-dev/ogre
- Blog de projected-abliteration: https://huggingface.co/blog/grimjim/projected-abliteration
- Modelo hermano Janus-35B-HERETIC: https://huggingface.co/FoolDev/Janus-35B-HERETIC
- Modelo hermano Thanatos-27B-HERETIC: https://huggingface.co/FoolDev/Thanatos-27B-HERETIC
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
