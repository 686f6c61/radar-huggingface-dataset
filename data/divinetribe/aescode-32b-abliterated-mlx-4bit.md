# divinetribe/AesCode-32B-abliterated-MLX-4bit

## Resumen

AesCode-32B-abliterated-MLX-4bit es una cuantización en 4 bits para MLX de microsoft/AesCode-32B, un modelo multimodal de 32.000 millones de parámetros especializado en generación de código estético: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrearla (presentaciones, pósters, dashboards, páginas de producto). Lo publica el usuario divinetribe y está pensado para ejecutarse en Apple Silicon de forma local y privada mediante mlx-vlm.

El modelo base es un finetune de Qwen/Qwen3-VL-32B-Instruct con arquitectura Qwen3VLForConditionalGeneration, es decir, un transformer multimodal con torre de visión y torre de lenguaje. Esta variante aplica una ablación direccional de la dirección de rechazo (Arditi et al. 2024) únicamente sobre la torre de lenguaje, tomando la dirección de la capa 44 de 64, mientras que la torre de visión queda intacta.

Su relevancia práctica radica en que permite ejecutar un modelo de 32B con visión en un Mac de gama alta sin conexión a la nube, con la torre de visión mantenida en bfloat16 (351 tensores `vision_tower.*`) para preservar la calidad del camino de imagen y solo el lenguaje cuantizado a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3VLForConditionalGeneration (torre de visión + torre de lenguaje) |
| Parametros totales | 32B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en torre de lenguaje, bf16 en torre de visión (familia: bf16, 8-bit, 4-bit) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), ~19,6 GB de tamaño de repo; ~18 GB en disco |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-32B-Instruct, un modelo vision-language con torre de visión y torre de lenguaje transformer, y sobre él Microsoft entrenó AesCode-32B para la tarea de generación de código HTML/CSS a partir de imágenes. El paper asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe el entrenamiento con recompensas multimodales desacopladas orientadas a estética y correctitud de reglas. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO.

La innovación destacable de esta build concreta es doble: por un lado, la ablación direccional de rechazo (Arditi et al. 2024) aplicada solo a la torre de lenguaje, con la dirección extraída de la capa 44 de 64; por otro, una cuantización selectiva que deja el lenguaje en 4 bits pero mantiene los 351 tensores de la torre de visión en bfloat16, junto con `vision_config` y los configs del procesador intactos, de modo que el modelo sigue "viendo" con calidad plena. El autor indica que cada tamaño de la familia pasa una prueba de visión antes de publicarse, consistente en auditar una captura real de una página de producto (SEO, marketing, accesibilidad y texto alternativo de imágenes).

## Capacidades

- Generación de código HTML y CSS a partir de capturas de pantalla: presentaciones, pósters, dashboards y páginas de producto.
- Comprensión de imágenes y texto (pipeline image-text-to-text) con la torre de visión en bf16.
- Auditoría de páginas web a partir de una captura: SEO, marketing y accesibilidad, incluida la redacción de texto alternativo para imágenes.
- Conversación multi-turno (tag conversational) en inglés.
- Generación de código en general, con especialización en HTML.
- Modo "abliterated": se elimina la dirección de rechazo del modelo, lo que reduce las negativas a responder peticiones.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Recreación de interfaces a partir de capturas: el modelo recibe un screenshot y devuelve un único archivo HTML con CSS inline, útil para prototipado rápido de UI a partir de referencias visuales.
- Generación de dashboards y páginas de producto: a partir de una imagen de diseño, produce el marcado y los estilos de la página, aprovechando su entrenamiento específico en código estético.
- Auditoría de accesibilidad y SEO sobre capturas: como demuestra la prueba del autor, puede describir los elementos reales de una página (imágenes, botones, breadcrumbs, badges) y proponer textos alternativos.
- Asistencia de código local en Mac: integrado con herramientas como Claude Code Local, permite generar y editar HTML/CSS sin conexión a la nube ni claves de API.
- Prototipado de pósters y material gráfico web: convierte una referencia visual en código reproducible para presentaciones o landing pages.
- Flujos de trabajo privados con datos sensibles: al ejecutarse íntegramente en Apple Silicon con mlx-vlm, no hay telemetría ni envío de imágenes a servicios externos, adecuado para capturas de productos no publicados.
- Educación y experimentación con modelos multimodales: permite estudiar cuantización selectiva y ablación direccional en un modelo de 32B ejecutable en un portátil.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del paper de AesCode y de la model card del modelo base (microsoft/AesCode-32B), evaluados sobre 300 muestras de estilo infográfico con puntuación de correctitud de reglas y calidad visual. Son cifras del modelo original, no de esta cuantización 4-bit.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No hay leaderboard público independiente que evalúe AesCode específicamente. Para métricas de visión general del backbone, el autor remite a las evaluaciones oficiales de Qwen3-VL-32B-Instruct. No se han publicado resultados de benchmarks de esta cuantización 4-bit concreta.

## Requisitos de hardware

- VRAM/unified memory estimada: ~18 GB en disco para los pesos 4-bit; se necesita algo más de memoria unificada para el contexto y la imagen (no se especifica cifra exacta).
- Hardware objetivo: Apple Silicon (series M), ejecutado con `mlx-vlm`. No está pensado para GPUs NVIDIA.
- ¿Cabe en GPU consumer? No aplica en el sentido habitual: está orientado a Macs con memoria unificada de al menos ~24-32 GB; no se documenta soporte en RTX 4090 ni similares.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`), integración con Claude Code Local. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Alternativas de la familia: bf16 (calidad completa), 8-bit (mitad de tamaño) y 4-bit (cuarto de tamaño).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-4bit | 32B | no disponible | 85.89 overall (modelo base) | apache-2.0 | MLX 4-bit, Apple Silicon |
| microsoft/AesCode-32B | 32B | no disponible | 85.89 overall | apache-2.0 | Pesos originales |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61.10 overall en benchmark AesCode | no disponible en la información | Base multimodal general |
| Claude Opus 4.8 | no disponible | no disponible | 76.78 overall (sin referencia) | propietaria | API |

La comparativa se limita a los datos del benchmark de AesCode; no hay información sobre contexto, cuantizaciones ni despliegue de los modelos alternativos en la documentación proporcionada.

## Limitaciones y advertencias

- La ablación elimina la dirección de rechazo del modelo: puede responder a peticiones que el modelo original rechazaría, con los riesgos de uso indebido que ello implica; el autor declara que la responsabilidad recae en quien lo usa.
- La cuantización 4-bit reduce precisión; no añade conocimiento ni garantiza que la salida sea correcta.
- Solo soporta inglés según la metadata del modelo.
- Longitud de contexto no documentada; no se puede asumir una ventana concreta.
- Sin datos de benchmarks de esta build 4-bit: el rendimiento medido corresponde al modelo base en precisión completa.
- El recuento de parámetros (32B) no está verificado y no debe inferirse VRAM exacta a partir de él.
- Dependencia de MLX y Apple Silicon: no es portable a CUDA sin conversión.
- Licencia apache-2.0 en esta build, pero conviene verificar las condiciones del modelo base Qwen3-VL y de AesCode para uso comercial.
- Riesgo de alucinación en la descripción de elementos de la imagen y en el código generado; requiere revisión humana en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Paper de ablación direccional: https://arxiv.org/abs/2406.11717
- Familia MLX bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Familia MLX 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Herramienta mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
