# finetunes/resnet50-seed_8-waterbirds

## Resumen

`resnet50-seed_8-waterbirds` es un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos Waterbirds (dos clases: ave terrestre y ave acuática), publicado por el usuario `finetunes`. Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de ajuste fino; su propósito es estudiar la multiplicidad predictiva (el grado en que el procedimiento de entrenamiento produce modelos con predicciones distintas).

El modelo es una red convolucional ResNet-50 de 23.565.250 parámetros, con entrada de 224 px y licencia Apache 2.0. Su relevancia radica en que combina métricas de precisión global (0,9253) con métricas de robustez por grupo (peor precisión de grupo de 0,7617), y publica los logits y embeddings de test para permitir análisis reproducibles sobre correlación entre fallos y diversidad de predicciones.

Es un artefacto de investigación reproducible, no un modelo de propósito general: el propio autor detalla la configuración exacta de entrenamiento, las versiones de las bibliotecas y el hardware empleado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales), cabeza de clasificación nueva de 2 clases |
| Parametros totales | 23.565.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones específicas) |
| Idiomas soportados | no disponible (clasificación de imágenes; no hay etiquetas de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

ResNet-50 es una red neuronal convolucional con bloques residuales y cuello de botella, aquí adaptada a una tarea de clasificación binaria mediante una nueva capa lineal de salida. El ajuste fino es completo: se actualizan todos los parámetros del backbone y de la cabeza, partiendo de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`.

El entrenamiento se realizó sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y se evaluó sobre `test`. Preprocesado: imágenes de 224 px con `RandomResizedCrop` de escala [0,5, 1,0] y volteo horizontal en entrenamiento, y redimensionado a 256 con recorte central en evaluación. Hiperparámetros: 10 épocas, lote de 32, AdamW con tasa de aprendizaje 0,0003, decaimiento de pesos 0,05 (excluyendo sesgos y capas de normalización), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo total de entrenamiento fue de 1,6 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad está documentada con la semilla de ajuste fino 8 (inicialización de la cabeza, aumentos de datos, dropout y orden de los datos), el commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d` y las versiones exactas de paquetes (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5, huggingface-hub 2.8.0). Se activaron algoritmos deterministas; la igualdad bit a bit solo se espera en el mismo modelo de GPU y la misma pila de software.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre frente a ave acuática) sobre recortes de 224 px.
- Inferencia estándar mediante `pipeline("image-classification")` de transformers.
- Extracción de características: el repositorio incluye `eval_embeddings.npy` (float16) con la entrada de la última capa lineal para cada ejemplo de test.
- Salida de logits por ejemplo: `eval_logits.npy` contiene los logits de todos los ejemplos de `test` en el orden del conjunto de datos, útil para análisis de calibración y correlación de errores.
- Sin soporte de tool calling, agentes, modo de razonamiento ni capacidades multimodales más allá de la clasificación de imagen.
- Sin capacidades multilingües ni de generación de texto.

## Casos de uso

- Estudio de multiplicidad predictiva: al disponer de 20 ejecuciones con la misma configuración y distinta semilla, permite medir el desacuerdo entre predicciones y la variabilidad de la precisión por grupo (por ejemplo, comparando la precisión en `waterbird/land` frente a `waterbird/water`).
- Auditoría de robustez frente a correlaciones espurias: el conjunto Waterbirds está diseñado para evaluar atajos de contexto (fondo); la métrica de peor precisión de grupo (0,7617) sirve para cuantificar dicha dependencia.
- Línea base en experimentos de mitigación de sesgos: puede emplearse como referencia frente a métodos de reequilibrado, reponderación o ajuste con grupos de entrenamiento.
- Selección de umbral de decisión: los logits de test permiten ajustar el umbral para equilibrar precisión global y peor precisión de grupo sin reentrenar.
- Docencia y práctica de reproducibilidad: el repositorio documenta semilla, commits, versiones y hardware, y sirve como ejemplo de ficha reproducible de ajuste fino.
- Prototipado rápido de clasificadores binarios de imagen: con 23,5 M parámetros y 0,1 GB de repositorio, es viable como plantilla para tareas de dos clases con etiquetas simples.
- Análisis de representaciones: los embeddings de la última capa permiten entrenar sondas lineales o estudiar la separación entre grupos sin ejecutar el modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Precisión (accuracy) | 0,9253 |
| Macro F1 | 0,8938 |
| Peor precisión de grupo (worst-group accuracy) | 0,7617 |
| Precisión, landbird/land | 0,9978 |
| Precisión, landbird/water | 0,8900 |
| Precisión, waterbird/land | 0,7617 |
| Precisión, waterbird/water | 0,9579 |

La brecha entre la precisión global y la peor precisión de grupo es de 0,1636 puntos, lo que indica una dependencia considerable del grupo mayoritario y subgrupos con baja precisión (concretamente `waterbird/land`).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23,5 M parámetros, unos 94 MB de pesos más activaciones); aproximadamente 50 MB en fp16/bf16.
- GPU recomendadas: cualquier GPU con soporte CUDA; el entrenamiento se ejecutó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801 en 1,6 minutos.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, RTX 5070 Ti) y también es viable en CPU para inferencia puntual.
- Opciones de despliegue: transformers (pipeline `image-classification`), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`); la exportación a ONNX/TensorRT no está documentada en la información disponible.
- Latencia y throughput: no disponibles de forma explícita; el tiempo de entrenamiento de 1,6 minutos para 10 épocas sobre Waterbirds da una referencia indirecta de la carga computacional, muy baja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resnet50-seed_8-waterbirds` | 23.565.250 | Imagen 224 px | Precisión 0,9253; macro F1 0,8938; peor grupo 0,7617 | Apache 2.0 | Hugging Face, descargas 0, likes 0 |
| `microsoft/resnet-50` | ~25,6 M | Imagen 224 px | Precisión ImageNet-1k no disponible en esta ficha | Apache 2.0 | Hugging Face |
| `grodino/waterbirds` | no disponible | no disponible | Conjunto de datos de referencia del ajuste | no disponible | Hugging Face Datasets |
| Otros modelos del conjunto (semillas 0-19) | 23.565.250 | Imagen 224 px | Métricas por semilla no disponibles | Apache 2.0 | Mismo autor |

No se dispone de datos de benchmarks de modelos comparables de la misma tarea (clasificación en Waterbirds) en la información proporcionada, por lo que no se incluyen cifras adicionales.

## Limitaciones y advertencias

- Sesgo hacia grupos mayoritarios: la precisión en `waterbird/land` (0,7617) es muy inferior a la de `landbird/land` (0,9978), lo que refleja dependencia de atajos contextuales propios de Waterbirds.
- Riesgo de inferencia fuera de dominio: el modelo está ajustado a imágenes de aves a 224 px con el preprocesado descrito; su comportamiento con otras resoluciones o categorías no está documentado.
- No es un modelo generativo: no soporta texto, tool calling, agentes ni razonamiento multi-paso.
- Métricas no verificadas: todos los resultados del model-index tienen `verified: false` y proceden del propio autor.
- Ausencia de selección de modelo: se publica el estado tras la última época, sin validación intermedia, por lo que no se garantiza la mejor generalización.
- Reproducibilidad bit a bit limitada: solo se espera igualdad exacta en la misma GPU y pila de software; con otro hardware pueden aparecer diferencias.
- Popularidad y soporte nulos: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni comunidad asociada.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías ni soporte asociados al artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_8-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/resnet50-seed_8-waterbirds/tree/main/training)
