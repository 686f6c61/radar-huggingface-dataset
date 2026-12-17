# divinetribe/AesCode-32B-abliterated-MLX-8bit

## Resumen

AesCode-32B-abliterated-MLX-8bit es una cuantizacion en 8 bits para MLX de microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a generacion de codigo estetico: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrearla (presentaciones, posters, dashboards, paginas de producto). El modelo lo publica el usuario divinetribe y esta pensado para ejecutarse en Apple Silicon mediante mlx-vlm, sin inferencia en la nube.

La build combina dos transformaciones: por un lado, una ablacion direccional de la direccion de rechazo (Arditi et al. 2024) aplicada solo a la torre de lenguaje, tomando la direccion de la capa 44 de 64; por otro, cuantizacion a 8 bits de la torre de lenguaje mientras los 351 tensores `vision_tower.*` se mantienen en bfloat16 para preservar la calidad de la ruta de imagen. El resultado ocupa aproximadamente 34 GB en disco, frente a los 36 GB del repositorio completo, y requiere hardware Apple Silicon.

Su relevancia actual radica en que permite ejecutar localmente un modelo multimodal de 32B especializado en generacion de codigo HTML/CSS a partir de imagenes, con la torre de vision intacta en bf16 y sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de vision) |
| Parametros totales | 32B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit en torre de lenguaje; bf16 en torre de vision |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base, microsoft/AesCode-32B, es un finetune de Qwen/Qwen3-VL-32B-Instruct con la clase `Qwen3VLForConditionalGeneration`, es decir, un transformer multimodal con torre de vision y torre de lenguaje. El entrenamiento especifico de AesCode se describe en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), que propone recompensas multimodales desacopladas para generar codigo visualmente fiel a una imagen de referencia. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Sobre esa base, esta build aplica dos modificaciones: ablacion direccional de la direccion de rechazo en la torre de lenguaje (direccion extraida de la capa 44 de 64, siguiendo el metodo de Arditi et al., arXiv:2406.11717), dejando la torre de vision sin tocar, y cuantizacion a 8 bits exclusivamente de la torre de lenguaje. Los 351 tensores de `vision_tower.*` permanecen en bfloat16, junto con `vision_config` y los configs del procesador, lo que preserva la calidad de la ruta de imagen.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una captura de pantalla (slides, posters, dashboards, paginas de producto).
- Comprension de imagen y texto (pipeline image-text-to-text).
- Auditoria de paginas a partir de capturas: SEO, marketing y accesibilidad, segun la prueba descrita en la model card.
- Generacion de texto alternativo (alt-text) para imagenes.
- Conversacion multimodal.
- Capacidad de generacion de codigo en general, segun los tags del repositorio.
- Idiomas: ingles unicamente.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Recreacion de interfaces a partir de capturas: el modelo recibe una imagen de una slide, poster o dashboard y devuelve un unico fichero HTML con CSS inline, lo que acelera prototipado y maquetacion.
- Auditoria de paginas web: a partir de una captura de una pagina en produccion, genera informes de SEO, marketing y accesibilidad, como demuestra la prueba incluida en la model card sobre una pagina de producto real.
- Generacion de alt-text accesible: produce descripciones de imagenes de producto utilizables en atributos alt, integrable en pipelines de contenido.
- Prototipado de paginas de producto y landing pages: convierte mockups visuales en codigo HTML/CSS listo para revision.
- Desarrollo local sin nube en Apple Silicon: al ejecutarse con mlx-vlm, permite flujos de generacion de codigo privados y offline en un Mac, sin claves de API ni telemetria.
- Integracion en flujos tipo Claude Code Local: la model card menciona su uso dentro de Claude Code Local para programar en local en un Mac.
- Generacion de codigo en pipelines de documentacion: convertir capturas de dashboards o informes en fragmentos HTML embebibles.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al modelo original AesCode-32B, no a esta build cuantizada. Provienen del benchmark de los autores sobre 300 muestras de estilo infografia, con puntuacion de correccion en seguimiento de reglas y calidad visual:

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No hay leaderboard publico independiente que liste AesCode. La model card indica que esta build de 8 bits paso la misma prueba de vision que la version de precision completa antes de publicarse, pero no se han publicado resultados numericos de benchmarks para esta cuantizacion concreta.

## Requisitos de hardware

- Tamano en disco: aproximadamente 34 GB (frente a 36 GB del repositorio completo).
- VRAM/unified memory estimada: el modelo esta disenado para memoria unificada de Apple Silicon; no se especifica un minimo exacto, pero el peso de 34 GB implica Macs con al menos 48 GB de memoria unificada para cargar el modelo con margen.
- GPU recomendadas: Apple Silicon (series M). No aplica a A100, H100 ni RTX 4090, ya que el formato MLX es especifico de Apple.
- Cabe en GPU consumer: si, en Macs con memoria unificada suficiente; no en GPUs NVIDIA mediante MLX.
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-8bit | 32B | no disponible | no medido en esta build | Apache 2.0 | MLX, Apple Silicon |
| AesCode-32B (original) | 32B | no disponible | 85.89 overall / 77.44 visual | Apache 2.0 | safetensors |
| Qwen3-VL-32B-Instruct (base) | 32B | no disponible | 61.10 overall con referencia | no disponible | safetensors |
| AesCode-32B-abliterated-MLX-bf16 | 32B | no disponible | no disponible | Apache 2.0 | MLX, precision completa |
| AesCode-32B-abliterated-MLX-4bit | 32B | no disponible | no disponible | Apache 2.0 | MLX, cuarto de tamano |

La familia incluye variantes bf16 (calidad completa), 8-bit (mitad de tamano) y 4-bit (cuarto de tamano), todas con la torre de vision preservada.

## Limitaciones y advertencias

- La ablacion elimina la direccion de rechazo del modelo: puede generar contenido que el modelo original rechazaria. La model card advierte explicitamente que el usuario es responsable de lo que construya.
- La cuantizacion a 8 bits reduce precision; no anade conocimiento ni garantiza correccion en la salida.
- El modelo solo soporta ingles.
- La longitud de contexto no esta documentada.
- La licencia Apache 2.0 permite uso comercial, pero la ablacion puede afectar el cumplimiento de politicas de uso responsable en entornos de produccion.
- Solo funciona en Apple Silicon con MLX; no es desplegable en infraestructura NVIDIA con las herramientas habituales.
- No hay benchmarks independientes de esta build cuantizada; los numeros publicados son del modelo original.
- Riesgo de alucinacion en la generacion de codigo y en las auditorias: la model card no documenta evaluaciones de fidelidad mas alla de la prueba cualitativa descrita.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Paper de ablacion direccional: https://arxiv.org/abs/2406.11717
- Herramienta mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
