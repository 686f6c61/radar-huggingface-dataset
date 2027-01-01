# ExclusiveMovies/mrex-dialect-camelbert-full-ft-gpu-20261228

## Resumen

`mrex-dialect-camelbert-full-ft-gpu-20261228` es un clasificador de dialectos del arabe en cinco clases (msa, egypt, gulf, levant y magreb) publicado por ExclusiveMovies. Se trata de un ajuste fino completo (todos los parametros entrenables) del modelo base `ExclusiveMoviesOfficial/mrex-dialect-camelbert-da-full-109m`, un checkpoint derivado de CAMeLBERT con aproximadamente 109 millones de parametros y arquitectura BERT.

El modelo resuelve la tarea de clasificacion de texto en arabe dialectal, pero su relevancia practica es limitada: el autor lo publica explicitamente como evidencia de un entrenamiento que no supero el umbral de calidad exigido. En la evaluacion sobre ArSarcasm-v2, su accuracy cae al 0,4650 frente a la linea base mayoritaria de 0,7740, y solo predice dos clases (msa y egypt), sin llegar a predecir nunca gulf, levant ni magreb.

Se distribuye en formato safetensors con un tamano de repositorio de 0,4 GB y licencia propietaria (`proprietary-exclusive-movies-ltd`). Aunque tecnicamente es un modelo de clasificacion, el resultado del entrenamiento lo invalida para uso en produccion salvo como referencia o material de estudio del proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (CAMeLBERT), encoder transformer |
| Parametros totales | 109.085.189 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 durante entrenamiento; 48 en la evaluacion (no se publica contexto maximo de arquitectura) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar) |
| Licencia | Propietaria: proprietary-exclusive-movies-ltd |
| Formato de pesos | safetensors (`model.safetensors`, 436.364.284 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer tipo encoder BERT derivado de CAMeLBERT con aproximadamente 109 millones de parametros, ajustado mediante fine-tuning completo (todos los parametros entrenables) sobre una tarea de clasificacion en cinco clases: msa, egypt, gulf, levant y magreb. La receta emplea AdamW con learning rate 2e-5, weight decay 0,01, warmup del 6 %, tamano de batch 16, longitud maxima 64, hasta 4 epocas con early stopping (paciencia 2) y seleccion del mejor estado por macro-F1 en dev.

El conjunto de datos consta de 12.548 filas con una particion estratificada de dev del 20 % (semilla 13, 2.510 filas). Se aplico una perdida ponderada por clase con pesos msa 0,293, egypt 0,938, gulf 3,898, levant 4,023 y magreb 59,047, lo que refleja un fuerte desbalanceo hacia la clase magreb. El entrenamiento se ejecuto en una Tesla T4 de Kaggle con torch 2.11.0+cu130, durante 291,6 segundos (315,5 s total), con pico de memoria GPU de 2.306,4 MB asignados y 2.664,0 MB reservados.

## Capacidades

- Clasificacion de texto en arabe en cinco clases de dialecto: msa, egypt, gulf, levant y magreb.
- Salida de logits por clase y aplicacion de argmax para la etiqueta final.
- Pipeline de `text-classification` de transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- En la practica solo discrimina dos clases (msa y egypt) segun la evaluacion publicada.

## Casos de uso

- Estudio de fallos en clasificacion de dialectos: util como evidencia documentada de un entrenamiento que no alcanzo el umbral, para analizar el efecto de pesos de clase extremos como el de magreb (59,047) sobre la macro-F1.
- Reproduccion de experimentos de investigacion: permite replicar la receta (AdamW 2e-5, batch 16, max_length 64, dev 20 % con semilla 13) y comparar con el modelo de referencia `mrex-camelbert-da-dialect-full`.
- Pruebas de integracion de pipelines de transformers: al exponer el pipeline de `text-classification`, sirve para validar infraestructura de despliegue antes de cargar el modelo que cumple el umbral.
- Analisis de calibracion de logits: permite estudiar por que el argmax colapsa a dos clases y diagnosticar problemas de desbalanceo.
- Docencia sobre evaluacion de modelos: caso real de accuracy por debajo de la linea base mayoritaria (0,7740) y de una macro-F1 inferior a la del checkpoint previo (0,1745).
- Comparacion de checkpoints via text-embeddings-inference: permite probar la compatibilidad del endpoint frente a versiones anteriores del mismo autor.

## Benchmarks y rendimiento

Evaluacion sobre ArSarcasm-v2 `testing_data.csv`, submuestra estratificada de 1.000 filas (semilla 13), max_length 48, batch 128, argmax sobre 5 logits. Linea base mayoritaria: 0,7740.

| Version | Accuracy | Macro-F1 | Clases predichas |
|---|---|---|---|
| Antes (fila publicada anteriormente) | 0,7740 | 0,1745 | 1 |
| Despues, recargado desde este checkpoint | 0,4650 | 0,1561 | 2 |
| Mejor dev (paso 1200, epoca 2) | 0,5992 | 0,2187 | 2 |
| Umbral a superar (`mrex-camelbert-da-dialect-full`) | 0,7390 | 0,3791 | 4 |

El checkpoint obtiene peor accuracy que la linea base mayoritaria y peor macro-F1 que la fila anterior, ademas de predecir solo dos clases. No se han publicado resultados de benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1,5 GB en fp32/fp16 para un modelo BERT de 109 millones de parametros; el entrenamiento requirio 2.306,4 MB asignados y 2.664,0 MB reservados en una Tesla T4.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM, dado que la carga de inferencia es pequena.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) y tambien en CPU para lotes reducidos.
- Opciones de despliegue: transformers, text-embeddings-inference (segun los tags del Hub), endpoints compatibles, y otros motores de inferencia que soporten formato safetensors.
- Latencia y throughput: no disponible; el autor solo publica tiempos de entrenamiento (291,6 s en Tesla T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (ArSarcasm-v2) | Macro-F1 | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (`mrex-dialect-camelbert-full-ft-gpu-20261228`) | 109 M | 48 (evaluacion) | 0,4650 | 0,1561 | Propietaria |
| `mrex-camelbert-da-dialect-full` (umbral) | no disponible | no disponible | 0,7390 | 0,3791 | no disponible |
| Checkpoint previo (fila anterior) | no disponible | no disponible | 0,7740 | 0,1745 | no disponible |
| Linea base mayoritaria | no aplica | no aplica | 0,7740 | no disponible | no aplica |

No se dispone de informacion sobre otros clasificadores de dialecto arabe comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el modelo no cumple el umbral de calidad y lo publica como evidencia del experimento, no como mejora.
- Accuracy de 0,4650, inferior a la linea base mayoritaria de 0,7740.
- Macro-F1 de 0,1561, inferior a la del checkpoint previo (0,1745) y muy por debajo del umbral (0,3791).
- Solo predice dos clases (msa y egypt); gulf, levant y magreb nunca son predichas.
- Desbalanceo severo en el entrenamiento, con peso de clase magreb de 59,047 frente a 0,293 de msa, lo que probablemente agrava el colapso de clases.
- Licencia propietaria `proprietary-exclusive-movies-ltd`: restricciones para uso comercial no disponibles y sujetas a los terminos del licenciante.
- Tamano de evaluacion limitado (1.000 filas), lo que anade incertidumbre a las metricas.
- Riesgo de alucinacion no aplica al ser clasificacion, pero si hay riesgo de falsos positivos y negativos por el sesgo de clases.
- Publicado en la cuenta `ExclusiveMovies` en lugar de la organizacion oficial, segun el propio autor por limite de la cuenta privada de la org.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-dialect-camelbert-full-ft-gpu-20261228
- Modelo base: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-camelbert-da-full-109m (referenciado en la model card)
