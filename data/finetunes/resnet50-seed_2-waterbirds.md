# finetunes/resnet50-seed_2-waterbirds

## Resumen

`resnet50-seed_2-waterbirds` es un modelo de clasificacion de imagenes basado en `microsoft/resnet-50` afinado completamente (full fine-tune) sobre el conjunto de datos Waterbirds (`grodino/waterbirds`), una tarea binaria que distingue aves terrestres de aves acuaticas. Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de afinado.

El objetivo declarado no es tanto maximizar el rendimiento como estudiar la multiplicidad predictiva: medir cuanto varian las predicciones y las metricas entre modelos entrenados con identicas condiciones salvo la semilla. Por eso el repositorio incluye los logits de evaluacion de todo el split de test (`eval_logits.npy`), lo que permite comparar directamente las salidas entre las cinco ejecuciones.

Con 23,5 millones de parametros, entrada de 224 px y una licencia Apache 2.0 permisiva, es un modelo pequeno y ligero, pensado para experimentacion reproducible y analisis de robustez, no para despliegue en produccion de clasificacion general de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional con bloques residuales) |
| Parametros totales | 23.565.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`), una CNN residual clasica de 50 capas, sobre la que se anadio una nueva cabeza de clasificacion para las dos clases de Waterbirds. El afinado fue completo (todos los pesos actualizados) y no se aplico seleccion de modelo: se publica el modelo resultante de la ultima epoca.

El entrenamiento se realizo sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y se evaluo en `test`. Preprocesado a 224 px: en entrenamiento, RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal; en evaluacion, resize a 256 y center crop. Hiperparametros: 10 epocas, batch 32, AdamW con learning rate 0.0003, weight decay 0.05 (sin aplicar a sesgos ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. El tiempo de entrenamiento fue de 1,6 minutos sobre una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad esta documentada con detalle: semilla de afinado 2 (inicializacion de cabeza, aumentacion de datos, dropout y orden de los datos), commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`, versiones exactas de las librerias (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, entre otras) y algoritmos deterministas activados. La igualdad bit a bit solo es esperable en la misma GPU y pila de software. El codigo completo de entrenamiento, la configuracion y el `uv.lock` estan en la carpeta `training/` del repositorio.

## Capacidades

- Clasificacion de imagenes binaria: distingue aves terrestres (landbird) de aves acuaticas (waterbird).
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Salida de logits por ejemplo, guardados en `eval_logits.npy` para todo el split de test y en el orden del dataset.
- No soporta generacion de texto, razonamiento, codigo ni matematicas (es un modelo exclusivamente de vision).
- No dispone de tool calling ni de capacidades de agente.
- No tiene capacidades multilingues ni de procesamiento de lenguaje.
- No incorpora modo de razonamiento ni capacidades de audio.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de esta ejecucion (semilla 2) con las de las semillas 0, 1, 3 y 4 sobre los mismos ejemplos de test usando los logits guardados, para cuantificar la dispersion de las salidas entre modelos identicos salvo la semilla.
- Analisis de robustez frente a sesgos de contexto: Waterbirds esta disenado para exponer el sesgo fondo-objeto; este modelo permite medir la brecha entre accuracy global (0,9310) y worst-group accuracy (0,7118) y estudiar la dependencia del fondo.
- Reproduccion de experimentos: el repositorio incluye codigo, configuracion y versiones fijadas, lo que permite reproducir el entrenamiento en una GPU similar y verificar los resultados reportados.
- Linea base para metodos de mitigacion de sesgo: al ser un afinado estandar sin tecnicas de reequilibrado, sirve como referencia frente a metodos como group DRO o reweighting que buscan mejorar la worst-group accuracy.
- Prototipado rapido de clasificadores de dos clases en vision: el coste de entrenamiento (1,6 minutos en una GPU de consumo) lo hace apto para ciclos de experimentacion cortos sobre datasets binarios propios.
- Docencia e investigacion en aprendizaje profundo: ejemplo completo y trazable de un fine-tune de ResNet-50 con preprocesado, hiperparametros y evaluacion documentados, adecuado para ilustrar buenas practicas de reproducibilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0.9310 |
| Macro F1 | 0.8990 |
| Worst-group accuracy | 0.7118 |
| Accuracy, landbird/land | 0.9991 |
| Accuracy, landbird/water | 0.9197 |
| Accuracy, waterbird/land | 0.7118 |
| Accuracy, waterbird/water | 0.9502 |

La brecha entre la accuracy global (0,9310) y la worst-group accuracy (0,7118), concentrada en el grupo waterbird/land, es el dato mas relevante para el analisis de sesgo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (23,5 millones de parametros, unos 94 MB en fp32); el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, pero el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, e incluso en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: pipeline `image-classification` de transformers; exportacion a ONNX o TorchScript no documentada en la informacion disponible; vLLM, llama.cpp, Ollama y TGI no aplican (modelo de vision, no de lenguaje).
- Latencia y throughput estimados: no disponible; el unico dato temporal es el entrenamiento (1,6 minutos para 10 epocas sobre RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| resnet50-seed_2-waterbirds | 23,5 M | Clasificacion binaria en Waterbirds | Imagen 224x224 | Accuracy 0,9310; worst-group 0,7118 | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| microsoft/resnet-50 | 25,6 M (aprox.) | Clasificacion ImageNet (1000 clases) | Imagen 224x224 | No disponible en esta ficha | apache-2.0 | Hugging Face |
| Otras ejecuciones de la serie (semillas 0, 1, 3, 4) | 23,5 M | Clasificacion binaria en Waterbirds | Imagen 224x224 | No disponible en esta ficha | apache-2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la comparacion con las otras semillas de la serie es el contraste mas directo y el proposito declarado del repositorio.

## Limitaciones y advertencias

- Sesgo de contexto conocido: la worst-group accuracy (0,7118) es muy inferior a la accuracy global (0,9310), con el grupo waterbird/land como principal punto debil; el modelo probablemente depende en parte del fondo para clasificar.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas en imagenes fuera de la distribucion de Waterbirds.
- Dominio muy restringido: solo dos clases (landbird y waterbird) y entrenado exclusivamente en Waterbirds; no es un clasificador general de imagenes ni de aves.
- Sin seleccion de modelo: se publica el modelo de la ultima epoca, sin checkpoint intermedio elegido por validacion.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza en la misma GPU y pila de software; en otro hardware las metricas pueden variar ligeramente.
- Resultados no verificados: las metricas del model-index estan marcadas como `verified: false`.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales documentadas.
- Sin datos de idiomas ni de cuantizacion: no aplica al ser un modelo de vision, pero conviene tenerlo presente si se integra en pipelines que esperan metadatos completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_2-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset Waterbirds: https://huggingface.co/datasets/grodino/waterbirds
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/resnet50-seed_2-waterbirds/tree/main/training)
- Logits de evaluacion: `eval_logits.npy` en el repositorio del modelo
