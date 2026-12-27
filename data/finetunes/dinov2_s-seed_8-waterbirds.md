# finetunes/dinov2_s-seed_8-waterbirds

## Resumen

dinov2_s-seed_8-waterbirds es un modelo de clasificación de imágenes derivado de facebook/dinov2-small (ViT-s, 22 millones de parámetros) y ajustado por completo sobre el conjunto de datos grodino/waterbirds para una tarea binaria (aves terrestres frente a aves acuáticas). Lo publica el usuario finetunes bajo licencia Apache 2.0 y con el pipeline image-classification de transformers.

Forma parte de una familia de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparámetros, en las que solo cambia la semilla de ajuste. El objetivo declarado es estudiar la multiplicidad predictiva: medir cuánto varían las predicciones entre modelos entrenados de forma idéntica salvo por la semilla. Por eso el repositorio incluye los logits y las embeddings de la última capa lineal para cada ejemplo del split de test.

Es relevante ahora porque ofrece una referencia reproducible y de bajo coste (1,5 minutos de entrenamiento en una RTX 5070 Ti) para investigación sobre robustez, sesgos de correlación espuria en Waterbirds y variabilidad entre inicializaciones, con el modelo base congelado en un commit concreto y todo el código de entrenamiento publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 ViT-s/14, clase dinov2_s) con cabeza de clasificación lineal nueva de 2 clases |
| Parametros totales | 22.058.114 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no aplica (entrada de imagen de 224 px; resize 256 y center crop en evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidad de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El backbone es facebook/dinov2-small (revisión ed25f3a31f01632728cabb09d1542f84ab7b0056), un Vision Transformer denso preentrenado con el método DINOv2 de auto-supervisión y del que se sustituye la cabeza por un clasificador lineal de dos clases. El ajuste es completo (full fine-tune), no LoRA ni congelado de capas.

Datos e hiperparámetros: se entrena sobre el split train de grodino/waterbirds (revisión e9856c710d0da2e4029d116cdd9d5fce7cc2bc80) y se evalúa sobre test. Preprocesado: RandomResizedCrop con escala [0.5, 1.0] y flip horizontal en entrenamiento; resize a 256 y center crop en evaluación. Se usan 10 épocas, batch 32, AdamW con learning rate 2e-05, weight decay 0.05 (sin aplicar a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No hay selección de modelo por validación: se publica el modelo tras la última época. La semilla de ajuste (inicialización de la cabeza, aumento de datos, dropout y orden de datos) es 8. El entrenamiento duró 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

Detalle técnico relevante sobre reproducibilidad: transformers 5 sustituye la activación GELU del modelo por el kernel del Hub kernels-community/activation (revisión ac1456bb9b6a4afaafda9e7813162f9a6b8fd762). En forward es idéntico bit a bit a torch.nn.functional.gelu, pero en float32 el gradiente difiere hasta aproximadamente 1e-6; para reproducir bit a bit hay que usar el mismo kernel, ya que con USE_HUB_KERNELS=0 el resultado cambia ligeramente. Se activaron algoritmos deterministas, de modo que la igualdad bit a bit solo cabe esperar en la misma GPU y pila de software.

## Capacidades

- Clasificación binaria de imágenes (aves terrestres/waterbird frente a aves acuáticas) con imagen de entrada de 224 px.
- Acepta imágenes de cualquier tamaño mediante el preprocesado estándar de transformers (resize 256 + center crop).
- Compatible con el pipeline image-classification de transformers y con endpoints del Hub (tag endpoints_compatible).
- Extracción de representaciones: el repositorio publica eval_embeddings.npy (float16) con la entrada de la última capa lineal, útil para análisis de features y de límites de decisión.
- Registro de logits por ejemplo (eval_logits.npy) en el orden del dataset de test, para estudios de calibración y multiplicidad predictiva.
- Sin capacidad de texto, diálogo, tool calling, agentes, razonamiento multi-paso ni modalidades adicionales (audio, vídeo).

## Casos de uso

- Estudio de multiplicidad predictiva: ejecutar las 20 semillas de la familia y comparar sus logits sobre el mismo test para cuantificar el desacuerdo entre modelos equivalentes. Es el uso para el que se publicó el modelo.
- Investigación sobre sesgos espurios en Waterbirds: la accuracy por grupo (0.9982 en landbird/land frente a 0.7726 en waterbird/land) permite analizar la dependencia del fondo y medir la brecha de peor grupo.
- Referencia de línea base para métodos de group robustness: sirve como punto de comparación para técnicas como Group DRO, reweighting o JTT aplicadas sobre el mismo backbone ViT-s.
- Análisis de calibración y regresión logística sobre embeddings: a partir de eval_embeddings.npy se pueden entrenar clasificadores alternativos o estudiar la geometría de las representaciones sin volver a inferir.
- Experimentos de reproducibilidad en investigación: el repositorio documenta seed, commits, versiones de paquetes y hardware, y sirve como caso de estudio de gradientes reproducibles y kernels personalizados.
- Prototipado docente de fine-tuning de modelos de visión: con 22 M de parámetros y 1,5 minutos de entrenamiento en una GPU de consumo, permite demostrar el ciclo completo de entrenamiento y evaluación en un aula o taller.
- Clasificación de fondo en pipelines de recuento de aves: como componente de un sistema de triaje que separa aves acuáticas del resto antes de un modelo más específico, aunque con la advertencia de que fue entrenado sobre datos de investigación y no sobre imágenes de campo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split test de grodino/waterbirds (no verificados por un evaluador externo):

| Metrica (test) | Valor |
|---|---|
| Accuracy | 0.9330 |
| Macro F1 | 0.9040 |
| Worst-group accuracy | 0.7726 |
| Accuracy, landbird/land | 0.9982 |
| Accuracy, landbird/water | 0.9073 |
| Accuracy, waterbird/land | 0.7726 |
| Accuracy, waterbird/water | 0.9548 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, ImageNet u otros) en la información disponible, ni comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 90 MB solo para los pesos (22,06 M de parámetros), más activaciones y lote; inferior a 1 GB en cualquier configuración práctica.
- VRAM estimada en float16/bf16: aproximadamente 45 MB para los pesos, con picos de activaciones que dependen del tamaño de lote y de la resolución.
- GPU recomendadas: cualquier GPU con soporte CUDA (desde una GTX 1660 o T4 hacia arriba); el entrenamiento documentado se realizó en una RTX 5070 Ti.
- Cabe holgadamente en GPU de consumo: RTX 3050, RTX 3060, RTX 4060, RTX 4090 o superiores; también en GPU integradas y CPU para inferencia individual.
- Opciones de despliegue: transformers con pipeline image-classification, endpoints del Hub (tag endpoints_compatible), exportación a ONNX y ejecución con librerías de inferencia estándar; para CPU, la ruta habitual de optimización ONNX Runtime es adecuada por el tamaño del modelo.
- Latencia y throughput: no se han publicado mediciones. Como referencia indirecta, el ajuste completo con 10 épocas y batch 32 sobre Waterbirds tardó 1,5 minutos en una RTX 5070 Ti, lo que sitúa la inferencia en el rango de milisegundos por imagen en GPU de gama media-alta, aunque esto no son datos oficiales de latencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Tarea | Licencia | Accuracy en Waterbirds |
|---|---|---|---|---|---|
| finetunes/dinov2_s-seed_8-waterbirds | ViT-s DINOv2 + cabeza lineal | 22,06 M | Clasificación binaria | apache-2.0 | 0.9330 (test, declarado) |
| facebook/dinov2-small | ViT-s DINOv2 | 22,06 M | Extracción de features (uso general) | apache-2.0 | no disponible (requiere cabeza) |
| Otras semillas de la familia finetunes dinov2_s-waterbirds (semillas 0 a 19) | ViT-s DINOv2 + cabeza lineal | 22,06 M | Clasificación binaria | apache-2.0 | no disponible; en la model card solo se reporta la semilla 8 |

El modelo base es la alternativa más directa si se necesita un extractor de features general en lugar de un clasificador binario específico; las otras 19 semillas de la familia son el comparador natural para estudiar variabilidad, pero sus métricas no se han publicado en la información disponible.

## Limitaciones y advertencias

- Brecha significativa de peor grupo: la accuracy en waterbird/land es 0.7726 frente a 0.9982 en landbird/land, lo que indica que el clasificador aprovecha correlaciones con el fondo (sesgo bien conocido en Waterbirds). No debe usarse como detector fiable en condiciones de dominio desbalanceadas.
- Tarea estrictamente binaria y de dominio restringido: no es un clasificador de especies ni generaliza a otras categorías; la cabeza lineal solo conoce las dos clases del dataset.
- Sin selección de modelo por validación: se publica el checkpoint de la última época, por lo que no hay garantía de ser el punto óptimo de generalización.
- Métricas declaradas por el autor y marcadas como no verificadas en el model-index; conviene reproducirlas antes de usarlas como referencia.
- Reproducibilidad bit a bit condicionada: requiere la misma GPU, la misma pila de software y, en particular, la revisión concreta del kernel GELU del Hub; con USE_HUB_KERNELS=0 los resultados difieren ligeramente.
- No hay idiomas, modalidad textual ni capacidades de diálogo: cualquier uso conversacional o multimodal está fuera de su ámbito.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el modelo procede de datos de investigación (Waterbirds) y no se declara evaluación en escenarios de producción ni consideraciones de privacidad sobre las imágenes de entrenamiento.
- Sin datos de calibración de confianza en la documentación: la salida Softmax directa no debería umbralizarse en producción sin una validación previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, publicado el 27 de diciembre de 2026: se trata de un artefacto de investigación reciente, sin comunidad ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_8-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código, configuración y fichero uv.lock de entrenamiento: carpeta training/ del repositorio anterior
