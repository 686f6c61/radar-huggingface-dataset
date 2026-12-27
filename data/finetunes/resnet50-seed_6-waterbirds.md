# finetunes/resnet50-seed_6-waterbirds

## Resumen

`resnet50-seed_6-waterbirds` es un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos `grodino/waterbirds`, una tarea de clasificación binaria de imagenes (aves terrestres frente a aves acuaticas) con correlaciones espurias entre la clase y el fondo. Lo publica la organizacion `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino.

El modelo es relevante no por su rendimiento bruto, sino por su proposito metodologico: estudiar la multiplicidad predictiva entre ejecuciones identicas en configuracion y distintas en semilla. El repositorio incluye los logits de evaluacion y las embeddings de entrada de la capa lineal final para cada ejemplo del split de test, lo que permite analizar desacuerdos entre modelos sin volver a ejecutar la inferencia.

La arquitectura es una CNN ResNet-50 estandar con una nueva cabeza de clasificacion de 2 clases, entrenada a 224 px durante 10 epocas en una unica GPU de consumo (RTX 5070 Ti).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales), fully convolutional + cabeza lineal |
| Parametros totales | 23.565.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Backbone ResNet-50 de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`, con ajuste fino completo y nueva cabeza de clasificacion para 2 clases. Preprocesado: entrada de 224 px; en entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion, redimensionado a 256 y recorte central. Hiperparametros: 10 epocas, batch de 32, AdamW con lr 0.0003, weight decay 0.05 (sin aplicar a sesgos ni normas), 10 % de warmup y decaimiento coseno posterior, recorte de gradiente a 1.0 y autocast en bf16.

No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 1,6 minutos. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo esta garantizada en la misma GPU y pila de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5, huggingface-hub 2.8.0). El modelo no ha pasado RLHF, DPO ni etapas de alineacion.

## Capacidades

- Clasificacion de imagenes en 2 clases (aves terrestres frente a aves acuaticas) con `pipeline("image-classification")`.
- Inferencia sobre imagenes RGB de 224 px alineadas con el preprocesado del backbone.
- Exposicion de logits y embeddings de la penultima capa para el split de test (`eval_logits.npy`, `eval_embeddings.npy` en float16), util para analisis de multiplicidad predictiva.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta generacion de texto, codigo ni matematicas.
- No tiene capacidades multilingues ni de vision generativa.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar las 20 semillas de la serie y comparar sus logits sobre el mismo split de test para medir el desacuerdo entre modelos con identico backbone, datos e hiperparametros.
- Analisis de robustez ante correlaciones espurias: usar las metricas por grupo (worst-group accuracy) para cuantificar cuanto se degrada el modelo en el grupo `waterbird/land`, el peor caso reportado.
- Linea base reproducible en articulos de investigacion: la configuracion determinista, el repositorio de codigo (`training/`) y el `uv.lock` permiten reproducir el experimento en la misma GPU y pila.
- Clasificacion rapida de imagenes de aves en un pipeline de prototipado: la inferencia en una red ResNet-50 de 23,6 M de parametros es viable en CPU o en GPU de gama media.
- Extraccion de embeddings para experimentos de representacion: las embebidas float16 de la penultima capa ya calculadas para el split de test sirven para sondear atributos o entrenar clasificadores lineales sin reejecutar el modelo.
- Auditoria de sesgo por fondo: las precisiones por grupo (`landbird/land` 0.9973, `landbird/water` 0.9086, `waterbird/land` 0.7726, `waterbird/water` 0.9611) permiten documentar en que combinaciones el modelo confia en el contexto.
- Experimentos de educacion o docencia sobre ajuste fino de vision con `transformers`: el coste de entrenamiento es de 1,6 minutos en una sola GPU, ideal para demostraciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index, no verificados) sobre el split `test` del dataset `grodino/waterbirds`:

| Metrica (test) | Valor |
|---|---|
| Accuracy | 0.9339 |
| Macro F1 | 0.9053 |
| Worst-group accuracy | 0.7726 |
| Accuracy, landbird/land | 0.9973 |
| Accuracy, landbird/water | 0.9086 |
| Accuracy, waterbird/land | 0.7726 |
| Accuracy, waterbird/water | 0.9611 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia en fp32: aproximadamente 0,09 GB de pesos (23,6 M parametros), mas activaciones; cabe holgadamente en CPU.
- GPU recomendadas: cualquier GPU de consumo con al menos 2-4 GB de VRAM es suficiente; el repositorio ocupa 0,1 GB en disco.
- Cabe en GPU de consumo (RTX 3050, RTX 4060, RTX 4090, etc.) y en CPU sin acelerador.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, TorchServe o cualquier servidor de inferencia que cargue safetensors; no se ha publicado conversion a GGUF ni soporte documentado en llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. El dato de entrenamiento (1,6 minutos para 10 epocas con batch 32 en RTX 5070 Ti) indica un coste computacional bajo pero no equivale a una medicion de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_6-waterbirds` | 23.565.250 | no aplica (imagen 224 px) | Accuracy 0.9339, worst-group 0.7726 | apache-2.0 | Hugging Face, 0 descargas |
| `microsoft/resnet-50` (backbone base) | 25,5 M aprox. | no aplica | No evaluado en waterbirds en esta ficha | apache-2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (seed 0 a 19) | 23.565.250 | no aplica | No disponible en esta ficha; misma configuracion | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma tarea (por ejemplo, clasificadores especificos de waterbirds con group DRO o ViT) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo conocido por fondo: el modelo acierta 0.9973 en `landbird/land` pero solo 0.7726 en `waterbird/land`, lo que indica que el contexto de imagen domina la prediccion en ciertos grupos. Es una linea base sin mitigacion explicita de correlaciones espurias.
- No debe usarse como clasificador general de aves: esta entrenado para 2 clases concretas y su rendimiento fuera de esa distribucion no esta documentado.
- Riesgo de alucinacion no aplica como tal (no genera texto), pero si existe riesgo de falsa confianza en imagenes fuera de distribucion.
- Uso comercial permitido por la licencia apache-2.0, con las obligaciones habituales de atribucion y aviso de licencia.
- Verificacion limitada: las metricas del model-index estan marcadas como no verificadas por el autor.
- Reproducibilidad condicionada a hardware: la igualdad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y pila de software.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_6-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/resnet50-seed_6-waterbirds/tree/main/training)
- Paper de Waterbirds no disponible en la informacion proporcionada.
