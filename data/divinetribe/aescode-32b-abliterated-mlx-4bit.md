# divinetribe/AesCode-32B-abliterated-MLX-4bit

## Resumen

AesCode-32B-abliterated-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune multimodal de Qwen/Qwen3-VL-32B-Instruct orientado a la generación de código estético: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrearla (presentaciones, pósters, paneles de control, páginas de producto). El modelo lo publica el usuario divinetribe, no Microsoft, y su valor añadido respecto al original es triple: cuantización a 4 bits del torre de lenguaje para reducir el peso en disco a unos 18 GB, abliteración de la dirección de rechazo (ablación direccional de Arditi et al. 2024) aplicada solo al torre de lenguaje, y preservación del torre de visión en bfloat16 para no degradar la ruta de imagen.

La arquitectura subyacente es Qwen3VLForConditionalGeneration, con 33.357.390.064 parámetros totales según los safetensors del repositorio, es decir, un transformer denso de aproximadamente 32B con torre de visión acoplada. El modelo base AesCode-32B se entrenó con recompensas desacopladas entre modalidades (paper arXiv:2610.18860) para optimizar simultáneamente el cumplimiento de reglas de maquetación y la calidad visual del resultado.

Es relevante ahora porque permite ejecutar localmente en un Mac con Apple Silicon un modelo multimodal de 32B especializado en generación de interfaces, sin claves de API ni telemetría, usando mlx-vlm. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque la abliteración elimina los mecanismos de rechazo y traslada al usuario toda la responsabilidad sobre el contenido generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer denso multimodal con torre de visión) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits en el torre de lenguaje, bfloat16 en el torre de visión (351 tensores vision_tower.*) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, librería mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo Qwen3-VL con codificador de visión integrado, en la variante Qwen3VLForConditionalGeneration. La torre de lenguaje se cuantizó a 4 bits, mientras que los 351 tensores de vision_tower.* se mantuvieron en bfloat16 junto con vision_config y los configs del procesador, de modo que la ruta de imagen conserva la precisión original. La abliteración se aplicó únicamente al torre de lenguaje, tomando la dirección de rechazo de la capa 44 de 64, siguiendo la técnica de ablación direccional de Arditi et al. (arXiv:2406.11717); la torre de visión quedó intacta.

El modelo base microsoft/AesCode-32B es un finetune de Qwen/Qwen3-VL-32B-Instruct entrenado con recompensas desacopladas entre modalidades (decoupled cross-modal rewards), según el paper arXiv:2610.18860. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición exacta del dataset ni los detalles del pipeline de RLHF o DPO empleado. El autor de esta cuantización declara que cada tamaño de la familia pasa una puerta de calidad de visión antes de publicarse: se alimenta una captura real de una página de producto y se comprueba que la auditoría SEO, de marketing y de accesibilidad, junto con el alt-text generado, siga siendo equiparable al modelo en precisión completa. Esta build de 4 bits superó dicha prueba.

## Capacidades

- Generación de código HTML y CSS a partir de una imagen: recrea capturas de pantalla de presentaciones, pósters, paneles de control y páginas de producto.
- Comprensión de imágenes: describe elementos de interfaz, jerarquía visual, colores y componentes de una página.
- Auditoría de accesibilidad y SEO sobre capturas: identifica estructura, textos alternativos y elementos interactivos.
- Generación de texto conversacional multi-turno.
- Capacidades de código generales heredadas del backbone Qwen3-VL-32B.
- Soporte multimodal image-text-to-text mediante el pipeline declarado.
- Ejecución local en Apple Silicon con mlx-vlm, sin servicios en la nube.
- Modo sin rechazos (abliterated): el modelo no aplica la dirección de rechazo del original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Recreación de maquetas a partir de capturas: un diseñador sube una captura de un póster o una diapositiva y el modelo devuelve un único archivo HTML con CSS en línea listo para iterar. Es adecuado porque el modelo se entrenó específicamente para esta tarea con recompensas de calidad visual.
- Prototipado rápido de interfaces en local: un desarrollador convierte bocetos o screenshots de referencia en componentes HTML/CSS sin enviar material confidencial a una API externa, gracias a la ejecución offline con mlx-vlm en un Mac.
- Auditoría de accesibilidad de páginas existentes: se introduce una captura de la página y se solicita un informe con alt-text, contraste y estructura semántica; el modelo identificó correctamente elementos reales en la prueba del autor.
- Generación de alt-text para catálogos de producto: a partir de capturas de fichas de producto, el modelo produce descripciones textuales utilizables en sistemas de gestión de contenido.
- Integración en Claude Code Local: el autor indica que el modelo puede ejecutarse dentro de Claude Code Local en el propio Mac, lo que permite asistencia de código privada y gratuita en un flujo de trabajo de terminal.
- Conversión de paneles de control a código mantenible: a partir de una captura de un dashboard, generar la estructura HTML y los estilos para reimplementarlo en un proyecto web, aprovechando la comprensión de jerarquía visual del modelo.
- Evaluación de sistemas de visión en Apple Silicon: sirve como banco de pruebas para medir hasta qué punto la cuantización de 4 bits del torre de lenguaje degrada tareas de imagen cuando el torre de visión se mantiene en bf16.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y la model card del modelo base AesCode-32B, no de esta cuantización concreta. El benchmark cubre 300 muestras de estilo infográfico y puntúa cumplimiento de reglas y calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks específicos de esta cuantización de 4 bits en la información disponible. El autor solo declara que superó la prueba cualitativa de visión descrita en la model card.

## Requisitos de hardware

- Tamaño en disco: aproximadamente 18 GB (el repositorio ocupa 19,6 GB).
- VRAM o memoria unificada estimada: al menos 18-20 GB libres para cargar los pesos; se recomienda 24 GB o más para dejar margen al contexto y a la imagen de entrada.
- Plataforma: Apple Silicon (M-series) mediante mlx-vlm; no está pensado para CUDA.
- GPU consumer: cabe en Mac con memoria unificada de 24 GB o superior (por ejemplo, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max con 24 GB o más). No aplica a GPU NVIDIA consumer porque el formato es MLX.
- Despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`); también puede usarse desde Claude Code Local según el autor.
- Alternativas de precisión: la familia incluye variantes bf16 (calidad completa) y 8 bits (mitad de tamaño) para máquinas con más memoria.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-4bit (esta ficha) | 33,36B | no disponible | Imagen a HTML/CSS, 4 bits MLX, abliterated | Apache 2.0 | Hugging Face, Apple Silicon |
| microsoft/AesCode-32B | no disponible | no disponible | Imagen a HTML/CSS, precisión completa | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | ~32B | no disponible | Visión-lenguaje general | no disponible en la informacion | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | Propietario, referencia en el benchmark | Propietaria | API |

La comparación cuantitativa del benchmark del modelo base sitúa a AesCode-32B (85,89 overall) por delante de Claude Opus 4.8 (76,78) y GPT-5.5 (76,31) en la tarea específica de generación de código estético, y muy por encima de su backbone Qwen3-VL-32B (61,10) cuando este recibe imagen de referencia. No hay datos que permitan comparar el rendimiento de la versión abliterada y cuantizada frente al original.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo del modelo: no aplicará negativas aprendidas y puede producir contenido inapropiado o dañino. El autor lo advierte explícitamente.
- Solo se declara inglés como idioma soportado; el rendimiento en castellano no está verificado.
- La cuantización a 4 bits introduce pérdida de precisión: el autor reconoce que no añade conocimiento ni garantiza correcciones, solo reduce tamaño.
- Riesgo de alucinación en la descripción de imágenes y en el código generado: el HTML/CSS producido debe revisarse antes de usarse en producción.
- No hay benchmarks independientes de esta cuantización; los números citados corresponden al modelo base en precisión completa.
- Formato MLX: no es portable a CUDA ni a servidores con GPU NVIDIA sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética del contenido generado recae en el usuario.
- El modelo se publica en un repositorio de un tercero (divinetribe), no en el oficial de Microsoft; conviene verificar la integridad de los pesos.
- El contexto máximo no se documenta en la información disponible, lo que dificulta planificar conversaciones largas o documentos extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Variante 8 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Paper de AesCode: https://arxiv.org/abs/2610.18860
- Paper de abliteración: https://arxiv.org/abs/2406.11717
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
