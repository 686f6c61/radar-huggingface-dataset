# Draskeer/vit-beans-demo

## Resumen

`vit-beans-demo` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT), desarrollado por el usuario Draskeer como proyecto de aprendizaje. Se trata de un fine-tuning de `google/vit-base-patch16-224-in21k` sobre el dataset publico `beans`, con el objetivo de clasificar fotografias de hojas de judia en tres clases: `angular_leaf_spot`, `bean_rust` y `healthy`. El modelo tiene aproximadamente 85,8 millones de parametros y procesa imagenes RGB redimensionadas a 224x224 pixeles.

El modelo resuelve una tarea acotada de clasificacion de imagenes en un solo paso (single-label), no genera texto ni mantiene conversaciones. Su relevancia es principalmente educativa y de demostracion: muestra el flujo completo de fine-tuning, publicacion en el Hub y despliegue mediante una demo en navegador con exportacion ONNX. El autor advierte explicitamente que no esta pensado para diagnostico agronomico real.

Al estar construido sobre un ViT base con patch size de 16 y resolucion de 224, su arquitectura es la de un transformer de vision estandar con encoder de 12 capas y atencion completa sobre los 196 tokens de imagen (14x14 parches). La licencia Apache 2.0 facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolucion 224x224) |
| Parametros totales | 85.800.963 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, 196 tokens de imagen) |
| Tipos de cuantizacion | no disponible (existe exportacion ONNX para demo en navegador) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/vit-base-patch16-224-in21k`, un ViT-Base preentrenado por Google en ImageNet-21k a resolucion 224x224 con parches de 16x16. Sobre esa base se realizo un fine-tuning supervisado de clasificacion de imagenes con 3 clases de salida, usando el dataset `beans` (aproximadamente 1.000 imagenes segun la model card). No se emplearon tecnicas de RLHF ni DPO, al tratarse de una tarea de clasificacion pura.

El entrenamiento se realizo con el Trainer de Transformers durante 4 epocas, con learning rate de 5e-05, batch size de 16, optimizador AdamW fused (betas 0.9 y 0.999, epsilon 1e-08), scheduler lineal con 100 pasos de warmup y semilla 42. El autor reporta una precision de validacion de 0,9774 en las epocas 1, 2 y 4, y 0,9624 en la epoca 3, con una evaluacion final de 0,961 de accuracy y perdida de 0,1366. Las versiones de framework indicadas son Transformers 5.17.0, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.23.1.

## Capacidades

- Clasificacion de imagenes en un solo paso (single-label) entre tres clases: `angular_leaf_spot`, `bean_rust` y `healthy`.
- Entrada de imagenes RGB redimensionadas a 224x224 pixeles.
- Inferencia directa mediante el pipeline `image-classification` de Transformers.
- Exportacion a ONNX disponible para ejecucion en navegador (demo en Hugging Face Spaces).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.
- No soporta vision mas alla de la clasificacion de imagen completa (no hay grounding, deteccion ni segmentacion).

## Casos de uso

- Demostracion educativa de fine-tuning de ViT: sirve como ejemplo reproducible para aprender a ajustar un modelo de vision preentrenado y publicarlo en el Hub con pesos safetensors.
- Clasificacion rapida en prototipos de aplicaciones agricolas: permite etiquetar fotografias de hojas en tres categorias dentro de un cuaderno de pruebas o una demo web, siempre con validacion posterior.
- Demo interactiva en navegador: la exportacion ONNX y el Space asociado permiten probar la inferencia en cliente sin servidor, util para talleres y presentaciones.
- Benchmark de pipelines de clasificacion: al ser un modelo pequeno (85,8 M de parametros), puede usarse como linea base para comparar tecnicas de aumento de datos o ajuste fino en datasets pequenos.
- Integracion en flujos de etiquetado asistido: el modelo puede preetiquetar imagenes de hojas para que un anotador humano revise y corrija, acelerando la creacion de datasets mayores.
- Pruebas de despliegue con Transformers y ONNX: permite validar el pipeline completo de exportacion, carga y ejecucion en entornos ligeros antes de invertir en modelos mayores.
- Material docente para explicar la diferencia entre modelos de vision y modelos de lenguaje: su naturaleza puramente discriminativa lo hace adecuado para clases introductorias.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Accuracy (validacion, epoca 1) | 0,9774 |
| Accuracy (validacion, epoca 2) | 0,9774 |
| Accuracy (validacion, epoca 3) | 0,9624 |
| Accuracy (validacion, epoca 4) | 0,9774 |
| Accuracy final (evaluacion del Trainer) | 0,961 |
| Loss final (evaluacion del Trainer) | 0,1366 |

No se han publicado resultados de benchmarks estandar (ImageNet, MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo esta especializado en una tarea de clasificacion de 3 clases sobre un dataset pequeno.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 350 MB para los pesos, mas overhead de activaciones; en fp16/bf16 alrededor de 175 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en CPU sin problemas para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU con ONNX Runtime.
- Opciones de despliegue: Transformers (`pipeline("image-classification")`), ONNX Runtime (exportacion ONNX mencionada para el Space), y despliegue en Hugging Face Spaces. No se mencionan soportes especificos para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En GPU consumer se espera inferencia por debajo de decenas de milisegundos por imagen, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Draskeer/vit-beans-demo | 85,8 M | 224x224, 3 clases | 0,961 accuracy en validacion (beans) | Apache 2.0 | Hugging Face Hub |
| google/vit-base-patch16-224-in21k | ~86 M | 224x224, 1000 clases (ImageNet) | Preentrenado en ImageNet-21k; no especifico de hojas | Apache 2.0 | Hugging Face Hub |
| google/vit-base-patch16-224 | ~86 M | 224x224, 1000 clases (ImageNet-1k) | ~81,6% top-1 en ImageNet-1k (dato de referencia del modelo base, no del fine-tuning) | Apache 2.0 | Hugging Face Hub |

No se dispone de comparativas con otros modelos especificos de clasificacion de enfermedades de hojas de judia en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que es un proyecto de aprendizaje y que no debe usarse para diagnostico agronomico real.
- El conjunto de entrenamiento es pequeno (aproximadamente 1.000 imagenes) y de un unico estilo fotografico, por lo que el rendimiento puede degradarse con otras condiciones de iluminacion, fondo, camara o cultivos.
- Riesgo de sobreajuste al estilo de las imagenes de `beans`: la accuracy de validacion (0,961-0,977) no garantiza generalizacion a fotografias de campo.
- No se recomienda tomar decisiones sobre cultivos reales sin validacion independiente.
- No dispone de capacidades de generacion de texto, razonamiento ni multilingues, por lo que no es adecuado para tareas conversacionales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta validado para produccion agronomica.
- No hay informacion sobre sesgos especificos ni sobre comportamiento fuera de distribucion mas alla de las advertencias del autor.
- El numero de descargas (30) y likes (0) sugiere un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Draskeer/vit-beans-demo
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset beans: https://huggingface.co/datasets/beans
- Demo en navegador (Space): https://huggingface.co/spaces/Draskeer/bean-leaf-classifier
