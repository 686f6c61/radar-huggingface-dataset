# jejejis/Qwen-Image-Edit

## Resumen

Qwen-Image-Edit es la variante de edición de imágenes de Qwen-Image, un modelo de difusión de 20.000 millones de parámetros desarrollado por el equipo Qwen (Alibaba). A diferencia de un modelo texto-a-imagen convencional, está diseñado para recibir una imagen de entrada junto con una instrucción en lenguaje natural y producir una versión editada, cubriendo tanto edición de apariencia (añadir, eliminar o modificar elementos manteniendo el resto de píxeles intactos) como edición semántica (rotación de objetos, transferencia de estilo, creación de IP).

Su rasgo diferencial es la edición precisa de texto: admite añadir, borrar o reemplazar texto en inglés y chino dentro de la imagen preservando tipografía, tamaño y estilo originales. Esto lo convierte en una de las pocas alternativas abiertas capaces de manipular rótulos, carteles o interfaces gráficas de forma fiable, algo relevante para flujos de diseño, publicidad y generación de variantes de producto.

El repositorio analizado es una réplica comunitaria (`jejejis/Qwen-Image-Edit`) con licencia Apache 2.0, pesos en safetensors y 20.430.401.088 parámetros según los metadatos del Hub. La arquitectura combina el backbone de difusión de Qwen-Image con dos ramas de condicionamiento: Qwen2.5-VL para el control semántico y el codificador VAE para el control de apariencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (texto/imagen a imagen) con doble condicionamiento: Qwen2.5-VL (semántica visual) y VAE Encoder (apariencia visual) |
| Parámetros totales | 20.430.401.088 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de edición de imagen; no se especifica ventana de contexto textual) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Qwen-Image-Edit se construye sobre el modelo base Qwen-Image de 20B, extendiendo su pipeline de difusión hacia la tarea de edición. La clave técnica es la doble realimentación de la imagen de entrada: por un lado se pasa por Qwen2.5-VL, que aporta representaciones semánticas de alto nivel; por otro, se pasa por el VAE Encoder, que aporta información de apariencia de bajo nivel. Esta combinación permite que el modelo elija entre mantener las regiones no editadas pixel a pixel o recomponer toda la imagen preservando la semántica.

El informe técnico asociado (`arxiv:2508.02324` y PDF de Qwen) documenta el entrenamiento, pero en la información proporcionada no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon etapas de RLHF o DPO. Sí se indica que el modelo hereda la capacidad de renderizado de texto de Qwen-Image, lo que habilita la edición de texto bilingüe dentro de la imagen.

## Capacidades

- Edición de apariencia: añadir, eliminar o modificar elementos concretos manteniendo el resto de la imagen sin cambios.
- Edición semántica: creación de IP, rotación de objetos (90° y 180°) y síntesis de nuevas vistas.
- Transferencia de estilo: conversión de retratos y escenas a estilos artísticos (por ejemplo, Studio Ghibli).
- Edición de texto precisa en inglés y chino, preservando fuente, tamaño y estilo.
- Edición bilingüe (en, zh).
- Generación de variantes de imagen a partir de una imagen de entrada y un prompt textual.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Publicidad y retail: sustituir el texto y el color de un envase o cartel manteniendo la tipografía original, útil para generar variantes de producto en distintos idiomas (inglés y chino) sin rehacer el diseño.
- Diseño de interfaz y mockups: editar etiquetas y botones dentro de capturas o maquetas para mostrar versiones localizadas a clientes.
- Creación de IP y merchandising: mantener la consistencia de un personaje (por ejemplo, una mascota de marca) mientras se cambian poses, fondos o estilos, como se muestra con la serie MBTI del capibara de Qwen.
- Síntesis de vistas de producto: rotar un objeto 90° o 180° para obtener imágenes de la parte trasera a partir de una sola foto de catálogo.
- Retoque fotográfico y avatares virtuales: transferir el estilo de un retrato a una estética artística concreta para avatares de redes o perfiles.
- Localización de material gráfico: traducir rótulos de inglés a chino (o viceversa) conservando el diseño, útil en campañas internacionales.
- Prototipado rápido en estudios de diseño: iterar cambios de color, iluminación o composición sobre una imagen base sin volver a generar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card afirma que Qwen-Image-Edit alcanza rendimiento SOTA en tareas de edición de imagen en varios benchmarks públicos, pero no incluye las tablas con las cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 20.430.401.088 parámetros en bfloat16, solo los pesos ocupan aproximadamente 40,9 GB, por lo que la inferencia completa no cabe en GPU de consumo estándar sin cuantizar.
- GPU recomendadas: no especificadas en la información disponible; por tamaño de pesos, el modelo encaja en A100 80GB o H100 80GB en bfloat16.
- Cuantización a 8 bits o 4 bits (no documentada en la ficha) sería necesaria para acercarse a una RTX 4090 de 24 GB, pero no se confirma soporte oficial de esos formatos.
- Opciones de despliegue: el autor indica `diffusers` (`QwenImageEditPipeline`), cargando en `torch.bfloat16` y ejecutando en CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de la model card emplea `num_inference_steps = 50` y `true_cfg_scale = 4.0`, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-Edit (este) | 20.430.401.088 | No disponible | Apache 2.0 | Hugging Face, ModelScope, Qwen Chat |
| Qwen-Image (base, texto a imagen) | 20B | No disponible | Apache 2.0 (según información) | Hugging Face, ModelScope |
| Resto de alternativas | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos comparables de otros modelos de edición de imagen, por lo que no se pueden contrastar cifras de parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- El repositorio `jejejis/Qwen-Image-Edit` es una réplica comunitaria con 0 descargas y 0 likes; para uso en producción conviene verificar los pesos originales de `Qwen/Qwen-Image-Edit`.
- No se documentan sesgos conocidos del modelo en la información disponible.
- Los modelos de difusión pueden producir ediciones inconsistentes, artefactos o alucinaciones visuales; no se aportan tasas de error.
- La edición de texto está documentada solo en inglés y chino; no se garantiza el soporte de otros idiomas, incluido el español.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base Qwen-Image y de Qwen2.5-VL utilizados como componentes.
- El tamaño del repositorio (57,7 GB) implica requisitos de almacenamiento elevados para descarga y despliegue.
- No se especifican límites de resolución de imagen ni número máximo de pasos de edición.
- La model card original contiene enlaces e instrucciones de uso; deben validarse en el repositorio oficial antes de adoptarlas en producción.

## Enlaces

- Repositorio analizado: https://huggingface.co/jejejis/Qwen-Image-Edit
- Repositorio oficial: https://huggingface.co/Qwen/Qwen-Image-Edit
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-Edit
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-Edit
- Qwen Chat: https://chat.qwen.ai/
- Blog: https://qwenlm.github.io/blog/qwen-image-edit/
- Informe técnico (PDF): https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen-Image/Qwen_Image.pdf
- Paper (arXiv): https://arxiv.org/abs/2508.02324
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image
- Discord: https://discord.gg/CV4E9rpNSD
