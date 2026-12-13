# gizai/Qwen3-VL-4B-L35-gizstack

## Resumen

Qwen3-VL-4B-L35-gizstack es un paquete de pesos preconvertidos del modelo Qwen/Qwen3-VL-4B-Instruct, publicado por el autor gizai dentro de su ecosistema GizStack. No se trata de un checkpoint estándar en safetensors, GGUF o FP8: es un formato propietario de GizStack (denominado gizstack) que empaqueta las 35 primeras capas del transformer en un formato de códec de 8 bits más una torre de visión de 831 MB, con un total de 3.949.167.360 parámetros y 5,2 GB de repositorio. Su propósito no es la inferencia conversacional generalista, sino actuar como codificador de texto multimodal compartido para los modelos de generación y edición de imagen FLUX.3 [klein] y Krea 2 Turbo.

El modelo base, Qwen3-VL-4B-Instruct, es un transformer multimodal de la familia Qwen3-VL desarrollado por Alibaba Qwen, con capacidades de visión-lenguaje, tool calling y soporte multilingüe (inglés, chino, coreano, japonés). Esta conversión concreta se distribuye bajo licencia Apache-2.0 y está pensada para ejecutarse con los motores de inferencia `@giz/llm` y `@giz/ai-media` de GizStack, que son binarios cerrados gratuitos, mientras que el compilador, runtime y CLI (gizlang) son de código abierto.

La relevancia de esta ficha es doble: por un lado, documenta una conversión de un modelo Qwen3-VL de 4B con cuantización de 8 bits orientada a producción en GPUs de consumo; por otro, advierte de que el formato no es cargable por vLLM, Transformers ni llama.cpp, lo que limita su uso al stack propietario del autor. Los datos de rendimiento publicados se centran en latencia de codificación de texto y generación de imagen, no en benchmarks de razonamiento o código del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), 35 capas empaquetadas en formato códec de 8 bits + torre de visión de 831 MB |
| Parámetros totales | 3.949.167.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit codebook (formato gizstack); no compatible con NVFP4/FP8/GGUF estándar |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | gizstack (ramas por formato, p. ej. `cb8` en `main`); no safetensors estándar, no GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal que combina un codificador de lenguaje con una torre de visión, diseñado para tareas de visión-lenguaje, extracción de características y generación de texto. Esta conversión concreta no reentrena el modelo: aplica una transformación de pesos a un formato de códec de 8 bits (etiquetado como `cb8`) sobre las 35 primeras capas del transformer y conserva la torre de visión en 831 MB. El resultado se empaqueta como un paquete gizstack de 5,20 GB con conversión cero en la descarga.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en esta conversión, ya que el autor no los detalla en la model card. La innovación técnica destacable es el formato gizstack en sí: un contenedor de pesos con ramas por formato, pensado para ser servido por los motores `@giz/llm` y `@giz/ai-media` sin Python, sin PyTorch, sin ComfyUI y sin toolkit CUDA. El autor menciona el uso de transformadas de Hadamard (tag `hadamard`) en el pipeline de cuantización, aunque no se especifica el detalle algorítmico.

## Capacidades

- Extracción de características multimodales (pipeline `feature-extraction`): genera embeddings de texto e imagen para condicionar modelos de difusión.
- Codificación de texto compartida para FLUX.3 [klein] (32 capas) y Krea 2 Turbo (35 capas + torre de visión para imágenes de referencia).
- Soporte de visión: la torre de visión permite codificar imágenes de referencia para edición y multi-referencia.
- Servicio vía API compatible con OpenAI `POST /v1/embeddings`, con caché de embeddings de visión por SHA-256.
- Capacidades heredadas del modelo base Qwen3-VL-4B-Instruct: generación de texto, razonamiento, tool calling y multilingüismo (en, zh, ko, ja), aunque esta conversión está orientada a codificación, no a chat.
- Integración con pipelines de imagen y vídeo nativos de Gizlang (FLUX.3, Krea 2, Z-Image, Ming-Image, MiniMax-H3, LTX-2.5).

## Casos de uso

- Codificador de texto compartido en producción para FLUX.3 [klein] y Krea 2 Turbo: un único `giz serve` carga el paquete una vez en memoria y sirve ambos modelos de difusión por `POST /v1/embeddings`, reduciendo el consumo de VRAM frente a cargar dos codificadores separados.
- Generación de imagen texto-a-imagen en GPUs de consumo: con FLUX.3 [klein] y este codificador, el autor reporta 1,95 s (con caché de pasos) a 1024×1024 en una RTX 4080 SUPER de 16 GB, lo que permite iteración interactiva en estaciones de trabajo de gama alta consumer.
- Edición multi-referencia: la torre de visión codifica imágenes de referencia para tareas de edición (cambio de fondo, sustitución de sujeto) con latencias de 4,25 s (1 referencia) y 6,86 s (2 referencias) en RTX 4080 SUPER.
- Despliegue en portátiles con 8 GB de VRAM: el autor reporta 8,2–10,2 s en una RTX 4060 Laptop para FLUX.3 [klein] a 1024×1024 con streaming automático VRAM/RAM, sin flag `--lowvram`.
- Pipelines de vídeo con audio: MiniMax-H3 a 832×480 y 124 frames en 31,5 s en RTX 4070 Ti SUPER, usando el mismo stack de codificación.
- Prototipado de investigación en generación multimodal sin dependencias de Python/PyTorch: útil en entornos donde no se puede instalar el ecosistema CUDA completo, gracias al CLI gizlang de código abierto.

## Benchmarks y rendimiento

Los datos publicados por el autor se centran en latencia de codificación y generación, no en benchmarks académicos (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de razonamiento o código en la información disponible.

| Modelo / carga | Hardware | Gizlang | Baseline | Mejora |
|---|---|---|---|---|
| FLUX.3 [klein] — codificación de texto (Qwen3-VL-4B Q8) | RTX 4080 SUPER 16 GB | 0,04 s | ComfyUI: 0,19 s | 4,75× más rápido |
| FLUX.3 [klein] — generación 1024×1024, 16 pasos (caché) | RTX 4080 SUPER 16 GB | 1,95 s | ComfyUI: 3,31 s | 1,70× más rápido |
| FLUX.3 [klein] — generación 1024×1024, 16 pasos (INT4) | RTX 4080 SUPER 16 GB | 2,33 s | — | — |
| FLUX.3 [klein] — generación 1024×1024, 16 pasos (full) | RTX 4080 SUPER 16 GB | 3,29 s | — | — |
| FLUX.3 [klein] — edición multi-ref 1248×832 (1 ref / 2 refs, INT8) | RTX 4080 SUPER 16 GB | 4,25 s / 6,86 s | ComfyUI: 6,63 s / 11,77 s | 1,56× / 1,72× |
| FLUX.3 [klein] — 1024×1024, streaming VRAM/RAM | RTX 4060 Laptop 8 GB | 8,2–10,2 s | — | sin OOM |
| Krea 2 Turbo — 1024×1024, 8 pasos | RTX 4060 Laptop 8 GB | 15–17 s | — | comparte codificador |
| Z-Image Turbo — 1024×1024, 8 pasos | RTX 4060 Laptop 8 GB | 9,0–9,5 s | — | — |
| Ming-Image 0.2 Design — 1024×1024, 12 pasos | GPU NVIDIA 8 GB+ | 3 s (cold start TE) | — | — |
| MiniMax-H3 — 832×480, 124 frames, 6 pasos | RTX 4070 Ti SUPER 16 GB | 31,5 s | WanGP: 85 s | 2,70× más rápido |
| FastH3 Omni — 832×480, 107 frames, 1 ref | RTX 4090 / 4070 Ti SUPER | 18,9 s / 29,3 s | — | — |
| LTX-2.5 Distilled — 832×480, 97 frames | RTX 4070 Ti SUPER / RTX 4060 | 16,9–17,3 s / 43–47 s | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete completo ocupa 5,20 GB en disco; en memoria, el autor demuestra funcionamiento en GPUs de 8 GB con streaming automático VRAM/RAM.
- GPU recomendadas: RTX 4080 SUPER (16 GB) para latencias de referencia; RTX 4070 Ti SUPER (16 GB) para vídeo; RTX 4090 para los escenarios más exigentes; RTX 4060 Laptop (8 GB) como mínimo práctico documentado.
- Cabe en GPU consumer: sí, desde 8 GB de VRAM con streaming automático, según las mediciones del autor.
- Opciones de despliegue: exclusivamente los motores `@giz/llm` y `@giz/ai-media` de GizStack, servidos con `giz serve`. No es cargable por vLLM, Transformers ni llama.cpp.
- Latencia y throughput: codificación de texto en 0,04 s en RTX 4080 SUPER; generación de imagen 1,95–3,29 s a 1024×1024 según modo; edición multi-referencia 4,25–6,86 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-L35-gizstack (esta ficha) | 3,95 B | no disponible | gizstack (8-bit codebook) | Apache-2.0 | Hugging Face, requiere GizStack |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4 B | no disponible | safetensors | Apache-2.0 | Hugging Face, estándar |
| Qwen3-VL-4B en GGUF/FP8 (conversiones de terceros) | ~4 B | no disponible | GGUF / FP8 | Apache-2.0 | Hugging Face, cargable en llama.cpp/vLLM |

La comparativa con alternativas de la misma categoría (codificadores de texto para difusión, como T5-XXL o CLIP) no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el formato propietario y la orientación a codificación para difusión, no a chat generalista.

## Limitaciones y advertencias

- El formato gizstack no es estándar: vLLM, Transformers y llama.cpp no pueden cargarlo. El uso queda atado a los binarios cerrados `@giz/llm` y `@giz/ai-media` de GizStack.
- Los motores de inferencia son binarios cerrados gratuitos bajo la GizStack Inference Free License; solo el compilador, runtime, kernel IR y CLI (gizlang) son de código abierto.
- La model card no documenta sesgos conocidos, tasa de alucinación ni limitaciones idiomáticas específicas de esta conversión.
- La longitud de contexto no se especifica en la información disponible.
- Aunque la licencia es Apache-2.0, los modelos de difusión downstream (FLUX.3) pueden estar sujetos a términos upstream y requerir `HF_TOKEN` y aceptación de condiciones.
- El pipeline declarado es `feature-extraction`, no `text-generation`: no está pensado para uso conversacional directo.
- Los benchmarks publicados son mediciones del autor en hardware concreto y no han sido verificados de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3-VL-4B-L35-gizstack
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Documentación del formato gizstack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia de inferencia GizStack: https://gizstack.com/license#gizstack-inference
- Repositorio gizlang: https://github.com/gizai/gizlang
- Plataforma giz.ai: https://giz.ai
- Instalador: https://gizstack.com/install
- Conversión relacionada Ming-Image: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-Gizlang-INT4
