# anionex/Unlimited-SVG-MLX-BF16

## Resumen

Unlimited-SVG MLX BF16 es una conversión a formato MLX del modelo baidu/Unlimited-SVG, un modelo multimodal image-text-to-text especializado en la generación de gráficos vectoriales SVG a partir de imágenes raster. El autor de la conversión es anionex, que publica los pesos originales en BF16 adaptados al ecosistema MLX de Apple Silicon, sin ningún tipo de cuantización. El modelo resuelve el problema de la vectorización automática de imágenes: dado un bitmap de entrada, produce código SVG editable y escalable.

La arquitectura es deepseek_vl_v2, un transformer multimodal con unos 3.336 millones de parámetros totales, según los datos reales de safetensors. El checkpoint espera una imagen global de 2048 × 2048 píxeles y un prompt concreto (`<image> SVG:`) para funcionar correctamente. Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan vectorizar imágenes de forma local, sin depender de servicios en la nube, con la ventaja de que la licencia MIT permite uso comercial sin restricciones.

Esta ficha se centra en la versión MLX BF16 publicada por anionex, una conversión de pesos que mantiene los valores originales del modelo de Baidu pero con nombres de tensor MLX, disposición de convolución adaptada y expertos apilados. El repositorio ocupa 6,7 GB y está pensado para ejecutarse mediante el paquete `unlimited-svg-mlx`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | deepseek_vl_v2 (transformer multimodal image-text-to-text) |
| Parámetros totales | 3.336.106.240 (aproximadamente 3,34 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 sin cuantizar (pesos originales); el runtime permite seleccionar precisión con `--precision` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura deepseek_vl_v2, un diseño multimodal que combina un codificador visual con un modelo de lenguaje para tareas image-text-to-text. La conversión de anionex mantiene los valores de peso originales en BF16, renombra los tensores al esquema de MLX, adapta la disposición de las convoluciones y apila los expertos, lo que sugiere la presencia de componentes tipo mixture-of-experts en el diseño original de DeepSeek-VL v2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de esta publicación no está en el entrenamiento, sino en la portabilidad: traslada un modelo de generación de SVG al ecosistema MLX para aprovechar la memoria unificada de los chips Apple Silicon. El checkpoint está calibrado para una entrada de imagen de 2048 × 2048 píxeles y un prompt específico, lo que condiciona tanto el preprocesado como la calidad de la salida.

## Capacidades

- Generación de gráficos vectoriales SVG a partir de imágenes raster (image-text-to-text).
- Vectorización de ilustraciones, logotipos e iconos con salida en código SVG editable.
- Procesamiento de imágenes de alta resolución (2048 × 2048) gracias a la configuración del checkpoint.
- Ejecución local en Apple Silicon mediante MLX, con soporte de precisión BF16.
- Interfaz de línea de comandos (`unlimited-svg-mlx generate`) y API de Python.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio adicionales: no disponible (la única modalidad documentada es imagen de entrada y SVG de salida).

## Casos de uso

- Vectorización de logotipos para diseño gráfico: se introduce el bitmap del logotipo y el modelo devuelve un SVG escalable que puede editarse en Illustrator o Inkscape, eliminando el trabajo manual de trazado.
- Conversión de iconos para interfaces: a partir de capturas o assets raster de una app, se generan iconos SVG ligeros y adaptables a distintos tamaños de pantalla.
- Preparación de ilustraciones para impresión: imágenes de 2048 × 2048 se convierten en vectores que mantienen nitidez al ampliarse para cartelería o serigrafía.
- Automatización de pipelines de diseño en Mac: integración del comando `unlimited-svg-mlx generate` en scripts de CI/CD locales o flujos de trabajo de estudio para procesar lotes de imágenes.
- Digitalización de material escaneado: conversión de dibujos o esquemas escaneados en SVG editables para documentación técnica o manuales.
- Prototipado rápido en entornos sin GPU dedicada: al ejecutarse en Apple Silicon con MLX, permite vectorizar imágenes en un portátil Mac sin depender de servicios en la nube ni de GPUs NVIDIA.
- Investigación en generación de código visual: uso del modelo como base para estudiar la síntesis de SVG condicionada por imagen y evaluar la calidad de la conversión raster a vector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de pesos BF16 de aproximadamente 3,34 mil millones de parámetros, el peso del modelo ronda los 6,7 GB; se necesita memoria adicional para activaciones y para la imagen de entrada de 2048 × 2048. En Apple Silicon, la memoria unificada debe cubrir el modelo más el margen de trabajo.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3 y M4, preferiblemente con 16 GB o más de memoria unificada). No está pensado para GPUs NVIDIA ni para CUDA.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente; no se documenta soporte para GPUs de consumo NVIDIA.
- Opciones de despliegue: MLX mediante el paquete `unlimited-svg-mlx` (CLI y API de Python). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG MLX BF16 (este) | ~3,34 mil millones | no disponible | Image-text-to-text (SVG) | MIT | Hugging Face, MLX |
| baidu/Unlimited-SVG | no disponible | no disponible | Image-text-to-text (SVG) | MIT | Hugging Face |
| Alternativas de vectorización raster a SVG | no disponible | no disponible | Vectorización | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El checkpoint espera una imagen de entrada de 2048 × 2048 píxeles y el prompt exacto `<image> SVG:`; desviarse de esta configuración puede degradar la calidad de la salida.
- Solo se documenta la modalidad imagen a SVG; no hay evidencia de capacidades de texto, código general, matemáticas o tool calling.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de calidad de los SVG generados.
- Los idiomas soportados no están documentados, lo que limita la evaluación de su comportamiento multilingüe.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia del modelo base baidu/Unlimited-SVG y los términos de los datos de entrenamiento originales.
- La ejecución está restringida al ecosistema MLX y Apple Silicon; no hay soporte documentado para CUDA, vLLM, llama.cpp u otros runtimes.
- Al ser una conversión de pesos, cualquier limitación del modelo base se hereda en esta versión.
- El número de descargas (115) y de likes (1) es bajo, lo que indica poca validación comunitaria hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anionex/Unlimited-SVG-MLX-BF16
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Checkpoint original de referencia: https://huggingface.co/baidu/Unlimited-SVG/tree/b75458ab68df9088cbb3ad64db7ea59ac6d062d6
- Runtime y API de Python: https://github.com/Anionex/unlimited-svg-mlx
