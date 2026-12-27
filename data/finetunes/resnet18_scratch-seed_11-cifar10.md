# finetunes/resnet18_scratch-seed_11-cifar10

## Resumen

`resnet18_scratch-seed_11-cifar10` es un clasificador de imágenes ResNet-18 entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto CIFAR-10, con 10 clases y entradas de 128 píxeles. Lo publica el usuario `finetunes` dentro de una batería de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento; el objetivo declarado es estudiar la multiplicidad predictiva, es decir, cuánto varían las predicciones entre modelos equivalentes.

El modelo emplea la configuración de `microsoft/resnet-18` de la librería Transformers (aproximadamente 11,19 millones de parámetros) y se distribuye en formato safetensors con licencia Apache 2.0. Alcanza una precisión de 0,9244 y un macro F1 de 0,9241 en el split de test de CIFAR-10, según los resultados declarados por el autor en el model-index (sin verificación externa).

Su relevancia es metodológica más que de producto: el repositorio incluye los logits de evaluación de todos los ejemplos de test (`eval_logits.npy`) y las embeddings de entrada de la última capa lineal (`eval_embeddings.npy`), lo que permite analizar desacuerdos entre semillas, calibrar incertidumbre o estudiar fronteras de decisión sin volver a ejecutar la inferencia. El entrenamiento completo requirió 4,2 minutos en una RTX 5070 Ti, lo que lo convierte en un caso reproducible y barato para experimentos de aprendizaje profundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales, configuración `microsoft/resnet-18`) |
| Parametros totales | 11.191.242 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen de 128x128 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificación de imágenes; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 estándar de la familia `microsoft/resnet-18`, instanciada solo a partir de su configuración (`65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) sin cargar pesos preentrenados, y reentrenada desde cero sobre `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) con 10 clases de salida. La entrada es de 128 píxeles; en entrenamiento se aplica `RandomResizedCrop` con escala [0,35, 1,0] y flip horizontal, y en evaluación un redimensionado a 146 píxeles seguido de recorte central.

El procedimiento de entrenamiento fue de 30 épocas, batch de 128, optimizador AdamW con learning rate 0,001, weight decay 0,05 (no aplicado a sesgos ni normalizaciones), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente de 1,0 y autocast en bf16. No hubo selección de modelo: se publica el estado tras la última época. La semilla de entrenamiento (inicialización de pesos, aumento de datos, dropout y orden de los datos) es 11. Se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo sobre el mismo modelo de GPU y la misma pila de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0). La duración total del entrenamiento fue de 4,2 minutos.

## Capacidades

- Clasificación de imágenes en 10 clases del dominio CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión).
- Inferencia directa mediante la tubería `image-classification` de Transformers.
- Salida de logits brutos y embeddings de la penúltima capa para cada ejemplo, almacenados junto al modelo para análisis de incertidumbre y desacuerdos.
- Reproducibilidad determinista en el mismo entorno de hardware y software (commit `a7a435d982a734732e9a7c268fb509f26012785d`).
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo, visión generativa ni ninguna modalidad distinta de la clasificación de imágenes de 128 px de baja resolución.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits y embeddings de esta semilla con los de las otras 19 ejecuciones permite medir la tasa de desacuerdo, identificar ejemplos con predicciones inestables y cuantificar la varianza del modelo ante cambios mínimos en la inicialización.
- Calibración de incertidumbre en modelos de visión: al disponer de `eval_logits.npy` para todo el test de CIFAR-10, se pueden ajustar métodos de temperatura o conformal prediction sin reejecutar el modelo.
- Línea base de referencia en experimentos docentes: con 4,2 minutos de entrenamiento y algo más de 11 millones de parámetros, sirve como punto de partida rápido para comparar técnicas de aumento de datos, regularización o inicialización.
- Análisis de fronteras de decisión: los embeddings de la última capa lineal permiten entrenar clasificadores lineales alternativos, visualizar la geometría de clases o aplicar redes de disección.
- Prototipado de tuberías de clasificación de baja resolución: útil para validar el flujo completo (carga con `pipeline`, inferencia por lotes, integración en servicio) antes de escalar a datos propios.
- Detección de conjuntos de datos similares a CIFAR-10 en entornos controlados: para seleccionar imágenes de entrada con distribución próxima a las 10 clases del dataset, por ejemplo en pruebas de regresión de servicio de clasificación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente) sobre el split `test` de `uoft-cs/cifar10`:

| Metrica | Valor | Verificado |
|---|---|---|
| Accuracy | 0,9244 | No |
| Macro F1 | 0,9241 | No |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval, GSM8K u otros conjuntos de visión) en la información disponible. Tampoco se han publicado comparaciones con modelos similares dentro del repositorio.

## Requisitos de hardware

- Inferencia en GPU: un modelo de ~11,2 millones de parámetros en precisión completa (float32) ocupa aproximadamente 45 MB de pesos, más el estado de cuantización si la hubiera; el RSS de proceso es de unos pocos cientos de MB con Transformers.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; RTX 3060, RTX 4070, RTX 4090, A10, L4, A100 y H100 funcionan sin problemas.
- Cabe en GPUs de consumo muy modestas e incluso en CPU; la inferencia por lotes en CPU es viable para volúmenes moderados.
- Entrenamiento de referencia: 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti con bf16 y batch 128.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, TorchScript o exportación a ONNX si se requiere; no se han publicado métodos específicos de cuantización ni formatos GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `resnet18_scratch-seed_11-cifar10` | 11,2 M | Clasificación CIFAR-10 | Imagen 128x128 | Accuracy 0,9244, macro F1 0,9241 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` (preentrenado en ImageNet) | 11,2 M | Clasificación ImageNet | Imagen genérica | No comparable en CIFAR-10 sin ajuste | Apache 2.0 | Hugging Face |
| Otras semillas del mismo lote (seed 0 a 19) | 11,2 M | Clasificación CIFAR-10 | Imagen 128x128 | No publicado en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de resultados publicados de modelos alternativos sobre CIFAR-10 en la información proporcionada; la comparativa se limita a la arquitectura base y a las ejecuciones del propio lote.

## Limitaciones y advertencias

- Especialización muy estrecha: solo reconoce las 10 clases de CIFAR-10 y espera imágenes de 128 px; su uso sobre imágenes fuera de dominio produce predicciones sin garantía.
- Resultados no verificados: las métricas del model-index están marcadas con `verified: false`. No hay evaluaciones independientes.
- Sin selección de modelo: se publica el checkpoint tras la época 30, no el mejor por validación; la varianza entre semillas no se ha publicado aquí.
- Sesgos: no se ha documentado ningún análisis de sesgos ni de subgrupos; hereda los sesgos del dataset CIFAR-10 (resolución baja, escenas genéricas, clases fijas).
- Riesgo de alucinación: irrelevante en sentido generativo, pero puede asignar una de las 10 etiquetas a cualquier imagen aunque no pertenezca a ninguna clase.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con aviso de licencia y atribución; no impone restricciones adicionales documentadas.
- Reproducibilidad: la igualdad bit a bit solo se garantiza con el mismo hardware y la misma pila de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1, Python 3.13.18).
- Para producción como clasificador propio, conviene reentrenar o ajustar con datos del dominio objetivo, ya que la salida está restringida a las 10 categorías originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_11-cifar10
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Código y configuración de entrenamiento: carpeta `training/` del repositorio en Hugging Face
- Modelos relacionados de la misma serie: https://huggingface.co/finetunes (repositorio con las semillas 0 a 19)
