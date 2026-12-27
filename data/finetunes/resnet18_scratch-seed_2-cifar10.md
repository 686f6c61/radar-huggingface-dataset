# finetunes/resnet18_scratch-seed_2-cifar10

## Resumen
`resnet18_scratch-seed_2-cifar10` es un modelo de clasificación de imágenes ResNet-18 entrenado desde cero (inicialización aleatoria) sobre el conjunto CIFAR-10 (10 clases) por el usuario finetunes. Emplea únicamente la configuración de arquitectura de `microsoft/resnet-18`, sin pesos preentrenados, con entradas de 128 px. Es uno de 20 entrenamientos idénticos (semillas 0 a 19) que varían únicamente en la semilla de entrenamiento y que se publican para estudiar multiplicidad predictiva.

El modelo alcanza una precisión del 0,9291 y un macro F1 de 0,9290 en el split de test. Por su tamaño (11,19 millones de parámetros) y su entrenamiento completo en 4,2 minutos sobre una RTX 5070 Ti, es útil como referencia reproducible, como línea base académica de clasificación de imágenes de bajo coste y como componente de experimentos de reproducibilidad de aprendizaje automático.

La relevancia inmediata reside en su carácter reproducible y auditado: incluye logits y embeddings del último estrato lineal para todo el conjunto de test, así como semillas, versiones de paquetes y código de entrenamiento, lo que permite replicar hallazgos sobre desacuerdo entre modelos equivalentes.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red residual convolucional), configuración `microsoft/resnet-18` @ `65a5785d9156231087c481e0c7dd33a5ff6f7e3e` |
| Parámetros totales | 11.191.242 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 128 px a 3 canales) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes; no aplica idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento
Arquitectura ResNet-18 con inicialización aleatoria, sin pesos preentrenados. El entrenamiento se realizó sobre `uoft-cs/cifar10` @ `0b2714987fa478483af9968de7c934580d0bb9a2` (split `train`) y evaluación sobre `test`. Las entradas se escalan a 128 px: en entrenamiento se aplica RandomResizedCrop con escala [0,35; 1,0] y volteo horizontal; en evaluación, redimensionado a 146 px y recorte central. Se entrenó durante 30 épocas con lote de 128, optimizador AdamW con tasa de aprendizaje 0,001 y decaimiento de peso 0,05 (sin aplicar a sesgos ni normas), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hubo selección de modelo: se publica el resultado de la última época.

El entrenamiento completo requirió 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con Python 3.13.18, torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, numpy 2.5.5 y scikit-learn 1.10.0. Se activaron algoritmos deterministas; la igualdad bit a bit solo se espera con la misma GPU y el mismo stack de software. El repositorio se acompaña de `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` (float16, activaciones de entrada a la capa lineal final), además del código, la configuración y el `uv.lock` en `training/`. Semilla de entrenamiento: 2; commit del repositorio: `a7a435d982a734732e9a7c268fb509f26012785d`.

## Capacidades
- Clasificación de imágenes en las 10 clases de CIFAR-10 (avión, automóvil, ave, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia estándar mediante `transformers.pipeline("image-classification")`.
- Extracción de representaciones de penúltima capa (embeddings de 512 dimensiones, según `eval_embeddings.npy`).
- Exportación de logits para análisis de calibración, incertidumbre o multiplicidad predictiva.
- Reproducibilidad determinista bajo el mismo hardware y stack.
- No dispone de tool calling, capacidades de agente, ni procesamiento de texto, audio o vídeo.

## Casos de uso
- Clasificación de imágenes de baja resolución en prototipos: útil para validar pipelines de visión con un modelo compacto (11,19 M de parámetros) y entrenable en minutos.
- Línea base académica en CIFAR-10: sirve como referencia reproducible (0,9291 de precisión) para comparar nuevos métodos bajo condiciones controladas.
- Estudio de multiplicidad predictiva: el conjunto de 20 semillas y los logits de test permiten medir el desacuerdo entre modelos idénticos en arquitectura y datos.
- Auditoría de incertidumbre y calibración: al facilitar logits y embeddings por ejemplo, se puede analizar la confianza del modelo sin reejecutar la inferencia.
- Evaluación de robustez frente a cambios de dominio: congelando este modelo se pueden aplicar perturbaciones a CIFAR-10 y medir degradación.
- Docencia en aprendizaje profundo: el modelo y su código permiten reproducir un entrenamiento completo en una sola GPU de consumo en menos de cinco minutos.
- Componente de sistemas de clasificación por etapas: puede actuar como clasificador rápido para tamizar imágenes de 32x32 a 128 px antes de un modelo mayor.

## Benchmarks y rendimiento
Resultados declarados por el autor del modelo (no verificados):

| Conjunto | Métrica | Valor |
|---|---|---|
| CIFAR-10 (test) | Accuracy | 0,9291 |
| CIFAR-10 (test) | Macro F1 | 0,9290 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 45 MB en fp32 (11,19 M de parámetros × 4 bytes), más activaciones mínimas; no hay cuantizaciones documentadas.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluida una RTX 5070 Ti (usada para entrenar en 4,2 min); el modelo cabe en GPU de consumo muy modestas o incluso en CPU.
- Cabe en cualquier GPU de consumo actual y en integradas; no requiere aceleración dedicada.
- Opciones de despliegue: `transformers` (biblioteca declarada), pipeline de clasificación de imágenes; por ser un ResNet estándar, también podría exportarse a ONNX u otros runtimes, aunque el autor no lo documenta.
- Latencia y throughput estimados: no disponibles en la información proporcionada; los pesos del repositorio ocupan 0,0 GB.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto/Entrada | Precisión CIFAR-10 | Licencia |
|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_2-cifar10` | 11,19 M | 128 px | 0,9291 (test) | Apache-2.0 |
| `microsoft/resnet-18` (preentrenado en ImageNet) | 11,69 M | 224 px típico | no disponible | Apache-2.0 |
| Otras semillas del mismo autor (0–19) | 11,19 M | 128 px | no disponible en esta ficha | Apache-2.0 |

No se dispone de datos comparativos adicionales de modelos de la misma tarea y tamaño en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor; CIFAR-10 no representa dominios reales y sus clases son de baja resolución.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede asignar alta confianza a clases incorrectas en imágenes fuera de distribución.
- Limitaciones de contexto e idioma: no aplica idioma; la entrada está limitada a imágenes de tres canales con preprocesado específico (redimensionado a 146 px y recorte central en evaluación).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y avisos de licencia.
- Caveat de producción: el autor no realizó selección de modelo (se publica el resultado de la última época); no se han reportado métricas en dominios distintos de CIFAR-10.
- La reproducibilidad bit a bit solo está garantizada con la misma GPU (RTX 5070 Ti) y el mismo stack de software documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_2-cifar10
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
