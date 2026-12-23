# divinetribe/AesCode-32B-abliterated-MLX-4bit

## Resumen

AesCode-32B-abliterated-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct especializado en generacion de codigo estetico: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrearla (presentaciones, posters, dashboards, paginas de producto). Lo publica el usuario divinetribe como build para Apple Silicon, con la torre de lenguaje cuantizada a 4 bits y la torre de vision mantenida en bfloat16 para preservar la calidad de la ruta de imagen.

La particularidad de este build es que aplica "abliteration" (ablacion direccional del vector de rechazo, segun Arditi et al. 2024) sobre la torre de lenguaje, tomando la direccion de la capa 44 de 64, mientras que la torre de vision queda intacta. El resultado es un modelo multimodal image-text-to-text que conserva las 351 tensores `vision_tower.*` en bf16, ocupa unos 18 GB en disco y se ejecuta con mlx-vlm en Macs con chip de la serie M, sin inferencia en la nube ni claves de API.

Es relevante porque permite ejecutar localmente y de forma privada un modelo de 32B con capacidad de vision y generacion de codigo HTML/CSS, orientado a flujos como replicar interfaces a partir de capturas, dentro de herramientas de desarrollo local como Claude Code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal, torre de lenguaje + torre de vision) |
| Parametros totales | 32B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en torre de lenguaje, bfloat16 en torre de vision (familia con builds bf16, 8-bit y 4-bit) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx, pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen/Qwen3-VL-32B-Instruct con la clase `Qwen3VLForConditionalGeneration`, es decir, un transformer multimodal con torre de vision y torre de lenguaje. El finetune de Microsoft, AesCode-32B, esta orientado a generacion de codigo estetico (HTML y CSS a partir de imagenes de referencia) y se describe en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Sobre esa base, el build de divinetribe aplica dos transformaciones: cuantizacion de 4 bits de la torre de lenguaje y ablacion direccional del rechazo (Arditi et al. 2024) unicamente en la torre de lenguaje, extrayendo la direccion de la capa 44 de 64. La torre de vision se mantiene en bfloat16 con sus 351 tensores intactos, junto con `vision_config` y los configs del procesador. El autor indica que cada tamano de la familia pasa un control de calidad de vision antes de publicarse: se introduce una captura real de una pagina de producto y se pide una auditoria SEO, de marketing y de accesibilidad mas texto alternativo para las imagenes; el build 4-bit supero esa prueba.

## Capacidades

- Generacion de codigo HTML y CSS a partir de capturas de pantalla: recreacion de slides, posters, dashboards y paginas de producto.
- Comprension de imagenes (vision): lectura de interfaces, elementos de pagina, texto en pantalla y generacion de texto alternativo.
- Generacion de texto conversacional en ingles.
- Capacidad multimodal image-text-to-text (entrada de imagen y texto, salida de texto).
- Generacion de codigo en general (tag `code-generation`).
- Ejecucion local y privada en Apple Silicon mediante mlx-vlm.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Recreacion de interfaces a partir de capturas: el modelo recibe una screenshot y devuelve un unico archivo HTML con CSS en linea; es adecuado porque su finetune esta entrenado especificamente para esa tarea y la torre de vision en bf16 conserva la lectura fiel de la imagen.
- Auditoria de paginas web: dado un screenshot de una pagina de producto, el modelo puede producir una auditoria SEO, de marketing y de accesibilidad y redactar textos alternativos para las imagenes, como demuestra la prueba de calidad del autor.
- Prototipado rapido de maquetas: a partir de un diseno de poster, slide o dashboard, generar el codigo base que luego se refina manualmente, reduciendo el tiempo de maquetacion inicial.
- Asistente de desarrollo local en Mac: integrado en herramientas como Claude Code Local, permite generar y editar codigo HTML/CSS sin enviar datos a la nube ni usar claves de API.
- Generacion de paginas de producto para comercio electronico: a partir de una referencia visual, obtener la estructura HTML/CSS de una ficha de producto con precios, botones y badges.
- Trabajo con datos sensibles que no pueden salir del equipo: al ejecutarse 100% en local con MLX, es apto para capturas de interfaces internas o de clientes que no deben subirse a servicios externos.
- Generacion de contenido visual accesible: redaccion de texto alternativo y revision de contraste/estructura a partir de imagenes, util como paso previo a publicar.

## Benchmarks y rendimiento

Los datos disponibles proceden del paper de AesCode (arXiv:2610.18860) y de la model card de microsoft/AesCode-32B, no de una evaluacion independiente de este build cuantizado. El benchmark consta de 300 muestras de tipo infografia, puntuadas en correccion de reglas y calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

Estos numeros corresponden al modelo original a precision completa, no al build 4-bit. Para evaluaciones de vision general del backbone, el autor remite a las evaluaciones oficiales de Qwen3-VL-32B-Instruct. No hay leaderboard publico independiente que liste AesCode.

## Requisitos de hardware

- VRAM/unified memory estimada: el autor indica unos 18 GB en disco para este build; en Apple Silicon la memoria unificada debe cubrir el modelo mas el contexto y la imagen, por lo que se recomienda al menos 24 GB de memoria unificada.
- GPU recomendadas: chips de Apple de la serie M (requisito de mlx-vlm). No se documenta soporte para GPU NVIDIA en esta build.
- Cabe en GPU consumer: si, en Macs con Apple Silicon con memoria unificada suficiente; no aplica a GPUs NVIDIA consumer porque el formato es MLX.
- Opciones de despliegue: mlx-vlm (libreria oficial de este build). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta build MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-4bit | 32B (4-bit en torre de lenguaje) | no disponible | no evaluado en el benchmark; el base obtiene 85.89 Overall | apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B | 32B | no disponible | 85.89 Overall, 77.44 Visual | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61.10 Overall con referencia en el benchmark AesCode | apache-2.0 (segun el modelo base) | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | 76.78 Overall sin referencia | propietaria | API |

La comparativa se limita a los modelos citados en la informacion proporcionada; no hay datos de otros modelos de generacion de codigo a partir de imagenes.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo del modelo: puede producir contenido que el modelo original rechazaria. El autor advierte explicitamente que el usuario es responsable de lo que construya.
- La cuantizacion a 4 bits reduce precision a cambio de tamano; no anade conocimiento ni garantiza correccion en las salidas.
- El modelo solo declara soporte de ingles (`language: en`); el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en la lectura de imagenes y en la generacion de codigo: el autor no publica tasas de error ni evaluaciones independientes de este build.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: apache-2.0, que permite uso comercial con atribucion; sin embargo, el comportamiento derivado de la abliteracion puede entrar en conflicto con politicas de uso de plataformas o productos concretos.
- Solo se ejecuta en Apple Silicon con mlx-vlm; no hay builds GGUF ni soporte documentado para CUDA.
- Los benchmarks citados son del modelo original a precision completa, no de este build cuantizado; no hay evaluacion publicada del impacto de la cuantizacion 4-bit en las metricas.
- El recuento de parametros de 32B procede del nombre del modelo base y no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper de AesCode: https://arxiv.org/abs/2610.18860
- Paper de abliteration (Arditi et al. 2024): https://arxiv.org/abs/2406.11717
- Build bf16 de la familia: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Build 8-bit de la familia: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Herramienta Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
