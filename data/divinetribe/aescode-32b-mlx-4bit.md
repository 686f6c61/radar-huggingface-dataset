# divinetribe/AesCode-32B-MLX-4bit

## Resumen

AesCode-32B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct especializado en generación de código estético a partir de imágenes. El modelo recibe una captura de pantalla (por ejemplo, de un dashboard, un póster o una página de producto) y produce el HTML y CSS necesarios para recrearla. Lo publica el usuario divinetribe, no el equipo original de Microsoft, y está pensado exclusivamente para ejecutarse en Apple Silicon mediante la librería mlx-vlm.

La relevancia de esta build concreta reside en su estrategia de cuantización mixta: solo la torre de lenguaje se reduce a 4 bits, mientras que los 351 tensores de la torre de visión se mantienen en bfloat16. Esto preserva la calidad del procesamiento de imagen, que es precisamente la entrada crítica del modelo, a cambio de un tamaño de aproximadamente 18 GB en disco. El resultado es un modelo multimodal de 32B parámetros que cabe en Macs de gama alta sin necesidad de inferencia en la nube ni claves de API.

La familia incluye tres variantes (bf16, 8 bits y 4 bits) y el autor publica cada una solo tras superar una prueba de visión sobre una captura real. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés, aunque el modelo base Qwen3-VL tiene capacidades multilingües más amplias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3VLForConditionalGeneration), torre de visión más torre de lenguaje |
| Parametros totales | 32B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en la torre de lenguaje, bfloat16 en la torre de visión |
| Idiomas soportados | inglés (declarado); el backbone Qwen3-VL soporta más idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), aproximadamente 18 GB en disco |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen3-VL-32B-Instruct, por lo que hereda la arquitectura transformer multimodal de Qwen3-VL: una torre de visión que procesa la imagen de entrada y una torre de lenguaje que genera la secuencia de tokens correspondiente al HTML y CSS. El pipeline declarado es image-text-to-text. El finetune original de Microsoft, AesCode-32B, se entrenó según el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), que propone un esquema de recompensas desacopladas entre modalidades para alinear la generación de código con criterios estéticos y de fidelidad visual. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

Esta build de divinetribe no reentrena el modelo: aplica cuantización de 4 bits a la torre de lenguaje y conserva la torre de visión en bfloat16, junto con los 351 tensores `vision_tower.*` y las configuraciones de visión y del procesador. El autor verifica cada tamaño publicado con una prueba funcional: alimenta una captura real de una página de producto y solicita una auditoría SEO, de marketing y de accesibilidad más textos alternativos de imagen; la build de 4 bits superó la prueba describiendo correctamente los elementos de la página.

## Capacidades

- Generación de código HTML y CSS a partir de una captura de pantalla, con salida en un único archivo y CSS en línea.
- Reconstrucción de interfaces: slides, pósters, dashboards, páginas de producto y páginas de aterrizaje.
- Procesamiento de imagen de alta fidelidad gracias a la torre de visión conservada en bfloat16.
- Auditoría de páginas web: análisis SEO, de marketing y de accesibilidad sobre capturas reales.
- Generación de textos alternativos (alt-text) para imágenes.
- Comprensión de estructura visual: navegación, rejillas de dos columnas, galerías de miniaturas, formularios de compra, badges de confianza y pestañas de descripción.
- Capacidades heredadas del backbone Qwen3-VL-32B-Instruct en razonamiento visual y generación de texto.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Recreación de maquetas a partir de capturas: un diseñador sube una captura de un dashboard y el modelo devuelve un archivo HTML con CSS en línea listo para iterar. Es adecuado porque el finetune está entrenado específicamente para esa tarea y la torre de visión conserva precisión.
- Prototipado rápido de páginas de producto: a partir de una captura de una ficha de producto (galería, precio, badges, pestañas), el modelo genera la estructura HTML que un equipo de frontend puede refinar.
- Auditoría de accesibilidad y SEO sobre capturas: el modelo puede señalar elementos de la página y proponer alt-text, como demuestra la prueba de validación del autor sobre una página real.
- Generación de slides y pósters: convertir una imagen de referencia en HTML/CSS para presentaciones o material promocional, útil en equipos de marketing que trabajan con plantillas.
- Flujos locales y privados en Mac: integración en herramientas de desarrollo local como Claude Code Local, sin enviar capturas a servicios en la nube, lo que resulta relevante para materiales confidenciales.
- Automatización de conversión diseño-a-código en pipelines internos: procesar lotes de capturas de un sistema de diseño para generar borradores de componentes que luego se revisan manualmente.
- Asistencia en docencia de frontend: generar ejemplos de HTML/CSS a partir de imágenes para ilustrar técnicas de maquetación.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y la model card del modelo original de Microsoft, sobre un benchmark de 300 muestras de estilo infográfico, con puntuación de corrección en el seguimiento de reglas y calidad visual. No son mediciones de esta build cuantizada.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

No se han publicado resultados de benchmarks específicos de la versión MLX 4-bit en la información disponible. El autor solo indica que superó la prueba cualitativa de visión descrita en la model card.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 18 GB en disco para los pesos; se necesita memoria unificada suficiente para cargar los pesos más el contexto y las activaciones, por lo que se recomienda un Mac con 32 GB o más.
- Hardware objetivo: Apple Silicon (series M). El modelo usa la librería MLX y no está pensado para GPU NVIDIA.
- GPU consumer: no aplica en el sentido habitual; el equivalente es un Mac con memoria unificada de 32 GB o superior. Las variantes bf16 y 8 bits de la familia requieren más memoria.
- Despliegue: mlx-vlm mediante `python -m mlx_vlm.generate`, con soporte de imagen y prompt. No hay información sobre vLLM, llama.cpp, Ollama o TGI para esta build, que es específica de MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-4bit | 32B | no disponible | Imagen a HTML/CSS, cuantizado 4 bits MLX | Apache 2.0 | Hugging Face, Apple Silicon |
| microsoft/AesCode-32B | 32B | no disponible | Imagen a HTML/CSS, precisión completa | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | Visión-lenguaje general | no disponible en la información | Hugging Face |
| Claude Opus 4.8 / GPT-5.5 | no disponible | no disponible | Modelos propietarios de propósito general | propietaria | API |

La comparación directa con los modelos propietarios solo es posible en el benchmark del paper, donde AesCode-32B supera a Claude Opus 4.8 y GPT-5.5 en la tarea específica de generación de código estético con imagen de referencia, aunque estos últimos se evaluaron sin referencia.

## Limitaciones y advertencias

- La cuantización a 4 bits reduce precisión: el autor advierte que no añade conocimiento ni garantiza la corrección de la salida.
- El modelo está especializado en una tarea concreta (imagen a HTML/CSS); su rendimiento en tareas generales de visión o texto puede degradarse respecto al backbone Qwen3-VL.
- El idioma declarado es únicamente inglés; el comportamiento en castellano no está verificado.
- Riesgo de alucinación en la interpretación de la imagen y en la generación de contenido no presente en la captura.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías sobre la salida generada.
- Requiere hardware Apple Silicon y la librería mlx-vlm; no es portable a otros entornos sin conversión adicional.
- Los benchmarks citados corresponden al modelo original en precisión completa, no a esta build cuantizada.
- El modelo base es un finetune de Qwen3-VL-32B-Instruct; conviene revisar las limitaciones y sesgos del backbone original, no detalladas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Modelo base original: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Variante 8 bits: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Herramienta de ejecución local: https://github.com/nicedreamzapp/claude-code-local
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Más modelos del autor: https://nicedreamzwholesale.com/software/huggingface/
