# kandinskylab/Kandinsky-ImageSR-2.0-Diffusers

## Resumen

Kandinsky ImageSR 2.0 es un modelo de superresolución de imagen desarrollado por KandinskyLab, orientado a mejorar la calidad de imágenes existentes y a ampliarlas hasta ×4 en un único paso de flujo. Este repositorio concreto (`Kandinsky-ImageSR-2.0-Diffusers`) contiene exactamente los mismos pesos que la versión original `kandinskylab/Kandinsky-ImageSR-2.0`, pero empaquetados en el formato nativo de la librería Diffusers, de modo que puede cargarse directamente con `KandinskyImageSRPipeline`.

El modelo se basa en un transformer de difusión (arquitectura de flow matching) con aproximadamente 3.960 millones de parámetros, lo que lo sitúa en la gama de los modelos generativos de imagen de gran tamano. A diferencia de los pipelines de upscaling por etapas, aquí un único transformer procesa la imagen a su resolución original (×1) o la escala ×2 o ×4 en una sola pasada, controlando el equilibrio entre fidelidad y detalle sintetizado mediante un parámetro de "creatividad" con niveles de 0 a 8.

Es relevante ahora porque ofrece una alternativa de código abierto (licencia MIT) para tareas de restauración y ampliación de imagen, con integración directa en Diffusers y una versión cuantizada en GGUF Q8_0 para entornos con menos VRAM. El repositorio es reciente y de baja difusión (43 descargas, 2 likes en el momento de la consulta), por lo que debe evaluarse con cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (flow matching), pipeline `KandinskyImageSRPipeline` |
| Parametros totales | 3.958.950.976 (aprox. 3,96 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; no procesa texto) |
| Tipos de cuantizacion | GGUF Q8_0 disponible en repo separado; pesos originales en bfloat16 |
| Idiomas soportados | No disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT (el VAE incluido proviene de FLUX.1-schnell, Apache-2.0) |
| Formato de pesos | safetensors (Diffusers); GGUF Q8_0 en repo alternativo |

## Arquitectura y entrenamiento

El modelo emplea un transformer de difusión formulado como flow matching, que realiza la superresolución en un único paso de flujo en lugar de una cadena de etapas de upscaling. El pipeline acepta una imagen de entrada tratada como sRGB y produce la salida a la misma resolución (×1) o ampliada ×2 o ×4. El control de "creatividad" (niveles 0 a 8, con el nivel 4 por defecto) se traduce internamente en un valor `t` que modula la cantidad de detalle sintetizado frente a la fidelidad al original: por ejemplo, para ×4 el rango va de 0,17 a 0,38 con valor por defecto 0,244; para ×2, de 0,07 a 0,30 con 0,15; y para ×1, de 0,005 a 0,118 con 0,05.

El VAE incluido en el pipeline procede de la release `black-forest-labs/FLUX.1-schnell`, con licencia Apache-2.0. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones adicionales más allá del esquema de un solo paso de flujo y el control de creatividad.

## Capacidades

- Superresolución de imagen con factores ×1, ×2 y ×4 en un único paso de flujo.
- Mejora de imagen a resolución original (×1), útil para restauración sin cambio de escala.
- Control ajustable de creatividad (niveles 0 a 8) para priorizar fidelidad o detalle sintetizado.
- Recomendación de niveles bajos para preservar texto fino y detalles delicados.
- Entrada tratada como sRGB.
- Integración nativa con la librería Diffusers mediante `KandinskyImageSRPipeline`.
- Carga de transformer cuantizado en GGUF Q8_0 mediante `KandinskyImageSRTransformer3DModel.from_single_file`.
- No se documentan capacidades de texto, código, tool calling, agentes, visión general ni audio; es un modelo específico de imagen.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: usar el modo ×2 o ×4 con un nivel de creatividad bajo (por ejemplo, 2 o 3) para recuperar detalle sin inventar rasgos inexistentes en rostros o texturas.
- Ampliación de material gráfico para impresión: escalar imágenes ×4 antes de enviarlas a imprenta, ajustando el nivel de creatividad según el tipo de contenido (nivel bajo para ilustraciones con texto, más alto para fotografía natural).
- Mejora de capturas de pantalla y documentos escaneados: emplear ×1 o ×2 con creatividad mínima para preservar la legibilidad del texto fino, tal como recomienda la model card.
- Preparación de assets para pipelines de generación de imagen: superresolver imágenes de referencia o resultados de otros modelos antes de reutilizarlas en flujos de image-to-image.
- Preprocesado en pipelines de visión por computador: aumentar la resolución de imágenes de entrada para etapas posteriores de detección o segmentación, usando ×2 con creatividad baja para no introducir artefactos.
- Despliegue en entornos con VRAM limitada: cargar el transformer cuantizado en GGUF Q8_0 y pasarlo al pipeline para reducir requisitos de memoria en GPUs de gama media.
- Prototipado rápido en aplicaciones web o demos: integrar el pipeline de Diffusers en un servicio de mejora de imágenes con la versión cuantizada y un único paso de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 3,96 mil millones de parámetros, los pesos en bfloat16 ocupan aproximadamente 7,9 GB, a los que hay que sumar el VAE y las activaciones; en la práctica se recomienda al menos 12-16 GB de VRAM para la versión completa, aunque este dato no está confirmado por el autor.
- Versión cuantizada GGUF Q8_0: reduce el peso del transformer a aproximadamente la mitad respecto a bfloat16, lo que facilita su uso en GPUs con 8-12 GB de VRAM (estimación, no confirmada).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabría esperar uso en A100, H100, RTX 4090 y GPUs consumer de gama alta; para GPUs de 8 GB sería necesario recurrir a la versión cuantizada.
- Cabe en GPU consumer: probablemente en RTX 4090 y modelos con 16 GB o más usando pesos bfloat16; en GPUs de 8-12 GB, con la versión GGUF Q8_0.
- Opciones de despliegue: Diffusers (pipeline nativo), con soporte de transformer cuantizado en GGUF. No se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI (estos últimos orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles. El modelo realiza la superresolución en un único paso de flujo, lo que en principio reduce el coste frente a pipelines multi-etapa, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas oficiales con otros modelos de superresolución en la información proporcionada. A continuación se indica qué datos sí están disponibles para este modelo; las alternativas se listan sin cifras verificadas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kandinsky ImageSR 2.0 | 3,96 mil millones | No aplica | MIT | safetensors (Diffusers), GGUF Q8_0 | Superresolución ×1/×2/×4 en un paso de flujo |
| Alternativas de superresolución | No disponible | No aplica | No disponible | No disponible | No se han proporcionado datos comparativos |

## Limitaciones y advertencias

- Modelo de imagen: no procesa texto, código ni lenguaje natural; no debe evaluarse como modelo de lenguaje.
- Riesgo de alucinación visual: los niveles de creatividad altos sintetizan detalle que puede no existir en la imagen original; para texto fino y detalles críticos se recomienda usar niveles bajos.
- Sin datos publicados de sesgos, composición del dataset ni evaluación de calidad; no es posible valorar sesgos demográficos o culturales.
- Repositorio con muy baja adopción (43 descargas, 2 likes) y creado recientemente; menor validación comunitaria frente a modelos establecidos.
- Licencia MIT para el código y el modelo, pero el VAE incluido proviene de FLUX.1-schnell (Apache-2.0), por lo que conviene revisar los términos de esa componente si se redistribuye.
- No se documentan límites de resolución de entrada, comportamiento con imágenes fuera de sRGB ni rendimiento en dominios específicos (médico, satelital, etc.).
- No hay información sobre latencia, throughput ni consumo de memoria reales; los requisitos de hardware indicados son estimaciones a partir del número de parámetros.

## Enlaces

- Repositorio Hugging Face (Diffusers): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Diffusers
- Repositorio base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Versión cuantizada GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Sitio web de KandinskyLab: https://kandinskylab.ai/
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
