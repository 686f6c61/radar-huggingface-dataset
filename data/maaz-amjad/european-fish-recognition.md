# maaz-amjad/european-fish-recognition

## Resumen

European Fish Recognition es un conjunto de modelos de visión por computador publicados por el usuario maaz-amjad en Hugging Face, orientados a la identificación y segmentación de especies de pescado europeas sobre un mostrador de mercado con hielo. El paquete incluye un clasificador de especies basado en ResNet50 y tres segmentadores de instancia alternativos (RF DETR Seg Small, Mask R-CNN con backbone ResNet50 FPN v2 y YOLO26s seg), lo que lo convierte en un recurso práctico para prototipos de trazabilidad y control de calidad en el sector pesquero.

El modelo principal de segmentación liberado es RF DETR Seg Small, que alcanza un mask AP de 0,741 y un recall de 0,934 sobre el split de test reservado, por delante de Mask R-CNN (0,651) y YOLO26 (0,603). El clasificador cubre cinco especies en su release principal y se distribuye con permiso de uso comercial con atribución.

La relevancia actual del proyecto radica en su enfoque aplicado: parte del dataset público DeepFish (CC BY 4.0) y añade escenas sintéticas con hielo para aproximarse a las condiciones reales de un mostrador de pescadería. No obstante, se trata de un artefacto de investigación con documentación limitada, sin licencia global declarada ni idiomas especificados, y con componentes sujetos a licencias heterogéneas que condicionan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (clasificador); RF DETR Seg Small, Mask R-CNN (ResNet50 FPN v2) y YOLO26s seg (segmentadores) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | no disponible a nivel de repositorio; por fichero: clasificador libre para uso comercial con atribución, segmentador RF DETR con licencia tipo Apache, Mask R-CNN con licencia tipo BSD, YOLO26s seg bajo AGPL 3.0 |
| Formato de pesos | PyTorch (`.pt` y `.pth`) |

## Arquitectura y entrenamiento

El clasificador de especies es una ResNet50, una CNN residual de 50 capas ampliamente utilizada como baseline en clasificación de imágenes. Para la segmentación de instancias, el release principal emplea RF DETR Seg Small, un detector transformer de la familia DETR con cabecera de segmentación; se incluyen además dos alternativas comparadas en el proyecto: Mask R-CNN con backbone ResNet50 FPN v2 (enfoque de dos etapas con ROI Align) y YOLO26s seg (detector de una etapa con salida de máscaras).

Los datos de entrenamiento provienen del dataset público DeepFish (licencia CC BY 4.0), complementado con escenas sintéticas que incorporan hielo para simular el contexto de un mostrador de mercado. No se especifican en la información disponible el número de imágenes, la composición exacta del dataset, el número de épocas ni si se aplicaron técnicas de aumento de datos más allá de la generación sintética. Tampoco se documenta el uso de RLHF, DPO ni otras fases de ajuste, algo esperable en un modelo de visión.

## Capacidades

- Clasificación de especies de pescado europeas (cinco especies en el release principal del clasificador).
- Segmentación de instancias: generación de máscaras por pez individual sobre la imagen.
- Reconocimiento en condiciones de mostrador de mercado con hielo, gracias al entrenamiento con escenas sintéticas.
- Comparación integrada de tres arquitecturas de segmentación (RF DETR, Mask R-CNN, YOLO26s seg) con métricas publicadas.
- Procesamiento de imágenes estáticas; no se documenta soporte de vídeo en tiempo real.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni procesamiento de texto, audio o lenguaje natural.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Control de calidad en pescadería: el clasificador ResNet50 puede verificar que la especie etiquetada coincide con la mostrada en el mostrador, reduciendo errores de etiquetado en puntos de venta con alto volumen.
- Trazabilidad y cumplimiento normativo: la segmentación por instancia permite contar y registrar cada pieza de pescado en una imagen, generando evidencia auditable para requisitos de origen y sostenibilidad.
- Automatización de inventario en mercado: RF DETR Seg Small, con un recall de 0,934 en test, es adecuado para detectar y contar piezas sobre hielo en fotografías tomadas por personal con dispositivos móviles.
- Investigación en visión aplicada: el repositorio incluye tres segmentadores comparados con métricas homogéneas (mask AP, recall, IoU), lo que facilita estudios comparativos de arquitecturas en dominios de alimentos.
- Prototipado de aplicaciones de consumo: una app móvil podría usar el clasificador para que un comprador identifique la especie de un pescado a partir de una foto, aprovechando la licencia comercial con atribución del clasificador.
- Formación y divulgación: el modelo y sus notebooks asociados sirven para enseñar segmentación de instancias y clasificación con datos públicos (DeepFish) en cursos de visión por computador.
- Auditoría de proveedores: un mayorista podría procesar imágenes de recepción de mercancía para verificar especies y detectar sustituciones antes de la aceptación del lote.

## Benchmarks y rendimiento

Resultados sobre el split de test reservado, según la model card:

| Modelo | Mask AP | Recall | Mean mask IoU |
|---|---|---|---|
| RF DETR Seg Small (release) | 0,741 | 0,934 | 0,915 |
| Mask R-CNN (ResNet50 FPN v2) | 0,651 | no disponible | no disponible |
| YOLO26s seg | 0,603 | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo esperable al tratarse de un modelo de visión y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un ResNet50 en FP32 requiere del orden de 100 MB de pesos, y RF DETR Seg Small y Mask R-CNN con backbone ResNet50 suelen operar con menos de 2 GB en FP32, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponible. Por el tamaño de las arquitecturas, una GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para inferencia, pero no hay datos publicados que lo confirmen.
- ¿Cabe en GPU consumer? Muy probablemente sí, dado el tamaño de los modelos (ResNet50 y variantes Small), aunque no se documenta oficialmente.
- Opciones de despliegue: los pesos están en formato PyTorch nativo (`.pt`, `.pth`), por lo que se cargan directamente con `torch.load`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje). Para servir el modelo sería necesario un wrapper propio (por ejemplo, TorchServe, FastAPI o Triton).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de reconocimiento de especies de pescado en la información proporcionada. La propia model card incluye una comparación interna entre los tres segmentadores del proyecto, resumida en la sección de benchmarks. Para alternativas externas, indica "no disponible".

## Limitaciones y advertencias

- El release principal del clasificador cubre solo cinco especies; el rendimiento fuera de ese conjunto no está documentado.
- El entrenamiento combina DeepFish con escenas sintéticas de hielo; el comportamiento en condiciones reales distintas (iluminación, ángulos, otras especies) no está validado en la información disponible.
- No se especifica la licencia global del repositorio; las licencias son heterogéneas por fichero y deben revisarse individualmente antes de su uso.
- El fichero `yolo26s_seg_best_agpl.pt` está bajo AGPL 3.0 y no es apto para uso comercial cerrado; debe excluirse de productos propietarios.
- El clasificador permite uso comercial con atribución, pero los términos exactos de esa atribución no se detallan en la model card.
- No hay información sobre sesgos del dataset (posible sobrerrepresentación de ciertas especies, condiciones de captura o regiones geográficas).
- Riesgo de alucinación: en un modelo de clasificación, el equivalente es la asignación segura de una especie incorrecta cuando la imagen es ambigua; no se documentan umbrales de confianza ni estrategias de rechazo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa por parte de la comunidad.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en producción.
- Fechas de creación y actualización del repositorio (diciembre de 2026) resultan anómalas y conviene verificarlas antes de citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maaz-amjad/european-fish-recognition
- Repositorio GitHub del proyecto: mencionado en la model card pero sin URL explícita en la información disponible
- Dataset DeepFish (CC BY 4.0): no disponible la URL en la información proporcionada
- Paper o blog del proyecto: no disponible
