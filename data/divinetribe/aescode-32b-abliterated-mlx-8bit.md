# divinetribe/AesCode-32B-abliterated-MLX-8bit

## Resumen

AesCode-32B-abliterated-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo microsoft/AesCode-32B, un fine-tune de Qwen3-VL-32B-Instruct orientado a la generación de código estético (HTML y CSS) a partir de una captura de pantalla. Lo publica el usuario divinetribe en Hugging Face y está pensado para ejecutarse en Apple Silicon de forma local y privada, sin API ni servicios en la nube. La arquitectura es la de un modelo multimodal de tipo `Qwen3VLForConditionalGeneration` (transformer con torre de visión) y el pipeline declarado es `image-text-to-text`.

El build aplica abliteración direccional sobre la torre de lenguaje (dirección extraída de la capa 44 de 64, técnica de Arditi et al. 2024) y cuantiza únicamente esa torre a 8 bits, manteniendo los 351 tensores `vision_tower.*` en bfloat16 para preservar la calidad de la ruta de imagen. El tamaño en disco es de aproximadamente 34 GB (36,0 GB de repositorio). La licencia declarada es Apache-2.0 y el único idioma listado es inglés.

Su relevancia actual radica en que permite ejecutar un modelo de 32B con visión en un Mac con memoria unificada suficiente, en un flujo de trabajo tipo Claude Code local, sacrificando la mitad de tamaño frente a la versión bf16 a cambio de una pérdida de calidad controlada en la torre de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de visión) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit en la torre de lenguaje; bfloat16 en la torre de visión |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base microsoft/AesCode-32B es un fine-tune de Qwen/Qwen3-VL-32B-Instruct que recibe una captura de pantalla y genera el HTML y CSS necesarios para recrearla (diapositivas, carteles, dashboards, páginas de producto). La arquitectura subyacente es un transformer multimodal con torre de visión y torre de lenguaje; el modelo original se entrenó con lo que el paper de los autores denomina "decoupled cross-modal rewards" (arXiv:2610.18860), una estrategia de recompensa desacoplada entre modalidades para generación de código estético.

Esta versión concreta introduce dos modificaciones respecto al original: (1) abliteración por ablación direccional aplicada solo a la torre de lenguaje, con la dirección calculada en la capa 44 de 64, dejando la torre de visión sin tocar; y (2) cuantización a 8 bits de la torre de lenguaje, manteniendo los 351 tensores de la torre de visión en bfloat16. El autor indica que la cuantización no añade conocimiento ni corrige la salida, y que la abliteración elimina la dirección de rechazo del modelo. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de código HTML y CSS a partir de una imagen de referencia (capturas de pantalla de diapositivas, carteles, dashboards y páginas de producto).
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con la torre de visión operativa en bf16.
- Auditoría de contenido visual: el autor documenta una prueba real sobre una página de producto en la que el modelo produce análisis de SEO, marketing y accesibilidad, además de texto alternativo para imágenes.
- Generación de texto conversacional en inglés.
- Capacidad de seguir instrucciones de formato (el ejemplo de la model card pide "un único archivo HTML con CSS en línea").
- Razonamiento multimodal orientado a diseño y estética visual.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking ni audio en la información disponible.

## Casos de uso

- Recreación de interfaces a partir de capturas: el modelo recibe una screenshot de una página o dashboard y devuelve un archivo HTML con CSS en línea, útil para prototipado rápido de front-end sin escribir el marcado a mano.
- Auditoría de accesibilidad y SEO sobre páginas renderizadas: a partir de una imagen de la página, el modelo identifica encabezados, llamadas a la acción y elementos visuales, y propone texto alternativo para las imágenes, como se documenta en la prueba del autor sobre ineedhemp.com.
- Generación de diapositivas y carteles: el modelo está entrenado específicamente para reconstruir layouts visuales (slides, posters) como código, lo que permite convertir un mockup en HTML reproducible.
- Desarrollo local en Apple Silicon sin nube: con `mlx-vlm` y la cuantización de 8 bits, se puede integrar en un flujo de trabajo tipo Claude Code local (el autor enlaza claude-code-local) sin API keys ni telemetría, adecuado para entornos con requisitos de privacidad.
- Prototipado de páginas de producto de comercio electrónico: a partir de una captura de una ficha de producto, generar el HTML/CSS de la ficha, incluyendo tarjetas, botones y valoraciones.
- Evaluación comparativa de calidad de cuantización: el propio autor usa este build como caso de estudio de hasta qué punto la cuantización 8-bit preserva la capacidad de visión frente a la versión bf16.
- Generación de componentes de interfaz para documentación técnica: convertir diagramas o capturas de paneles de administración en fragmentos HTML embebibles.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del paper de AesCode (arXiv:2610.18860), con una evaluación de 300 muestras de estilo infográfico puntuadas por corrección de reglas y calidad visual. Son cifras del modelo original microsoft/AesCode-32B, no de esta cuantización:

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

No se han publicado resultados de benchmarks específicos para esta versión abliterada y cuantizada a 8 bits en la información disponible. El autor solo documenta una prueba cualitativa de visión sobre una captura real, sin métricas numéricas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 36,0 GB y el autor indica unos 34 GB en disco; para inferencia en Apple Silicon se necesita memoria unificada suficiente para cargar los pesos más el contexto y las activaciones, por lo que se requiere un Mac con al menos 48 GB de memoria unificada (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: Apple Silicon de la serie M (M-series Mac); no se documenta soporte para GPU NVIDIA en este build, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada alta; no aplica a RTX 4090 u otras GPU NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`), y el proyecto claude-code-local del autor para uso integrado en Claude Code. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este build.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Overall, benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-8bit (este) | no disponible (base 32B) | no disponible | no disponible para este build | Apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B | 32B (según nombre) | no disponible | 85,89 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61,10 (con referencia) | no disponible en la información | Hugging Face |
| AesCode-32B-abliterated-MLX-bf16 | no disponible (base 32B) | no disponible | no disponible | Apache-2.0 | Hugging Face (misma familia) |
| AesCode-32B-abliterated-MLX-4bit | no disponible (base 32B) | no disponible | no disponible | Apache-2.0 | Hugging Face (misma familia) |

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo del modelo: puede producir contenido que el modelo original rechazaría. El autor advierte explícitamente que el usuario es responsable de lo que construya.
- La cuantización a 8 bits introduce pérdida de precisión en la torre de lenguaje; el autor indica que no añade conocimiento ni garantiza corrección de la salida.
- Riesgo de alucinación en la generación de código y en las auditorías visuales: el modelo puede inventar elementos de la página o atributos que no están en la imagen.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para conversaciones o documentos largos.
- Restricción de plataforma: el formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en infraestructura NVIDIA sin reconversión.
- Licencia Apache-2.0: permite uso comercial, pero debe verificarse el cumplimiento de las licencias del modelo base (Qwen3-VL-32B-Instruct) y del fine-tune original.
- El recuento de parámetros no está verificado y el tamaño de pesos no debe inferirse de él.
- No hay benchmarks independientes que evalúen específicamente esta cuantización abliterada.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Paper de abliteración (Arditi et al. 2024): https://arxiv.org/abs/2406.11717
- Versión bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Versión 4bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
