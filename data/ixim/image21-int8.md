# ixim/Image21-INT8

## Resumen

Image21-INT8 es una conversión comunitaria del modelo de difusión Qwen-Image-2.1 (desarrollado por Qwen, el equipo de modelos de Alibaba) al formato INT8 mediante bitsandbytes. Lo publica el usuario ixim en Hugging Face y su propósito es reducir el coste de memoria de un modelo de generación y edición de imágenes de aproximadamente 7.100 millones de parámetros, manteniendo los pesos en 8 bits. No es un lanzamiento oficial de Qwen, sino una derivación independiente que hereda la licencia qwen-research del modelo base.

El modelo resuelve dos tareas dentro del pipeline `QwenImage21Pipeline` de diffusers: text-to-image y edición de imágenes por instrucciones, incluyendo la generación de imágenes con canal alfa (RGBA) y la eliminación de fondos con transparencia real. La cuantización a INT8 resulta relevante para equipos con VRAM limitada, ya que el repositorio ocupa 18,9 GB frente a los aproximadamente 28 GB que exigiría un checkpoint en BF16 con el mismo número de parámetros.

La model card documenta una revisión de la evaluación de edición fechada el 24 de septiembre de 2026 en la que los pesos no cambian, pero se corrige el protocolo de semillas y se retira la recomendación previa de generar a 2048 px con decodificación VAE por teselas. Esa revisión, junto con los avisos sobre artefactos residuales, conviene tenerla presente antes de adoptar el modelo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusión para imágenes (pipeline `QwenImage21Pipeline` en diffusers); detalles internos no disponibles |
| Parametros totales | 7.116.566.528 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | INT8 (bitsandbytes); el modelo base admite BF16 |
| Idiomas soportados | en, zh |
| Licencia | qwen-research (etiqueta `license: other` en Hugging Face) |
| Formato de pesos | safetensors (con cuantización bitsandbytes) |
| Libreria | diffusers |
| Tamano del repositorio | 18,9 GB |
| Tarea | text-to-image y edición de imágenes (RGBA) |
| Descargas / likes | 27 / 1 |
| Fecha de creacion | 2026-09-20 |
| Ultima actualizacion | 2026-09-26 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen-Image-2.1: no se especifica si emplea un transformer de difusión estándar, un esquema MMDiT o variantes híbridas, ni se documentan el número de tokens de entrenamiento, la composición del dataset o si hubo fases de ajuste por preferencias. Lo que sí consta es que el pipeline de diffusers asociado es `QwenImage21Pipeline` y que el modelo maneja entradas y salidas con canal alfa, lo que implica un tratamiento específico de la transparencia en la generación.

La contribución de esta ficha es la cuantización: los pesos se han convertido a INT8 con bitsandbytes, una técnica de cuantización de precisión reducida que disminuye el espacio en memoria y el ancho de banda necesario para mover los pesos, a cambio de una posible pérdida de fidelidad. La model card indica explícitamente que los pesos no cambiaron en la revisión del 24 de septiembre de 2026, solo el protocolo de evaluación y los valores por defecto de inferencia. No se documentan innovaciones arquitectónicas propias de esta conversión; el trabajo del autor se limita a la cuantización y a la evaluación comparativa BF16 frente a INT8.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en inglés y chino.
- Edición de imágenes guiada por instrucciones en lenguaje natural, con preservación del sujeto y del fondo cuando la instrucción lo exige.
- Generación y edición con canal alfa (RGBA), incluyendo eliminación real de fondo con transparencia.
- Control de la semilla de generación y de la semilla de la imagen de origen de forma independiente, con rechazo explícito de colisiones conocidas entre ambas.
- Control de la resolución de la imagen de referencia y de las dimensiones de salida mediante parámetros separados (`--resolution`, `--width`, `--height`).
- Soporte de decodificación VAE por teselas como opción de ahorro de memoria, no como mejora de calidad.
- Soporte de KV cache y de CPU offload del modelo en el pipeline de inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general o audio; el alcance es generación y edición de imágenes.

## Casos de uso

- Edición de producto para catálogo de comercio electrónico: cambiar el color o el material de un objeto (por ejemplo, una taza) manteniendo iluminación y fondo, usando una semilla de edición independiente de la de origen para evitar la reproducción del ruido original.
- Eliminación de fondos con transparencia real: generar PNG con canal alfa para fichas de producto, avatares o material de marketing, aprovechando la capacidad RGBA del pipeline.
- Sustitución de fondos en fotografía de retrato o de naturaleza: reemplazar un fondo por otro (por ejemplo, nieve) conservando el sujeto principal, con la advertencia de que la preservación no es perfecta en todos los casos.
- Prototipado rápido de conceptos visuales en equipos con GPU de gama media: la versión INT8 reduce el requisito de VRAM frente al checkpoint BF16, lo que permite iterar en estaciones de trabajo con 24 GB o menos.
- Generación de ilustraciones bilingües para mercados anglófono y sinófono: el modelo declara soporte de inglés y chino, útil para materiales localizados en ambos idiomas.
- Automatización de variantes creativas en pipelines de diseño: integrar el script de inferencia en un flujo por lotes que aplique instrucciones de edición sobre una misma imagen base con semillas controladas y reproducibles.
- Evaluación comparativa de cuantización: usar los conjuntos de muestras BF16 e INT8 incluidos en el repositorio para medir la degradación introducida por la cuantización antes de decidir el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, SSIM u otros) en la información disponible. La model card incluye una evaluación cualitativa de edición con cinco casos y dos semillas independientes (1000042 y 1000123), comparando BF16 e INT8 a 1024 px, 40 pasos, CFG=1, con KV cache, CPU offload y VAE sin teselas, pero el autor la describe como muestras informales y no como un benchmark oficial. Tampoco se ofrecen cifras de latencia o throughput en esa revisión, ya que la captura de latentes estaba activada con fines de diagnóstico.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio INT8 ocupa 18,9 GB en disco; en ejecución se necesita espacio adicional para activaciones, latentes y el VAE, por lo que conviene reservar un margen por encima de los pesos. No se publica una cifra oficial de VRAM pico.
- GPU recomendadas: no disponibles de forma oficial. Por tamaño de pesos, encajan GPU profesionales con 24 GB o más (A100, H100, L40S, RTX 4090) y, con CPU offload activado, tarjetas de menor capacidad.
- ¿Cabe en GPU de consumo? Con 18,9 GB de pesos en INT8, una RTX 4090 (24 GB) es la opción de consumo más realista; en tarjetas de 16 GB o menos sería necesario el offload a CPU, con la penalización de velocidad correspondiente.
- Opciones de despliegue: diffusers con el pipeline `QwenImage21Pipeline` y bitsandbytes para la carga INT8; el script `scripts.infer` incluido en el repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo de difusión.
- Latencia y throughput: no disponibles. La model card renuncia explícitamente a reclamar mejoras de velocidad en la revisión de evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Image21-INT8 (esta ficha) | 7.116.566.528 | INT8 (bitsandbytes) | edicion a 1024 px en la suite evaluada; 2048 px con teselas desaconsejado | qwen-research | Hugging Face, diffusers |
| Qwen/Qwen-Image-2.1 (base) | no disponible en la informacion | BF16 | misma familia de pipeline | qwen-research | Hugging Face, oficial |
| Otras conversiones comunitarias de Qwen-Image | no disponible en la informacion | no disponible | no disponible | qwen-research | no disponible |

La comparación directa con alternativas de otros fabricantes (FLUX, Stable Diffusion 3.5, etc.) no está disponible en la información proporcionada, por lo que no se incluyen cifras que no puedan verificarse.

## Limitaciones y advertencias

- Es una conversión comunitaria, no una versión oficial de Qwen; el soporte y la validación corren a cargo del autor de la conversión.
- La cuantización INT8 puede introducir degradación de calidad frente a BF16; la propia model card conserva un control fallido en el que una manzana verde cambia a amarilla con la semilla 1000123 en ambas precisiones.
- La recomendación anterior de generar a 2048 px con decodificación VAE por teselas queda retirada: se detectaron manchas verticales atribuidas al tiling del VAE en el ejemplo auditado. El tiling sigue disponible como opción de memoria, no como garantía de calidad.
- Reutilizar la semilla de la imagen de origen al editar puede reproducir el ruido original y confundir la evaluación; se debe usar una semilla de edición independiente.
- La preservación del sujeto y del detalle fino no es perfecta: en muestras revisadas se pierden ramas o detalle de un pájaro ya presentes en la edición fallida.
- Idiomas declarados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Licencia qwen-research: conviene revisar sus términos antes de cualquier uso comercial, ya que las licencias de investigación suelen imponer restricciones.
- Riesgo de sesgos y de alucinación visual inherente a los modelos generativos; no se documentan evaluaciones de sesgo en la información disponible.
- No se publican cifras de latencia ni de VRAM pico, lo que dificulta el dimensionamiento previo de infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ixim/Image21-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Discusión sobre semillas en diffusers: https://github.com/huggingface/diffusers/issues/14824
- Auditoría visual de la evaluación: https://huggingface.co/ixim/Image21-INT8/resolve/main/evaluation/editing-v2/AUDIT.md
- Comparativa interactiva: https://huggingface.co/ixim/Image21-INT8/resolve/main/evaluation/editing-v2/comparison.html
- Resultados de búsqueda web sobre "ixim": no relevantes para este modelo (corresponden a una sociedad francesa, un grupo de trabajo del Consejo de la UE y una web de estilo de vida; no guardan relación con el autor del modelo).
