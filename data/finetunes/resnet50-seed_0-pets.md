# finetunes/resnet50-seed_0-pets

## Resumen

`resnet50-seed_0-pets` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-50 (`microsoft/resnet-50`), afinado completamente (full fine-tune) sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`) con 37 clases de razas de perros y gatos. Lo publica la organizacion `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino.

El proposito declarado del modelo es el estudio de la multiplicidad predictiva (predictive multiplicity): al disponer de cinco modelos identicos en diseno pero con inicializaciones y orden de datos distintos, se pueden analizar discrepancias entre predicciones sobre el mismo conjunto de test. No es un modelo de proposito general, sino un artefacto de investigacion reproducible con licencia Apache 2.0.

El modelo cuenta con 23.636.965 parametros, un tamano de repositorio de 0,1 GB y una precision declarada de 0,9324 en accuracy y 0,9314 en macro F1 sobre el split de test. Su relevancia es metodologica: permite reproducir experimentos de variabilidad entre semillas en clasificacion de imagenes con un coste computacional minimo (1,2 minutos de entrenamiento en una RTX 5070 Ti).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual) |
| Parametros totales | 23.636.965 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estandar, una CNN residual de 50 capas con conexiones de salto, tomada de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`. Se realiza un ajuste fino completo del backbone y se sustituye la cabeza de clasificacion por una nueva de 37 clases, correspondientes a las razas de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenando con el split `train` y evaluando con `test`.

El entrenamiento usa imagenes de 224 px con `RandomResizedCrop` (escala 0,5 a 1,0) y volteo horizontal en train, y redimensionado a 256 px con recorte central en evaluacion. Se ejecutan 10 epocas con batch 32, optimizador AdamW con learning rate 0,0003, weight decay 0,05 (sin aplicar a sesgos ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No se realiza seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo total de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). Se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en la misma GPU y stack de software. La semilla de ajuste fino (inicializacion de cabeza, aumento de datos, dropout y orden de datos) es 0.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos del dataset Oxford-IIIT Pet.
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Salida de logits por clase, con `eval_logits.npy` incluido en el repositorio con los logits de cada ejemplo de test en orden del dataset.
- Capacidad de reproducibilidad experimental: forma parte de una serie de 5 semillas para analisis de multiplicidad predictiva.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de vision-lenguaje: es un clasificador de imagenes puro.
- No dispone de modo de razonamiento ni de procesamiento de audio.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de las cinco semillas (0 a 4) sobre el mismo split de test para cuantificar la variabilidad entre modelos con identico diseno, usando los logits almacenados en `eval_logits.npy`.
- Linea base reproducible en investigacion de clasificacion de imagenes: servir como referencia controlada en experimentos que evaluen tecnicas de regularizacion, aumentos de datos o funciones de perdida, al estar documentados todos los hiperparametros, versiones de paquetes y commits.
- Clasificacion de razas de mascotas en aplicaciones de demostracion: un pipeline de transformers puede etiquetar fotografias de perros y gatos en 37 categorias con precision superior al 93 % en el dominio de Oxford-IIIT Pet.
- Prototipado rapido de modelos de vision en entornos con recursos limitados: con 23,6 millones de parametros y un repositorio de 0,1 GB, se puede cargar y ejecutar en GPU de consumo o incluso en CPU para pruebas.
- Validacion de infraestructura de entrenamiento determinista: el modelo documenta commits, versiones exactas de librerias y hardware, por lo que sirve para verificar que un pipeline de entrenamiento reproduce resultados en el mismo stack.
- Benchmark de pipelines de clasificacion en produccion: util como caso de prueba para medir latencia y throughput de servidores de inferencia (vLLM, TGI, endpoints de Hugging Face) con un modelo CNN pequeno y bien caracterizado.
- Docencia y formacion en ajuste fino de CNN: el entrenamiento completo en 1,2 minutos y el codigo incluido en `training/` facilitan demostraciones practicas de fine-tuning supervisado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | timm/oxford-iiit-pet / test | 0,9324 |
| Macro F1 | timm/oxford-iiit-pet / test | 0,9314 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es un clasificador de imagenes y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en precision completa (23,6 millones de parametros en fp32 equivalen a unos 95 MB de pesos, mas activaciones de un batch pequeno).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: pipeline `image-classification` de transformers; tambien es compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Como referencia indirecta, el entrenamiento completo de 10 epocas tardo 1,2 minutos en una RTX 5070 Ti, lo que indica una inferencia del orden de milisegundos por imagen en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| resnet50-seed_0-pets | 23,6 M | Clasificacion de imagenes (37 razas) | Imagen 224x224 px | Accuracy 0,9324, macro F1 0,9314 en Oxford-IIIT Pet test | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 | 25,6 M (aproximado) | Clasificacion de imagenes ImageNet-1k (1000 clases) | Imagen 224x224 px | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (seed_1 a seed_4) | 23,6 M | Clasificacion de imagenes (37 razas) | Imagen 224x224 px | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, tarea, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse sobre Oxford-IIIT Pet, el modelo puede comportarse de forma degradada con imagenes fuera de ese dominio (otras especies, condiciones de iluminacion o encuadres distintos).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no procesa texto ni idiomas; su entrada es exclusivamente una imagen de 224x224 px con el preprocesado documentado (resize 256 y recorte central en evaluacion).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveats para produccion: el modelo se publica sin seleccion de modelo (estado tras la ultima epoca) y forma parte de un estudio de multiplicidad predictiva, no de un producto optimizado; la reproducibilidad bit a bit solo se garantiza en la misma GPU y stack de software; las metricas del model-index estan marcadas como no verificadas; el numero de descargas y likes es 0, por lo que no hay evidencia de uso en comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_0-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
