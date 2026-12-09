# Agustin1987/flux-3-image-klein-pup

## Resumen

FLUX 3 Image Klein Prompt Upsampler es un modelo visión-lenguaje de 9B parámetros desarrollado por Agustin1987 (fine-tune sobre Qwen3.5-9B de Alibaba) que actúa como expansor de prompts para el modelo generativo de imágenes FLUX 3 Image Klein de Black Forest Labs. Su función es transformar una petición breve del usuario (por ejemplo, "un hombre paseando a su perro, sol de tarde") en un prompt detallado de unas 220 palabras con decisiones explícitas sobre medio, estilo, composición, iluminación, cámara, sujetos, materiales y posiciones en el encuadre.

El modelo resuelve un problema concreto del pipeline text-to-image: los modelos de difusión de última generación responden mejor a descripciones densas y estructuradas que a peticiones coloquiales. Este upsampler acepta hasta 10 imágenes de referencia y listas opcionales de bounding boxes, y devuelve un único prompt optimizado para FLUX 3 Image Klein, incluyendo una tabla de cajas cuando se proporcionan. Es un fine-tune completo de Qwen3.5-9B con la torre de visión congelada.

Es relevante porque Black Forest Labs lo integra por defecto en su código de inferencia y en la pipeline modular de Diffusers, y porque está liberado bajo Apache 2.0, lo que permite su uso comercial y su despliegue en producción sin restricciones adicionales. El modelo se publicó el 9 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (Qwen3.5-9B con torre de visión congelada) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (salida); la petición de entrada puede estar en cualquier idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 18.8 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de Qwen3.5-9B, un transformer multimodal de la familia Qwen 3.5 con torre de visión, sobre el que se ha realizado un ajuste en dos etapas. En la primera, entrenamiento supervisado sobre pares de peticiones cortas y sus prompts expandidos; en la segunda, ajuste por preferencias (preference tuning) sobre pares de prompts generados por el propio modelo, renderizados con FLUX 3 Image Klein con la misma semilla y ordenados según la calidad de la imagen resultante. Durante todo el proceso la torre de visión permaneció congelada.

La innovación principal no está en la arquitectura, sino en el propósito: el modelo está especializado en producir prompts estructurados que cubren medio y estilo, escena, iluminación y cámara, y cada sujeto con sus colores, materiales y posición en el encuadre. Cuando hay bounding boxes, las conserva exactamente como una tabla de cajas tras el prompt, y el prompt cita cada caja por su id. El texto que debe renderizarse en la imagen se mantiene literal, entre comillas. El modelo dispone de cuatro system prompts (`t2i`, `i2i`, `t2i_bbox`, `i2i_bbox`) que seleccionan el modo de operación.

## Capacidades

- Expansión de prompts para text-to-image: convierte peticiones breves en descripciones densas de ~220 palabras con decisiones explícitas de estilo, composición e iluminación.
- Expansión de prompts para edición de imagen (i2i): con hasta 10 imágenes de referencia, redacta la instrucción describiendo qué cambia y qué permanece, por apariencia.
- Soporte de layout con bounding boxes: acepta cajas como JSON y devuelve el prompt con una tabla de cajas que el modelo de imagen respeta.
- Procesamiento multimodal: recibe texto e imágenes de referencia en el mismo mensaje.
- Salida en inglés independientemente del idioma de la petición.
- Sin soporte documentado de tool calling ni de razonamiento multi-paso más allá del propio proceso de reescritura.
- Modo thinking desactivado en los ejemplos de uso (`enable_thinking=False`).

## Casos de uso

- Pipeline de generación de imágenes en producción: integrar el upsampler por defecto antes de FLUX 3 Image Klein para elevar la calidad y fidelidad de las imágenes generadas a partir de peticiones coloquiales de usuarios finales.
- Edición de imágenes con referencias: en herramientas de retoque asistido, el modelo analiza las imágenes de referencia y redacta instrucciones precisas ("pon una bandana roja al perro") adaptadas al contenido real de las referencias.
- Composición con layout controlado: en diseño gráfico automatizado, el modelo recibe bounding boxes y genera prompts que sitúan cada elemento exactamente donde indica la caja, útil para maquetación de banners o carteles.
- Herramienta de autoría de prompts: exponer el modelo como servicio independiente (vía `python -m flux3.pup`) para que creadores obtengan prompts detallados sin ejecutar el generador de imágenes.
- Integración en ComfyUI: activar el switch `enable_prompt_upsampler` de las plantillas oficiales para mejorar los flujos de trabajo de artistas digitales sin cambiar de herramienta.
- Localización de peticiones multilingües: al aceptar peticiones en cualquier idioma y devolver prompts en inglés, sirve de puente para usuarios hispanohablantes que trabajan con FLUX 3 Image Klein.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede ejecutarlo en bfloat16 con `device_map="auto"`.
- Cuantización a 8 bits o 4 bits permitiría ajustarlo en GPUs de 16 GB o 12 GB, aunque no se documentan recetas oficiales de cuantización.
- Opciones de despliegue: Transformers (`Qwen3_5ForConditionalGeneration`), código de inferencia oficial de FLUX 3 Image Klein, pipeline modular de Diffusers y ComfyUI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX 3 Image Klein Pup (este) | 9,4B | no disponible | Upsampling de prompts para FLUX 3 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | VLM generalista | según Qwen | Hugging Face |
| LLM genérico con system prompt | variable | variable | Upsampling con `system_prompts.json` | variable | Amplia |

El modelo base Qwen3.5-9B puede realizar la misma tarea usando los system prompts oficiales, pero sin el ajuste específico ni el preference tuning sobre renders de FLUX 3. Cualquier otro LLM puede sustituirlo con esos prompts, según indica la propia model card, aunque con menor alineación al formato esperado.

## Limitaciones y advertencias

- La salida es siempre en inglés; la petición de entrada puede estar en cualquier idioma, pero el prompt resultante no.
- Los prompts están optimizados exclusivamente para FLUX 3 Image Klein; ningún otro modelo de imagen participó en el entrenamiento, por lo que su uso con otros generadores puede degradar resultados.
- Riesgo de alucinación: al expandir peticiones breves, el modelo inventa detalles (vestuario, iluminación, composición) que el usuario no solicitó; es un comportamiento por diseño, pero puede sorprender en flujos donde se espera fidelidad literal.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria independiente.
- No se documentan sesgos específicos ni evaluación de robustez multilingüe más allá de la entrada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de FLUX 3 Image Klein (modelo de imagen al que sirve) antes de desplegar en producción.
- El modelo se publicó bajo el espacio de un usuario individual (Agustin1987), no bajo la organización oficial de Black Forest Labs, pese a que la model card referencia el repo oficial `black-forest-labs/flux-3-image-klein-pup`; conviene confirmar la procedencia antes de usarlo en entornos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/Agustin1987/flux-3-image-klein-pup
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- FLUX 3 Image Klein base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Repositorio de inferencia: https://github.com/black-forest-labs/flux-3-image-klein
- Ejemplo de prompt expandido: https://github.com/black-forest-labs/flux-3-image-klein/blob/main/examples/base/man_dog.json
- Plantillas ComfyUI: https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy
