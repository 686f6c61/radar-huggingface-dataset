# LibreYOLO/LibreYOLO26xl-cls

## Resumen

LibreYOLO26xl-cls es el modelo de clasificación de imágenes de mayor tamaño de la familia LibreYOLO26, desarrollada por LibreYOLO y publicada bajo licencia Apache 2.0. Clasifica imágenes de entrada de 224 x 224 píxeles en las 1.000 clases de ImageNet-1K, con una precisión Top-1 declarada del 84,3 %. Cuenta con 35,33 millones de parámetros, 13,1 GFLOPs y un tiempo de inferencia de 2,00 ms en una NVIDIA T4.

El modelo parte del backbone HGNetv2 (`hgnetv2_b5.ssld_stage2_ft_in1k`, pesos PaddleClas publicados por timm) y se ha afinado sobre ImageNet-1K para la tarea de clasificación. Forma parte de una colección que cubre detección, segmentación, pose, orientación y clasificación en cinco escalas (n, s, m, l, xl).

Su relevancia actual radica en que ofrece una alternativa de código abierto con licencia permisiva (Apache 2.0) para clasificación en tiempo real, con pesos de solo 142,2 MB en formato `.pt` y una latencia de 2 ms en GPU T4, lo que lo hace apto para pipelines de visión por computador en producción y para experimentación académica sin restricciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone HGNetv2 (parte de `hgnetv2_b5.ssld_stage2_ft_in1k` de timm) ajustado para clasificación de imágenes |
| Parametros totales | 35,33 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen 224 x 224 píxeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin salida textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), 142,2 MB, SHA-256 `d58ce6b93129f2b4976f5c6cf32e4cc81a22607ebde309cb3808a9a345122f3e` |

## Arquitectura y entrenamiento

El modelo emplea un backbone HGNetv2, en concreto los pesos `hgnetv2_b5.ssld_stage2_ft_in1k` publicados por timm (procedentes de PaddleClas), adaptado y afinado para la tarea de clasificación de imágenes en 1.000 clases. La entrada es de 224 x 224 píxeles. El modelo ejecuta 13,1 GFLOPs por imagen y tiene 35,33 M de parámetros.

El entrenamiento consistió en un ajuste fino sobre ImageNet-1K a partir de los pesos preentrenados del backbone HGNetv2. La model card no detalla el número de épocas, la composición exacta del dataset, el uso de técnicas de aumento de datos ni si se aplicaron métodos de regularización o destilación. Tampoco se documenta el uso de RLHF, DPO u otras técnicas de alineación, que no aplican a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K.
- Entrada de imagen de 224 x 224 píxeles.
- Inferencia en tiempo real: 2,00 ms por imagen en GPU NVIDIA T4.
- Modelo de visión pura, sin generación de texto ni capacidades multimodales.
- No soporta tool calling, function calling ni agentes.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades multilingües (no produce texto).
- Compatible con la librería `libreyolo` (a partir de la versión 1.10.0) para carga, inferencia y guardado de resultados.

## Casos de uso

- Clasificación de imágenes en producción a gran escala: con 2,00 ms por imagen en T4 y 13,1 GFLOPs, el modelo puede procesar miles de imágenes por segundo en lotes, adecuado para moderación de contenido o etiquetado automático de catálogos.
- Preetiquetado de datasets: como clasificador de 1.000 clases con 84,3 % de Top-1, puede generar etiquetas preliminares sobre grandes volúmenes de imágenes antes de una revisión humana.
- Sistemas de visión en el borde (edge): con 35,33 M de parámetros y 142,2 MB de pesos, cabe en dispositivos con recursos limitados para clasificación en tiempo real en cámaras o sensores.
- Filtrado y enrutamiento de imágenes: en pipelines de datos, el modelo puede clasificar imágenes entrantes para dirigirlas a modelos especializados (por ejemplo, separar imágenes de documentos, productos o escenas naturales).
- Investigación y benchmarking: como referencia de clasificación con licencia Apache 2.0, útil para comparar metodologías de entrenamiento o para experimentar con el backbone HGNetv2.
- Integración en aplicaciones de escritorio o móviles: los pesos ligeros y la API sencilla de `libreyolo` permiten incorporar clasificación de imágenes en herramientas locales sin dependencias de servicios en la nube.
- Control de calidad visual: clasificación de imágenes de producto en líneas de inspección para detectar categorías incorrectas o elementos fuera de especificación.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card) sobre ImageNet-1K val:

| Modelo | Top-1 (%) | Params (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-cls | 73,4 | 2,87 | 0,6 | 0,34 |
| LibreYOLO26s-cls | 75,4 | 3,21 | 1,0 | 0,39 |
| LibreYOLO26m-cls | 79,9 | 7,55 | 2,3 | 0,63 |
| LibreYOLO26l-cls | 82,4 | 15,58 | 5,5 | 1,02 |
| **LibreYOLO26xl-cls** | **84,3** | **35,33** | **13,1** | **2,00** |

El dato de Top-1 (84,3 %) está marcado como no verificado (`verified: false`) en el model-index. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35,33 M de parámetros en FP32 los pesos ocupan aproximadamente 142 MB, por lo que la inferencia cabe en GPUs con muy poca memoria (incluso menos de 1 GB en FP32, y menos aún en FP16).
- GPU recomendadas: NVIDIA T4 (2,00 ms por imagen), y por extensión GPUs de gama media como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con al menos 1 GB de VRAM; también es viable en CPU para cargas moderadas.
- Opciones de despliegue: librería `libreyolo` (a partir de 1.10.0) con carga directa del archivo `.pt`; no se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 2,00 ms por imagen en T4; el throughput en lote no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26xl-cls | 35,33 M | 224 x 224 | 84,3 % (declarado, no verificado) | Apache 2.0 | Hugging Face, librería `libreyolo` |
| LibreYOLO26l-cls | 15,58 M | 224 x 224 | 82,4 % | Apache 2.0 | Hugging Face, librería `libreyolo` |
| LibreYOLO26m-cls | 7,55 M | 224 x 224 | 79,9 % | Apache 2.0 | Hugging Face, librería `libreyolo` |
| Otros clasificadores de ImageNet de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables externos a la familia LibreYOLO26 en la información proporcionada.

## Limitaciones y advertencias

- El resultado de Top-1 (84,3 %) está marcado como no verificado en el model-index; debe validarse de forma independiente antes de usarlo en decisiones de producción.
- No se documentan análisis de sesgos del modelo; como clasificador entrenado sobre ImageNet-1K, hereda los sesgos de clase y de representación del dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede asignar una clase incorrecta con alta confianza en imágenes fuera de distribución o ambiguas.
- No se documentan limitaciones de idioma (el modelo no procesa texto), pero sí está limitado a las 1.000 clases de ImageNet-1K; no reconoce categorías fuera de ese conjunto.
- La entrada está fijada a 224 x 224 píxeles; resoluciones distintas requerirán redimensionado.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; las atribuciones de terceros están en el archivo NOTICE.
- No se documentan opciones de cuantización ni formatos de exportación alternativos, lo que puede limitar el despliegue en entornos que no usen PyTorch o la librería `libreyolo`.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-cls
- Repositorio GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentación: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección de modelos: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Pesos del backbone: https://huggingface.co/timm/hgnetv2_b5.ssld_stage2_ft_in1k
- Dataset: https://huggingface.co/datasets/ILSVRC/imagenet-1k
