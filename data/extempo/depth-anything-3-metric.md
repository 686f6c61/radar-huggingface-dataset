# Extempo/depth-anything-3-metric

## Resumen

Depth Anything 3 Metric Large (Core ML) es una conversión a Core ML del modelo Depth Anything 3 Metric Large, desarrollado originalmente por el equipo ByteDance Seed. Se trata de un modelo de estimación de profundidad monocular que predice la distancia en metros de cada píxel de una imagen, es decir, profundidad métrica y no solo relativa. Esta versión ha sido convertida y cuantizada por el autor Extempo para su uso en la aplicación Extempo en macOS, ejecutándose de forma local y sin conexión.

El modelo original es de tipo transformer con arquitectura de estimación de profundidad, e incluye una cabeza auxiliar que predice la máscara de cielo. La conversión a Core ML compila los pesos a un formato `mlmodelc` con cuantización por canal a 8 bits y matemáticas en media precisión, orientado a macOS 15. El repositorio ocupa aproximadamente 0,3 GB, lo que refleja el peso cuantizado del modelo.

Su relevancia radica en que permite obtener profundidad métrica directamente en dispositivos Apple sin necesidad de GPU dedicada ni conexión a servidores, lo que facilita integrar percepción 3D en aplicaciones de escritorio. No obstante, al ser una conversión de terceros con 0 descargas y 0 likes, debe considerarse un artefacto derivado y no la referencia oficial del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de estimación de profundidad monocular (Depth Anything 3), con cabeza auxiliar de cielo |
| Parametros totales | No disponible (el peso cuantizado ocupa 337.457.728 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | Cuantización por canal a 8 bits; matemáticas en media precisión (FP16) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (`mlmodelc`); el modelo base original está en PyTorch |
| Tamaño del repositorio | 0,3 GB |
| Resoluciones de entrada | Seis tamaños compartiendo un único fichero de pesos: 504x280, 504x378, 280x504, 364x210, 364x280, 210x364 |
| Entrada | `image` [1,3,H,W] RGB en rango 0–1 (normalización incluida en el modelo) |
| Salidas | `depth` y `sky`, ambas [1,1,H,W] |
| Plataforma objetivo | macOS 15 (Core ML) |
| Modelo base | depth-anything/DA3METRIC-LARGE (commit 4010e39f3634a45bc60553321fb49fb760bd594e) |

## Arquitectura y entrenamiento

El modelo base Depth Anything 3 Metric Large es un transformer de estimación de profundidad monocular desarrollado por ByteDance Seed. Predice profundidad métrica (distancias reales en metros) a partir de una única imagen RGB, a diferencia de modelos de profundidad relativa. La arquitectura incluye una salida adicional `sky` que segmenta las regiones de cielo, útil para refinar la estimación en exteriores. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la información proporcionada.

La conversión realizada por Extempo no implica reentrenamiento: se tomaron los pesos PyTorch del modelo original y se convirtieron con coremltools a un modelo Core ML compilado, aplicando cuantización por canal a 8 bits y matemáticas en media precisión, con objetivo macOS 15. Seis tamaños de entrada distintos comparten un único fichero de pesos (`weight.bin`), lo que reduce el espacio en disco. La normalización de la imagen de entrada está integrada dentro del propio modelo.

## Capacidades

- Estimación de profundidad monocular métrica (distancias en metros) a partir de una imagen RGB.
- Predicción de máscara de cielo como salida auxiliar.
- Soporte de seis resoluciones de entrada predefinidas que comparten un mismo fichero de pesos.
- Ejecución local y offline en macOS mediante Core ML, sin necesidad de conexión a red.
- Inferencia en el dispositivo (Mac) sin GPU dedicada ni servidores externos.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Estimación de profundidad en aplicaciones de escritorio macOS: la app Extempo descarga el modelo bajo demanda desde Ajustes ▸ Modelos y lo ejecuta en local para calcular distancias en metros de cada píxel, sin conexión.
- Realidad aumentada y superposición de objetos: al conocer la profundidad métrica, se puede colocar un objeto virtual a una distancia real concreta de la escena capturada por la cámara del Mac.
- Edición fotográfica con desenfoque selectivo: la salida `depth` permite generar máscaras de profundidad para aplicar desenfoque de fondo (efecto bokeh) o reenfocar regiones de la imagen.
- Segmentación de cielo en paisajes: la salida `sky` facilita reemplazar el cielo, ajustar su exposición o aplicar efectos atmosféricos en imágenes de exteriores.
- Medición aproximada de distancias en inspección visual: en tareas de documentación o revisión de espacios, el modelo ofrece una estimación métrica de la distancia a los objetos de la escena.
- Preprocesado para reconstrucción 3D o navegación: la profundidad métrica sirve como entrada para pipelines de reconstrucción de escena, planificación de trayectorias o generación de nubes de puntos en aplicaciones de robótica o visión por computador en Mac.
- Control de calidad en flujos de captura: detectar imágenes con profundidades anómalas o validar que la escena contiene la geometría esperada antes de procesarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos cuantizado ocupa 337.457.728 bytes (aproximadamente 337 MB), por lo que el consumo de memoria es moderado.
- GPU recomendadas: no se especifican; el modelo está orientado a ejecución en Mac mediante Core ML, aprovechando la GPU o el Neural Engine del chip Apple según disponga el sistema.
- Cabe en hardware consumer: sí, al ser un modelo Core ML de ~0,3 GB orientado a macOS 15, está pensado para ejecutarse en equipos Mac de consumo.
- Opciones de despliegue: Core ML (formato `mlmodelc`) en macOS 15; la aplicación Extempo lo descarga bajo demanda. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Profundidad | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Extempo/depth-anything-3-metric (este) | Conversión Core ML de DA3 Metric Large | Métrica | Core ML (`mlmodelc`) | Apache 2.0 | Hugging Face, 0 descargas |
| depth-anything/DA3METRIC-LARGE | Modelo original de ByteDance Seed | Métrica | PyTorch | Apache 2.0 | Hugging Face (oficial) |
| Otros modelos de profundidad monocular | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es una conversión de terceros (Extempo), no el modelo oficial; para uso en producción conviene validar frente al modelo original de ByteDance Seed.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso ni validación comunitaria.
- La cuantización por canal a 8 bits y las matemáticas en media precisión pueden introducir una pérdida de precisión frente a los pesos PyTorch originales; no se han publicado métricas de degradación.
- La salida es una estimación métrica aproximada; no debe usarse como medición de precisión en aplicaciones críticas de seguridad o ingeniería.
- Dependencia de plataforma: el modelo está compilado para macOS 15 y Core ML; no es portable a otros sistemas operativos ni a entornos con GPU NVIDIA.
- No se especifican sesgos conocidos ni limitaciones de idioma (no aplica al ser un modelo de visión), pero la precisión puede degradarse en escenas con condiciones de iluminación, texturas o geometrías poco representadas en el entrenamiento original.
- Riesgo de alucinación en profundidad: en regiones ambiguas o sin textura, el modelo puede predecir distancias incorrectas.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener la atribución a los autores originales (ByteDance Seed) y conservar el texto de la licencia.
- El modelo se distribuye "tal cual", sin garantía.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Extempo/depth-anything-3-metric
- Modelo base original: https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Código original: https://github.com/ByteDance-Seed/Depth-Anything-3
