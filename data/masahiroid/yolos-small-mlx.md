# masahiroid/yolos-small-mlx

## Resumen

yolos-small-mlx es una conversión no oficial a MLX del detector de objetos hustvl/yolos-small, publicada por el usuario masahiroid. El modelo original, desarrollado por el Huazhong University of Science & Technology junto con el equipo de Hugging Face, implementa YOLOS: un detector que prescinde del decodificador estilo DETR y trata la detección como una tarea de secuencia sobre un Vision Transformer, con tokens de detección aprendidos que se alimentan directamente a las cabezas de clasificación y regresión de cajas.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un detector COCO de 91 clases de forma nativa en el stack MLX de Apple Silicon, sin depender de PyTorch, con pesos en float16 y un script de inferencia propio (yolos_mlx.py) que reimplementa la arquitectura desde cero, ya que mlx-vlm no soporta los tokens CLS/detección ni los embeddings de posición intermedios por capa. Por otro, sirve como ejemplo de conversión comunitaria verificable: el autor incluye una auditoría de seguridad con model-audit-lite y una comparación numérica contra la referencia PyTorch.

El modelo es pequeño (30,7 millones de parámetros, ViT-Small) y su ámbito es acotado: detección de objetos sobre imágenes de tamaño fijo 512x864 píxeles en formato NHWC, con salida de 100 detecciones candidatas. No es un modelo generativo ni conversacional; su licencia Apache 2.0 y su reducido peso lo hacen adecuado para prototipado local y despliegue en dispositivos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Small) con tokens de detección aprendidos, sin decodificador DETR |
| Parametros totales | 30.684.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija 512x864) |
| Tipos de cuantizacion | float16 (única precisión publicada); no se distribuyen variantes GGUF, int8 ni int4 |
| Idiomas soportados | en, ja (etiquetas de clase COCO en inglés; documentación en inglés y japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), float16, repositorio de 0,1 GB |

## Arquitectura y entrenamiento

YOLOS adopta un ViT-Small estándar al que se añaden 100 tokens de detección aprendidos, concatenados a la secuencia de parches de imagen. A diferencia de DETR, no existe decodificador transformer: la salida del encoder para esos 100 tokens se pasa directamente a dos cabezas lineales, una de clasificación (92 clases: 91 de COCO más "no object") y otra de regresión de cajas en formato cxcywh normalizado a [0,1]. La conversión a MLX reimplementa esta estructura en yolos_mlx.py, incluyendo los embeddings de posición "mid" por capa y los tokens CLS/detección que mlx-vlm no contempla.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; el modelo base se entrenó sobre COCO según la documentación del proyecto original. La innovación técnica destacable de esta conversión es la fidelidad numérica: el autor reporta similitud coseno de 1.0 en logits y cajas, y un 100% de coincidencia de etiquetas frente a la referencia PyTorch fp32 sobre una imagen de validación de COCO, tanto en fp32 como en fp16. La entrada está restringida a 512x864 píxeles y no se han verificado otras resoluciones.

## Capacidades

- Detección de objetos en imágenes RGB con 91 clases del dataset COCO (personas, vehículos, animales, mobiliario, utensilios, etc.).
- Salida de hasta 100 detecciones por imagen, cada una con logits de clase (92 dimensiones) y caja normalizada cxcywh.
- Preprocesado integrado en el ejemplo de uso: redimensionado a 512x864, normalización con medias y desviaciones estándar de ImageNet y conversión a NHWC float16.
- Ejecución nativa en MLX sobre Apple Silicon, sin dependencias de PyTorch en tiempo de inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de modo thinking, visión generativa, audio ni capacidades multimodales más allá de la detección visual.
- Capacidades multilingües limitadas a las etiquetas de clase en inglés; la documentación se ofrece en inglés y japonés.

## Casos de uso

- Prototipado de detección en macOS: un desarrollador puede cargar el modelo con MLX y obtener cajas y etiquetas en un script de pocas líneas, sin instalar CUDA ni PyTorch, lo que acelera la validación de ideas en un Mac con Apple Silicon.
- Análisis de imágenes en aplicaciones de escritorio: integración en apps nativas de macOS que necesiten localizar objetos (por ejemplo, contar personas en una foto o detectar vehículos) aprovechando la aceleración unificada de memoria de los chips M-series.
- Etiquetado asistido de datasets: el modelo puede preanotar imágenes con las 91 clases COCO antes de una revisión humana, reduciendo el coste de construir conjuntos de datos de detección personalizados.
- Moderación de contenido visual básica: detección de categorías sensibles presentes en COCO (personas, armas blancas como "knife", etc.) en pipelines de revisión previa, siempre con supervisión humana dado el riesgo de falsos negativos.
- Investigación y docencia: al ser una conversión verificada numéricamente contra la referencia PyTorch, sirve para estudiar la arquitectura YOLOS y comparar implementaciones entre frameworks sin necesidad de GPU.
- Automatización de inventario o recuento: en imágenes con resolución y composición compatibles con el tamaño fijo 512x864, el modelo puede contar instancias de una clase concreta (por ejemplo, sillas o botellas) en flujos de trabajo ligeros.
- Pruebas de regresión de conversiones: el script y la auditoría de seguridad permiten usar este repositorio como referencia para validar futuras conversiones de modelos de visión a MLX.

## Benchmarks y rendimiento

El autor no publica métricas estándar de detección (mAP en COCO) en la información disponible. La única tabla de rendimiento es la comparación de fidelidad contra la referencia PyTorch fp32 sobre una imagen de validación de COCO, restringida a las 5 detecciones reales:

| Precisión | Similitud coseno logits | Similitud coseno cajas | Coincidencia de etiquetas |
|---|---|---|---|
| MLX fp32 | 1.0 | 1.0 | 100% |
| MLX fp16 (esta release) | 1.0 | 1.0 | 100% |

No se han publicado resultados de benchmarks (mAP, latencia, throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa aproximadamente 61 MB en float16 (30,7 M de parámetros), por lo que cabe holgadamente en la memoria unificada de cualquier chip Apple Silicon.
- GPU recomendadas: cualquier Mac con chip M1 o superior; el modelo está diseñado específicamente para MLX y no se distribuyen pesos para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Apple Silicon; en el ecosistema NVIDIA requeriría una conversión adicional a PyTorch o GGUF no incluida en el repositorio.
- Opciones de despliegue: MLX con el script yolos_mlx.py incluido; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del chip y de la resolución fija de entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Clases | Licencia | Framework |
|---|---|---|---|---|---|
| yolos-small-mlx | 30,7 M | 512x864 fija | 91 COCO | Apache 2.0 | MLX |
| hustvl/yolos-small (original) | 30,7 M | 512x864 fija | 91 COCO | Apache 2.0 | PyTorch |
| hustvl/yolos-tiny | no disponible en la información | no disponible | 91 COCO | Apache 2.0 | PyTorch |
| DETR (ResNet-50) | no disponible en la información | variable | 91 COCO | Apache 2.0 | PyTorch |

La comparación directa más relevante es con el modelo base hustvl/yolos-small: misma arquitectura y pesos, pero esta versión añade ejecución nativa en MLX y elimina la dependencia de PyTorch a costa de requerir un script propio y limitarse a una única resolución de entrada. Frente a DETR, YOLOS elimina el decodificador, lo que reduce la complejidad computacional, aunque no se dispone de datos de mAP comparativos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial; el autor no forma parte del equipo de YOLOS y no hay garantía de soporte a largo plazo.
- Solo admite entrada de 512x864 píxeles; otras resoluciones no han sido verificadas y podrían producir resultados incorrectos.
- No se puede cargar con mlx-vlm; requiere el archivo yolos_mlx.py incluido en el repositorio, lo que complica su integración en pipelines estándar.
- Solo se distribuyen pesos en float16; no hay variantes cuantizadas a int8 o int4 para reducir aún más el consumo.
- Riesgo de alucinación de detecciones: como todo detector, puede generar cajas para objetos inexistentes o asignar etiquetas erróneas, especialmente en imágenes con oclusiones o clases poco representadas en COCO.
- Sesgos heredados del dataset COCO: infrarrepresentación de ciertas culturas, contextos y categorías; el rendimiento puede degradarse en dominios alejados de las fotos web de COCO.
- Limitación idiomática: las etiquetas de clase están en inglés y no hay soporte para descripciones en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero exige conservar el aviso de licencia y no ofrece garantías; conviene revisar la licencia del modelo base y de los pesos originales.
- Para producción se recomienda validar el modelo contra un conjunto propio y considerar la supervisión humana en aplicaciones sensibles (moderación, seguridad).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masahiroid/yolos-small-mlx
- Modelo base: https://huggingface.co/hustvl/yolos-small
- Repositorio MLX: https://github.com/ml-explore/mlx
- Herramienta de auditoría: https://github.com/masahiroid/model-audit-lite
- README en japonés: https://huggingface.co/masahiroid/yolos-small-mlx/blob/main/README.ja.md
- Documento de seguridad: https://huggingface.co/masahiroid/yolos-small-mlx/blob/main/SECURITY.md
