# divinetribe/AesCode-32B-abliterated-MLX-4bit

## Resumen

AesCode-32B-abliterated-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo microsoft/AesCode-32B, publicada por el usuario divinetribe para su ejecucion nativa en Apple Silicon. AesCode-32B es a su vez un ajuste fino de Qwen/Qwen3-VL-32B-Instruct desarrollado por el equipo de Microsoft, especializado en generacion de codigo estetico: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrearla (presentaciones, posters, dashboards, paginas de producto). Esta version anade una ablacion direccional de rechazo (abliteration) aplicada solo a la torre de lenguaje.

El modelo conserva la torre de vision completa en bfloat16 (351 tensores `vision_tower.*`), de modo que la ruta de imagen mantiene su calidad mientras que solo la torre de lenguaje se cuantiza a 4 bits. El resultado ocupa aproximadamente 18-19,6 GB en disco, lo que permite ejecutarlo en equipos Mac con memoria unificada suficiente sin recurrir a inferencia en la nube ni a claves de API.

La relevancia de esta publicacion radica en que acerca un modelo multimodal de 33.357.390.064 parametros al hardware de consumo de Apple, manteniendo las capacidades de vision y generacion de codigo, y eliminando el mecanismo de rechazo del modelo base mediante la tecnica de ablacion direccional descrita por Arditi et al. (2024).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3VLForConditionalGeneration): torre de vision mas torre de lenguaje |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en la torre de lenguaje; bfloat16 en la torre de vision (351 tensores `vision_tower.*`) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano en disco | aproximadamente 18-19,6 GB |
| Framework de ejecucion | mlx-vlm (Apple Silicon) |
| Modelo base | microsoft/AesCode-32B (finetune de Qwen/Qwen3-VL-32B-Instruct) |
| Tecnica de modificacion | Ablacion direccional de rechazo (Arditi et al. 2024), direccion extraida de la capa 44 de 64, solo en la torre de lenguaje |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3VLForConditionalGeneration, que combina una torre de vision con una torre de lenguaje transformer. El modelo base microsoft/AesCode-32B es un ajuste fino de Qwen/Qwen3-VL-32B-Instruct orientado a la generacion de codigo estetico, es decir, a transformar una imagen de referencia en HTML y CSS que la reproduzcan fielmente. El paper asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe el entrenamiento con recompensas multimodales desacopladas.

Esta build concreta aplica dos transformaciones sobre el modelo base. Por un lado, una ablacion direccional de rechazo segun la tecnica de Arditi et al. (2024), calculando la direccion a partir de la capa 44 de las 64 de la torre de lenguaje y aplicandola unicamente a esa torre; la torre de vision queda intacta. Por otro, una cuantizacion a 4 bits exclusiva de la torre de lenguaje, mientras que los 351 tensores de la torre de vision se mantienen en bfloat16 para preservar la calidad de la ruta de imagen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de codigo HTML y CSS a partir de capturas de pantalla, con enfasis en fidelidad visual (presentaciones, posters, dashboards, paginas de producto).
- Comprension de imagenes: analisis de layouts, identificacion de elementos de interfaz, jerarquia visual y paletas de color.
- Generacion de texto descriptivo asociado a imagenes, incluido texto alternativo (alt-text) para accesibilidad.
- Auditorias de SEO, marketing y accesibilidad sobre capturas de paginas web reales.
- Capacidades multimodales de imagen-texto a texto (pipeline image-text-to-text).
- Ejecucion local y offline en Apple Silicon, sin telemetria ni claves de API.
- La ablacion de rechazo amplia el rango de respuestas que el modelo esta dispuesto a generar (comportamiento menos restrictivo en cuanto a negativas).
- No se ha documentado soporte especifico de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Recreacion de interfaces a partir de capturas: dado un screenshot de una pagina o aplicacion, el modelo genera un unico archivo HTML con CSS en linea que reproduce el diseno; es adecuado porque su entrenamiento esta especificamente orientado a esta tarea.
- Prototipado rapido de paginas de producto: a partir de una imagen de referencia de una ficha de producto, se obtiene el marcado base para iterar en el diseno sin partir de cero.
- Auditoria de accesibilidad y SEO: el modelo analiza una captura de una pagina real, identifica elementos (breadcrumb, titulo, precio, botones, badges) y propone texto alternativo y mejoras, como demuestra la prueba descrita en la model card.
- Generacion de dashboards y presentaciones: convierte bocetos o imagenes de referencia en estructuras HTML/CSS para paneles de datos o diapositivas.
- Desarrollo asistido en local dentro de editores tipo Claude Code: la model card menciona su uso mediante Claude Code Local para flujos de generacion de codigo privados y offline en un Mac.
- Procesamiento por lotes de capturas de sitios web: al ejecutarse localmente con mlx-vlm, permite automatizar la conversion de muchas capturas a HTML sin costes de API ni envio de datos a terceros.
- Trabajo con contenido sensible que requiera ausencia de restricciones de rechazo: la ablacion direccional permite generar respuestas que el modelo base rechazaria, util en entornos de investigacion controlados.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del paper y la model card del modelo base microsoft/AesCode-32B, evaluado sobre 300 muestras de estilo infografico y puntuado en correccion de seguimiento de reglas y calidad visual. No son mediciones de esta cuantizacion concreta.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

No se han publicado resultados de benchmarks especificos de esta build cuantizada a 4 bits en la informacion disponible. La model card indica que la build supero una prueba cualitativa de vision (auditoria de una pagina de producto real) comparable a la version de precision completa.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 18-19,6 GB para los pesos en 4 bits; se necesita memoria adicional para el contexto y las activaciones, por lo que se recomienda un Mac con al menos 24-32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores); no esta pensado para GPU NVIDIA.
- Cabe en equipos de consumo Apple con memoria suficiente; no es ejecutable en GPUs de consumo tipo RTX 4090 mediante este formato.
- Despliegue: mlx-vlm, mediante el comando `python -m mlx_vlm.generate`; tambien puede integrarse en Claude Code Local segun la model card.
- No compatible de forma nativa con vLLM, llama.cpp, Ollama o TGI, al estar en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- La variante bf16 ofrece calidad completa y la de 8 bits ocupa aproximadamente el doble; esta de 4 bits es la mas ligera de la familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-4bit (este) | 33,36 B | no disponible | Imagen a HTML/CSS, multimodal, sin rechazo | apache-2.0 | Hugging Face, MLX |
| microsoft/AesCode-32B | no disponible | no disponible | Imagen a HTML/CSS, multimodal | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32 B (aproximado) | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |
| AesCode-32B-abliterated-MLX-bf16 / 8bit | 33,36 B | no disponible | Misma tarea, mayor precision | apache-2.0 | Hugging Face, MLX |

## Limitaciones y advertencias

- La ablacion de rechazo elimina la direccion de negativa del modelo; puede producir contenido que el modelo base rechazaria, lo que exige supervision y filtros propios en produccion.
- La cuantizacion a 4 bits reduce precision: no anade conocimiento y no garantiza que la salida sea correcta; puede degradar ligeramente la fidelidad del codigo generado frente a bf16.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente al inferir elementos no visibles en la captura.
- Solo se declara soporte de ingles (`en`); el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta especificada en la informacion disponible, lo que limita la planificacion de cargas con entradas largas.
- Licencia apache-2.0, que permite uso comercial, pero el autor declina responsabilidad sobre lo que se construya con el modelo.
- Dependencia del ecosistema MLX y de Apple Silicon: no es portable a otros backends sin conversion.
- Los benchmarks citados corresponden al modelo base, no a esta cuantizacion; no deben tomarse como rendimiento de esta build.
- El modelo tiene pocas descargas (655) y cero likes en el momento de la consulta, lo que reduce la validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper de AesCode: https://arxiv.org/abs/2610.18860
- Paper de ablacion direccional: https://arxiv.org/abs/2406.11717
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Variante 8 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
