# divinetribe/AesCode-32B-abliterated-MLX-8bit

## Resumen

AesCode-32B-abliterated-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct especializado en generación de código estético: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrearla (presentaciones, pósters, dashboards, páginas de producto). Lo publica el usuario divinetribe en Hugging Face y está pensado para ejecutarse en Apple Silicon mediante la librería mlx-vlm.

El modelo combina dos modificaciones sobre el original: una ablación direccional de rechazo (técnica de Arditi et al., 2024) aplicada únicamente a la torre de lenguaje, con dirección extraída de la capa 44 de 64, y una cuantización a 8 bits también solo de la torre de lenguaje. La torre de visión mantiene sus 351 tensores en bfloat16, de modo que la ruta de imagen conserva la precisión original. El resultado ocupa aproximadamente 34 GB en disco, frente al tamaño completo en bf16.

Es relevante porque permite ejecutar localmente, sin nube ni claves de API, un modelo multimodal de 32B parámetros orientado a visión y generación de código HTML/CSS en equipos Mac con chip de la serie M, manteniendo la calidad de la parte visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de lenguaje y torre de visión) |
| Parametros totales | 32B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en la torre de lenguaje; bf16 en la torre de visión (existen variantes bf16 y 4 bits en la misma familia) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-vlm) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-32B-Instruct: un transformer multimodal con torre de lenguaje y torre de visión, bajo la clase Qwen3VLForConditionalGeneration. Sobre esa base, Microsoft realizó un finetune específico para generación de código estético a partir de imágenes de referencia, documentado en el artículo "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), que propone recompensas multimodales desacopladas para evaluar tanto el cumplimiento de reglas como la calidad visual del código generado.

El build de divinetribe añade dos transformaciones: una ablación direccional de rechazo sobre la torre de lenguaje (dirección tomada de la capa 44 de 64, siguiendo a Arditi et al. 2024) y una cuantización a 8 bits de esa misma torre. La torre de visión no se toca: sus 351 tensores `vision_tower.*` permanecen en bfloat16, junto con `vision_config` y los configs del procesador. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el finetune original.

## Capacidades

- Generación de código HTML y CSS a partir de una captura de pantalla: recrea slides, pósters, dashboards y páginas de producto.
- Comprensión de imágenes (image-text-to-text) con la torre de visión intacta en bf16.
- Auditoría de páginas web a partir de capturas: SEO, marketing y accesibilidad, además de generación de texto alternativo para imágenes (según la prueba descrita en la model card).
- Generación de texto conversacional en inglés.
- Capacidad multimodal de entrada imagen + texto con salida de texto/código.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Recreación de interfaces a partir de capturas: el modelo recibe un screenshot de una página o slide y devuelve un único archivo HTML con CSS en línea, útil para prototipado rápido de UI.
- Auditoría SEO y de accesibilidad de páginas existentes: a partir de una captura, el modelo identifica encabezados, llamadas a la acción y elementos visuales, y propone texto alternativo para imágenes.
- Prototipado de dashboards y pósters: dado un diseño de referencia en imagen, genera el marcado y los estilos correspondientes sin salir del Mac.
- Asistencia de código integrada en Claude Code Local: el autor recomienda ejecutarlo dentro de esa herramienta para flujos de codificación privados y offline en Apple Silicon.
- Generación de páginas de producto para comercio electrónico: a partir de una captura de una ficha de producto, produce el HTML/CSS que la reproduce.
- Evaluación de calidad visual de código generado: el modelo sirve como referencia para comparar la fidelidad de reconstrucciones HTML/CSS frente a una imagen original.
- Flujos de trabajo sin conexión con requisitos de privacidad: al ejecutarse con mlx-vlm en local, no envía datos a la nube ni requiere claves de API.

## Benchmarks y rendimiento

Los números disponibles provienen del artículo y la model card del modelo original microsoft/AesCode-32B, evaluados sobre 300 muestras de estilo infografía con puntuación de cumplimiento de reglas y calidad visual. No son mediciones específicas de esta cuantización de 8 bits.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks independientes para esta cuantización MLX de 8 bits en la información disponible.

## Requisitos de hardware

- Tamaño en disco: aproximadamente 34 GB (el repositorio ocupa 36.0 GB).
- VRAM/unified memory estimada: no disponible de forma explícita; por el tamaño del repo, se necesita un Mac con al menos ~36 GB de memoria unificada para cargar el modelo completo.
- GPU recomendadas: Apple Silicon de la serie M con memoria unificada suficiente (los modelos de 32B en 8 bits requieren configuraciones de gama alta, como M2/M3/M4 Max o Ultra; el dato concreto no está especificado).
- No está pensado para GPUs NVIDIA: el formato es MLX, específico de Apple Silicon.
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate`), y la herramienta Claude Code Local del autor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-8bit | 32B | no disponible | 85.89 (heredado del original) | Apache 2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B (original) | 32B | no disponible | 85.89 | Apache 2.0 | Hugging Face, bf16 |
| Qwen/Qwen3-VL-32B-Instruct (base) | 32B | no disponible | 61.10 (con referencia) | Apache 2.0 | Hugging Face |
| AesCode-32B-abliterated-MLX-bf16 | 32B | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX bf16 |
| AesCode-32B-abliterated-MLX-4bit | 32B | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX 4 bits |

## Limitaciones y advertencias

- La ablación de rechazo elimina la dirección de rechazo del modelo: puede producir contenido que el modelo original rechazaría. El autor declara que el usuario es responsable de lo que construya.
- La cuantización a 8 bits introduce pérdida de precisión; no añade conocimiento ni garantiza corrección en la salida.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en tareas de generación de código a partir de imágenes.
- Solo soporta inglés según los metadatos; no se documenta multilingüismo.
- Longitud de contexto no disponible en la información proporcionada.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a GPUs NVIDIA ni a entornos Linux estándar sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el finetune tienen sus propias condiciones que conviene revisar.
- Los benchmarks citados son del modelo original, no de esta cuantización; el rendimiento real de la versión de 8 bits puede diferir.
- El recuento de parámetros no está verificado y no debe inferirse de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Modelo Qwen3-VL base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Variante 4 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Artículo AesCode: https://arxiv.org/abs/2610.18860
- Artículo sobre ablación de rechazo: https://arxiv.org/abs/2406.11717
- Herramienta Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
