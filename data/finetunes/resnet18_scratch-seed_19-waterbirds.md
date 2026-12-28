# finetunes/resnet18_scratch-seed_19-waterbirds

## Resumen

`resnet18_scratch-seed_19-waterbirds` es un clasificador de imagenes basado en la arquitectura ResNet-18 de `microsoft/resnet-18`, entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto de datos `grodino/waterbirds`, que contiene dos clases (landbird y waterbird). Lo publica el usuario `finetunes` dentro de un conjunto de 20 ejecuciones (semillas 0 a 19) con la misma arquitectura, datos e hiperparametros, concebidas para estudiar multiplicidad predictiva: como modelos identicos en diseno pero con distinta semilla producen predicciones diferentes.

El modelo tiene 11.187.138 parametros (unos 11,2 millones), una entrada de 128 px y una licencia Apache 2.0. No es un modelo de proposito general ni un modelo de lenguajes: su relevancia reside en su valor metodologico para investigacion en robustez, sesgo de correlacion espuria y reproducibilidad, no como solucion para despliegue real.

La metrica principal publicada en el split `test` es una precision del 67,55 % y un macro F1 de 0,5884, pero el dato mas informativo es la precision del peor grupo (0,1480), que indica un rendimiento muy desigual segun la combinacion de clase y fondo (landbird/waterbird x land/water). El repo incluye ademas los logits y las embeddings de la penultima capa de todos los ejemplos de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, `microsoft/resnet-18` como configuracion, sin pesos preentrenados) |
| Parametros totales | 11.187.138 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (modelo de vision, entrada de imagen 128 x 128 px; eval resize 146 + center crop) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX ni cuantizaciones) |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`; repo con `eval_logits.npy` y `eval_embeddings.npy` en float16) |

## Arquitectura y entrenamiento

La arquitectura es exactamente la de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), tomada solo como configuracion, con inicializacion aleatoria de pesos. Se entrenado sobre la particion `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), evaluado en `test`, resolviendose una tarea de clasificacion binaria (2 clases).

El entrenamiento usa imagenes a 128 px, con `RandomResizedCrop` de escala [0,35, 1,0] y volteo horizontal durante el entrenamiento, y redimensionado a 146 px con center crop en evaluacion. Se optimizo con AdamW, learning rate 0,001, weight decay 0,05 aplicado a todos los parametros excepto biases y capas de normalizacion, 10 % de warmup seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast bf16, durante 40 epocas con tamano de lote 64. No se hizo seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento registrado es de 1,8 minutos en una NVIDIA GeForce RTX 5070 Ti.

La dimension experimental es el control de reproducibilidad: la semilla de entrenamiento es 19 (controla inicializacion, aumentacion, dropout y orden de datos), los algoritmos deterministas estan activados y se espera igualdad bit a bit solo sobre el mismo modelo de GPU y la misma pila de software (Python 3.13.18, torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, numpy 2.5.5, scikit-learn 1.10.0, CUDA 13.2, cuDNN 92801, commit de repo `a7a435d982a734732e9a7c268fb509f26012785d`). El codigo completo, la configuracion y el `uv.lock` estan en el directorio `training/` del repo.

## Capacidades

- Clasificacion de imagenes en dos categorias (landbird y waterbird) sobre imagenes de aves a 128 px.
- Uso directo con `transformers.pipeline("image-classification")` y compatibilidad con `safetensors`.
- Extraccion de logits por ejemplo (`eval_logits.npy`, en orden del dataset `test`).
- Acceso a la activacion de la capa lineal final (`eval_embeddings.npy`, float16) para todos los ejemplos de test, util para analisis de representaciones.
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso ni multiples idiomas.
- No dispone de modo de razonamiento ni de capacidades de vision adicionales mas alla de la clasificacion de imagen.

## Casos de uso

- Estudio de multiplicidad predictiva: agrupando las 20 semillas se puede medir con que frecuencia dos modelos identicos en arquitectura y datos discrepan en una misma imagen de test, usando los logits guardados.
- Analisis de sesgo de correlacion espuria: la precision contrastada entre grupos (landbird/land 0,9778 frente a waterbird/land 0,1480) permite ilustrar hasta que punto el modelo depende del fondo y no del objeto.
- Linea base de robustez en investigacion: comparar contra variantes con reweighting, Group DRO o preentrenamiento sobre ImageNet para medir la mejora en precision del peor grupo.
- Reproduccion de experimentos de aprendizaje profundo: el repo incluye semillas, commit, versiones de librerias y `uv.lock`, lo que permite reproducir el entrenamiento completo en menos de dos minutos en una GPU de consumo.
- Validacion de pipelines de investigacion sobre `grodino/waterbirds`: al estar publicado el `test` con logits y embeddings, se pueden desarrollar y depurar metricas de imparcialidad sin reentrenar.
- Ejercicios docentes sobre entrenamiento desde cero frente a fine-tuning: mismo modelo, misma particion y sin pesos preentrenados, lo que aisla el efecto del preentrenamiento.
- Auditoria de determinismo numerico: se puede comprobar la igualdad bit a bit al repetir el entrenamiento bajo la misma pila de software y tarjeta grafica.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) sobre `grodino/waterbirds`, split `test`:

| Metrica | Valor |
|---|---|
| Precision (accuracy) | 0,6755 |
| Macro F1 | 0,5884 |
| Precision del peor grupo (worst-group accuracy) | 0,1480 |
| Precision, landbird/land | 0,9778 |
| Precision, landbird/water | 0,4812 |
| Precision, waterbird/land | 0,1480 |
| Precision, waterbird/water | 0,8240 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no aplican a un modelo de clasificacion de imagenes.

## Requisitos de hardware

- Inferencia: 11,2 millones de parametros; en float32 ocupan unos 45 MB y en float16 unos 22 MB, por lo que caben con holgura en cualquier GPU de consumo, en CPU y en entornos con menos de 1 GB de VRAM.
- Entrenamiento: el autor lo ejecuto en 1,8 minutos sobre una NVIDIA GeForce RTX 5070 Ti con autocast bf16; la memoria necesaria es muy reducida dado el tamano de lote 64 y la resolucion de 128 px.
- GPU recomendadas: no se requiere hardware de centro de datos; RTX 5070 Ti (referencia del autor), cualquier RTX serie 30/40/50, e incluso Apple Silicon o CPU sirven para inferencia.
- Despliegue: `transformers` (pipeline `image-classification`) es la via documentada; no se mencionan repositorios vLLM, llama.cpp, Ollama ni TGI, y ninguno es aplicable a un modelo CNN de clasificacion.
- Latencia y throughput: no disponibles; no se han publicado mediciones de inferencia.
- Almacenamiento: el tamano del repo figura como 0.0 GB, con pesos safetensors y dos ficheros NumPy adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_19-waterbirds` | 11.187.138 | Imagen 128 px | Accuracy 0,6755; macro F1 0,5884; peor grupo 0,1480 | Apache 2.0 | Hugging Face Hub, `transformers` |
| `microsoft/resnet-18` | 11,7 millones (referencia de la arquitectura) | Imagen 224 px | No comparable: pesos preentrenados en ImageNet, sin evaluacion publicada en Waterbirds | Apache 2.0 | Hugging Face Hub, `transformers` |
| Otras semillas del mismo experimento (seeds 0-18, 20) | 11.187.138 | Imagen 128 px | No disponibles en la informacion proporcionada | Apache 2.0 | Repositorio del mismo autor |

No se conocen en la informacion disponible otros modelos de clasificacion sobre `grodino/waterbirds` con los que comparar directamente. La comparacion con `microsoft/resnet-18` es solo arquitectonica: ese checkpoint parte de pesos preentrenados en ImageNet y no se ha evaluado en este conjunto de datos.

## Limitaciones y advertencias

- Precision del peor grupo de solo 0,1480: el modelo predice mayoritariamente a partir del fondo (landbird/land 0,9778 frente a landbird/water 0,4812), una dependencia clara de correlaciones espurias.
- Sesgo de correlacion clase-fondo: la diferencia entre grupos es de hasta 0,67 puntos de precision dentro de la misma clase, lo que invalida su uso en produccion sin estrategias de correccion.
- Alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea de alta confianza en ejemplos fuera de distribucion.
- Alcance restringido: solo dos clases (landbird y waterbird), imagenes a 128 px, sin capacidades linguisticas, multilingues ni de generacion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de aviso y atribucion; aun asi, el modelo no es adecuado para aplicaciones comerciales por su rendimiento por grupo.
- Reproducibilidad limitada al entorno: la igualdad bit a bit solo se espera con la misma GPU y la misma pila de software; otras tarjetas o versiones pueden dar diferencias numericas.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, sin validacion ni checkpoint mejor puntuado.
- Metadatos incompletos: el campo de idiomas no esta declarado y las metricas figuran como no verificadas por el autor.
- Sin cuantizaciones ni formatos optimizados publicados, no se documentan requisitos de hardware ni latencias de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_19-waterbirds
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
