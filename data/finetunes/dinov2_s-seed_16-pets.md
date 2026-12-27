# finetunes/dinov2_s-seed_16-pets

## Resumen

dinov2_s-seed_16-pets es un clasificador de imagenes de razas de mascotas obtenido mediante ajuste fino completo (full fine-tune) de facebook/dinov2-small sobre el conjunto de datos timm/oxford-iiit-pet, que cubre 37 clases. Lo publica el usuario finetunes dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y solo difieren en la semilla de ajuste, pensada para estudiar multiplicidad predictiva.

El modelo hereda la arquitectura DINOv2-small (ViT-S, basado en transformer con auto-atencion y entrenamiento auto-supervisado) y la sustituye la cabeza original por una nueva capa lineal de clasificacion de 37 salidas. El ajuste completo entrena aproximadamente 22 millones de parametros durante 10 epocas, con entradas de 224 px, en una sola GPU de consumo (RTX 5070 Ti) y con un tiempo de entrenamiento de 1,2 minutos.

Su relevancia es metodologica mas que de producto: al publicar los logits de evaluacion de cada semilla (eval_logits.npy) y las embeddings de la penultima capa (eval_embeddings.npy), permite reproducir y analizar el desacuerdo entre modelos con la misma exactitud agregada. La licencia Apache 2.0 y el formato safetensors facilitan su integracion en pipelines de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-small (ViT-S, transformer de vision con auto-atencion) con cabeza lineal de clasificacion de 37 clases |
| Parametros totales | 22.085.029 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen de 224 px, crop de 256 px en evaluacion) |
| Tipos de cuantizacion | no disponible (pesos en float32/float16; cuantizacion en int8/fp16 no documentada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es facebook/dinov2-small en la revision ed25f3a31f01632728cabb09d1542f84ab7b0056, un transformer de vision de tipo ViT-S entrenado por Meta con el metodo DINOv2 (auto-destilacion auto-supervisada). El ajuste a la tarea es un fine-tune completo: se entrena todo el backbone y una nueva cabeza de clasificacion de 37 clases, sin congelar capas.

Los datos son timm/oxford-iiit-pet en la revision 089695c834a7deb60505b7cc506672db1c31a6aa, usando el split train para entrenar y test para evaluar. El preprocesamiento usa RandomResizedCrop con escala [0,5, 1,0] y volteo horizontal en entrenamiento; en evaluacion, redimensionado a 256 px y center crop. El entrenamiento dura 10 epocas con batch 32, AdamW con learning rate 2e-5, weight decay 0,05 (sin aplicarlo a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1,0 y autocast bf16. No hay seleccion de modelo: se publica el estado tras la ultima epoca.

La ejecucion usa semilla de ajuste 16 y registro de commit a7a435d982a734732e9a7c268fb509f26012785d. Con transformers 5.x, la funcion GELU puede resolverse mediante el kernel de Hub kernels-community/activation (revision ac1456bb9b6a4afaafda9e7813162f9a6b8fd762), cuyo backward difiere de PyTorch en hasta ~1e-6 en float32; por eso la reproduccion bit a bit exige el mismo kernel, y con USE_HUB_KERNELS=0 el resultado varia ligeramente. Se activaron algoritmos deterministas; la igualdad exacta solo es esperable en el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificacion de imagenes entre 37 clases de mascotas del dataset Oxford-IIIT Pet.
- Extraccion de embeddings de representacion de imagen (salida de la capa previa a la lineal final, expuesta en eval_embeddings.npy).
- Inferencia mediante el pipeline image-classification de transformers.
- Analisis de multiplicidad predictiva y comparacion entre semillas de ajuste.
- No soporta generacion de texto, razonamiento, codigo ni tool calling.
- No dispone de interfaz multimodal ni de entrada de texto.

## Casos de uso

- Clasificacion de razas de mascotas en aplicaciones de demostracion o prototipado: el modelo asigna probabilidades sobre las 37 clases de Oxford-IIIT Pet, suficiente para un clasificador ligero en una app de pruebas.
- Estudio academicos de multiplicidad predictiva: la serie de 20 semillas permite comparar predicciones individuales con la misma exactitud agregada (0,9286) y detectar desacuerdos en casos ambiguos.
- Linea base de comparacion para experimentos de fine-tuning: sirve como referencia reproducible (commit, semilla y entorno documentados) frente a otros ajustes sobre el mismo dataset.
- Extraccion de embeddings para analisis o clustering: las representaciones de la penultima capa pueden usarse para cercania entre imagenes o visualizacion con UMAP/t-SNE.
- Aprendizaje activo y seleccion de muestras: los logits publicados por ejemplo facilitan estimar incertidumbre y priorizar imagenes ambiguas para etiquetado.
- Docencia y tutoriales de vision: el ajuste completo se completa en 1,2 minutos en una RTX 5070 Ti, lo que lo hace adecuado para practicas de transformers y datasets.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Metrica | Split | Valor |
|---|---|---|
| Accuracy | test | 0,9286 |
| Macro F1 | test | 0,9276 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores. No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks de vision adicionales.

## Requisitos de hardware

- Inferencia: 22 millones de parametros, por lo que el modelo requiere menos de 100 MB de pesos en fp32 y alrededor de 0,1 GB de repositorio; cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: cualquier NVIDIA con al menos 4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100). El ajuste fino se realizo en una RTX 5070 Ti, pero training en una GPU de consumo modesta es viable por el tamano reducido.
- Cabe en GPU de consumo: si, en cualquiera con soporte CUDA actual.
- Opciones de despliegue: pipeline de transformers, vLLM (soporte de vision en versiones recientes, aunque este modelo es de clasificacion), ONNX Runtime, TorchScript o exportacion a TensorRT. Ollama y llama.cpp no son la via principal para un modelo de vision con safetensors, aunque puede convertirse con herramientas externas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_16-pets | 22,085 M | imagen 224 px | accuracy 0,9286 en Oxford-IIIT Pet | apache-2.0 | Hugging Face, transformers |
| facebook/dinov2-small | ~22 M | imagen 224 px | clasificacion zero-shot/lineal; valores no disponibles | apache-2.0 | Hugging Face |
| Otros fine-tunes de la serie semillas 0-19 | 22,085 M | imagen 224 px | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena solo con las 37 clases de Oxford-IIIT Pet; cualquier imagen de otra categoria sera forzada a una de esas clases.
- Riesgo de alucinacion: en clasificacion no aplica generacion, pero si puede producir etiquetas con alta confianza sobre imagenes fuera de dominio.
- Limitaciones de contexto o idioma: no maneja texto ni idiomas; solo imagenes. La entrada se limita a 224 px, con posible perdida de detalle en imagenes complejas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset timm/oxford-iiit-pet y de los pesos base facebook/dinov2-small.
- Caveat de reproducibilidad: la igualdad bit a bit depende del mismo kernel GELU de Hub, la misma GPU y la misma pila de software; con USE_HUB_KERNELS=0 los resultados varian ligeramente.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, por lo que no se garantiza el mejor checkpoint.
- No dispone de documentacion de cuantizacion ni de metricas de calibracion de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_16-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel de activacion usado: https://huggingface.co/kernels-community/activation
