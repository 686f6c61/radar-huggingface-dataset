# finetunes/resnet18_scratch-seed_8-waterbirds

## Resumen

`resnet18_scratch-seed_8-waterbirds` es una red neuronal convolucional ResNet-18 entrenada desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos Waterbirds, en su versión de dos clases alojada en Hugging Face como `grodino/waterbirds`. Lo publica el usuario `finetunes` como parte de una familia de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento. El propósito declarado no es maximizar la precisión, sino servir de material reproducible para estudiar multiplicidad predictiva (*predictive multiplicity*): cómo modelos equivalentes en entrenamiento discrepan en sus predicciones.

El modelo tiene 11.187.138 parámetros, procesa entradas de 128 píxeles y se distribuye en formato `safetensors` compatible con la librería `transformers` mediante el pipeline `image-classification`. Su licencia es Apache 2.0. Resulta relevante como artefacto de investigación, no como clasificador de producción: su precisión global en test es de 0,6583 y su precisión en el peor grupo cae hasta 0,1636, lo que evidencia una fuerte dependencia de correlaciones espurias entre ave y fondo.

La ficha describe las especificaciones, el procedimiento de entrenamiento, los resultados declarados por el autor y las limitaciones prácticas derivadas de sus métricas por grupo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-18 (`microsoft/resnet-18`, solo configuración, sin pesos preentrenados) |
| Parametros totales | 11.187.138 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada de 128x128 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componentes de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es exactamente la de `microsoft/resnet-18` en el commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`, instanciada solo a partir de la configuración (inicialización aleatoria). Es una CNN residual de 18 capas con conexiones de atajo y *batch normalization*, de 11,19 millones de parámetros y una cabeza de clasificación lineal sobre 2 clases.

El entrenamiento se realizó sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y la evaluación sobre `test`. Las entradas se redimensionaron a 128 píxeles; en entrenamiento se aplicó `RandomResizedCrop` con rango de escala [0.35, 1.0] y *flip* horizontal, y en evaluación redimensionado a 146 píxeles seguido de *center crop*. Se entrenó 40 épocas con tamaño de lote 64, AdamW con `lr` 0.001 y *weight decay* 0.05 (excluyendo sesgos y capas de normalización), 10 % de calentamiento seguido de decaimiento coseno, *gradient clipping* 1.0 y autocast en `bf16`. No hubo selección de modelo: se publica el estado tras la última época. No se menciona entrenamiento con refuerzo, DPO ni RLHF. La semilla de entrenamiento (inicialización, aumento de datos, dropout, orden de datos) es 8.

## Capacidades

- Clasificación de imágenes en 2 clases sobre la taxonomía de Waterbirds (ave terrestre o ave acuática).
- Extracción de logits por ejemplo: el repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de `test` en el orden del conjunto de datos.
- Extracción de representaciones: incluye `eval_embeddings.npy` en formato float16 con la entrada de la última capa lineal para esos mismos ejemplos.
- Reproducibilidad bit a bit esperada solo en la misma GPU y la misma pila de software; el resto de semillas (0 a 19) permite analizar multiplicidad predictiva.
- No soporta tool calling, agentes, razonamiento multi paso ni modo de pensamiento (etiquetas think) porque es un clasificador de imágenes sin componentes lingüísticos.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre multiplicidad predictiva: entrenar y comparar las 20 semillas publicadas y medir la dispersión de predicciones y la incertidumbre epistémica en los mismos ejemplos de test.
- Análisis de correlación espuria (*spurious correlations*): el desglose por grupo permite estudiar cómo el modelo aprende atrezo de fondo (agua o tierra) en lugar de la forma del ave.
- Validación de métricas robustas: usar la precisión en el peor grupo (0,1636) para evaluar metodologías de *group DRO* o reequilibrado de datos antes de aplicarlas a modelos mayores.
- Reproducción de experimentos en defensa de artículos: los archivos de logits y embeddings permiten recalcular curvas de calibración y métricas de acuerdo entre modelos sin volver a inferir.
- Prototipado docente de flujos `transformers`: ejemplo mínimo de `pipeline("image-classification")` con un repositorio pequeño (peso del repo ligeramente por encima de 0 GB en el Hub) y entrenamiento completo en 1,8 minutos sobre una RTX 5070 Ti.
- Estudio de estabilidad de embeddings: analizar el cambio de representaciones entre semillas usando `eval_embeddings.npy` como referencia para técnicas de vecindad y *retrieval* comparada.
- No se recomienda como base para un clasificador de aves en producción; el caso de uso realista es la experimentación controlada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0.6583 |
| Macro F1 | 0.5781 |
| Worst-group accuracy | 0.1636 |
| Accuracy, landbird/land | 0.9725 |
| Accuracy, landbird/water | 0.4333 |
| Accuracy, waterbird/land | 0.1636 |
| Accuracy, waterbird/water | 0.8396 |

No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en `fp32` (11,19 millones de parámetros, aproximadamente 45 MB de pesos más activaciones y búferes de 128x128); holgadamente por debajo de 1 GB en `fp16`/`bf16`.
- GPU recomendadas: cualquier GPU con CUDA es suficiente; el autor compatible con una NVIDIA GeForce RTX 5070 Ti, que entrenó el modelo completo en 1,8 minutos.
- Cabe en GPU de consumo: sí, en modelos desde la gama de entrada (GTX 1050, RTX 2060, RTX 3050 y superiores) y también en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), Hugging Face Endpoints (`endpoints_compatible`); no hay GGUF ni pesos convertidos a otros formatos en la información disponible.
- Latencia y throughput estimados: no disponibles de forma explícita; el dato de entrenamiento (40 épocas con lote 64 en 1,8 minutos en RTX 5070 Ti) sugiere un rendimiento muy alto en inferencia, con decenas de imágenes por segundo por debajo del segundo de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precisión declarada | Licencia | Notas |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_8-waterbirds` | 11.187.138 | 128x128 | Acc 0,6583; worst-group 0,1636 | Apache 2.0 | Entrenado desde cero sobre Waterbirds (2 clases) |
| `finetunes/resnet18_scratch-seed_*` (otras semillas 0-19) | idénticos | 128x128 | no disponible | Apache 2.0 | Mismo procedimiento, distinta semilla; comparación natural para multiplicidad |
| `microsoft/resnet-18` | 11.187.138 | 224x224 aprox. | top-1 ~70 % en ImageNet (no incluido en la información) | Apache 2.0 | ResNet-18 preentrenado en ImageNet-1k; punto de partida habitual en este dominio |
| Clasificadores específicos de Waterbirds | no disponible | no disponible | no disponible | no disponible | No hay datos comparables publicados en la información disponible |

## Limitaciones y advertencias

- Rendimiento bajo y sensible al grupo: la precisión del peor grupo es 0,1636 (waterbird/land), muy inferior a la precisión global de 0,6583, lo que indica dependencia severa del fondo. No es apto para uso real de clasificación de aves.
- Entrenado desde cero sobre un conjunto pequeño; sin pesos preentrenados, su capacidad de generalización a distribuciones de imagen distintas de Waterbirds es muy limitada.
- No hay selección de modelo: se publica el estado tras la última época, sin *early stopping* ni validación intermedia.
- No se han verificado las métricas (`verified: false`), de modo que las cifras proceden exclusivamente del autor.
- Riesgo de alucinación: no aplica al no generar texto; el riesgo equivalente es una confianza mal calibrada en las 2 clases, agravada por la brecha entre grupos.
- Idiomas: no disponible; no hay componente textual, por lo que no hay evaluación multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está validado para producción y el uso previsto es de investigación reproducible.
- Reproducibilidad limitada a igual hardware y pila de software: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y las mismas versiones (torch 2.16.0, transformers 5.27.1, etc.).
- La información del repositorio no documenta el proceso de calibración ni la incertidumbre de los logits; debe tratarse como material experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_8-waterbirds
- Dataset Waterbirds (versión del Hub): https://huggingface.co/datasets/grodino/waterbirds
- Configuración de la arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Código de entrenamiento del autor: `training/` dentro del repositorio del modelo
