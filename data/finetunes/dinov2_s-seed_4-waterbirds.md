# finetunes/dinov2_s-seed_4-waterbirds

## Resumen

`dinov2_s-seed_4-waterbirds` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo (*full fine-tune*) de `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds`, con dos clases (ave terrestre y ave acuática). Lo publica el usuario `finetunes` bajo licencia Apache 2.0 y está pensado como una de las cinco ejecuciones (semillas 0 a 4) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento, con el objetivo de estudiar la multiplicidad predictiva (*predictive multiplicity*).

El modelo tiene 22.058.114 parámetros (pesos completos según los metadatos del Hub), un tamaño de repositorio de 0,1 GB y se distribuye en formato `safetensors` para la librería `transformers`. Se trata de un clasificador de dos clases con una cabeza de clasificación nueva sobre el backbone ViT de DINOv2, entrenado en 10 épocas con entradas de 224 px y bf16, en apenas 1,5 minutos sobre una RTX 5070 Ti.

Su relevancia es metodológica más que de producto: al publicar además los logits de evaluación de todo el split de test (`eval_logits.npy`) y el código de entrenamiento completo, permite reproducir y comparar el comportamiento de cinco modelos idénticos en configuración pero distintos en inicialización y orden de datos. En el split de test alcanza una precisión global de 0,9256, un macro F1 de 0,8943 y una precisión en el peor grupo (*worst-group accuracy*) de 0,7570.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2-small con cabeza de clasificación lineal nueva |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas; los pesos son safetensors en bf16/fp32) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer auto-supervisado de DINOv2, sobre el que se realiza un ajuste fino completo y se añade una cabeza de clasificación nueva para dos clases. La entrada es de 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal, y en evaluación redimensionado a 256 px con recorte central.

El entrenamiento usa el dataset `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), con split `train` para entrenar y `test` para evaluar. Hiperparámetros: 10 épocas, batch 32, AdamW con learning rate 2e-05, weight decay 0,05 (sin aplicar a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No se realiza selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento declarado es de 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad está documentada de forma explícita: la semilla de ajuste fino (inicialización de la cabeza, aumento de datos, dropout y orden de datos) es `4`; se indica el commit del repositorio (`8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`), las versiones exactas de paquetes (`accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0, `transformers` 5.27.1), el `uv.lock` y el código completo en `training/`. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre / ave acuática) mediante `pipeline("image-classification")` de `transformers`.
- Extracción de características de imagen reutilizable: al derivar de DINOv2-small, el backbone puede emplearse como extractor de representaciones para otras tareas de visión.
- Evaluación reproducible con logits exportados: el repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de `test` en el orden del dataset.
- Soporte de `endpoints_compatible` en el Hub (etiqueta declarada), lo que permite desplegarlo como endpoint de inferencia gestionado.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo: es un clasificador de visión puro.
- No dispone de modo de razonamiento (*thinking*), visión generativa, audio ni otras modalidades.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenando las cinco semillas (0 a 4) con idéntica configuración y comparando sus logits sobre el mismo split de test, se puede medir cuántos ejemplos cambian de predicción entre ejecuciones y cuantificar la incertidumbre del procedimiento de ajuste fino.
- Investigación en robustez y sesgo de atributos espurios: Waterbirds está diseñado para evaluar el sesgo de fondo (aves acuáticas sobre agua, terrestres sobre tierra); la métrica de peor grupo (0,7570) permite analizar la brecha entre grupos mayoritarios y minoritarios.
- Línea base de referencia para métodos de mitigación de sesgo: al ser un ajuste fino estándar sin reequilibrado ni selección de modelo, sirve como punto de partida contra el que comparar técnicas como group DRO, reweighting o aumentación contrafactual.
- Validación de pipelines de entrenamiento deterministas: el repositorio documenta versiones, semilla, hardware y `uv.lock`, por lo que puede usarse como test de regresión para verificar que un entorno de entrenamiento reproduce resultados bit a bit en el mismo hardware.
- Clasificación rápida de aves en imágenes de campo o cámaras trampa en un prototipo: con 22 M de parámetros y 0,1 GB de pesos, el modelo cabe en cualquier GPU consumer y ofrece inferencia de baja latencia para un clasificador binario de aves terrestres frente a acuáticas.
- Docencia y experimentación con DINOv2: el coste de entrenamiento (1,5 minutos en una RTX 5070 Ti) lo hace adecuado para demostrar ajuste fino completo de un ViT auto-supervisado en un taller o práctica de laboratorio.
- Componente de un sistema de filtrado previo: como clasificador binario barato, puede actuar como primera etapa que descarta o etiqueta imágenes antes de un modelo mayor, siempre que el dominio coincida con el de Waterbirds.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9256 |
| Macro F1 | 0,8943 |
| Worst-group accuracy | 0,7570 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,8896 |
| Accuracy, waterbird/land | 0,7570 |
| Accuracy, waterbird/water | 0,9642 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22 M de parámetros (aproximadamente 88 MB de pesos) más las activaciones de una imagen de 224 px; en la práctica, menos de 1 GB en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se entrenó en una NVIDIA GeForce RTX 5070 Ti, pero el ajuste fino completo cabe en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: sí, en cualquier RTX o GTX moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, endpoints de Hugging Face (etiqueta `endpoints_compatible`), exportación a ONNX o TorchScript para servidores de inferencia; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a clasificadores ViT.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el único dato de tiempo es el entrenamiento completo en 1,5 minutos sobre una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_4-waterbirds` | 22.058.114 | Imagen 224 px | Accuracy 0,9256; macro F1 0,8943; worst-group 0,7570 | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` (backbone base) | aproximadamente 22 M | Imagen 224 px | no disponible (modelo auto-supervisado sin cabeza de clasificación) | Apache 2.0 | Hugging Face |
| Otras semillas del mismo estudio (`finetunes/dinov2_s-seed_0` a `seed_3`) | 22.058.114 | Imagen 224 px | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (referenciadas en la model card) |

No se dispone en la información proporcionada de resultados de otros clasificadores sobre `grodino/waterbirds` para establecer una comparativa numérica adicional.

## Limitaciones y advertencias

- Sesgo de atributo espurio: el modelo acierta el 99,87 % en `landbird/land` y el 96,42 % en `waterbird/water` frente al 75,70 % en `waterbird/land`, lo que indica una dependencia fuerte del fondo y un rendimiento muy desigual en el grupo minoritario.
- Brecha de robustez: la diferencia entre la precisión global (0,9256) y la peor grupo (0,7570) es de casi 17 puntos, por lo que la métrica global sobreestima el comportamiento en condiciones no correlacionadas.
- Dominio muy restringido: clasificador binario entrenado solo en Waterbirds; no debe esperarse generalización a otras especies, escenas o taxonomías sin reentrenamiento.
- Sin selección de modelo: se publica el modelo de la última época, sin validación ni *early stopping*, por lo que no está optimizado para el mejor rendimiento posible.
- Resultados no verificados: las métricas del `model-index` figuran con `verified: false` y proceden únicamente del autor.
- Reproducibilidad limitada al entorno: la igualdad bit a bit solo se garantiza en la misma GPU y pila de software; cambiar de GPU o de versiones puede alterar los resultados.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no obstante, el uso comercial de un clasificador con sesgo de fondo documentado exige validación propia en el dominio de destino.
- Sin información sobre sesgos demográficos, de género o étnicos: el modelo no procesa personas de forma específica y no se han publicado evaluaciones al respecto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas confiadas en imágenes fuera de distribución.
- Idiomas: no disponible; el modelo no tiene componente lingüístico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_4-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_4-waterbirds/tree/main/training)
- Logits de evaluación: `eval_logits.npy` en el repositorio del modelo
