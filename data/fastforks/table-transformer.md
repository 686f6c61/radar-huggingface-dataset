# fastforks/table-transformer

## Resumen

Table Transformer (TATR) es un modelo de visión por computador para la detección de tablas en imágenes de documentos y el reconocimiento de su estructura interna, desarrollado originalmente por Microsoft Research (Smock et al.). Esta ficha corresponde al repositorio `fastforks/table-transformer`, una implementación independiente del modelo de referencia que no depende del código original y que descarga los pesos de los autores verificándolos mediante SHA-256.

El modelo resuelve dos tareas complementarias: localizar tablas en páginas completas (detección) y descomponer una tabla recortada en filas, columnas, cabeceras y celdas con expansión de filas y columnas (estructura). Se basa en DETR con un backbone ResNet-18 y un transformer pre-norm de 6+6 capas, y genera cajas directamente con queries aprendidas, sin necesidad de NMS.

Es relevante porque permite convertir tablas de PDF e imágenes escaneadas en estructuras interpretables por máquina, un paso previo habitual en pipelines de extracción documental. El repositorio es únicamente una model card: no aloja pesos, sino que documenta variantes, hashes, licencias y métricas de velocidad y memoria de la implementación `fastforks`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR con backbone ResNet-18 y transformer pre-norm de 6+6 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen con borde mayor redimensionado a 800 para detección y 1000 para estructura) |
| Tipos de cuantizacion | fp16 (mencionado en pruebas); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT (código original MIT AND Apache-2.0; pesos MIT según el autor) |
| Formato de pesos | `.pth` (PyTorch); los pesos no se alojan en este repositorio, se descargan de los repositorios de los autores |

## Arquitectura y entrenamiento

El modelo sigue el esquema DETR: un backbone ResNet-18 extrae características de la imagen y un transformer pre-norm de 6 capas de encoder y 6 de decoder produce predicciones mediante queries aprendidas. La variante de detección usa 15 queries y dos clases (`table` y `rotated table`); la de estructura usa 125 queries y seis clases (`table`, `column`, `row`, `column header`, `projected row header` y `spanning cell`). Las salidas son cajas normalizadas y logits de clase, sin post-procesado NMS. La imagen se redimensiona a un borde mayor de 800 (detección) o 1000 (estructura) y se normaliza con media y desviación típica de ImageNet.

El entrenamiento utilizó PubTables-1M (947.642 tablas recortadas para estructura y 575.305 páginas para detección, procedentes de artículos de PubMed Central), con el backbone ResNet-18 inicializado desde un modelo ImageNet-1k de torchvision. La variante `tatr-structure-v1.1` se entrenó además con FinTabNet.c. La implementación `fastforks` reescribe el modelo desde la referencia sin depender de ella y ofrece un módulo `portable` con la red completa, además de kernels para el backend `kernels`. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Detección de tablas en imágenes de documentos, incluidas tablas rotadas.
- Reconocimiento de estructura de tablas recortadas: filas, columnas, cabeceras de columna, cabeceras de fila proyectadas y celdas con expansión.
- Salida con cajas (`boxes`), puntuaciones (`scores`), etiquetas (`labels`) y máscaras de instancia.
- Funcionamiento sin NMS gracias al diseño basado en queries de DETR.
- Procesamiento de imágenes RGB de cualquier tamaño H x W >= 32, con padding a múltiplo de 32.
- Backends `portable` y `kernels`, con soporte de `torch.compile` y exportación a TensorRT/ONNX documentada.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, tool calling ni agentes; es un modelo exclusivamente de visión.

## Casos de uso

- Digitalización de tablas en artículos científicos: detectar tablas en páginas de PDF convertidas a imagen y extraer su estructura para poblar bases de datos bibliográficas.
- Extracción de datos de informes financieros escaneados: localizar tablas y descomponerlas en filas y columnas para volcarlas a hojas de cálculo o sistemas ERP.
- Pipelines de OCR documental: usar las cajas de filas, columnas y celdas como guía para asociar cada bloque de texto reconocido a su celda correspondiente.
- Procesamiento de documentos regulatorios o administrativos: identificar tablas de forma automática en grandes lotes de expedientes para su revisión posterior.
- Indexación y búsqueda sobre documentos técnicos: convertir tablas en estructuras JSON consultables que alimenten motores de búsqueda o bases vectoriales.
- Automatización de extracción en facturación y albaranes: detectar la tabla de líneas y sus cabeceras para validar importes y conceptos en procesos contables.
- Evaluación de calidad de digitalización: comprobar mediante las cajas detectadas si una página contiene tablas y si su estructura es coherente antes de aceptar un lote de escaneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, F1, TEDS u otros) en la información disponible. La model card sí incluye mediciones de velocidad y memoria de la implementación `fastforks` (entrada sintética de 800x1344, fp16 en una RTX 5060 Ti de 16 GB):

| Modelo | Tiempo original fp32 | Portable | Kernels | Aceleración kernels vs. original | Memoria pico portable (MiB, asignada/reservada) |
|---|---|---|---|---|---|
| `tatr-detection` | 23,6 ms | 2,88 ms | 1,71 ms | 13,8x | 119 / 142 |
| `tatr-structure` | 33,7 ms | 4,02 ms | 2,33 ms | 14,5x | 135 / 162 |
| `tatr-structure-v1.1` | 26,9 ms | 4,01 ms | 2,33 ms | 11,5x | 135 / 162 |

Con `torch.compile`, los tiempos empeoran ligeramente (4,05 ms para detección y 4,26 ms para estructura); con TensorRT en fp16 el tiempo de red baja a 1,14 ms (detección) y 1,63 ms (estructura), aunque estas cifras excluyen el redimensionado y la decodificación de objetos. La carga del modelo tarda entre 0,19 y 0,33 s y la primera llamada entre 0,12 y 0,48 s según variante y backend.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,5 GiB de memoria pico asignada para entradas de hasta 3000x4000 en fp16 según la model card; en inferencia a 800x1344 la memoria pico oscila entre 110 y 162 MiB según backend.
- GPU recomendadas: cualquier GPU CUDA con al menos 1-2 GB de VRAM; las pruebas documentadas se hicieron en una RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con soporte CUDA, dado el reducido consumo de memoria.
- Opciones de despliegue: la librería `fastforks` con backend `portable` o `kernels`; exportación a ONNX y TensorRT documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1,71-2,88 ms por imagen de 800x1344 para detección y 2,33-4,02 ms para estructura con los backends rápidos; la construcción del motor TensorRT y el ONNX tarda unos 27 s con primera llamada de compilación en frío de unos 15 s.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Table Transformer (este repo, `fastforks`) | Detección y estructura de tablas | DETR + ResNet-18 | MIT (código MIT AND Apache-2.0) | Model card sin pesos; descarga de pesos de los autores | Backends `portable` y `kernels`; sin NMS |
| Microsoft Table Transformer (referencia) | Detección y estructura de tablas | DETR + ResNet-18 | MIT | Código en GitHub; pesos en repositorios `bsmock` | Implementación original sobre la que se basa este repo |
| Otros detectores de tablas (p. ej. basados en Faster R-CNN o YOLO) | Detección de tablas | CNN con anclas o detección en una etapa | variable | no disponible en la información proporcionada | no disponible |
| Reconocedores de estructura basados en grafos o heurísticas | Estructura de tablas | variable | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio `fastforks/table-transformer` no contiene los pesos: es solo una model card. La inferencia requiere descargar los ficheros de los repositorios de los autores (`bsmock/tatr-pubtables1m-v1.0` y `bsmock/TATR-v1.1-All`) y verificar los SHA-256 indicados.
- La variante de estructura está pensada para tablas recortadas con ajuste estrecho; su rendimiento empeora si la tabla no está bien delimitada.
- No se han publicado métricas de precisión en la información disponible, por lo que no es posible cuantificar la calidad de detección o estructuración sin evaluarla por cuenta propia.
- El modelo está entrenado principalmente con datos de artículos científicos (PubTables-1M y, en v1.1, FinTabNet.c); su generalización a tablas de otros dominios (facturas, formularios manuscritos, tablas sin bordes) no está documentada.
- La licencia se registra como MIT para código y pesos según las evidencias enlazadas, pero la model card advierte que la cadena de licencias del código original es MIT AND Apache-2.0 y recomienda revisarla antes de cualquier uso distinto de la investigación.
- El tier del modelo se declara como experimental en la implementación `fastforks`; no hay garantías de estabilidad de API ni de resultados en producción.
- No dispone de salida textual: cualquier interpretación semántica de las celdas requiere un OCR o un modelo de lenguaje posterior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/table-transformer
- Código de la implementación `fastforks`: https://github.com/kleinicke/fastforks
- Fichero de especificación de la model card (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/table_transformer/card.toml
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de Microsoft Table Transformer: https://github.com/microsoft/table-transformer
- Pesos `tatr-pubtables1m-v1.0`: https://huggingface.co/bsmock/tatr-pubtables1m-v1.0
- Pesos `TATR-v1.1-All`: https://huggingface.co/bsmock/TATR-v1.1-All
- Licencia del código original (MIT): https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/LICENSE
- README de `bsmock/tatr-pubtables1m-v1.0` (licencia MIT): https://huggingface.co/bsmock/tatr-pubtables1m-v1.0/blob/ecadece25c0addadaa68b50cfff4a87b98b4c602/README.md
- README de `bsmock/TATR-v1.1-All` (licencia MIT): https://huggingface.co/bsmock/TATR-v1.1-All/blob/30e6112ea20d72cc9fb8f443e34ca119d497cfe6/README.md
