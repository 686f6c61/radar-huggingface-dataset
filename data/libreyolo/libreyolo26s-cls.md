# LibreYOLO/LibreYOLO26s-cls

## Resumen
LibreYOLO26s-cls es el modelo de talla small de la familia LibreYOLO26 para clasificación de imágenes, desarrollado por LibreYOLO. Clasifica entradas de 224 x 224 píxeles en las 1.000 clases de ImageNet-1K y está pensado para inferencia en tiempo real con un coste computacional muy bajo: 3,21 millones de parámetros, 1,0 GFLOPs y 0,39 ms por imagen en una GPU T4.

La arquitectura sigue el diseño YOLO aplicado a clasificación y utiliza un backbone HGNetv2 inicializado con los pesos PaddleClas publicados por timm, afinado posteriormente sobre ImageNet-1K. Se distribuye bajo licencia Apache 2.0 y en formato de pesos PyTorch (.pt) consumible desde la librería `libreyolo` a partir de la versión 1.10.0.

Es relevante ahora porque completa el extremo de bajo coste de la familia LibreYOLO26: con 13,1 MB de pesos y 0,39 ms de latencia en T4, permite clasificación en producción sobre hardware modesto, pudiendo escalar a las variantes m, l y xl (79,9 %, 82,4 % y 84,3 % de top-1 respectivamente) si se necesita mayor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional estilo YOLO con backbone HGNetv2 (familia LibreYOLO26) |
| Parametros totales | 3,21 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija de 224 x 224 píxeles |
| Tipos de cuantizacion | Cuantización a FP16/INT8 no documentada; cuantización dinámica posible con PyTorch (no disponible en la documentación) |
| Idiomas soportados | No aplica (tarea de visión, sin modalidad de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, 13,1 MB); SHA-256 `6f05aab3270e023362ee713031e149cd67a7f2452393f54c0a1656d2f4d8475d` |

## Arquitectura y entrenamiento
El modelo emplea el backbone HGNetv2 (variante B1) que sirve de base a la familia LibreYOLO26, con cabecera de clasificación para 1.000 clases y entrada de 224 x 224. Según la model card, los pesos se inicializan desde `timm/hgnetv2_b1.ssld_stage2_ft_in1k` (pesos PaddleClas publicados por timm) y después se afinan sobre ImageNet-1K (`ILSVRC/imagenet-1k`). La model card no detalla el número de épocas, la política de aumentos de datos ni si se aplicó una segunda fase de ajuste de la cabecera.

El entrenamiento se limita a la etiqueta de clasificación de ImageNet; no se ha publicado información sobre el uso de técnicas como RLHF o DPO (no aplicables en una tarea de clasificación supervisada), ni sobre optimizaciones adicionales del proceso de entrenamiento. El consumo declarado del modelo es de 1,0 GFLOPs y 0,39 ms por inferencia en una GPU T4.

## Capacidades
- Clasificación de imágenes a 224 x 224 en las 1.000 clases de ImageNet-1K (top-1 del 75,38 % según `model-index`).
- Inferencia en tiempo real: 0,39 ms por imagen en T4, 1,0 GFLOPs.
- Ejecución mediante la librería `libreyolo` (a partir de la versión 1.10.0): `LibreYOLO("LibreYOLO26s-cls.pt")` y llamada directa sobre la imagen.
- Salida con guardado opcional de resultados (`save=True`).
- No dispone de tool calling, razonamiento multi-etapa, generación de texto ni modalidades de audio o vídeo.
- No es un modelo multilingüe ni multimodal: solo procesa imágenes.

## Casos de uso
- Clasificación masiva de catálogo: para bibliotecas de fotografías, archivos digitales de medios o catálogos de producto, donde las 1.000 clases de ImageNet-1K cubren categorías genéricas y el coste por imagen es de 0,39 ms en T4.
- Triaje en pipelines industriales: usar el modelo como filtro rápido y barato que descarta imágenes claramente no relevantes antes de pasar a un detector de mayor coste.
- Clasificación en dispositivos de borde: los 13,1 MB de pesos permiten ejecutarlo en placas embebidas o en CPU industrial con presupuesto de memoria reducido.
- Modo asistente de etiquetado: etiquetar automáticamente imágenes de un conjunto propio con las clases de ImageNet y revisar manualmente solo las de baja confianza.
- Monitorización en videovigilancia: clasificar fotogramas de cámaras a 224 x 224 para activar alertas por clase, ya que la latencia de 0,39 ms en T4 deja libre un margen amplio para el resto del pipeline.
- Clasificación dentro de aplicaciones interactivas: selección de contenido o reencuadre automático en una aplicación donde el modelo se ejecuta localmente en el cliente.
- Benchmark de referencia y línea base: comparar modelos propios contra un modelo de 3,21 M de parámetros con un resultado publicado de top-1 del 75,38 % en ImageNet-1K.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` de la model card:

| Modelo | Top-1 ImageNet-1K val (%) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-cls | 73,4 | 2,87 | 0,6 | 0,34 |
| **LibreYOLO26s-cls** | **75,38** (declarado 75,4) | **3,21** | **1,0** | **0,39** |
| LibreYOLO26m-cls | 79,9 | 7,55 | 2,3 | 0,63 |
| LibreYOLO26l-cls | 82,4 | 15,58 | 5,5 | 1,02 |
| LibreYOLO26xl-cls | 84,3 | 35,33 | 13,1 | 2,00 |

Nota: el resultado de 75,38 % aparece en el `model-index` con `verified: false`; el resto de filas provienen de la tabla comparativa de la model card. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas frente a modelos no pertenecientes a la familia LibreYOLO26) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los pesos (3,21 M de parámetros ocupan del orden de 13 MB en FP32), por lo que la memoria requerida la marca sobre todo el tamaño del lote.
- GPU recomendadas: cualquier GPU moderna con capacidad de cómputo FP32/FP16; el autor publica latencias medidas en una NVIDIA T4 (0,39 ms por imagen).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual (por ejemplo, RTX 3060, RTX 4090) y en aceleradores como Jetson; también es viable en CPU con latencias mayores (no se publican tiempos de CPU).
- Opciones de despliegue: la vía documentada es la librería `libreyolo` (`pip install -U libreyolo`, versión 1.10.0 o superior). No se mencionan integraciones concretas con vLLM, TGI, llama.cpp ni Ollama, que no son aplicables a un modelo de clasificación de imágenes. Al ser pesos PyTorch, también puede exportarse a otros formatos con herramientas de la propia librería si estas lo soportan (no detallado en la documentación).
- Latencia y throughput: 0,39 ms por imagen en una NVIDIA T4 según la model card; no se publica throughput por lote ni latencia en CPU.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros (M) | Top-1 ImageNet (%) | Latencia T4 (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| LibreYOLO26s-cls (este) | Clasificacion | 3,21 | 75,38 | 0,39 | Apache 2.0 | Hugging Face + GitHub |
| LibreYOLO26m-cls | Clasificacion | 7,55 | 79,9 | 0,63 | Apache 2.0 | Hugging Face + GitHub |
| LibreYOLO26l-cls | Clasificacion | 15,58 | 82,4 | 1,02 | Apache 2.0 | Hugging Face + GitHub |
| LibreYOLO26n-cls | Clasificacion | 2,87 | 73,4 | 0,34 | Apache 2.0 | Hugging Face + GitHub |

Las alternativas de la misma categoría (modelos de clasificación de imagen de tamaño similar fuera de esta familia, como el backbone HGNetv2 de timm del que deriva) no se han incluido en la comparativa por no disponer de datos de su model card en la información proporcionada.

## Limitaciones y advertencias
- El espacio de etiquetas está fijado a las 1.000 clases de ImageNet-1K: cualquier categoría fuera de ese conjunto se clasificará erróneamente en la clase más parecida.
- La entrada está fijada a 224 x 224 píxeles; objetos pequeños o imágenes con mucho detalle se verán degradados por la resolución baja.
- Riesgo de alucinación de clase: no hay mecanismo de rechazo ("desconocido"), por lo que siempre devolverá una etiqueta con una probabilidad asociada; conviene aplicar un umbral de confianza en producción.
- Sesgos: ImageNet-1K tiene una distribución sesgada respecto a ciertos países, géneros y contextos culturales; los sesgos del dataset se trasladan al modelo.
- El único dato de precisión publicado es la precisión top-1 en ImageNet-1K val (75,38 %, marcado como no verificado); no se han publicado métricas por subconjunto, sensibilidad a rotaciones, o resultados en datasets alternativos.
- Licencia Apache 2.0: permite uso comercial con atribución y respeto de las condiciones de la licencia. El modelo deriva de pesos HGNetv2 de PaddleClas publicados por timm; el repositorio incluye un archivo `NOTICE` con las atribuciones correspondientes, que debe revisarse.
- En el momento de la redacción la ficha registra 0 descargas y 0 likes, y el modelo es muy reciente (creado el 24 de diciembre de 2026), por lo que no hay evidencia empírica de la comunidad sobre su estabilidad en producción.
- No se ha documentado cuantización oficial ni integración con frameworks de despliegue estándar más allá de `libreyolo`, lo que añade una dependencia directa de esa librería.
- La documentación no especifica tiempo de entrenamiento, datos de preprocesamiento ni la receta de afinado; reproduce con cautela los resultados reportados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26s-cls
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Resultados y metodología (paper repo): https://github.com/LibreYOLO/libreyolo26#results
- Documentación de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección de todos los modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Backbone base en timm: https://huggingface.co/timm/hgnetv2_b1.ssld_stage2_ft_in1k
- Dataset de entrenamiento (ImageNet-1K): https://huggingface.co/datasets/ILSVRC/imagenet-1k
