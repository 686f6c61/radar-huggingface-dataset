# kurzemnieks/depthpro2-small-onnx

## Resumen

Depth Pro 2 Small (ONNX) es una exportación comunitaria del modelo DepthPro2-S de Apple Machine Learning Research, convertida a formato ONNX con pesos en fp16 e inferencia en fp32, y modificada para funcionar sobre DirectML en Windows. El modelo original resuelve la estimación de profundidad métrica monocular: a partir de una sola imagen RGB devuelve un mapa de profundidad en metros, además de la longitud focal de la cámara en píxeles mediante un estimador de focal integrado. La relevancia de esta ficha concreta es que empaqueta el modelo en un único fichero ONNX de 97.129.287 bytes (opset 18) que se ejecuta tanto en CPU como en GPU DirectML, lo que permite integrarlo en aplicaciones de escritorio nativas de Windows sin depender de PyTorch.

El modelo base, DepthPro2-S, se describe en el artículo "Depth Pro 2: Sharp and Temporally Consistent Metric Monocular Depth" (arXiv 2611.26603) de Peiyun Hu y colaboradores. La exportación la mantiene el usuario kurzemnieks y está pensada para el método "Metric" de Depth Estimate dentro de ReComp, un compositor de código abierto que descarga el fichero verificando su SHA-256 tras la aceptación de la licencia. No existe afiliación ni respaldo por parte de Apple.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0,1 GB y licencia apple-amlr, que restringe el uso a investigación científica y desarrollo académico no comercial. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de estimación de profundidad monocular; detalles arquitectónicos no incluidos en la información) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | pesos fp16 con inferencia fp32 en el fichero ONNX exportado |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement), solo investigación no comercial |
| Formato de pesos | ONNX (opset 18), fichero `depthpro2-s-dynamic-fp16-dml.onnx` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base DepthPro2-S: no se especifica si emplea un transformer, una red convolucional o una arquitectura híbrida, ni se documentan el número de parámetros, el volumen de datos de entrenamiento o el uso de RLHF/DPO. Lo que sí se documenta es el comportamiento de la exportación: el fichero ONNX acepta una entrada `image_rgb` de tipo uint8 en formato [1, 3, H, W] de cualquier tamaño (ReComp alimenta múltiplos de 32) y produce tres salidas: `depth` [H, W] en metros (con valor infinito para el cielo), `inverse_depth` [H, W] calculada como focal / (ancho × metros) y `focallength_px`. La innovación destacable del modelo original es la estimación conjunta de profundidad métrica y longitud focal a partir de una sola imagen, lo que elimina la necesidad de calibrar la cámara.

La exportación se realizó a partir del export comunitario cansik/depthpro2-onnx (fichero `depthpro2-s-dynamic-fp16.onnx`, revisión f51b2da) con un único cambio: todos los nodos `Reshape` usan `allowzero=0` en lugar de 1, requisito de DirectML porque la versión de origen falla en el estimador de focal sobre DirectML. Las formas objetivo provienen de `view()` de torch y nunca solicitan una dimensión de tamaño 0, por lo que el resultado es equivalente: en una imagen de 1920 × 1088, CPU y DirectML coinciden con un error de 2e-5 en profundidad inversa y la longitud focal calculada es la misma. El script de exportación está disponible en el repositorio de ReComp.

## Capacidades

- Estimación de profundidad métrica monocular: devuelve distancias en metros a partir de una única imagen RGB.
- Estimación de longitud focal en píxeles mediante el estimador de focal integrado.
- Cálculo de profundidad inversa normalizada por focal y anchura de imagen.
- Entrada de resolución dinámica: acepta imágenes de cualquier tamaño (ReComp usa múltiplos de 32).
- Ejecución en CPU y en GPU mediante DirectML en Windows.
- Inferencia de aproximadamente 0,15 s por fotograma en una RTX 5090 y unos 5 s en CPU.
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo ni modos de razonamiento, por tratarse de un modelo de visión.

## Casos de uso

- Composición y posproducción de vídeo: ReComp integra el modelo en su método Metric para generar mapas de profundidad por fotograma y aplicar efectos de desenfoque, oclusión o integración de capas 3D; los 0,15 s por fotograma en una RTX 5090 permiten un flujo casi interactivo.
- Reconstrucción 3D y fotogrametría: la profundidad métrica en metros y la focal estimada permiten generar nubes de puntos a escala real a partir de fotografías sin calibrar la cámara.
- Edición fotográfica con desenfoque selectivo: el mapa de profundidad permite separar sujeto y fondo en una sola imagen para aplicar desenfoque sintético o sustituir el fondo con precisión métrica.
- Robótica y navegación asistida: la salida en metros es directamente utilizable para planificación de trayectorias y evitación de obstáculos en sistemas con una única cámara RGB.
- Aplicaciones de escritorio nativas en Windows: al ser un único fichero ONNX con DirectML, se puede embeber en aplicaciones C++/C# sin dependencias de PyTorch ni CUDA, reduciendo el tamaño del instalador.
- Realidad aumentada y superposición de objetos: la profundidad métrica y la focal permiten anclar objetos virtuales con escala correcta sobre la imagen de la cámara.
- Procesamiento por lotes en servidores sin GPU: la ejecución en CPU a unos 5 s por imagen es viable para pipelines offline de generación de mapas de profundidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento medidos son los de la exportación: aproximadamente 0,15 s por fotograma en una RTX 5090 y unos 5 s en CPU, con una concordancia entre CPU y DirectML de 2e-5 en profundidad inversa sobre una imagen de 1920 × 1088.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero ONNX ocupa 97 MB con pesos fp16, por lo que la huella de memoria es reducida y cabe con holgura en GPUs de consumo.
- GPU recomendadas: RTX 5090 (medición de referencia con DirectML); cualquier GPU compatible con DirectML en Windows debería funcionar.
- Cabe en GPU de consumo: sí, dado el tamaño del modelo (0,1 GB de repositorio) y la inferencia en fp32 sobre pesos fp16.
- Opciones de despliegue: ONNX Runtime con ejecución DirectML (Windows) o CPU; integración directa en ReComp.
- Latencia y throughput estimados: 0,15 s por fotograma en RTX 5090 (aproximadamente 6,7 fps) y 5 s por imagen en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kurzemnieks/depthpro2-small-onnx | no disponible | no aplica | apple-amlr (no comercial) | ONNX (DirectML) | Hugging Face, 0 descargas |
| apple/DepthPro2-S | no disponible | no aplica | apple-amlr | no disponible | Hugging Face (modelo base) |
| cansik/depthpro2-onnx | no disponible | no aplica | apple-amlr | ONNX | Hugging Face (export de origen) |

No se dispone de datos de benchmarks para comparar el rendimiento entre estas variantes ni con otros modelos de estimación de profundidad monocular.

## Limitaciones y advertencias

- Licencia restrictiva: apple-amlr limita el uso a investigación científica y desarrollo académico no comercial; queda prohibida la explotación comercial, el desarrollo de productos y el uso en productos o servicios comerciales.
- Es un modelo derivado: el fichero es una modificación de un modelo de Apple y debe conservar la licencia original y los avisos de terceros sin cambios.
- No está afiliado ni respaldado por Apple.
- El repositorio no documenta sesgos, tasas de alucinación ni limitaciones idiomáticas; al ser un modelo de visión, el riesgo principal es la imprecisión en escenas fuera de la distribución de entrenamiento, no la alucinación textual.
- La salida `depth` devuelve infinito para el cielo, lo que requiere tratamiento explícito en los consumidores de la salida.
- La versión de origen falla en DirectML en el estimador de focal; solo esta exportación con `allowzero=0` funciona correctamente en esa ruta.
- Sin descargas ni validación comunitaria en el momento de la consulta: conviene verificar el SHA-256 antes de su uso en producción.
- No se documentan idiomas soportados ni capacidades de texto, por lo que no es adecuado para tareas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kurzemnieks/depthpro2-small-onnx
- Modelo base DepthPro2-S: https://huggingface.co/apple/DepthPro2-S
- Modelo base DepthPro2-focal: https://huggingface.co/apple/DepthPro2-focal
- Export comunitario de origen: https://huggingface.co/cansik/depthpro2-onnx
- Repositorio de código y pesos de Apple: https://github.com/apple-aiml-research/ml-depth-pro-2
- Licencia del modelo: https://github.com/apple-aiml-research/ml-depth-pro-2/blob/main/LICENSE_MODEL
- Artículo: arXiv 2611.26603, "Depth Pro 2: Sharp and Temporally Consistent Metric Monocular Depth"
- ReComp (compositor que integra el modelo): https://github.com/kurzemnieks/recomp
- Script de exportación: https://github.com/kurzemnieks/recomp/blob/main/scripts/models/export_depth_pro_2.py
