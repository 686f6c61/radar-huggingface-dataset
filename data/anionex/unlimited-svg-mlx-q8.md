# anionex/Unlimited-SVG-MLX-Q8

## Resumen

Unlimited-SVG MLX Q8 es una conversión cuantizada del modelo baidu/Unlimited-SVG, un sistema de imagen-a-texto especializado en la generación de gráficos vectoriales SVG a partir de imágenes ráster. La conversión la mantiene el desarrollador independiente anionex y está optimizada para ejecutarse en Apple Silicon mediante el framework MLX de Apple. El modelo resuelve el problema de la vectorización automática de imágenes: dada una imagen de entrada, produce código SVG editable y escalable, una tarea relevante para diseño gráfico, edición y pipelines de producción que necesitan assets vectoriales.

Arquitectura y tamaño: se trata de un modelo multimodal basado en la familia DeepSeek-VL2 (tag `deepseek_vl_v2`), con 3.336.106.240 parámetros totales según los pesos safetensors del repositorio. La cuantización es affine de 8 bits con group size 64, aplicada a las proyecciones lineales, los expertos enrutados y el embedding del lenguaje, mientras que convoluciones, tablas de posición, normas y pesos del router conservan precisión en coma flotante. El repositorio ocupa 3,6 GB.

La relevancia actual del checkpoint radica en que permite ejecutar localmente en hardware Apple Silicon un modelo de vectorización de imágenes sin depender de servicios en la nube, con licencia MIT heredada del modelo base. La entrada esperada es una imagen global de 2048 × 2048 y el prompt `<image> SVG:`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-VL2 (vision-lenguaje, tag `deepseek_vl_v2`) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8-bit, group size 64 (Q8) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El checkpoint deriva de baidu/Unlimited-SVG, un modelo de la familia DeepSeek-VL2 que combina un codificador visual con un modelo de lenguaje para tareas de imagen-a-texto. La conversión a MLX aplica cuantización affine de 8 bits con group size 64 sobre las proyecciones lineales, los expertos enrutados y el embedding del lenguaje; las convoluciones, las tablas de posición, las capas de normalización y los pesos del router se mantienen en coma flotante para preservar la precisión en los componentes sensibles. El resultado es un checkpoint de 3,6 GB ejecutable con la librería MLX de Apple.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la propia cuantización MLX y del pipeline de generación SVG. La conversión se realizó a partir del commit `b75458ab68df9088cbb3ad64db7ea59ac6d062d6` del repositorio de Baidu.

## Capacidades

- Generación de código SVG a partir de imágenes ráster (vectorización imagen-a-SVG).
- Procesamiento de imagen multimodal con entrada de 2048 × 2048 píxeles.
- Salida de gráficos vectoriales editables y escalables.
- Ejecución local en Apple Silicon mediante MLX.
- Interfaz de línea de comandos y API de Python a través del paquete `unlimited-svg-mlx`.
- Soporte de prompts con la plantilla `<image> SVG:`.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades más allá de la vectorización.

## Casos de uso

- Vectorización de logotipos y marcas: a partir de un PNG o JPG de un logotipo, el modelo genera un SVG editable que puede ajustarse en Illustrator o Inkscape, evitando el trazado manual.
- Conversión de assets para diseño web: transformar ilustraciones ráster en SVG para reducir peso y permitir escalado sin pérdida en sitios y aplicaciones.
- Preparación de material para impresión: generar versiones vectoriales de ilustraciones que deban imprimirse a gran formato con calidad.
- Automatización de pipelines de diseño: integrar la CLI `unlimited-svg-mlx` en scripts de procesamiento por lotes que conviertan carpetas de imágenes a SVG.
- Prototipado en equipos de diseño: generar borradores vectoriales rápidos que los diseñadores refinan después, reduciendo el tiempo de trazado inicial.
- Investigación en visión-lenguaje: usar el checkpoint como base para experimentos de generación de código estructurado a partir de imágenes en entornos Apple Silicon.
- Flujos offline en macOS: vectorizar imágenes localmente sin enviar datos a servicios externos, útil por privacidad o por falta de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el checkpoint pesa 3,6 GB en disco; en ejecución en Apple Silicon se necesita memoria unificada suficiente para cargar los pesos Q8 más las activaciones del codificador visual y del modelo de lenguaje. No se dispone de cifra oficial de memoria pico.
- GPU recomendadas: Apple Silicon (familias M1, M2, M3, M4 y superiores) con memoria unificada suficiente; el modelo está empaquetado específicamente para MLX, no para CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no aplica a GPU NVIDIA por el formato MLX.
- Opciones de despliegue: librería MLX, paquete `unlimited-svg-mlx` (CLI y API de Python). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Unlimited-SVG MLX Q8 (este) | 3.336.106.240 | no disponible | safetensors MLX Q8 | MIT | Apple Silicon |
| baidu/Unlimited-SVG (base) | no disponible | no disponible | safetensors | MIT | no disponible |
| Otros vectorizadores imagen-a-SVG | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint cuantizado a 8 bits: puede presentar una ligera pérdida de fidelidad respecto al modelo base en coma flotante.
- La entrada debe ser una imagen global de 2048 × 2048 y el prompt debe seguir la plantilla `<image> SVG:`; otros formatos pueden degradar el resultado.
- El modelo está empaquetado para MLX y Apple Silicon; no es directamente desplegable en CUDA ni en entornos x86 sin conversión adicional.
- Riesgo de alucinación en la generación de código SVG: puede producir paths malformados o geometrías que no correspondan fielmente a la imagen de entrada.
- No se documentan sesgos conocidos, pero al derivar de un modelo multimodal general pueden aparecer sesgos heredados del modelo base.
- Idiomas soportados no disponibles; la tarea principal es visual y la salida es código, no texto en lenguaje natural.
- Licencia MIT heredada del modelo base, lo que permite uso comercial, pero conviene verificar los términos del checkpoint original de Baidu.
- No se documentan garantías de calidad para producción; se recomienda validación humana de los SVG generados.

## Enlaces

- Hugging Face: https://huggingface.co/anionex/Unlimited-SVG-MLX-Q8
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Commit del checkpoint original: https://huggingface.co/baidu/Unlimited-SVG/tree/b75458ab68df9088cbb3ad64db7ea59ac6d062d6
- Runtime y API de Python: https://github.com/Anionex/unlimited-svg-mlx
