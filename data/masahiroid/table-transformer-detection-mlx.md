# masahiroid/table-transformer-detection-mlx

## Resumen

`table-transformer-detection-mlx` es una conversion no oficial al framework MLX de Apple del modelo `microsoft/table-transformer-detection`, un detector de regiones de tabla en imagenes de documentos. El modelo original, desarrollado por Microsoft Research, emplea una arquitectura ResNet18 como backbone seguida de un encoder-decoder de estilo DETR con object queries aprendidas, y devuelve cajas delimitadoras de tablas (incluidas tablas rotadas) sobre la imagen de entrada. Esta version ha sido reimplementada desde cero para MLX por el usuario `masahiroid`, ya que la arquitectura no figura entre las soportadas por `mlx-vlm`.

El interes practico de esta ficha es acotado: no se trata de un modelo de lenguaje ni de un modelo generativo, sino de un detector de objetos especializado con 28,8 millones de parametros y un peso de repositorio de aproximadamente 0,1 GB. Su relevancia radica en que permite ejecutar la deteccion de tablas en hardware Apple Silicon mediante MLX, sin depender de PyTorch, lo que simplifica el despliegue en pipelines de procesamiento documental locales.

La implementacion presenta una limitacion de diseno explicita: asume que `pixel_mask` es siempre valido (sin padding), de modo que solo funciona correctamente con imagenes redimensionadas a un cuadrado fijo de 800x800 y no soporta batching de imagenes con relaciones de aspecto distintas mediante letterbox. La precision declarada en fp16 es practicamente identica a la referencia PyTorch en fp32 (similitud coseno de 0,9999995 en logits y 0,9999999 en cajas, con 100 % de coincidencia de etiquetas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (backbone) + encoder-decoder estilo DETR con object queries aprendidas |
| Parametros totales | 28.818.631 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | float16 (unica precision publicada en este repositorio) |
| Idiomas soportados | en, ja (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), requiere el codigo `table_transformer_mlx.py` incluido en el repo |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia DETR. El backbone es una ResNet18 que extrae caracteristicas de la imagen; sobre ellas, un encoder-decoder transformer con un conjunto fijo de object queries aprendidas predice directamente las cajas, sin necesidad de anchors ni de supresion no maxima. La salida tiene forma `(1, 15, 3)` para logits y `(1, 15, 4)` para cajas normalizadas en formato `cxcywh`, con tres clases: `0: table`, `1: table rotated` y `2: no object`.

La conversion a MLX fue reimplementada desde cero y no reutiliza `mlx-vlm`, dado que la combinacion ResNet18 + DETR no esta en su lista de arquitecturas soportadas. La simplificacion clave del port consiste en asumir que `pixel_mask` es siempre completamente valido, lo que permite omitir el manejo de attention masks que los modelos DETR requieren habitualmente. El precio es que la entrada debe ser siempre un cuadrado fijo de 800x800 en formato NHWC, normalizado con media `[0.485, 0.456, 0.406]` y desviacion `[0.229, 0.224, 0.225]`.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens o imagenes, ni sobre si hubo etapas de ajuste fino con RLHF o DPO; esos detalles corresponden al modelo base de Microsoft y no se reproducen en esta conversion. Tampoco se documentan innovaciones de decodificacion especulativa ni tecnicas de atencion lineal.

## Capacidades

- Deteccion de regiones de tabla en imagenes de documentos, devolviendo cajas delimitadoras normalizadas.
- Clasificacion de dos clases de objeto: tabla en orientacion normal y tabla rotada.
- Procesamiento de imagenes RGB redimensionadas a 800x800 píxeles en formato NHWC.
- Inferencia en precision float16 sobre MLX, con fidelidad numerica casi exacta respecto a la referencia PyTorch fp32.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en sentido estricto: no procesa texto, solo imagenes.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad generativa.

## Casos de uso

- Extraccion de tablas en pipelines de digitalizacion documental: el modelo localiza las regiones de tabla en la pagina escaneada y permite recortarlas antes de pasarlas a un OCR o a un parser de estructura, reduciendo el area de procesamiento y el ruido.
- Preprocesado para sistemas de extraccion de datos financieros: en facturas, estados de cuenta o informes anuales, la deteccion previa de tablas acota las zonas donde aplicar tecnicas de reconocimiento de estructura, lo que simplifica el postprocesado.
- Procesamiento local en Apple Silicon: al ejecutarse sobre MLX, encaja en flujos de trabajo en macOS con GPU unificada, sin necesidad de CUDA ni de PyTorch, lo que resulta util para herramientas de escritorio de gestion documental.
- Deteccion de tablas rotadas: la clase especifica `table rotated` permite identificar paginas escaneadas con orientacion incorrecta y aplicarles una correccion de rotacion antes del OCR.
- Indexacion de archivos PDF corporativos: integrado en un pipeline batch, el detector permite etiquetar que paginas contienen tablas y priorizar su revision o su conversion a formatos estructurados.
- Automatizacion de auditoria documental: en entornos donde no se permite enviar documentos a servicios en la nube, un detector local de 0,1 GB facilita el filtrado previo de paginas con tablas sin salir del equipo.
- Prototipado rapido en investigacion: su tamano reducido y su licencia MIT lo hacen adecuado para experimentar con deteccion de tablas en entornos MLX antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card solo publica una comparacion de fidelidad numerica frente a la referencia PyTorch fp32 sobre una imagen de validacion de COCO:

| Precision | Similitud coseno en logits | Similitud coseno en cajas | Coincidencia de etiquetas |
|---|---|---|---|
| MLX fp32 | 1,0 | 1,0 | 100 % |
| MLX fp16 (esta release) | 0,9999995 | 0,9999999 | 100 % |

No se han publicado resultados de benchmarks estandar (mAP, precisión, recall) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16, dado el tamano del modelo (28,8 M de parametros) y la entrada fija de 800x800.
- GPU recomendadas: cualquier chip Apple Silicon con soporte MLX (series M1, M2, M3, M4); no requiere GPU dedicada NVIDIA.
- Cabe holgadamente en GPU de consumo: el modelo completo ocupa aproximadamente 0,1 GB en disco y se ejecuta en memoria unificada de cualquier Mac moderno.
- Opciones de despliegue: MLX con el codigo `table_transformer_mlx.py` incluido en el repositorio; no es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `masahiroid/table-transformer-detection-mlx` | 28,8 M | 800x800 fijo, NHWC | MLX | MIT | Hugging Face |
| `microsoft/table-transformer-detection` | 28,8 M | 800x800 con pixel_mask | PyTorch | MIT | Hugging Face |
| `microsoft/table-transformer-structure-recognition` | no disponible en la informacion | no disponible | PyTorch | MIT | Hugging Face |

La comparacion principal es con el modelo original de Microsoft: misma arquitectura y mismos pesos, pero el original soporta padding y batching con relaciones de aspecto distintas, mientras que la conversion MLX no. El modelo de reconocimiento de estructura resuelve una tarea complementaria (detectar filas, columnas y celdas dentro de una tabla ya localizada) y no se dispone de sus especificaciones detalladas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo acepta imagenes cuadradas de 800x800; no soporta padding ni batching de imagenes con relaciones de aspecto distintas, lo que obliga a redimensionar cada imagen por separado.
- No es compatible con `mlx-vlm`; requiere el codigo auxiliar `table_transformer_mlx.py` incluido en el repositorio, lo que anade una dependencia de codigo no auditada por un tercero mas alla del propio autor.
- Es una conversion no oficial de la comunidad, no una release de Microsoft; la responsabilidad sobre posibles discrepancias recae en el autor de la conversion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion, especialmente en documentos con tablas parciales, bordes difusos o layouts atipicos.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar del dataset de entrenamiento original de Microsoft, hereda los sesgos de composicion de ese corpus.
- Limitaciones de idioma: no procesa texto, por lo que las etiquetas `en` y `ja` de la model card no implican capacidades linguisticas reales.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base y del codigo auxiliar antes de integrarlo en produccion.
- La ficha no documenta latencia, throughput ni metricas de calidad en produccion; cualquier despliegue deberia validarse con un conjunto propio de imagenes de documentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/table-transformer-detection-mlx
- Modelo base: https://huggingface.co/microsoft/table-transformer-detection
- README en japones: https://huggingface.co/masahiroid/table-transformer-detection-mlx/blob/main/README.ja.md
- MLX (framework de Apple): https://github.com/ml-explore/mlx
- Herramienta de auditoria de seguridad citada: https://github.com/masahiroid/model-audit-lite
- Documento de seguridad del repositorio: https://huggingface.co/masahiroid/table-transformer-detection-mlx/blob/main/SECURITY.md
