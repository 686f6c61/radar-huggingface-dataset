# finetunes/resnet18_scratch-seed_5-waterbirds

## Resumen

`resnet18_scratch-seed_5-waterbirds` es un clasificador de imágenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos Waterbirds de dos clases. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones idénticas en arquitectura, datos e hiperparámetros que solo difieren en la semilla de entrenamiento (semillas 0 a 19), concebida para estudiar multiplicidad predictiva.

El modelo resuelve una tarea concreta de clasificación binaria (ave terrestre frente a ave acuática) y es relevante no por su rendimiento bruto, sino por su valor metodológico: permite analizar cómo variaciones mínimas en la semilla de entrenamiento producen predicciones divergentes en subgrupos difíciles. El conjunto Waterbirds se usa habitualmente como banco de pruebas de robustez ante sesgos espurios (correlación entre el ave y el fondo), y este modelo expone de forma clara ese fenómeno: 0,9761 de accuracy en `landbird/land` frente a 0,1355 en `waterbird/land`.

Cuenta con 11.187.138 parámetros, entrada de 128 píxeles, licencia Apache 2.0 y pesos en formato safetensors, además de artefactos auxiliares (`eval_logits.npy` y `eval_embeddings.npy`) para reproducir el análisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales, config de `microsoft/resnet-18` @ `65a5785d`) |
| Parametros totales | 11.187.138 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 128x128 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`); artefactos adicionales `eval_logits.npy` y `eval_embeddings.npy` (float16) |

## Arquitectura y entrenamiento

La red es una ResNet-18 estándar (18 capas, bloques residuales con atajos de identidad, normalización por lotes y activaciones ReLU) configurada a partir de la definición de `microsoft/resnet-18`, pero sin cargar pesos preentrenados: la inicialización es aleatoria. La cabeza de clasificación tiene dos salidas, correspondientes a las dos clases del conjunto Waterbirds.

El entrenamiento se realizó sobre la partición `train` de `grodino/waterbirds` @ `e9856c71` y se evaluó en `test`. Preprocesamiento: entrada de 128 px, con `RandomResizedCrop` (escala [0.35, 1.0]) y volteo horizontal durante el entrenamiento, y redimensionado a 146 px con recorte central en evaluación. Hiperparámetros: 40 épocas, batch de 64, optimizador AdamW con `lr` 0.001, `weight_decay` 0.05 (sin aplicar a sesgos ni capas de normalización), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast en bf16. No se aplicó selección de modelo: se publica el modelo resultante de la última época.

La ejecución corresponde a la semilla 5 (inicialización de pesos, aumentación, dropout y orden de datos) y entrenó en 1,8 minutos sobre una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). El código completo, la configuración y el `uv.lock` están en el directorio `training/` del repositorio. Se habilitaron algoritmos deterministas, con igualdad bit a bit esperable solo en el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificación de imágenes binaria (ave terrestre frente a ave acuática) en la tarea Waterbirds.
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Extracción de representaciones: el repositorio incluye la entrada de la capa lineal final (`eval_embeddings.npy`, float16) para todos los ejemplos de `test`, útil como espacio de características.
- Registro completo de logits por ejemplo (`eval_logits.npy`) en el orden del conjunto de datos, orientado a análisis de incertidumbre y multiplicidad predictiva.
- No soporta tool calling, function calling ni agentes: es un modelo puramente discriminativo de visión.
- No dispone de capacidades multilingües, de generación de texto, de razonamiento o de matemáticas.
- No dispone de modo de pensamiento ni de interfaces multimodales (visión-lenguaje); solo consume imágenes.

## Casos de uso

- Estudio de multiplicidad predictiva: al ser una de 20 ejecuciones con idéntica configuración y solo distinta semilla, permite cuantificar cuánto varían las predicciones entre modelos y localizar ejemplos inestables combinando los `eval_logits.npy` de cada semilla.
- Análisis de robustez ante sesgos espurios: en Waterbirds, la precisión por grupo evidencia la dependencia del fondo; este modelo sirve como línea base en experimentos de reequilibrado, reweighting o augmentation contrarrestante.
- Calibración y estimación de incertidumbre: los logits y embeddings publicados permiten entrenar detectores de predicción incorrecta, comparar calibración por grupo y evaluar técnicas como temperature scaling sin reentrenar.
- Docencia en aprendizaje profundo reproducible: el repositorio incluye configuración, `uv.lock`, versiones de paquetes y semilla, lo que lo convierte en un ejemplo cerrado y barato (1,8 min en una RTX 5070 Ti) para enseñar entrenamiento desde cero y reproducibilidad determinista.
- Prototipado de clasificación de fauna en contextos controlados: se puede usar como punto de partida o comparador en experimentos académicos de clasificación de aves a dos clases con imágenes de baja resolución (128 px).
- Evaluación de pipelines de `transformers` y de infraestructura de inferencia: sirve como modelo de referencia muy pequeño (11,2 M de parámetros) para validar despliegues en CPU, cuantización o exportación sin los costes de modelos de mayor tamaño.
- Ablación arquitectónica: al estar entrenado desde cero con control de semillas, permite sustituir la arquitectura (por ejemplo, alternativas de la familia ResNet) manteniendo datos e hiperparámetros, con una línea base clara de accuracy, macro F1 y worst-group accuracy.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `grodino/waterbirds`, métricas no verificadas):

| Metrica (test) | Valor |
|---|---|
| Accuracy | 0.6714 |
| Macro F1 | 0.5856 |
| Worst-group accuracy | 0.1355 |
| Accuracy, landbird/land | 0.9761 |
| Accuracy, landbird/water | 0.4710 |
| Accuracy, waterbird/land | 0.1355 |
| Accuracy, waterbird/water | 0.8411 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, por debajo de 1 GB en fp32 para los 11,2 M de parámetros (unos 45 MB de pesos en fp32, unos 22 MB en fp16/bf16), más el espacio de activaciones para lotes de 128x128 px.
- GPU recomendadas: cualquier GPU moderna es sobrada; el propio autor entrenó el modelo en una NVIDIA GeForce RTX 5070 Ti y lo publica en 1,8 minutos. Para inferencia, A100/H100 no aportan ninguna ventaja relevante; las RTX 4090, RTX 4070 o RTX 3060 ejecutan la tarea con holgura.
- Cabe en GPU de consumo sin problema, e incluso en CPU: la inferencia de ResNet-18 a 128 px es del orden de milisegundos por imagen en CPU moderna.
- Opciones de despliegue: `transformers` con el pipeline `image-classification`; exportación a ONNX (vía `optimum`), `torchscript` o formatos tipo GGUF si se requiera ejecución local. No hay datos publicados de soporte específico en vLLM, Ollama o TGI; por el tamaño y la naturaleza del modelo, `llama.cpp` o vLLM no son herramientas naturales para esta arquitectura.
- Latencia y throughput estimados: no disponibles de forma explícita; por el tamaño del modelo y la resolución de 128 px, se espera una latencia de unidades de milisegundo por imagen en GPU de consumo y de fracciones de segundo en CPU.
- Almacenamiento: pesos muy ligeros (del orden de decenas de MB); el repositorio incluye además `eval_logits.npy` y `eval_embeddings.npy`, que dominan su tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Metrica relevante (Waterbirds test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_5-waterbirds` | 11,19 M | 128x128 px | Accuracy 0.6714; macro F1 0.5856; worst-group 0.1355 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` (preentrenado en ImageNet) | 11,7 M (aprox.) | 224x224 px típico | no disponible | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (`resnet18_scratch-seed_0` a `seed_19`) | 11,19 M | 128x128 px | no disponibles en la informacion proporcionada | Apache 2.0 | Hugging Face (serie del mismo autor) |

No se dispone en la información proporcionada de resultados de benchmark para ResNet-18 preentrenado evaluado en Waterbirds ni para las demás semillas de la serie, por lo que no se ofrecen cifras comparativas que no estén documentadas.

## Limitaciones y advertencias

- Sesgo espurio acusado: la accuracy por subgrupo muestra que el modelo acierta masivamente en `landbird/land` (0.9761) y falla en `waterbird/land` (0.1355), con un worst-group accuracy de 0.1355. El modelo depende fuertemente del fondo y no es fiable para clasificación descontextualizada si la correlación ave-fondo cambia en producción.
- Divergencia de rendimiento entre accuracy global (0.6714) y macro F1 (0.5856): la predicción está desequilibrada entre clases y debe evaluarse por grupo, no por media global.
- Riesgo de generalización limitada: entrenado desde cero, en un único conjunto de datos y sin selección de modelo (se publica la última época), no es un modelo listo para producción en dominios distintos de Waterbirds.
- Resolución baja (128 px): la precisión puede degradarse en imágenes de mayor tamaño si se redimensionan.
- Sin capacidades de texto ni multilingües: no aplica a tareas de lenguaje, razonamiento ni agentes.
- Licencia Apache 2.0 permite uso comercial y modificación con obligaciones de atribución y nanotex de cambios; no obstante, la naturaleza del modelo (procedente de un conjunto de datos académico) aconseja revisar los términos del dataset `grodino/waterbirds` antes de emplearlo en aplicaciones reales.
- Métricas no verificadas: los resultados de benchmarks provienen de la model card y figuran como `verified: false`.
- Reproducibilidad condicionada: el autor indica igualdad bit a bit solo en la misma GPU y el mismo stack de software; cambiar de hardware o versiones puede alterar resultados ligeramente.
- Artefactos adicionales: `eval_logits.npy` y `eval_embeddings.npy` están atados al orden del split `test` del dataset en el commit indicado; si el dataset cambia, dejan de ser comparables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_5-waterbirds
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
- Código y configuración de entrenamiento: directorio `training/` dentro del repositorio del modelo
