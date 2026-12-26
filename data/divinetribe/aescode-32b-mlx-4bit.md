# divinetribe/AesCode-32B-MLX-4bit

## Resumen

AesCode-32B-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/AesCode-32B, un ajuste fino de Qwen3-VL-32B-Instruct (arquitectura Qwen3VLForConditionalGeneration) especializado en generar codigo HTML y CSS a partir de una captura de pantalla. Lo publica el usuario divinetribe en Hugging Face y esta empaquetado con la libreria MLX de Apple para ejecutarse de forma local y privada en Mac con chip de la serie M. El modelo combina dos torres: una torre de lenguaje cuantizada a 4 bits y una torre de vision que se mantiene en bfloat16 (351 tensores `vision_tower.*`) para no degradar la lectura de imagenes.

El problema que resuelve es la recreacion fiel de interfaces visuales (diapositivas, posters, dashboards, paginas de producto) como marcado web, una tarea en la que los modelos de vision-lenguaje genericos suelen fallar en fidelidad visual y cumplimiento de reglas. El modelo base AesCode-32B fue desarrollado por el equipo de Microsoft (paper arXiv:2610.18860) y se evalua sobre un benchmark propio de 300 muestras de tipo infografia. Esta version cuantizada ocupa unos 18-19,6 GB en disco, lo que permite ejecutarla en equipos Apple Silicon de gama alta sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | no disponible (el recuento del repositorio no es verificable) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en la torre de lenguaje; bf16 en la torre de vision |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3-VL-32B-Instruct, un transformer multimodal con torre de vision y torre de lenguaje. En esta build concreta, la torre de lenguaje se cuantiza a 4 bits mientras que los 351 tensores de la torre de vision (`vision_tower.*`) y los ficheros de configuracion (`vision_config` y configuracion del procesador) se conservan en bfloat16, de modo que el camino de procesamiento de imagen mantiene su calidad. El modelo base AesCode-32B fue entrenado por Microsoft con un esquema de recompensas multimodales desacopladas para generacion de codigo estetico, segun el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860).

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni de si se aplico RLHF o DPO en el ajuste fino. La cuantizacion MLX no anade conocimiento al modelo: unicamente reduce la precision de pesos para disminuir el tamano. El autor indica que cada build se somete a una prueba de vision antes de publicarse (auditoria de una captura real de una pagina de producto), y que esta version de 4 bits la supero.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una imagen de referencia (capturas de pantalla de slides, posters, dashboards y paginas de producto).
- Generacion de texto y conversacion multimodal (pipeline image-text-to-text).
- Razonamiento visual: descripcion de elementos de una interfaz, auditoria SEO, marketing y accesibilidad, y redaccion de textos alternativos (alt-text) para imagenes.
- Capacidad de seguimiento de instrucciones para recrear una captura como un unico fichero HTML con CSS en linea.
- Ejecucion local y offline en Apple Silicon mediante mlx-vlm, sin claves de API ni telemetria.
- No se documenta soporte de tool calling, function calling, modo agente ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Recreacion de maquetas y disenos como HTML/CSS: se introduce una captura de un diseno y se pide un unico fichero HTML con CSS en linea; el modelo base esta ajustado especificamente para esta tarea y la build conserva la torre de vision en bf16 para mantener la fidelidad.
- Auditoria de accesibilidad y SEO de paginas existentes: a partir de una captura, el modelo identifica elementos reales de la pagina (navegacion, formularios, imagenes) y propone alt-text y mejoras, como demuestra la prueba del autor sobre una pagina de producto.
- Prototipado rapido de dashboards e infografias: el modelo base se evalua sobre 300 muestras de tipo infografia, por lo que es adecuado para convertir bocetos visuales en marcado estructurado.
- Desarrollo asistido en local para desarrolladores front-end: integrable en un flujo de trabajo tipo Claude Code Local en un Mac, permitiendo generar y revisar marcado sin enviar capturas a servicios externos.
- Generacion de paginas de producto y landing pages: el modelo puede tomar una referencia visual de tienda y producir la estructura HTML/CSS correspondiente, util para equipos de e-commerce que trabajan con plantillas.
- Procesamiento privado de capturas sensibles: al ejecutarse completamente offline en Apple Silicon, es apto para entornos donde no se pueden subir imagenes de interfaces internas a la nube.
- Analisis de interfaces para documentacion tecnica: descripcion de componentes y jerarquia visual de una pantalla para alimentar guias o especificaciones.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y la model card del modelo base microsoft/AesCode-32B, no de esta build cuantizada. El benchmark consta de 300 muestras de tipo infografia evaluadas en correccion de reglas y calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

No hay resultados publicados especificos para la version MLX 4-bit. El autor afirma que la build de 4 bits supero la prueba cualitativa de vision, pero no aporta metricas cuantitativas de la cuantizacion.

## Requisitos de hardware

- Tamano en disco del repositorio: 19,6 GB (unos 18 GB segun la model card), frente a bf16 (calidad completa) y 8-bit (mitad de tamano) disponibles en la misma familia.
- VRAM/memoria unificada estimada: no disponible de forma oficial; por el tamano del repositorio, se requiere memoria unificada de al menos 24 GB para cargar el modelo y contexto, y se recomienda 32 GB o mas para margen de ejecucion.
- GPU recomendadas: Apple Silicon de la serie M (M-series), requisito del framework MLX; no se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon de gama alta; no aplica a RTX 4090 ni similares por el framework MLX.
- Opciones de despliegue: mlx-vlm (unica via documentada), con ejemplo de ejecucion via `python -m mlx_vlm.generate`. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-4bit (este) | no disponible (base 32B) | no disponible | no disponible para la build 4-bit | apache-2.0 | Hugging Face, MLX |
| AesCode-32B (base) | 32B | no disponible | 85,89 Overall / 77,44 Visual | apache-2.0 | Hugging Face |
| Qwen3-VL-32B-Instruct (base del backbone) | 32B | no disponible | 61,10 Overall (con referencia) | no disponible en la informacion | Hugging Face |
| AesCode-32B-MLX-8bit / bf16 | 32B | no disponible | no disponible | apache-2.0 | Hugging Face, MLX |

La comparativa con modelos propietarios aparece en el benchmark del paper (Claude Opus 4.8 y GPT-5.5, sin imagen de referencia), pero no hay datos de contexto ni de parametros para ellos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits reduce precision; el autor advierte explicitamente que no anade conocimiento ni garantiza que la salida sea correcta.
- Solo se declara soporte de ingles (`en`); el rendimiento en otros idiomas no esta documentado.
- Longitud de contexto no disponible; no se puede asumir una ventana concreta para entradas largas.
- Riesgo de alucinacion en la descripcion de elementos de una imagen no documentado cuantitativamente; la prueba del autor es cualitativa y sobre una unica pagina.
- Los benchmarks publicados corresponden al modelo base AesCode-32B, no a esta build cuantizada.
- Restriccion de plataforma: requiere Apple Silicon y la libreria MLX; no es desplegable en infraestructura NVIDIA con las herramientas habituales.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los modelos base (Qwen3-VL) en la cadena de dependencias.
- No se documenta soporte de tool calling ni de modo agente, por lo que no es adecuado para pipelines que dependan de esas capacidades sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Modelo base AesCode-32B: https://huggingface.co/microsoft/AesCode-32B
- Backbone Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper AesCode (arXiv:2610.18860): https://arxiv.org/abs/2610.18860
- Version MLX bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Version MLX 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Pagina de software del autor: https://nicedreamzwholesale.com/software/huggingface/
