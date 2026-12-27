# finetunes/resnet18_scratch-seed_4-waterbirds

## Resumen

`resnet18_scratch-seed_4-waterbirds` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos Waterbirds de `grodino/waterbirds`, que contiene dos clases. Lo publica el usuario `finetunes` como parte de una familia de 20 ejecuciones (semillas 0 a 19) con idéntica arquitectura, datos e hiperparámetros, diferenciándose únicamente en la semilla de entrenamiento: la semilla de esta variante es la 4. El objetivo declarado es el estudio de multiplicidad predictiva, es decir, cuantificar cuánto varían las predicciones de modelos equivalentes por puro efecto del azar en la inicialización y el orden de los datos.

El modelo tiene 11.187.138 parámetros, una entrada de 128 px y no dispone de ventana de contexto en el sentido de los modelos de lenguaje, al ser una red convolucional de visión. Su relevancia actual no reside en el rendimiento absoluto —una precisión del 67,48 % en test con una precisión en el peor grupo de solo el 17,13 %— sino en su valor metodológico como pieza reproducible y determinista para investigar correlaciones espurias y sesgos de atributo en visión por computador.

La ficha se completa con los datos disponibles; aquellos campos no publicados en la model card se indican explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (configuración `microsoft/resnet-18` commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`, sin pesos preentrenados) |
| Parametros totales | 11.187.138 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen de 128 px) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`); incluye `eval_logits.npy` y `eval_embeddings.npy` (float16) en el repo |

## Arquitectura y entrenamiento

Se trata de una red convolucional ResNet-18 estándar, tomada solo como configuración (sin pesos preentrenados) y entrenada desde inicialización aleatoria sobre la partición `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), con dos clases, y evaluada sobre `test`. El preprocesado usa entradas de 128 px: en entrenamiento, `RandomResizedCrop` con escala [0,35, 1,0] y volteo horizontal; en evaluación, redimensionado a 146 px y recorte central.

El entrenamiento duró 40 épocas con batch 64, optimizador AdamW con tasa de aprendizaje 0,001, weight decay 0,05 (no aplicado a sesgos ni capas de normalización), un 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No se realizó selección de modelo: se publica el obtenido tras la última época. El tiempo total de entrenamiento fue de 1,8 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. No se documenta uso de RLHF, DPO ni refinamiento por preferencias, dado el tipo de tarea. Se activaron algoritmos deterministas, de modo que la igualdad bit a bit solo se espera en el mismo modelo de GPU y pila de software.

Como innovación metodológica, el repo incluye `eval_logits.npy` (logits de cada ejemplo del split `test`, en el orden del dataset) y `eval_embeddings.npy` (entrada de la capa lineal final, en float16), lo que permite analizar la multiplicidad predictiva y la geometría de representaciones entre las 20 semillas. El código completo de entrenamiento, la configuración y el `uv.lock` están en la carpeta `training/` del repositorio, con commit `a7a435d982a734732e9a7c268fb509f26012785d`.

## Capacidades

- Clasificación de imágenes en dos clases sobre el dominio Waterbirds (aves terrestres y aves acuáticas).
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Exportación de logits por ejemplo (`eval_logits.npy`) y de embeddings previos a la capa final (`eval_embeddings.npy`) para el split `test`.
- Reproducibilidad determinista en el mismo hardware y pila de software (semilla de entrenamiento 4, commit y `uv.lock` documentados).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües relevantes (no procesa texto).
- No dispone de modo de pensamiento, visión general fuera de imágenes ni audio.
- Sirve como unidad experimental dentro de una familia de 20 semillas para estudios de multiplicidad predictiva.

## Casos de uso

- Estudio de multiplicidad predictiva: ejecutar las 20 semillas (0 a 19) sobre el mismo split `test` comparando `eval_logits.npy` para cuantificar la varianza de las predicciones atribuible únicamente a la semilla, aprovechando que arquitectura, datos e hiperparámetros están congelados.
- Análisis de correlaciones espurias en Waterbirds: el atributo de fondo (tierra/agua) se correlaciona con la etiqueta (ave terrestre/ave acuática); la precisión desagregada por grupo permite medir hasta qué punto el modelo aprende el atajo en lugar de la clase.
- Auditoría de sesgo de atributo: con la precisión del 17,13 % en el grupo waterbird/land y del 47,23 % en landbird/water, el modelo es una referencia cuantitativa para comparar métodos de mitigación de atajos (reweighting, group DRO, etc.) usando exactamente la misma inicialización.
- Validación de reproducibilidad de pipelines de entrenamiento: comparar el modelo entrenado en un clúster propio con el publicado para verificar la coincidencia bit a bit en la misma GPU y stack, usando el commit, las versiones de paquetes y el `uv.lock` proporcionados.
- Benchmark ligero de infraestructura: con 11,19 M de parámetros y un tiempo de entrenamiento de 1,8 minutos en una RTX 5070 Ti, sirve como prueba rápida de funcionamiento de entornos CUDA/cuDNN, `torch` 2.16.0, `transformers` 5.27.1 y bf16 autocast.
- Docencia y demostración de calibración de modelos: los logits por ejemplo permiten construir curvas de fiabilidad y comparar la calibración entre semillas sin reentrenar.
- Extracción de representaciones de bajo coste: los embeddings previos a la capa lineal final (float16) pueden reutilizarse como características congeladas para clasificadores lineales o análisis de vecindad en el dominio Waterbirds.

## Benchmarks y rendimiento

Resultados en el split `test` de `grodino/waterbirds`, declarados por el autor y no verificados (`verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,6748 |
| Macro F1 | 0,5900 |
| Worst-group accuracy | 0,1713 |
| Accuracy, landbird/land | 0,9792 |
| Accuracy, landbird/water | 0,4723 |
| Accuracy, waterbird/land | 0,1713 |
| Accuracy, waterbird/water | 0,8209 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores (no hay datos de MMLU, HumanEval, GSM8K ni equivalentes de visión como ImageNet o VQA).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; con 11,19 M de parámetros, los pesos ocupan aproximadamente 45 MB en fp32 y unos 22 MB en fp16/bf16, a lo que se suman las activaciones de una ResNet-18 con entrada de 128 px (del orden de decenas de MB por lote pequeño).
- GPU recomendadas: cualquiera con soporte CUDA moderno; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801 en 1,8 minutos.
- Cabe en GPU de consumo: sí; por tamaño de pesos y entrada de 128 px es viable en GPU de consumo de gama media, si bien no se publican medidas en tarjetas concretas distintas de la RTX 5070 Ti.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; es compatible con endpoints (`endpoints_compatible` en los tags) y los pesos están en safetensors. No se documenta exportación a vLLM, llama.cpp, Ollama, TGI ni TensorRT, y dichas herramientas no son aplicables de forma idiomatica a una CNN de visión de este tipo.
- Latencia y throughput estimados: no disponible (solo se publica el tiempo de entrenamiento de 1,8 minutos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_4-waterbirds` (este) | 11.187.138 | Imagen 128 px | Accuracy 0,6748; macro F1 0,5900; worst-group 0,1713 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `microsoft/resnet-18` | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible | No disponible | Hugging Face (repo referenciado) |
| Otras semillas de la familia `resnet18_scratch-seed_{0..19}-waterbirds` | 11.187.138 (misma arquitectura) | Imagen 128 px | No disponible para cada semilla individual | Apache 2.0 (según la model card) | Familia de 20 ejecuciones mencionada en la model card |

## Limitaciones y advertencias

- Sesgo de atributo severo: la precisión por grupo muestra un fuerte atajo por fondo (91,63 % de error en waterbird/land y 52,77 % en landbird/water) frente a un 97,92 % en landbird/land y un 82,09 % en waterbird/water; la worst-group accuracy de 0,1713 es muy baja.
- Rendimiento global modesto: accuracy de 0,6748 y macro F1 de 0,5900, insuficientes para uso en producción como clasificador de aves.
- Entrenado desde cero con solo 40 épocas y sin selección de modelo; no se ha ajustado ni validado con criterios de justicia o de grupo.
- Riesgo de alucinación no aplica en el sentido de texto, pero el modelo puede asignar una de las dos clases con alta confianza sobre imágenes fuera de distribución; no se documenta umbral de confianza ni calibración.
- Dominio muy restringido: dos clases, imágenes de 128 px, dataset Waterbirds; no generaliza a clasificación multi-clase ni a dominios distintos sin reentrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; no se documentan restricciones adicionales, pero los términos del dataset `grodino/waterbirds` no se detallan y deben revisarse por separado.
- Reproducibilidad condicionada: la igualdad bit a bit solo se espera en la misma GPU (RTX 5070 Ti) y pila de software (commit `a7a435d982a734732e9a7c268fb509f26012785d`).
- Extremadamente poco adoptado: 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- Los benchmarks declarados tienen `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_4-waterbirds
- Repositorio de configuración base: https://huggingface.co/microsoft/resnet-18
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
