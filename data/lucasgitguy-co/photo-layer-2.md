# Lucasgitguy-co/Photo-Layer-2

## Resumen

Photo-Layer-2 es un modelo de segmentación de imagen especializado en *matting* y separación de capas. Lo desarrolla Lucasgitguy-co y parte del checkpoint DA3-SMALL de depth-anything, sobre el que se añade una rama adicional que estima transparencia (alfa) para rótulos, line art y formas sobre fondos casi uniformes. El objetivo es descomponer una fotografía RGB en capas editables: PNGs de primer plano, un PNG de fondo y un documento OpenRaster listo para abrir en Krita o GIMP.

El modelo no es un LLM ni un transformer generativo de texto: es un pipeline de visión por computador para segmentación y matting. Su relevancia reside en que mejora de forma medible la calidad del alfa frente al checkpoint COCO original, reduciendo el error de alfa de 0,03377 a 0,00928 (MAE) en un conjunto de 64 gráficos de 224 píxeles. El repositorio ocupa 0,1 GB y se distribuye con licencia Apache 2.0.

La ficha se centra en lo que la model card documenta explícitamente. No hay información publicada sobre idiomas, parámetros totales ni benchmarks estándar de texto, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación y matting basada en depth-anything/DA3-SMALL (encoder) más una rama de refinamiento en espacio de imagen para estimar alfa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224 píxeles en la ruta foto y resolución nativa en la ruta gráfico) |
| Tipos de cuantizacion | no disponible (se distribuyen variantes GGUF y MLX, sin detalle de niveles) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo reutiliza el checkpoint foto entrenado con COCO del proyecto original para detección de sujetos y completado de fondo. Sobre esa base se añade una rama pequeña que estima transparencia para rótulos, line art y formas sobre fondos casi uniformes. Esta rama emplea el generador RGBA con antialiasing de Layars-1 y aprende a partir de composites RGB de 8 bits aplanados con objetivos de alfa recto conocidos. La proyección del decodificador Ming de Layars-1 depende de las características latentes de Ming; Photo-Layer-2 usa el generador y la formulación de pérdida, pero con su propia red de refinamiento en espacio de imagen.

La pérdida combina error de alfa, error de alfa ponderado por bordes y error de color visible sobre negro y blanco. La ejecución local en CPU usó 400 pasos de optimizador, seis gráficos nuevos por paso y 20 gráficos de validación separados para seleccionar checkpoint; se eligió el paso 360. Existe además un flujo de entrenamiento en Modal con una GPU L4 durante un máximo de una hora, 800 pasos a 168 píxeles, con checkpoints cada 40 pasos en el volumen `photo-layer-2-training`. El run local usó PyTorch 2.15.0 y Pillow 13.0.0.

## Capacidades

- Separación de una imagen RGB en capas de primer plano editables, fondo y documento OpenRaster.
- *Matting* con alfa de alta calidad para rótulos, line art y formas sobre fondos uniformes.
- Detección y extracción de múltiples sujetos en la ruta foto (modelo COCO de 224 píxeles).
- Estimación del fondo a partir del borde de la imagen cuando el perímetro es suficientemente uniforme, extrayendo una capa de artwork combinada.
- Cálculo del matte gráfico por teselas a resolución nativa de la imagen.
- Exportación a formatos compatibles con Krita y GIMP mediante OpenRaster.
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Capacidades especiales: variantes GGUF y MLX para despliegue en otros entornos.

## Casos de uso

- Edición gráfica profesional: separar un cartel o logotipo de su fondo uniforme para obtener un PNG con alfa limpio que se pueda recolocar en una maqueta sin halos. La rama de matting está entrenada específicamente para rótulos y line art, lo que reduce el error de borde frente al checkpoint COCO.
- Preparación de assets para diseño web: extraer formas y lettering de capturas para generar capas independientes y exportarlas como PNG con transparencia, integrándolas después en un pipeline de build de frontend.
- Limpieza de fotografía de producto: aislar el sujeto principal de una foto con fondo relativamente uniforme y generar un fondo completado, útil para catálogos de e-commerce.
- Flujos de trabajo en Krita o GIMP: abrir directamente el `layers.ora` generado para seguir editando capas por separado (primer plano, fondo, artwork) sin volver a segmentar.
- Automatización por lotes en CPU: el modelo cabe en 0,1 GB y la ejecución local se hizo en CPU, por lo que se puede usar para procesar carpetas de imágenes en servidores sin GPU.
- Investigación en matting: servir de base reproducible para comparar formulaciones de pérdida de alfa y estrategias de refinamiento en espacio de imagen, con scripts de entrenamiento y evaluación incluidos.
- Despliegue en Apple Silicon: la variante MLX permite ejecutar la separación de capas en equipos Mac sin depender de CUDA.

## Benchmarks y rendimiento

Datos de la model card. Menor es mejor.

| Métrica | Checkpoint COCO original | Photo-Layer-2 |
|---|---:|---:|
| Alpha MAE (64 gráficos de 224 px) | 0,03377 | 0,00928 |
| Boundary-weighted alpha MAE | 0,27684 | 0,06284 |
| Composite MAE en blanco y negro | 0,01709 | 0,00464 |
| Exported alpha MAE (32 gráficos) | 0,03211 | 0,00672 |
| Foreground exports correctos (32 gráficos) | 29 | 32 |
| Mean mask IoU (4 fotos darktable) | 0,53380 | 0,53380 |

En la comprobación mediante el exportador con 32 gráficos nuevos y cuatro fotos darktable, los exports de primer plano pasaron de 29 a 32 y el MAE de alfa exportado bajó de 0,03211 a 0,00672. En las cuatro fotos con contornos aproximados ambos modelos obtuvieron el mismo IoU medio de máscara (0,53380). El benchmark de gráficos usa fondos uniformes y la misma familia de generador que el entrenamiento, lo que conviene tener en cuenta al extrapolar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0,1 GB, por lo que el modelo es muy ligero y probablemente quepa en GPUs de gama baja, pero no se publica una cifra de VRAM.
- GPU recomendadas: el entrenamiento documentado usa una NVIDIA L4 en Modal; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: no se confirma, pero el tamaño del repo (0,1 GB) sugiere que sí en la mayoría de GPUs de consumo; no hay dato oficial.
- Ejecución en CPU: documentada. El run local de entrenamiento y la comprobación de exports se hicieron en CPU con PyTorch 2.15.0 y Pillow 13.0.0.
- Opciones de despliegue: script `separate.py` del repositorio, variante GGUF y variante MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Formatos | Datos de rendimiento |
|---|---|---|---|---|---|
| Photo-Layer-2 | Segmentación y matting | DA3-SMALL | Apache 2.0 | safetensors, GGUF, MLX | Alpha MAE 0,00928 en 64 gráficos |
| Checkpoint COCO original (proyecto base) | Segmentación foto | COCO | no disponible en la información | no disponible | Alpha MAE 0,03377 en 64 gráficos |
| Layars-1 | Generador RGBA con antialiasing | — | no disponible en la información | no disponible | No comparable directamente; se reutiliza su generador y pérdida |

No se dispone de datos de otros modelos de matting (por ejemplo, familia SAM o similares) en la información proporcionada, por lo que la comparativa se limita a los elementos documentados por el autor.

## Limitaciones y advertencias

- Un gráfico incrustado en una foto con mucho contenido puede agruparse con otros sujetos en lugar de aislarse.
- Colores de primer plano y fondo similares pueden producir estimaciones de alfa ambiguas.
- El benchmark de gráficos usa fondos uniformes y la misma familia de generador que el entrenamiento, lo que puede inflar la mejora observada respecto a escenas reales.
- En las cuatro fotos darktable con contornos aproximados el IoU medio no mejora respecto al checkpoint original (0,53380 en ambos), lo que indica que la ganancia se concentra en gráficos y no necesariamente en fotografía general.
- No hay información sobre sesgos demográficos o de otro tipo; al ser un modelo de visión, los sesgos dependerían de los datos COCO y de los gráficos sintéticos de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de completar fondos de forma incorrecta cuando el perímetro no es uniforme.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribución del encoder original recogida en NOTICE y LICENSE-DA3.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos, con 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación externa.
- No se documentan idiomas ni contexto textual porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/Lucasgitguy-co/Photo-Layer-2
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-MLX
- Repositorio de código, entrenamiento y evaluación: https://github.com/Gitguy268/photo-layer-2
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Modelo base: https://huggingface.co/depth-anything/DA3-SMALL
