# divinetribe/AesCode-32B-abliterated-MLX-8bit

## Resumen

AesCode-32B-abliterated-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct especializado en generar codigo HTML y CSS a partir de capturas de pantalla (slides, posters, dashboards, paginas de producto). Lo publica el usuario divinetribe y esta empaquetado en formato MLX para ejecutarse de forma nativa en Macs con chip M-series mediante la libreria mlx-vlm. El modelo resuelve el problema de la generacion de codigo estetico guiado por imagen, es decir, reconstruir interfaces visuales fieles a una referencia grafica.

La arquitectura es un transformer multimodal de tipo Qwen3VLForConditionalGeneration (vision-language model) con torre de vision y torre de lenguaje. En esta build solo la torre de lenguaje se cuantiza a 8 bits, mientras que los 351 tensores de vision_tower se mantienen en bfloat16 para preservar la calidad de la ruta de imagen. Ademas, se ha aplicado una ablacion direccional de rechazo (abliteration, Arditi et al. 2024) sobre la torre de lenguaje, tomando la direccion de la capa 44 de 64, lo que elimina el comportamiento de rechazo.

Es relevante para desarrolladores que quieren ejecutar un modelo multimodal de 32B en local sobre hardware Apple sin depender de la nube, con un tamano en disco de aproximadamente 34-36 GB, y para investigadores interesados en tecnicas de abliteration aplicadas a modelos multimodales. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 32B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en torre de lenguaje (MLX); torre de vision en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano en disco | ~34-36 GB |
| Framework de inferencia | mlx-vlm |
| Hardware objetivo | Apple Silicon (M-series) |
| Modelo base | microsoft/AesCode-32B (finetune de Qwen/Qwen3-VL-32B-Instruct) |
| Tecnica de alineacion | abliteration direccional (Arditi et al. 2024), capa 44 de 64, solo torre de lenguaje |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-32B-Instruct: un transformer multimodal con una torre de vision (351 tensores `vision_tower.*`) y una torre de lenguaje. AesCode-32B es un finetune de ese backbone orientado a la generacion de codigo estetico, desarrollado por el equipo de Microsoft y descrito en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). El entrenamiento emplea recompensas multimodales desacopladas para optimizar tanto el cumplimiento de reglas como la calidad visual del codigo generado. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento ni de la composicion exacta del dataset.

Sobre esta base, divinetribe aplica dos transformaciones. Primero, una ablacion direccional de rechazo (abliteration) sobre la torre de lenguaje, calculando la direccion de rechazo en la capa 44 de 64 y eliminando esa direccion de los pesos; la torre de vision queda intacta. Segundo, una cuantizacion a 8 bits exclusivamente de la torre de lenguaje, manteniendo los tensores de vision en bfloat16. El autor valido la ruta de vision antes de publicar cada tamano: introdujo una captura real de una pagina de producto y comprobo que el modelo seguia identificando elementos de la pagina y generando alt-text utilizable. No se mencionan innovaciones como decodificacion especulativa ni attention linear.

## Capacidades

- Generacion de codigo HTML y CSS a partir de imagenes o capturas de pantalla: reconstruye slides, posters, dashboards y paginas de producto.
- Comprension de imagenes (image-text-to-text): audita paginas web en terminos de SEO, marketing y accesibilidad, y genera textos alternativos (alt-text) para imagenes.
- Generacion de texto conversacional multimodal (pipeline image-text-to-text, conversational).
- Capacidades de la torre de lenguaje heredadas de Qwen3-VL-32B-Instruct (razonamiento, codigo, matematicas), aunque no se detallan en la informacion disponible.
- Comportamiento de rechazo eliminado mediante abliteration, lo que amplia el rango de peticiones que el modelo atiende.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: integracion con Claude Code Local para ejecucion local y offline en Mac.

## Casos de uso

- Reconstruccion de interfaces a partir de mockups: dado un screenshot de un diseno, el modelo genera un unico archivo HTML con CSS inline que reproduce la maqueta; util para prototipado rapido de front-end.
- Generacion de paginas de producto: a partir de una captura de una ficha de producto, produce el codigo de la pagina con estructura y estilos equivalentes, aprovechando su entrenamiento especifico en estetica visual.
- Auditoria SEO y de accesibilidad: el modelo analiza una captura de una pagina y emite recomendaciones sobre encabezados, jerarquia y elementos interactivos, ademas de alt-text para imagenes.
- Conversion de slides y posters a HTML: digitaliza material grafico convirtiendolo en codigo web editable, util para equipos de marketing que reciben disenos en formato imagen.
- Desarrollo local y privado en Mac: al ejecutarse con mlx-vlm sobre Apple Silicon sin telemetria ni claves de API, es adecuado para entornos donde el codigo y las capturas no pueden salir del dispositivo.
- Integracion en Claude Code Local: el modelo puede usarse como backend local dentro de esta herramienta para asistencia de codigo offline, segun indica el autor.
- Investigacion en abliteration: sirve como caso de estudio de ablacion direccional aplicada a un modelo multimodal, comparando el comportamiento con la version no abliterada.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del paper y la model card del modelo original AesCode-32B, sobre un benchmark de 300 muestras de estilo infografico, puntuadas por cumplimiento de reglas y calidad visual. No son resultados de esta build cuantizada ni de la version abliterada.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks especificos de esta build MLX 8-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 34-36 GB en disco; en Apple Silicon la memoria unificada debe cubrir el modelo mas el contexto. Se recomienda un Mac con al menos 48 GB de memoria unificada para margen operativo.
- GPU recomendadas: chips Apple M-series con memoria unificada suficiente (M2/M3/M4 Max o Ultra). No esta pensado para GPU NVIDIA.
- Cabe en GPU consumer: si, en Macs con memoria unificada adecuada; no aplica a GPU consumer NVIDIA en este formato MLX.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`), Claude Code Local. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-8bit | 32B (sin verificar) | no disponible | Codigo estetico multimodal, abliterado, MLX 8-bit | apache-2.0 | Hugging Face |
| microsoft/AesCode-32B | 32B | no disponible | Codigo estetico multimodal (original) | no disponible | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | Vision-lenguaje general | no disponible | Hugging Face |
| AesCode-32B-abliterated-MLX-bf16 | 32B | no disponible | Misma build en precision completa | apache-2.0 | Hugging Face |
| AesCode-32B-abliterated-MLX-4bit | 32B | no disponible | Misma build en 4 bits | apache-2.0 | Hugging Face |

En rendimiento, el benchmark del paper situa a AesCode-32B (85.89 overall) por encima de Claude Opus 4.8 y GPT-5.5 en la tarea especifica de generacion de codigo estetico con imagen de referencia, y muy por encima de Qwen3-VL-32B base (61.10). No hay datos comparativos de esta build cuantizada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que puede hacer que el modelo responda a peticiones que el original rechazaria; el autor advierte que el usuario es responsable del uso.
- La cuantizacion a 8 bits reduce precision y tamano, pero no anade conocimiento ni garantiza correccion del codigo generado.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta validado.
- No se dispone de datos sobre longitud de contexto, sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- Modelo especializado en generacion de codigo a partir de imagenes; su rendimiento en tareas generales de texto puede diferir del backbone Qwen3-VL.
- Formato MLX limita el despliegue a Apple Silicon; no es portable a ecosistemas CUDA sin conversion.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/AesCode-32B y de Qwen3-VL-32B-Instruct.
- El recuento de parametros (32B) no esta verificado y no debe inferirse de los pesos ni de la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Modelo base AesCode-32B: https://huggingface.co/microsoft/AesCode-32B
- Backbone Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Version bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Version 4bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Paper abliteration (Arditi et al.): https://arxiv.org/abs/2406.11717
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
