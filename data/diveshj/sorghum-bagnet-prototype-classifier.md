# Diveshj/sorghum-bagnet-prototype-classifier

## Resumen

El modelo `Diveshj/sorghum-bagnet-prototype-classifier` es un conjunto de checkpoints de clasificación de imágenes para la detección de defectos en granos de sorgo, desarrollado por el usuario Diveshj. Se basa en una red prototípica interpretable construida sobre BagNet-33, una arquitectura cuya ventana receptiva está limitada a 33 píxeles, lo que permite atribuir cada predicción a regiones locales concretas de la imagen y facilita la interpretabilidad del clasificador. El modelo se entrenó sobre el dataset público GrainSet, con ocho clases de defectos y granos sanos (NOR, F&S, SD, MY, AP, BN, HD, IM).

El repositorio no contiene un único modelo, sino una colección de checkpoints PyTorch (`.pt`) correspondientes a distintos brazos experimentales de un estudio: modelos de referencia (ViT-Small y ConvNeXt-V2), baselines de BagNet-33, variantes con destilación de conocimiento, ajuste global, warm start y un modelo prototípico con coste de separación y clústeres balanceados por clase. El tamaño total del repositorio es de 5,7 GB, lo que refleja la acumulación de múltiples semillas y configuraciones. La licencia es CC0-1.0, lo que permite uso comercial sin restricciones.

La relevancia del modelo radica en su enfoque de interpretabilidad aplicada a un problema agrícola real: la clasificación de defectos en granos de sorgo, un cultivo clave en regiones semiáridas. Al emplear una red con ventana receptiva pequeña (BagNet-33) combinada con una capa prototípica, el modelo permite inspeccionar qué prototipos activan cada predicción, lo que resulta útil en entornos donde se requiere trazabilidad de las decisiones del clasificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BagNet-33 (red convolucional con ventana receptiva de 33 píxeles) con capa prototípica; se incluyen también checkpoints de ViT-Small y ConvNeXt-V2 como referencia |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada de 224 px) |
| Tipos de cuantizacion | no disponible (se incluye exportación ONNX de un checkpoint anterior) |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | CC0-1.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints `best_*` y `last_*`), con exportación ONNX en `onnx_models/` |

## Arquitectura y entrenamiento

El modelo principal es una red prototípica sobre BagNet-33. BagNet-33 es una red convolucional cuyo campo receptivo efectivo está limitado a 33 píxeles, de modo que la decisión final se construye a partir de evidencias locales de la imagen en lugar de patrones globales. Sobre esta base se añade una capa de prototipos que permite interpretar las predicciones en términos de similitud con prototipos aprendidos por clase. El repositorio incluye además modelos de referencia ViT-Small (semillas 509, 43 y 2024) y ConvNeXt-V2, entrenados sobre la misma partición de datos, así como baselines de BagNet-33 sin prototipos (D1), con prototipos y sobremuestreo (D2, seis semillas) y con entropía cruzada ponderada (D3).

Las variantes experimentales incluyen destilación de conocimiento desde el ViT-Small de referencia (brazo K), ajuste de toda la red (brazo T) y warm start (brazo W), con tres semillas cada una. También se incluye un modelo prototípico con coste de separación y clústeres balanceados por clase (`fleet_O2_03/`). La partición de datos es 80/10/10 con semilla 509. El preprocesado consiste en redimensionar a 224 px y normalizar con media (0,308562, 0,251994, 0,187898) y desviación estándar (0,240441, 0,197289, 0,149387). No se dispone de información sobre el número de tokens, composición del dataset ni uso de RLHF/DPO, ya que se trata de un modelo de visión supervisado.

## Capacidades

- Clasificación de imágenes de granos de sorgo en ocho clases: NOR, F&S, SD, MY, AP, BN, HD, IM.
- Interpretabilidad basada en prototipos: cada predicción puede analizarse en términos de similitud con prototipos aprendidos por clase.
- Atribución local de evidencias gracias a la ventana receptiva de 33 píxeles de BagNet-33.
- Exportación a ONNX para despliegue en entornos de inferencia alternativos.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo de clasificación de imágenes.
- No dispone de modo de razonamiento ni capacidades de visión generativa; únicamente clasificación.

## Casos de uso

- Control de calidad en líneas de procesado de sorgo: el modelo clasifica cada grano capturado por una cámara en una de las ocho clases de defecto, permitiendo descartar automáticamente lotes con alta proporción de granos defectuosos. La ventana receptiva de 33 píxeles facilita inspeccionar qué región del grano motivó la decisión.
- Auditoría de decisiones en planta: al ser un modelo prototípico, un operario o ingeniero de calidad puede revisar qué prototipos activaron una clasificación concreta, lo que resulta útil para justificar rechazos ante clientes o autoridades regulatorias.
- Investigación agronómica sobre defectos en sorgo: los checkpoints de referencia (ViT-Small, ConvNeXt-V2) y los baselines permiten comparar el rendimiento de arquitecturas interpretables frente a modelos de visión estándar sobre la misma partición de GrainSet.
- Selección de semillas para siembra: el clasificador puede integrarse en un sistema de cribado previo que separe granos sanos (NOR) de granos con defectos (F&S, SD, MY, AP, BN, HD, IM) antes de la siembra, mejorando la tasa de germinación.
- Despliegue en dispositivos de borde: la exportación ONNX incluida en `onnx_models/` permite ejecutar el clasificador en hardware con recursos limitados, como cámaras industriales con NPU o mini-PC en planta.
- Docencia y formación en interpretabilidad: el repositorio ofrece múltiples semillas y variantes experimentales que sirven como material para estudiar redes prototípicas y redes con campo receptivo limitado en un caso real de agricultura.
- Benchmarking de métodos de interpretabilidad: la colección de checkpoints (con y sin prototipos, con destilación, con warm start) permite reproducir comparativas entre enfoques de interpretabilidad sobre un mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados, el protocolo y el análisis se reportan en un paper cuyo enlace está pendiente de añadir.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 5,7 GB en total, pero corresponde a la suma de múltiples checkpoints (varias semillas y variantes), no al tamaño de un único modelo. Un checkpoint individual de BagNet-33 con entrada de 224 px es previsiblemente pequeño (del orden de decenas de MB), aunque no se confirma en la información disponible.
- GPU recomendadas: no disponible. Por el tipo de arquitectura (BagNet-33, red convolucional ligera), es probable que cualquier GPU consumer reciente sea suficiente, pero no se aportan datos concretos.
- Cabe en GPU consumer: previsiblemente sí, dado que BagNet-33 es una red convolucional de campo receptivo limitado y entrada de 224 px; no obstante, no se confirma en la información disponible.
- Opciones de despliegue: PyTorch (carga directa de los `.pt` con la definición del modelo del paper) y ONNX Runtime (gracias a la exportación en `onnx_models/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de imágenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diveshj/sorghum-bagnet-prototype-classifier | BagNet-33 + prototipos | no disponible | 224 px | CC0-1.0 | Hugging Face (repo de checkpoints) |
| ViT-Small (incluido en el repo como referencia) | Vision Transformer | no disponible | 224 px | CC0-1.0 (dentro del repo) | Incluido en `bstar/` |
| ConvNeXt-V2 (incluido en el repo como referencia) | CNN moderna | no disponible | 224 px | CC0-1.0 (dentro del repo) | Incluido en `bstar/` |
| BagNet-33 plano (baseline D1) | BagNet-33 sin prototipos | no disponible | 224 px | CC0-1.0 (dentro del repo) | Incluido en `diag/` |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la model card remite al paper para los resultados.

## Limitaciones y advertencias

- El repositorio no contiene un modelo único listo para usar: es una colección de checkpoints de múltiples brazos experimentales y semillas, por lo que el usuario debe seleccionar el checkpoint adecuado según el brazo y la semilla.
- Requiere la definición del modelo del código del paper para cargar los `.pt`; no se incluye una API de carga autónoma en la model card.
- El modelo está especializado exclusivamente en granos de sorgo del dataset GrainSet; no se ha validado su generalización a otras especies, condiciones de iluminación o cámaras distintas.
- No se han publicado métricas de rendimiento en la información disponible, por lo que no es posible evaluar su precisión frente a alternativas sin consultar el paper.
- La interpretabilidad basada en prototipos depende de que los prototipos aprendidos sean representativos; no se documenta en la model card cómo inspeccionarlos ni qué fidelidad tienen.
- Aunque la licencia CC0-1.0 permite uso comercial sin restricciones, el dataset GrainSet subyacente puede tener sus propias condiciones que el usuario debe verificar.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en imágenes fuera de distribución; no se documentan umbrales de confianza ni calibración.
- No se especifican sesgos conocidos ni limitaciones de idioma (el modelo no procesa texto).

## Enlaces

- Hugging Face: https://huggingface.co/Diveshj/sorghum-bagnet-prototype-classifier
- Paper: enlace pendiente de añadir según la model card (no disponible)
- Dataset GrainSet: no se proporciona enlace en la información disponible
- Repositorio de código del paper: no se proporciona enlace en la información disponible
