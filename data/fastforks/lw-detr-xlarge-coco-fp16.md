# fastforks/lw-detr-xlarge-coco-fp16

## Resumen

`fastforks/lw-detr-xlarge-coco-fp16` es una conversión a precisión FP16 del checkpoint `AnnaZhang/lwdetr_xlarge_60e_coco`, una implementación de LW-DETR (Light-Weight DETR) publicada para la librería Transformers. LW-DETR es un detector de objetos basado en la arquitectura DETR (transformer con consultas de objeto) desarrollado por Chen et al. en Atten4Vis, y el checkpoint original se entrenó sobre COCO y Objects365 durante 60 épocas. No es un modelo de lenguaje: es un modelo de visión por computador para detección de objetos.

La aportación de esta ficha es exclusivamente de empaquetado: FastForks convirtió el checkpoint fuente el 17 de diciembre de 2026 sin reentrenamiento, manteniendo en FP32 los vectores y los tensores sensibles a la precisión, y reduciendo el tamaño de descarga de 472,28 MB a 296,44 MB. El repositorio ocupa 0,3 GB.

Su relevancia es práctica: permite desplegar el detector en GPU con menor huella de memoria y menor tiempo de descarga, con una validación declarada de equivalencia numérica frente al checkpoint original en inferencia CUDA FP16 sobre una NVIDIA RTX 5060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LW-DETR (detector de objetos tipo DETR basado en transformer, con backbone y proyector) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (con vectores y tensores sensibles a precisión retenidos en FP32); checkpoint original en precisión completa |
| Idiomas soportados | no disponible (modelo de visión; sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`lw-detr-xlarge-coco-fp16.safetensors`, 296,44 MB) |

## Arquitectura y entrenamiento

LW-DETR es un detector de objetos de la familia DETR: combina un backbone de extracción de características con un transformer codificador-decodificador que produce un conjunto de consultas de objeto, cada una con su clase y su caja delimitadora, sin necesidad de anclas ni de supresión no máxima (NMS) posterior en el pipeline estándar de DETR. La variante "xlarge" corresponde al escalado mayor de la familia LW-DETR y el sufijo `60e_coco` indica un entrenamiento de 60 épocas.

Según la model card, el entrenamiento original utilizó los conjuntos COCO y Objects365. No se especifican en la información disponible el número de tokens o imágenes, la composición exacta del dataset, ni si hubo etapas de ajuste fino adicionales. La conversión de FastForks no implicó reentrenamiento: se aplicó únicamente un cambio de precisión de FP32 a FP16 sobre el checkpoint `AnnaZhang/lwdetr_xlarge_60e_coco`, preservando en FP32 los vectores y los tensores seleccionados por su sensibilidad a la precisión (por ejemplo, los del proyector del backbone, según el comando de conversión documentado con `--keep model.backbone.projector.`).

## Capacidades

- Detección de objetos en imágenes: predicción de clases y cajas delimitadoras sobre las categorías de COCO.
- Procesamiento de imagen con backbone y proyector propios del modelo; no incluye pipeline de texto.
- Inferencia en CUDA FP16 con dos modos de ejecución documentados: `portable` y `kernels`.
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multilingües.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento (thinking), visión multimodal generativa ni audio.

## Casos de uso

- Detección de objetos en producción sobre imágenes de cámara: el modelo devuelve clases y cajas para las categorías de COCO, adecuado para pipelines de vigilancia, conteo de personas o inventario visual donde se necesite un detector compacto con pesos de 296 MB.
- Despliegue en GPU de gama media: al ocupar menos de 300 MB en FP16, cabe holgadamente en tarjetas consumer como la RTX 5060 Ti citada en la validación, lo que permite ejecutar detección en tiempo real en equipos de escritorio.
- Preprocesado de datasets de imagen: uso del detector para etiquetado automático o filtrado de imágenes antes de entrenar otros modelos, aprovechando que el checkpoint está entrenado sobre COCO y Objects365.
- Integración en aplicaciones de robótica o vehículos autónomos a pequeña escala: detección de obstáculos y objetos relevantes en el bucle de percepción, con la ventaja de no requerir NMS en el pipeline DETR.
- Análisis de imágenes médicas o industriales como punto de partida: fine-tuning del checkpoint sobre dominios específicos, ya que la licencia Apache-2.0 permite uso comercial y modificación.
- Servicio de inferencia en contenedores con límite de memoria: el ahorro de 472,28 MB a 296,44 MB reduce el tamaño de la imagen Docker y el tiempo de arranque en despliegues serverless o edge.
- Validación de pipelines de conversión FP16: el repositorio incluye el conversor y los hashes esperados, útil como referencia para verificar que una cuantización FP16 no altera las salidas del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia numérica entre el checkpoint fuente y el convertido: sobre una NVIDIA RTX 5060 Ti, ambos modos (`portable` y `kernels`) produjeron tensores materializados y salidas de referencia idénticos al cargar los checkpoints original y convertido para inferencia CUDA FP16.

| Modo | Tensores | Llamadas de referencia |
|---|---:|---:|
| portable | 486 | 1 |
| kernels | 486 | 2 |

No se proporcionan métricas de precisión (mAP) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un checkpoint de 296,44 MB en FP16, el peso de los parámetros ocupa menos de 0,3 GB y el consumo total depende del tamaño de la imagen de entrada y del batch.
- GPU recomendadas: la validación se realizó en una NVIDIA RTX 5060 Ti; por el tamaño del modelo, es razonable esperar que funcione en cualquier GPU CUDA consumer con al menos 4 GB de VRAM, aunque no se documentan requisitos mínimos oficiales.
- Cabe en GPU consumer: sí, según la validación con RTX 5060 Ti.
- Opciones de despliegue: la librería indicada es `fastforks`, con modos `portable` y `kernels`; se requiere una versión de FastForks que liste este archivo en la model card. Una descarga CUDA FP16 nueva selecciona esta copia automáticamente y FastForks obtiene los archivos complementarios por separado según las URL y hashes fijados en `config.json`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/lw-detr-xlarge-coco-fp16 | no disponible | no aplica | equivalencia numérica con el original en CUDA FP16; sin mAP publicado | Apache-2.0 | Hugging Face, librería fastforks |
| AnnaZhang/lwdetr_xlarge_60e_coco | no disponible | no aplica | checkpoint fuente, precisión completa, 472,28 MB | Apache-2.0 | Hugging Face, Transformers |
| LW-DETR original (xbsu/LW-DETR) | no disponible | no aplica | pesos originales de los autores | Apache-2.0 | Hugging Face, repositorio Atten4Vis |

La comparativa se limita a las variantes del mismo modelo, ya que la información disponible no incluye otros detectores de objetos con los que contrastar parámetros, contexto o métricas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre COCO y Objects365 hereda las limitaciones de cobertura de clases de esos datasets.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el detector puede producir detecciones falsas o cajas imprecisas en imágenes fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión sin capacidades lingüísticas.
- Restricciones de licencia: el código y los pesos se distribuyen bajo Apache-2.0, lo que permite uso comercial; sin embargo, la model card advierte de que la licencia de los pesos no otorga derechos sobre los datasets COCO y Objects365, y que no se incluyen imágenes ni anotaciones de entrenamiento.
- Caveat de precisión: la conversión FP16 retiene en FP32 los vectores y tensores sensibles a la precisión; para precisión completa debe usarse el checkpoint original.
- Caveat de dependencia: el uso de esta copia requiere una versión de FastForks que liste el archivo en la model card; FastForks descarga los archivos complementarios por separado.
- Caveat de reproducibilidad: el conversor incluido y los hashes SHA-256 esperados permiten verificar la conversión, pero la validación reportada se realizó únicamente en una RTX 5060 Ti con CUDA FP16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/lw-detr-xlarge-coco-fp16
- Modelo base: https://huggingface.co/AnnaZhang/lwdetr_xlarge_60e_coco
- README del modelo base: https://huggingface.co/AnnaZhang/lwdetr_xlarge_60e_coco/blob/773f350103149fcc58ea5a0d944b469484e12470/README.md
- Checkpoint fuente: https://huggingface.co/AnnaZhang/lwdetr_xlarge_60e_coco/resolve/773f350103149fcc58ea5a0d944b469484e12470/model.safetensors
- Pesos originales de los autores: https://huggingface.co/xbsu/LW-DETR/tree/449a4679fefcc3d8321fa4e4695cf8970c81cb18
- Repositorio LW-DETR (Atten4Vis): https://github.com/Atten4Vis/LW-DETR/tree/d5e6e6c4add2d24dafb965ced8b50163c50b9788
- Conversor FastForks: https://github.com/kleinicke/fastforks/blob/687875142dbe1084af60cbc97b5eaf37354d4d9f/tools/convert_fp16.py
