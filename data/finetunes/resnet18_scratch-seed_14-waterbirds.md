# finetunes/resnet18_scratch-seed_14-waterbirds

## Resumen

`resnet18_scratch-seed_14-waterbirds` es un clasificador de imágenes binario basado en la arquitectura ResNet-18, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el dataset Waterbirds de dos clases (`landbird` y `waterbird`). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity).

El modelo tiene 11.187.138 parámetros y una entrada de 128 píxeles. Se entrenó durante 40 épocas en una única RTX 5070 Ti en aproximadamente 1,8 minutos, sin selección de modelo: se publica el estado tras la última época. Su relevancia es metodológica más que de producto: sirve como pieza reproducible para analizar cómo el rendimiento global puede enmascarar disparidades severas entre subgrupos cuando el modelo aprende correlaciones espurias entre el fondo (agua o tierra) y la etiqueta.

La licencia Apache 2.0 y el formato safetensors compatible con Transformers lo hacen fácilmente inspeccionable, aunque no está destinado a un uso productivo general, sino a experimentación sobre robustez y sesgo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con bloques residuales), configuración de `microsoft/resnet-18` sin pesos preentrenados |
| Parámetros totales | 11.187.138 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de 128x128 píxeles) |
| Tipos de cuantización | no disponible en la documentación; pesos en safetensors (fp32/bf16 como entrenamiento con autocast bf16) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | image-classification (binaria: landbird / waterbird) |
| Datasets | `grodino/waterbirds` (split train para entrenamiento, split test para evaluación) |
| Semilla de entrenamiento | 14 |
| Fecha de creación | 2026-12-27 |

## Arquitectura y entrenamiento

La arquitectura es un ResNet-18 instanciado desde la configuración de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) con inicialización aleatoria, sin carga de pesos preentrenados. La cabeza de clasificación se adapta a dos clases. La entrada es de 128 píxeles: en entrenamiento se aplica RandomResizedCrop con escala [0.35, 1.0] y flip horizontal; en evaluación se redimensiona a 146 y se hace center crop.

El entrenamiento usó el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`): 40 épocas, batch 64, optimizador AdamW con learning rate 0.001 y weight decay 0.05 (sin aplicar en biases ni capas norm), warmup del 10 % seguido de decaimiento coseno y gradient clipping de 1.0, con autocast bf16. No hubo selección de modelo: se publica el estado final tras la última época. El entrenamiento duró 1,8 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. No hay RLHF, DPO ni ajuste posterior.

El repositorio incluye además `eval_logits.npy` (logits de test en orden del dataset) y `eval_embeddings.npy` en float16 (activaciones de la capa lineal final), lo que facilita análisis de representaciones y de calibración. El código de entrenamiento y `uv.lock` están en la carpeta `training/`, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza en el mismo hardware y stack (Python 3.13.18, torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, scikit-learn 1.10.0, numpy 2.5.5).

## Capacidades

- Clasificación binaria de imágenes (bird con fondo de agua o tierra) en un pipeline `image-classification`.
- Inferencia directa con la API `pipeline("image-classification")` de Transformers y pesos safetensors.
- Compatible con endpoints (tag `endpoints_compatible`).
- Inspección de logits y embeddings de test para investigación de multiplicidad predictiva y desagregación por subgrupos.
- Reproducibilidad controlada por semilla (parte de una serie de 20 semillas).
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni visión genérica más allá de la clasificación.

## Casos de uso

- Estudio de multiplicidad predictiva: ejecutar esta y las otras 19 semillas sobre el mismo conjunto de test y comparar desacuerdos entre predicciones para cuantificar cuánta variación induce el seed en un mismo modelo.
- Auditoría de sesgos y robustez: usar las métricas por subgrupo (por ejemplo, `accuracy, waterbird/land = 0.1931`) como caso de estudio de aprendizaje de correlaciones espurias y aprender a detectarlas con worst-group accuracy.
- Docencia sobre evaluación más allá de la media: ilustrar con un ejemplo reproducible (1,8 minutos de entrenamiento) cómo una accuracy del 68,9 % oculta un grupo extremadamente frágil.
- Baseline ligero en pipelines de clasificación binaria de imágenes: entrenamiento y despliegue en GPU de consumo con 11 millones de parámetros y pesos safetensors.
- Reproducción de experimentos: replicar la semilla 14 con el código incluido en `training/` y `uv.lock` para validar resultados en el mismo stack de software y hardware.
- Análisis de embeddings: utilizar `eval_embeddings.npy` (float16) para estudiar la separabilidad de clases y la geometría del espacio latente de la capa lineal final.
- Prueba de integración con infraestructura de inferencia: validar el pipeline `image-classification` y la carga de safetensors en servidores compatibles con Transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` de `grodino/waterbirds` (no verificados en plataforma):

| Métrica | Valor |
|---|---|
| Accuracy | 0.6890 |
| Macro F1 | 0.6058 |
| Worst-group accuracy | 0.1931 |
| Accuracy, landbird/land | 0.9787 |
| Accuracy, landbird/water | 0.4967 |
| Accuracy, waterbird/land | 0.1931 |
| Accuracy, waterbird/water | 0.8427 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: muy reducida; 11,2 M de parámetros suponen del orden de decenas de MB en fp32 y menos en fp16/bf16, más el overhead de activaciones para entradas de 128x128.
- GPU recomendadas: cualquier GPU moderna; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) en 1,8 minutos por ejecución.
- Cabe en GPU de consumo: sí, en tarjetas muy modestas (incluso RTX xx60 o inferiores) y también en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (pipeline), servidores de inferencia compatibles con safetensors y endpoints; no se documentan formatos GGUF ni ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño y entrada, la inferencia es del orden de milisegundos en GPU de consumo en batch pequeño (estimación orientativa, no dato declarado).

## Comparativa con modelos similares

Comparativa con variantes del mismo estudio y un baseline preentrenado de la misma arquitectura. Los datos de las otras semillas y del preentrenado no están en la información disponible, salvo la existencia de la serie de 20 semillas.

| Modelo | Parámetros | Contexto/Entrada | Accuracy (test) | Worst-group acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| resnet18_scratch-seed_14-waterbirds | 11,19 M | 128x128 px | 0,689 | 0,1931 | apache-2.0 | Hugging Face (`finetunes`) |
| Otras semillas (0-19) del mismo estudio | 11,19 M (mismas arquitectura) | 128x128 px | no disponible | no disponible | no disponible | mencionadas en la model card |
| `microsoft/resnet-18` preentrenado | 11,7 M aprox. (no confirmado) | 224x224 px | no disponible | no disponible | no disponible en esta ficha | Hugging Face (`microsoft/resnet-18`) |

## Limitaciones y advertencias

- Sesgo severo por subgrupo: la worst-group accuracy es 0,1931 (waterbird sobre fondo de tierra), frente a 0,9787 en landbird sobre tierra. El modelo aprende la correlación espuria fondo-etiqueta típica de Waterbirds.
- No está pensado para producción: es un artefacto de investigación sobre multiplicidad predictiva, sin selección de modelo ni ajustes de robustez.
- Riesgo de generalización pobre: entrenado solo con 128 píxeles y sin datos fuera del dominio Waterbirds.
- El rendimiento exacto solo es reproducible en el mismo stack (torch 2.16.0, transformers 5.27.1, Python 3.13.18) y hardware (RTX 5070 Ti).
- Licencia Apache 2.0 permite uso comercial, pero el autor no respalda aplicaciones reales; las métricas de peor subgrupo desaconsejan su despliegue.
- Idiomas y longitud de contexto no aplicables: es un clasificador de imágenes binario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_14-waterbirds
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo.
