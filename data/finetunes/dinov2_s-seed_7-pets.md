# finetunes/dinov2_s-seed_7-pets

## Resumen

dinov2_s-seed_7-pets es un modelo de clasificacion de imagenes de 37 clases de mascotas, obtenido mediante fine-tuning completo de facebook/dinov2-small sobre el dataset timm/oxford-iiit-pet. Lo publica el usuario finetunes y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros que solo difieren en la semilla de fine-tuning, disenada para estudiar multiplicidad predictiva (predictive multiplicity).

El backbone es un Vision Transformer DINOv2 en su variante small, con 22.085.029 parametros y una cabeza de clasificacion lineal nueva. El entrenamiento completo apenas requiere 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti, por lo que el modelo es adecuado como referencia reproducible y como caso de estudio metodologico mas que como modelo de produccion general.

Su relevancia radica en la trazabilidad: se documentan commits exactos del modelo base y del dataset, versiones de librerias, semilla, hardware y hasta el kernel GELU empleado, ademas de incluir los logits y las embeddings de la capa final para todos los ejemplos de test. Las metricas declaradas por el autor en el split de test son 0,93 de accuracy y 0,9287 de macro F1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 small) con cabeza de clasificacion lineal |
| Parametros totales | 22.085.029 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada a 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de facebook/dinov2-small (commit ed25f3a31f01632728cabb09d1542f84ab7b0056), un Vision Transformer auto-supervisado, y se le anade una cabeza de clasificacion lineal nueva para 37 clases. El fine-tuning es completo, no por adaptadores ni LoRA. La entrada es de 224 px; durante el entrenamiento se aplican RandomResizedCrop con escala [0,5, 1,0] y volteo horizontal, y en evaluacion un redimensionado a 256 px seguido de recorte central.

El entrenamiento se realizo sobre timm/oxford-iiit-pet (commit 089695c834a7deb60505b7cc506672db1c31a6aa), usando el split train y evaluando en test, durante 10 epocas con batch 32, AdamW con learning rate 2e-05, weight decay 0,05 (no aplicado a sesgos ni normalizaciones), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente a 1,0 y autocast en bf16. No se aplico seleccion de modelo: se publica el modelo tras la ultima epoca. La semilla de fine-tuning es 7 (inicializacion de la cabeza, augmentacion, dropout y orden de datos). Se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

Una salvedad tecnica documentada: transformers 5 sustituye la activacion GELU del modelo por el kernel del Hub kernels-community/activation (revision ac1456bb9b6a4afaafda9e7813162f9a6b8fd762), cuyo forward coincide con torch.nn.functional.gelu pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6. Para reproduccion bit a bit debe usarse el mismo kernel; con USE_HUB_KERNELS=0 el resultado cambia ligeramente. La revision 6064191d675bef0616c20c22cc66a24bf7a800f1 produce resultados identicos.

## Capacidades

- Clasificacion de imagenes en 37 clases del dataset Oxford-IIIT Pet.
- Extraccion de caracteristicas visuales mediante las embeddings de la capa anterior a la cabeza lineal (incluidas en el repositorio como eval_embeddings.npy en float16).
- Analisis de multiplicidad predictiva: los logits de test (eval_logits.npy, en el orden del dataset) permiten comparar las 20 semillas de la serie.
- Reproducibilidad bit a bit documentada sobre el mismo hardware y versiones de librerias.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, modos de pensamiento, audio ni vision generativa. No hay capacidades multilingues porque la tarea es puramente visual.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de test de esta semilla con los de las otras 19 semillas para medir la variacion en las predicciones y la incertidumbre del procedimiento de fine-tuning. Es el proposito declarado del autor y la razon de publicar logits y embeddings.
- Referencia reproducible en investigacion: servir como punto de partida verificado (versiones, commits, semilla, hardware) para experimentos que necesiten un baseline de clasificacion de mascotas con resultados controlados.
- Clasificacion de fotos de mascotas en aplicaciones cotidianas: con un accuracy de 0,93 en test, el modelo puede etiquetar automaticamente imagenes de perros y gatos en las 37 razas del dataset, por ejemplo para organizar bibliotecas fotograficas personales.
- Prototipado rapido de pipelines de image-classification: el uso mediante transformers.pipeline permite integrar la clasificacion en un script en pocas lineas y validar un flujo completo antes de invertir en un modelo mayor.
- Extraccion de embeddings para busqueda o agrupamiento: las embeddings de la capa final pueden usarse para similitud visual, agrupamiento por raza o recuperacion de imagenes similares dentro del dominio canino y felino.
- Evaluacion de robustez y calibracion: al disponer de logits por ejemplo, se pueden calcular metricas de confianza, curvas de calibracion y deteccion de casos ambiguos en el split de test.
- Docencia y formacion en vision por computador: es un ejemplo completo y barato (1,2 minutos de entrenamiento) de fine-tuning de un ViT con un protocolo experimental detallado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de timm/oxford-iiit-pet (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9300 |
| Macro F1 | 0,9287 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc. no aplican a un modelo de clasificacion de imagenes) en la informacion disponible. No hay datos comparativos frente a otras semillas ni frente a otros backbones en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un ViT small de 22 millones de parametros y 0,1 GB de repositorio, cabe holgadamente en cualquier GPU consumer; la VRAM necesaria es del orden de unos pocos cientos de MB para pesos en fp32, sin incluir buffers de activacion.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en GPU consumer: si, incluidas tarjetas de gama baja y anteriores (por ejemplo, RTX 20/30/40/50, y tarjetas con poca VRAM).
- Opciones de despliegue: transformers pipeline (metodo documentado), ademas de servidores compatibles con endpoints (el tag endpoints_compatible lo indica). Otros runners (vLLM, llama.cpp, Ollama, TGI) no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput estimados: no disponible. Se conoce solo el tiempo de entrenamiento (1,2 min para 10 epocas) en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_7-pets (este) | 22.085.029 | imagenes 224 px | accuracy 0,9300; macro F1 0,9287 | Apache 2.0 | Hugging Face |
| facebook/dinov2-small (base, sin fine-tuning) | no disponible en la informacion | imagenes 224 px | no disponible | Apache 2.0 | Hugging Face |
| Otras semillas de la serie finetunes (seeds 0-19) | 22.085.029 (misma configuracion) | imagenes 224 px | no disponible para cada semilla | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de cifras de rendimiento de alternativas de la misma categoria (por ejemplo, ViT o ConvNeXt fine-tuned en Oxford-IIIT Pet), por lo que la comparativa cuantitativa queda limitada a los datos declarados por el autor.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica 37 clases de mascotas del dataset Oxford-IIIT Pet; fuera de ese dominio sus predicciones carecen de garantia.
- Riesgo de alucinacion: como clasificador, siempre asigna una de las 37 etiquetas, incluso ante imagenes que no corresponden a ninguna raza; conviene anadir umbrales de confianza o deteccion de fuera de dominio.
- Sesgos: no se documentan analisis de sesgo; el dataset Oxford-IIIT Pet tiene una distribucion concreta de razas, condiciones de imagen y origenes que puede no representar otros contextos.
- Metrica no verificada: los valores de accuracy y macro F1 (0,9300 y 0,9287) estan declarados por el autor con verified: false; no se han validado de forma independiente.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU, la misma pila de software y el mismo kernel GELU; con USE_HUB_KERNELS=0 la salida cambia ligeramente.
- Sin seleccion de modelo: se publica la ultima epoca, sin early stopping ni validacion intermedia, por lo que no hay garantia de ser el mejor checkpoint posible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye como material de investigacion sobre multiplicidad predictiva y no se ha validado para produccion.
- El tag "pets" y el nombre indican fine-tuning especifico; no debe confundirse con un modelo general de vision.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_7-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
