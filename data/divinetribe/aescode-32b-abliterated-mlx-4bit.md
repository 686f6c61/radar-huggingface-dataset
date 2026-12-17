# divinetribe/AesCode-32B-abliterated-MLX-4bit

## Resumen

AesCode-32B-abliterated-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a la generacion de codigo HTML y CSS a partir de capturas de pantalla. El modelo original lo desarrolla el equipo AesCode de Microsoft, y esta variante la publica el usuario divinetribe con dos modificaciones: cuantizacion 4-bit de la torre de lenguaje y abliteracion direccional del rechazo (Arditi et al. 2024) aplicada solo a la torre de lenguaje, manteniendo la torre de vision en bfloat16.

La relevancia de esta build es practica: permite ejecutar un modelo multimodal de 32B en Apple Silicon de forma local y offline, sin claves de API ni telemetria, mediante mlx-vlm. La torre de vision conserva los 351 tensores en bf16, de modo que la ruta de imagen no pierde calidad por la cuantizacion.

El modelo resuelve la tarea de "screenshot-to-code" de alta fidelidad visual (slides, posters, dashboards, paginas de producto) y, al estar abliterado, elimina la direccion de rechazo del modelo, lo que amplia el rango de peticiones que acepta sin filtros de negativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de vision) |
| Parametros totales | 32B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en torre de lenguaje; bf16 en torre de vision |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen3-VL-32B-Instruct, un transformer multimodal de la familia Qwen3-VL que combina una torre de lenguaje con una torre de vision capaz de procesar imagenes y texto. AesCode-32B se entrena especificamente para la tarea de generacion de codigo estetico: recibe una captura de pantalla y produce el HTML y CSS que la recrean, con un enfoque de "decoupled cross-modal rewards" descrito en el paper del equipo (arXiv:2610.18860).

Esta build concreta aplica dos transformaciones sobre el modelo base: cuantizacion 4-bit de la torre de lenguaje (manteniendo los 351 tensores `vision_tower.*` en bfloat16) y abliteracion direccional del rechazo segun el metodo de Arditi et al. (arXiv:2406.11717), tomando la direccion de la capa 44 de 64 de la torre de lenguaje. La torre de vision no se modifica. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el finetune original.

## Capacidades

- Generacion de codigo HTML y CSS a partir de imagenes (screenshot-to-code) con enfasis en calidad visual.
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Razonamiento multimodal: auditorias de paginas web (SEO, marketing, accesibilidad) y generacion de texto alternativo para imagenes.
- Generacion de texto y codigo en general, heredada de Qwen3-VL-32B-Instruct.
- Capacidad de seguir instrucciones complejas de diseno (slides, posters, dashboards, paginas de producto).
- Ejecucion local y privada en Apple Silicon mediante mlx-vlm.
- Comportamiento sin rechazo en la torre de lenguaje por la abliteracion aplicada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Recreacion de interfaces a partir de capturas: el modelo recibe un screenshot de una pagina de producto o dashboard y devuelve un unico archivo HTML con CSS inline, util para prototipado rapido y migracion de disenos.
- Auditoria de accesibilidad y SEO sobre paginas existentes: a partir de una captura, el modelo identifica elementos de la pagina (titulos, botones, badges, breadcrumbs) y genera texto alternativo para imagenes, como se documenta en la prueba de vision del autor.
- Generacion de slides y posters: el modelo produce HTML/CSS con calidad visual evaluada en el benchmark de AesCode, adecuado para herramientas de diseno automatizado.
- Prototipado de paginas de producto en comercio electronico: dada una referencia visual, genera la maqueta funcional con los elementos clave (precio, selector de cantidad, boton de compra), reduciendo el tiempo de maquetacion.
- Asistente de codigo local en Mac: integrado en flujos tipo Claude Code Local, permite generar y editar codigo front-end sin conexion ni claves de API, con privacidad total.
- Evaluacion de fidelidad visual en pipelines de QA: el modelo puede comparar una captura de la implementacion con la referencia y describir discrepancias de layout.
- Generacion de dashboards y paneles de datos: a partir de una imagen de referencia, produce el HTML/CSS del panel, util para equipos que necesitan maquetas rapidas.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del paper de AesCode (arXiv:2610.18860) y de la model card de microsoft/AesCode-32B. Corresponden al modelo original, no a esta cuantizacion 4-bit. El benchmark consta de 300 muestras de estilo infografia, puntuadas en correccion de seguimiento de reglas y calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks independientes para esta build cuantizada. El autor indica que la build 4-bit supero una prueba cualitativa de vision (auditoria de una pagina real de ineedhemp.com) comparada con la version de precision completa.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 18 GB en disco para los pesos; en Apple Silicon se recomienda al menos 24 GB de memoria unificada para inferencia comoda con contexto y procesamiento de imagenes.
- GPU recomendadas: Apple Silicon M-series (M1 Pro/Max/Ultra, M2/M3/M4 Pro/Max/Ultra). No esta pensado para GPU NVIDIA; requiere el framework MLX.
- Cabe en GPU consumer: si, en Macs con 24 GB o mas de memoria unificada; no aplica a GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-vlm (libreria oficial para ejecutar el modelo), con ejemplo de linea de comandos `python -m mlx_vlm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-4bit | 32B | no disponible | no evaluado en esta build (base: 85.89) | apache-2.0 | Hugging Face, MLX |
| microsoft/AesCode-32B | 32B | no disponible | 85.89 | apache-2.0 | Hugging Face |
| Qwen3-VL-32B-Instruct | 32B | no disponible | 61.10 (con referencia) | no disponible | Hugging Face |
| AesCode-32B-abliterated-MLX-bf16 | 32B | no disponible | no disponible | apache-2.0 | Hugging Face, MLX |
| AesCode-32B-abliterated-MLX-8bit | 32B | no disponible | no disponible | apache-2.0 | Hugging Face, MLX |

La comparativa directa mas relevante es con las otras builds de la misma familia (bf16 y 8-bit), que ofrecen mayor fidelidad a cambio de mas espacio en disco. Frente a Qwen3-VL-32B-Instruct, AesCode mejora notablemente la calidad visual en la tarea de generacion de codigo a partir de imagen.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo del modelo: puede generar contenido que el modelo original rechazaria. El usuario es responsable del uso.
- La cuantizacion 4-bit reduce precision; no anade conocimiento ni garantiza correccion en las salidas.
- La torre de vision se mantiene en bf16, pero la cuantizacion de la torre de lenguaje puede afectar tareas de razonamiento complejo.
- Solo se declara soporte de ingles (`en`); el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL y del finetune de Microsoft.
- El modelo esta disenado para Apple Silicon con MLX; no es directamente desplegable en infraestructura NVIDIA sin conversion.
- Los benchmarks disponibles corresponden al modelo original sin cuantizar ni abliterar; no hay evaluacion independiente de esta build.
- Riesgo de alucinacion en la generacion de codigo y en la descripcion de imagenes: no se han publicado tasas de error.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Build bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Build 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Paper abliteracion: https://arxiv.org/abs/2406.11717
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
