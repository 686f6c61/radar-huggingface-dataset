# finetunes/resnet50-seed_14-waterbirds

## Resumen

`resnet50-seed_14-waterbirds` es un modelo de clasificacion de imagenes basado en `microsoft/resnet-50` (ResNet-50, 23.565.250 parametros) afinado por completo sobre el conjunto de datos `grodino/waterbirds` de dos clases (ave terrestre frente a ave acuatica). Lo publica el usuario `finetunes` bajo licencia Apache 2.0 y en formato safetensors, compatible con la libreria `transformers`.

El modelo no busca ser un clasificador generalista, sino una pieza experimental: es una de veinte ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparametros, variando unicamente la semilla de ajuste fino. El objetivo declarado es estudiar la multiplicidad predictiva (predictive multiplicity), es decir, hasta que punto modelos con rendimiento agregado casi identico difieren en sus predicciones individuales.

Su relevancia radica en que Waterbirds es un benchmark de robustez frente a sesgos espurios: la metrica clave no es la precision global (0,9263 en el split de test), sino la precision del peor grupo (0,7414), que revela la brecha entre el grupo mayoritario y el grupo con correlacion espuria. El repo incluye ademas los logits (`eval_logits.npy`) y las embeddings de la ultima capa lineal (`eval_embeddings.npy`, float16) de todo el test, lo que facilita analisis posteriores sin reejecutar inferencia. Contexto: no aplica, es un modelo de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional con conexiones residuales), cabeza de clasificacion lineal nueva de 2 clases |
| Parametros totales | 23.565.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estandar de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) con ajuste fino completo y una nueva cabeza de clasificacion de dos clases. La entrada es de 224 px; durante el entrenamiento se aplican `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal, y en evaluacion redimensionado a 256 px con recorte central.

El ajuste fino usa el dataset `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando sobre `train` y evaluando sobre `test`. Hiperparametros: 10 epocas, batch 32, AdamW con lr 0,0003, weight decay 0,05 (no aplicado a sesgos ni a capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento declarado es de 1,6 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad es parte central del diseno: la semilla de ajuste fino es 14 (afecta a la inicializacion de la cabeza, aumentos de datos, dropout y orden de datos), se habilitaron algoritmos deterministas y el codigo, la configuracion y el `uv.lock` estan en la carpeta `training/` del repositorio (commit `a7a435d982a734732e9a7c268fb509f26012785d`). La igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificacion de imagenes en dos clases (ave terrestre frente a ave acuatica) sobre imagenes de 224 px.
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Extraccion de caracteristicas: el repositorio publica las embeddings de la entrada a la ultima capa lineal (`eval_embeddings.npy`, float16) para todo el split de test.
- Analisis de logits sin reejecutar el modelo: `eval_logits.npy` contiene los logits de cada ejemplo de test en el orden del dataset.
- Soporte de tool calling / function calling: no disponible (modelo de vision, no de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: ejecucion reproducible con semilla documentada y parte de una familia de 20 ejecuciones pensada para estudios de multiplicidad predictiva.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo con los de las otras 19 semillas sobre el mismo split de test para medir la fraccion de ejemplos en los que los modelos discrepan, gracias a que `eval_logits.npy` elimina la necesidad de reejecutar inferencia.
- Analisis de robustez frente a sesgos espurios: usar la precision del peor grupo (0,7414) y el desglose por grupo (landbird/land 0,9996; landbird/water 0,8949; waterbird/land 0,7414; waterbird/water 0,9642) para cuantificar la brecha entre subgrupos correlacionados y no correlacionados con el fondo.
- Docencia e investigacion en aprendizaje reproducible: el repositorio incluye codigo, configuracion, `uv.lock`, semillas y versiones exactas de paquetes, lo que permite replicar el ajuste fino en 1,6 minutos sobre una GPU de consumo.
- Validacion de pipelines de evaluacion: servir como caso de prueba para verificar que una infraestructura de evaluacion de clasificacion de imagenes reproduce las metricas declaradas (accuracy, macro F1 y worst-group accuracy) a partir de los logits publicados.
- Prototipado de extraccion de caracteristicas: reutilizar `eval_embeddings.npy` (float16) para entrenar clasificadores lineales o sondas sobre las representaciones del backbone afinado sin pasar imagenes por la red.
- Clasificacion auxiliar en proyectos de vision con dos categorias: pese a su proposito experimental, el modelo puede integrarse con `pipeline("image-classification")` en demos o prototipos donde las dos clases de Waterbirds coincidan con el problema.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el split `test` de `grodino/waterbirds`:

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0,9263 |
| Macro F1 | 0,8946 |
| Worst-group accuracy | 0,7414 |
| Accuracy, landbird/land | 0,9996 |
| Accuracy, landbird/water | 0,8949 |
| Accuracy, waterbird/land | 0,7414 |
| Accuracy, waterbird/water | 0,9642 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K y similares no aplican a un modelo de clasificacion de imagenes) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 23,57 millones de parametros y pesos en safetensors, el modelo ocupa del orden de decenas de megas en fp32 (el repo completo pesa 0,1 GB), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU CUDA moderna; el autor documento el ajuste fino en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA con CUDA, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; el tag `endpoints_compatible` indica compatibilidad con los endpoints del Hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican o no estan disponibles para este modelo).
- Latencia y throughput estimados: no disponibles; el unico dato temporal publicado es el tiempo de ajuste fino completo (1,6 minutos, 10 epocas, batch 32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_14-waterbirds | 23.565.250 | imagen 224 px | accuracy 0,9263; worst-group 0,7414 (test) | Apache 2.0 | Hugging Face |
| Las otras 19 semillas de la serie `finetunes` (seeds 0-19) | 23.565.250 | imagen 224 px | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` (backbone base) | 23.565.250 (etiquetas ImageNet) | imagen 224 px | no disponible (no afinado en Waterbirds) | Apache 2.0 | Hugging Face |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo distingue dos clases (ave terrestre frente a ave acuatica); no es un clasificador general de imagenes y no debe usarse fuera de ese dominio.
- Riesgo de sesgo espurio: la precision cae a 0,7414 en el grupo waterbird/land frente a 0,9996 en landbird/land, senal de que el modelo se apoya parcialmente en el fondo y no solo en el ave.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si el riesgo de confianza excesiva en una probabilidad incorrecta cuando la imagen difiere de la distribucion de Waterbirds; no se han publicado calibraciones ni matrices de confusion.
- No hubo seleccion de modelo: se publica el estado tras la ultima epoca, sin validacion intermedia, por lo que no hay garantia de que sea el punto optimo de la curva de entrenamiento.
- La reproducibilidad bit a bit solo esta garantizada en la misma GPU modelo y el mismo stack de software documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos originales de Waterbirds y del dataset derivado `grodino/waterbirds` para usos que redistribuyan imagenes.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha, y las metricas declaradas no estan verificadas por terceros.
- No se documentan idiomas, cuantizaciones alternativas ni umbrales de confianza recomendados para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_14-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Commit del repo del modelo: `a7a435d982a734732e9a7c268fb509f26012785d` (codigo y configuracion en la carpeta `training/` del repositorio)
- Commit del modelo base: `34c2154c194f829b11125337b98c8f5f9965ff19`
- Commit del dataset: `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`
- Papers, blogs, repos o demos adicionales: no disponibles en la informacion proporcionada.
