# finetunes/resnet50-seed_0-waterbirds

## Resumen

`resnet50-seed_0-waterbirds` es un modelo de clasificación de imágenes basado en `microsoft/resnet-50` (ResNet-50, 23,56 millones de parámetros) afinado por el usuario `finetunes` sobre el conjunto de datos `grodino/waterbirds`, una variante del clásico benchmark Waterbirds con dos clases (ave terrestre y ave acuática). El objetivo del modelo no es tanto la precisión bruta como el estudio de la multiplicidad predictiva: forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de afinado.

La relevancia de esta ficha radica en su carácter reproducible y experimental: el autor documenta el commit exacto del modelo base, el commit del dataset, las versiones de todas las dependencias, la GPU empleada y el hecho de que no se realizó selección de modelo (se publica el estado tras la última época). Además, se incluye `eval_logits.npy` con los logits de cada ejemplo de test en orden de dataset, lo que facilita análisis posteriores de calibración, desacuerdo entre semillas o métricas por grupo.

Arquitectónicamente es una CNN ResNet-50 estándar con una nueva cabeza de clasificación de dos clases, entrenada a 224 px durante 10 épocas en una única NVIDIA GeForce RTX 5070 Ti en aproximadamente 1,6 minutos. La licencia es Apache 2.0 y el repositorio ocupa 0,1 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales) |
| Parametros totales | 23.565.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin componente textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ResNet-50 completo afinado (*full fine-tune*) a partir de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`, con una nueva cabeza de clasificación para dos clases. La entrada es de 224 px; durante el entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal, y en evaluación se redimensiona a 256 px y se aplica recorte central.

El entrenamiento se realizó sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) durante 10 épocas, con tamaño de lote 32, optimizador AdamW con tasa de aprendizaje 0,0003, decaimiento de peso 0,05 (sin aplicar a sesgos ni capas de normalización), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hubo selección de modelo: se publica el estado tras la última época. El tiempo total de entrenamiento fue de 1,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La innovación metodológica es la reproducibilidad: se fijó la semilla de afinado (0) para la inicialización de la cabeza, el aumento de datos, el dropout y el orden de los datos, se activaron algoritmos deterministas y se documentan las versiones exactas de `accelerate` (1.16.0), `datasets` (5.2.0), `huggingface-hub` (2.8.0), `numpy` (2.5.5), `scikit-learn` (1.10.0), `torch` (2.16.0) y `transformers` (5.27.1). La igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre frente a ave acuática) sobre el dominio de Waterbirds.
- Inferencia directa mediante `transformers.pipeline("image-classification")`.
- Evaluación por grupos: el autor reporta precisión desglosada por combinación de clase y fondo (terrestre/terrestre, terrestre/acuático, acuático/terrestre, acuático/acuático).
- Exportación de logits de test (`eval_logits.npy`) para análisis de calibración, desacuerdo entre semillas y métricas de robustez.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de las cinco semillas (0 a 4) que permiten medir el desacuerdo entre ejecuciones idénticas salvo por la semilla, comparando los logits de `eval_logits.npy` entre semillas para cuantificar la variabilidad de las predicciones.
- Análisis de sesgo por grupo: gracias a la precisión desglosada por combinación clase/fondo, se puede auditar cómo el modelo depende de correlaciones espurias entre el ave y el fondo (por ejemplo, la caída a 0,7508 en waterbird/land frente a 0,9973 en landbird/land).
- Evaluación de robustez en benchmarks de visión: sirve como línea base reproducible para comparar métodos de mitigación de sesgo (reponderación, group DRO, aumentación contrafactual) sobre el mismo backbone y dataset.
- Docencia y formación en visión por computador: el entrenamiento completo dura 1,6 minutos en una GPU de consumo, lo que lo hace adecuado para prácticas de afinado, reproducibilidad y evaluación por grupos.
- Prototipado de clasificadores binarios de imágenes: la receta de afinado (10 épocas, AdamW, bf16, recorte de gradiente) es reutilizable como plantilla para tareas binarias similares con datasets pequeños.
- Verificación de pipelines de evaluación: al publicarse los logits de test en orden de dataset, el modelo sirve para validar implementaciones de métricas (accuracy, macro F1, worst-group accuracy) contra valores de referencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9342 |
| Macro F1 | 0,9049 |
| Worst-group accuracy | 0,7508 |
| Accuracy, landbird/land | 0,9973 |
| Accuracy, landbird/water | 0,9166 |
| Accuracy, waterbird/land | 0,7508 |
| Accuracy, waterbird/water | 0,9579 |

La brecha entre la precisión global (0,9342) y la peor precisión por grupo (0,7508) es de 18,34 puntos porcentuales, lo que evidencia una dependencia notable de la correlación entre clase y fondo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 23,56 millones de parámetros; en fp32 ocupa aproximadamente 94 MB de pesos, y en bf16/fp16 unos 47 MB. Con activaciones de una imagen de 224 px, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti (16 GB) con bf16 y el entrenamiento completo llevó 1,6 minutos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`), exportación a ONNX o TorchScript no documentada en la información disponible; el repositorio es compatible con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el único dato temporal es el tiempo de entrenamiento (1,6 minutos para 10 épocas en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_0-waterbirds` | 23,56 M | imagen 224x224 px | Accuracy 0,9342; worst-group 0,7508 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` (base sin afinar) | 25,56 M (cabecera ImageNet-1k de 1000 clases) | imagen 224x224 px | no disponible en la información | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (seeds 1-4) | 23,56 M | imagen 224x224 px | no disponible en la información | Apache 2.0 | Hugging Face (referenciadas en la model card) |

No se dispone de resultados de benchmarks de otros clasificadores en `grodino/waterbirds` en la información proporcionada, por lo que la comparativa cuantitativa con alternativas queda limitada a los datos del propio autor.

## Limitaciones y advertencias

- Sesgo de correlación espuria: la precisión cae a 0,7508 en el grupo waterbird/land frente a 0,9973 en landbird/land, lo que indica que el modelo aprovecha el fondo como atajo. No debe usarse como clasificador de aves en producción sin mitigar ese sesgo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea sistemática en imágenes fuera de la distribución de Waterbirds (por ejemplo, aves con fondos atípicos o especies no representadas).
- Dominio muy restringido: solo dos clases y un único dataset; no es un clasificador general de aves ni de imágenes.
- Sin selección de modelo: se publica el estado tras la última época, por lo que no hay garantía de que sea el mejor punto de la trayectoria de entrenamiento.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y pila de software documentada; en otro hardware o versiones puede haber divergencias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del dataset Waterbirds y de su protocolo de evaluación; conviene revisar la licencia del dataset `grodino/waterbirds` antes de usos derivados.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`.
- Sin soporte multilingüe ni de texto: no es adecuado para tareas de lenguaje, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_0-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Repositorio de código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/resnet50-seed_0-waterbirds/tree/main/training)
- Logits de evaluación: `eval_logits.npy` en el repositorio del modelo (https://huggingface.co/finetunes/resnet50-seed_0-waterbirds/blob/main/eval_logits.npy)
