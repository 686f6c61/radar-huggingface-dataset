# LibreYOLO/LibreYOLO26n-cls

## Resumen

LibreYOLO26n-cls es el modelo de clasificación de imágenes de tamano nano de la familia LibreYOLO26, desarrollado por LibreYOLO (autor de la ficha: Xuban Ceccon). Clasifica entradas de 224 x 224 píxeles en las 1.000 clases de ImageNet-1K y su propósito es ofrecer inferencia en tiempo real con un coste computacional mínimo.

Con 2,87 millones de parámetros y 0,6 GFLOPs, el modelo alcanza un 73,36 % de Top-1 en ImageNet-1K val con una latencia de 0,34 ms en una GPU NVIDIA T4. Es relevante ahora porque la familia LibreYOLO26 se publica bajo licencia Apache 2.0 con toda su matriz de variantes (detección, segmentación, pose, orientación y clasificación), lo que permite integrar modelos de visión de muy bajo coste en pipelines de producción sin restricciones de licencia.

La arquitectura parte del backbone HGNetv2 (variante B0 preentrenada en PaddleClas y publicada por timm) fine-tuneado sobre ImageNet-1K. El modelo se distribuye como pesos PyTorch (`.pt` de 11,6 MB) y se carga mediante la librería `libreyolo` desde la versión 1.10.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional con backbone HGNetv2 (B0) fine-tuneado |
| Parametros totales | 2,87 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de 224 x 224 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible (clasificación de imágenes en 1.000 clases de ImageNet) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), 11,6 MB, SHA-256 `b8f0e817321e6a21cc9d246ce4efc71a5a13778daf3720e132a5bc6bc4c23958` |

## Arquitectura y entrenamiento

El modelo emplea un backbone HGNetv2 B0 que parte de los pesos `hgnetv2_b0.ssld_stage2_ft_in1k` de timm (originate de PaddleClas); las primeras capas son propias de LibreYOLO y no proceden de ese fichero. Sobre ese backbone se realizó un fine-tuning sobre ImageNet-1K para obtener el clasificador de 1.000 clases, con resolución de entrada fija de 224 x 224 píxeles.

La model card no documenta el número de tokens ni el detalle del dataset más allá de `ILSVRC/imagenet-1k`, ni indica si se usó RLHF, DPO u otras técnicas de ajuste. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el foco del modelo es la eficiencia: 0,6 GFLOPs y 2,87 M de parámetros.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K con una única etiqueta por imagen.
- Inferencia en tiempo real: latencia medida de 0,34 ms en GPU NVIDIA T4.
- Entrada de imagen fija de 224 x 224 píxeles.
- Integración mediante la librería `libreyolo` (`LibreYOLO("LibreYOLO26n-cls.pt")`), con guardado opcional de resultados.
- No dispone de soporte de tool calling ni de funcionamiento como agente (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de generación de texto, código o razonamiento matemático.
- No se documenta visión en el sentido de descripción generativa: solo devuelve etiquetas de clase.

## Casos de uso

- Clasificación de imágenes a gran escala en servidores: con 0,34 ms por imagen en T4 y 0,6 GFLOPs, el modelo puede procesar lotes de miles de imágenes por segundo para etiquetado automático o moderación de catálogos.
- Prefiltrado de datasets de visión: sirve para descartar o agrupar imágenes antes de pipelines más costosos (detección, segmentación o modelos fundacionales).
- Aplicaciones en dispositivos de borde: 2,87 M de parámetros permiten desplegarlo en hardware con recursos muy limitados para clasificación de escenas, producto o tipo de objeto.
- Control de calidad industrial sencillo: clasificación de piezas o defectos en categorías fijas predefinidas a partir de recortes de 224 x 224.
- Automatización de archivos y bibliotecas multimedia: etiquetado rápido de imágenes para motores de búsqueda o sistemas de gestión documental.
- Prototipos de reconocimiento visual en investigación: punto de partida ligero y con licencia permisiva para comparar contra backbones más grandes.
- Integración como etapa previa en pipelines de detección: su familia comparte librería y convenciones con las variantes de detección, segmentación y pose, lo que facilita combinarlos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Modelo | Top-1 (%) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-cls | 73,36 | 2,87 | 0,6 | 0,34 |
| LibreYOLO26s-cls | 75,4 | 3,21 | 1,0 | 0,39 |
| LibreYOLO26m-cls | 79,9 | 7,55 | 2,3 | 0,63 |
| LibreYOLO26l-cls | 82,4 | 15,58 | 5,5 | 1,02 |
| LibreYOLO26xl-cls | 84,3 | 35,33 | 13,1 | 2,00 |

Dataset: ImageNet-1K val. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: muy baja; los pesos ocupan 11,6 MB en precisión original, por lo que la inferencia cabe en cualquier GPU y en la memoria de un dispositivo móvil o de borde.
- GPU recomendadas: NVIDIA T4 para la latencia medida (0,34 ms por imagen); también apto para A100, H100 y GPUs de consumo como RTX 4090, donde la latencia será aún menor.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU actual, así como en CPU y dispositivos embebidos.
- Opciones de despliegue: librería `libreyolo` (instalación con `pip install -U libreyolo`, desde la versión 1.10.0); pesos en formato PyTorch `.pt`. No se documentan exportaciones a ONNX, GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: 0,34 ms por imagen en T4 según la model card; el throughput exacto en lotes no está documentado.

## Comparativa con modelos similares

| Modelo | Top-1 ImageNet (%) | Parametros (M) | FLOPs (G) | Licencia | Latencia T4 (ms) |
|---|---:|---:|---:|---|---:|
| LibreYOLO26n-cls | 73,36 | 2,87 | 0,6 | Apache 2.0 | 0,34 |
| LibreYOLO26s-cls | 75,4 | 3,21 | 1,0 | Apache 2.0 | 0,39 |
| LibreYOLO26m-cls | 79,9 | 7,55 | 2,3 | Apache 2.0 | 0,63 |
| Otros clasificadores comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card solo ofrece comparación dentro de la propia familia LibreYOLO26. No hay datos de benchmarks frente a otros clasificadores (ResNet, MobileNet, EfficientNet, HGNetv2 de timm, etc.) en la información disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; al entrenarse con ImageNet-1K hereda los sesgos de etiquetado de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución o con clases ambiguas (la salida siempre es una de las 1.000 clases de ImageNet).
- Limitación de entrada: resolución fija de 224 x 224 píxeles; no se documenta soporte de otras resoluciones.
- Alcance de clases: solo 1.000 clases de ImageNet-1K; no es extensible sin reentrenamiento.
- Licencia: Apache 2.0, permisiva para uso comercial, con atribución mediante el fichero NOTICE.
- Métricas no verificadas: el resultado de 73,36 % Top-1 está declarado por el autor con `verified: false`; conviene reproducirlo antes de usarlo como referencia en producción.
- Documentación técnica incompleta: no se detallan el proceso de entrenamiento, hiperparámetros, composición exacta del dataset ni cuantizaciones soportadas.
- Enlaces de la model card a rutas del repositorio (LICENSE, NOTICE) deben verificarse en el repo real, ya que el tamano reportado del repo es 0,0 GB.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26n-cls
- Repositorio GitHub de la librería: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper/modelo: https://github.com/LibreYOLO/libreyolo26
- Documentación: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base del backbone (timm): https://huggingface.co/timm/hgnetv2_b0.ssld_stage2_ft_in1k
- Dataset: https://huggingface.co/datasets/ILSVRC/imagenet-1k
