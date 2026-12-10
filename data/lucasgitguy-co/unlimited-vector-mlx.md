# Lucasgitguy-co/Unlimited-Vector-MLX

## Resumen

Unlimited-Vector-MLX es la conversión al formato MLX (Apple Silicon) del modelo Unlimited-Vector, desarrollado por Lucasgitguy-co. No se trata de un modelo de lenguaje generativo al uso, sino de un modelo de visión con pipeline image-to-text especializado en vectorización de imágenes a SVG. El modelo recibe una imagen rasterizada y produce una representación vectorial, lo que lo sitúa en la categoría de herramientas de conversión raster-a-vector más que en la de asistentes conversacionales.

La arquitectura es personalizada (etiqueta custom_code), lo que implica que no es compatible con los runners estándar como llama.cpp, Ollama o mlx-lm. El repositorio contiene únicamente los tensores entrenados en contenedores sin pérdida (nombres, formas y dtypes originales, con verificación SHA-256 de cada tensor en `parameters.json`). La carga requiere el script `tensor_export.py` incluido y el código del proyecto en GitHub.

El repo ocupa 6,7 GB y contiene 2.735 tensores distribuidos en 8 ficheros. La licencia es MIT. No se dispone de información sobre número de parámetros, longitud de contexto ni idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (custom_code), no compatible con runners estándar |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo image-to-text, no conversacional) |
| Tipos de cuantizacion | no disponible (contenedores sin pérdida de los tensores originales) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedores propios MLX (8 ficheros, 2.735 tensores) cargables con `tensor_export.py`; también existe versión GGUF, ONNX y original |
| Tamano del repo | 6,7 GB |
| Pipeline | image-to-text |
| Modelo base | Lucasgitguy-co/Unlimited-Vector |

## Arquitectura y entrenamiento

La model card indica explícitamente que la arquitectura es personalizada y que los pesos son contenedores sin pérdida de los tensores entrenados, preservando nombres, formas y dtypes originales. Cada tensor lleva asociado un hash SHA-256 registrado en `parameters.json` y verificado tras la escritura. Esta verificación se comprobó el 2026-12-08: los 2.735 tensores de los 8 ficheros son idénticos valor a valor al checkpoint original en el commit `1867ee8`.

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card remite a `training/` para la descripción del entrenamiento y el fine-tuning, y a `calibration/README.md` para la calibración aplicable a este repo, pero el contenido de esos documentos no está incluido en la información disponible. La herramienta de calibración es `lvw-calibrate`.

## Capacidades

- Vectorización de imágenes a SVG: la tarea principal del modelo, según el pipeline image-to-text y las etiquetas svg y vectorization.
- Conversión raster-a-vector con salida en formato SVG.
- Carga de pesos en MLX para inferencia en Apple Silicon mediante `tensor_export.py`.
- Exportación del state dict a PyTorch con `torch_state()` para usar la red original.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, tool calling, agentes ni multimodalidad más allá de la entrada de imagen.

## Casos de uso

- Vectorización de logotipos y marcas: el modelo convierte un PNG o JPG de un logotipo en SVG editable, lo que permite escalado sin pérdida y edición vectorial en herramientas de diseño.
- Digitalización de planos y esquemas técnicos: a partir de capturas rasterizadas de diagramas se obtiene un SVG que puede abrirse en editores vectoriales y modificarse por capas.
- Preparación de assets para web: conversión de iconos e ilustraciones a SVG para reducir peso y permitir escalado responsive, integrándolo en un pipeline previo al despliegue.
- Recreación de gráficos y charts: la referencia a `chart-head` en el ejemplo de carga sugiere un uso orientado a gráficos; útil para extraer figuras de documentos e informes a formato vectorial.
- Limpieza de material escaneado: vectorización de bocetos o ilustraciones escaneadas para su uso en impresión a gran formato.
- Flujo local en macOS: al estar en formato MLX, permite ejecutar la vectorización en equipos Apple Silicon sin depender de servicios en la nube, útil en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que, al ser los pesos idénticos al checkpoint original, los resultados de la tarjeta de Unlimited-Vector aplican sin cambios a esta copia MLX; sin embargo, esos resultados no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo pesa 6,7 GB en formato MLX sin pérdida, por lo que la huella en memoria será del orden de esa cifra más overhead.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (memoria unificada), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: previsiblemente ejecutable en Macs con Apple Silicon y memoria unificada suficiente para alojar el modelo; no se especifican modelos concretos.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni mlx-lm. La carga debe hacerse con `tensor_export.py` y el código del proyecto. Existe una versión ONNX para navegador/WebGPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de vectorización raster-a-SVG con arquitectura personalizada y distribución MLX.

## Limitaciones y advertencias

- La arquitectura es personalizada: no puede ejecutarse con los runners estándar (llama.cpp, Ollama, mlx-lm) y requiere el código del proyecto y `tensor_export.py`.
- No es un modelo de lenguaje: no genera texto libre ni mantiene conversaciones; su salida es SVG.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación no evaluable: no hay benchmarks publicados en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y del código del proyecto en GitHub.
- El repo tiene solo 18 descargas y 0 likes, lo que sugiere poca validación por parte de la comunidad; tratar como modelo experimental.
- El tamaño del repo (6,7 GB) y la ausencia de cuantizaciones documentadas limitan su despliegue en entornos con poca memoria.
- La fecha de creación indicada (2026-12-06) y la de verificación (2026-12-08) deben tomarse tal cual figuran en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-MLX
- Modelo base (original): https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-GGUF
- Versión ONNX (navegador, WebGPU): https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-ONNX
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/unlimited-vector
- Scripts de verificación (verify_container.py / verify_pair.py): https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
