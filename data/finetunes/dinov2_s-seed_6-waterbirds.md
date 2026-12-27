# finetunes/dinov2_s-seed_6-waterbirds

## Resumen

`dinov2_s-seed_6-waterbirds` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo (*full fine-tune*) de `facebook/dinov2-small` sobre el conjunto de datos Waterbirds, con dos clases (ave terrestre y ave acuatica). Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, donde la unica variable es la semilla de entrenamiento. El objetivo no es la precision maxima, sino estudiar la *predictive multiplicity*: hasta que punto modelos entrenados de forma casi identica discrepan entre si.

El modelo tiene 22.058.114 parametros, se distribuye en formato safetensors con licencia Apache 2.0 y se carga con la libreria `transformers` (`pipeline("image-classification")`). En la particion de test de Waterbirds declara una precision global de 0,9279, un F1 macro de 0,8970 y una *worst-group accuracy* de 0,7555, esta ultima en el grupo ave acuatica sobre fondo terrestre.

Su relevancia es metodologica: el repositorio incluye los logits (`eval_logits.npy`) y las embeddings de entrada de la ultima capa (`eval_embeddings.npy`) para cada ejemplo de test, ademas de configuracion, codigo y dependencias bloqueadas, lo que permite reproducir el experimento y analizar desacuerdos entre semillas sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) DINOv2, backbone `facebook/dinov2-small` con nueva cabeza de clasificacion lineal |
| Parametros totales | 22.058.114 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen 224x224 px |
| Tipos de cuantizacion | no disponible; pesos publicados en bf16/safetensors sin cuantizacion declarada |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin salida de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer entrenado con el metodo DINOv2 de destilacion autosupervisada. Sobre el se ha aplicado un ajuste fino completo con una cabeza lineal nueva para clasificacion binaria. La configuracion de preprocesado usa imagenes de 224 px: en entrenamiento `RandomResizedCrop` con escala [0,5, 1,0] y flip horizontal; en evaluacion, redimensionado a 256 px y recorte central (*center crop*).

El entrenamiento se realizo sobre la particion `train` de `grodino/waterbirds` (revision `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) durante 10 epocas, con batch 32, optimizador AdamW, tasa de aprendizaje 2e-05, *weight decay* 0,05 (sin aplicar a sesgos ni normalizaciones), 10 % de *warmup* seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast bf16. No se aplico seleccion de modelo: lo publicado es el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La semilla de ajuste fino (inicializacion de la cabeza, aumento de datos, dropout y orden de los datos) es 6. Se activaron algoritmos deterministas y se fija el commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`; la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software. Una advertencia tecnica: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, por lo que la reproducion exacta requiere la misma revision del kernel (`ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`, equivalente a `6064191d675bef0616c20c22cc66a24bf7a800f1` en reutilizacion bit a bit); con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.

## Capacidades

- Clasificacion de imagenes binaria: distingue aves terrestres de aves acuaticas.
- Extraccion de caracteristicas: al ser un ViT DINOv2, puede usarse como backbone congelado para tareas downstream de vision.
- Obtencion de embeddings: el repo publica `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para cada ejemplo de test.
- Generacion de logits crudos por ejemplo: `eval_logits.npy` en el orden del conjunto de test, util para analisis de calibracion y desacuerdos.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- Estudio de *predictive multiplicity*: forma parte de una serie de 20 modelos con solo la semilla cambiada.

## Casos de uso

- Estudio academico de predictive multiplicity: comparar los 20 modelos de la serie (semillas 0 a 19) para medir la tasa de desacuerdo entre predicciones sobre el mismo conjunto de test, usando los logits y embeddings publicados sin reentrenar.
- Analisis de robustez frente a sesgos espurios: evaluar la brecha entre precision global (0,9279) y worst-group accuracy (0,7555) para cuantificar cuanta capacidad depende del fondo del escenario.
- Benchmarking reproductible: servir como referencia fija y determinista en pipelines de evaluacion de metodos de vision que necesiten un punto de comparacion con semilla controlada.
- Clasificacion de aves en prototipos: filtrar imagenes de fauna ornitologica en dos categorias (terrestres y acuaticas) cuando las etiquetas de diseno (fondo) estan controladas.
- Destilacion y aprendizaje activo: aprovechar los logits y embeddings almacenados para seleccionar ejemplos ambiguos o entrenar modelos mas pequenos (modelos de calibracion o destilacion) sin reejecutar inferencia.
- Docencia y validacion de metodologia: usar el repositorio como caso de estudio de buenas practicas de reproducibilidad en ajuste fino (versionado de datasets, kernels y dependencias con `uv.lock`).
- Investigacion sobre incertidumbre (uncertainty)：utilizar las discrepancias entre semillas para calibrar estimadores de confianza con coste cero en la particion de test.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`) sobre la particion `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9279 |
| Macro F1 | 0,8970 |
| Worst-group accuracy | 0,7555 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,8967 |
| Accuracy, waterbird/land | 0,7555 |
| Accuracy, waterbird/water | 0,9611 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones formales con modelos distintos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los 22,06 M de parametros ocupan aproximadamente 88 MB en FP32 y 44 MB en bf16/FP16; la inferencia con batch pequeno cabe con holgura en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: la entrenada utilizo una NVIDIA GeForce RTX 5070 Ti; para inferencia es suficiente una RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU reciente, y probablemente en CPU con latencia aceptable para lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, exportacion a ONNX Runtime, TorchScript o marcos especializados de vision. No requiere vLLM, llama.cpp, Ollama ni TGI, que son para LLMs.
- Latencia y throughput: no disponible de forma explicita; como referencia, el ajuste fino completo de 10 epocas sobre todo el conjunto tardo 1,5 minutos en una RTX 5070 Ti.
- Nota de reproducibilidad: la igualdad bit a bit exige la misma GPU (RTX 5070 Ti) y el mismo stack (torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, CUDA 13.2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_6-waterbirds (este) | 22,06 M | 224x224 px | Accuracy 0,9279; worst-group 0,7555 | Apache 2.0 | HF Hub |
| facebook/dinov2-small (base) | 22,06 M | 224x224 px | No disponible en esta informacion | Apache 2.0 | HF Hub |
| Otras semillas de la serie `dinov2_s-seed_0..19` | 22,06 M | 224x224 px | No disponible en esta informacion | Apache 2.0 | HF Hub (mismo autor) |
| Modelos CLIP ViT-B/32 ajustados a Waterbirds | no disponible | 224x224 px | no disponible | no disponible | HF Hub |

No se dispone de datos suficientes para comparar frente a arquitecturas alternativas (ResNet-50, ConvNeXt) en el mismo benchmark. La comparacion directa mas relevante es con `facebook/dinov2-small`, que es la base de la que deriva, y con las 19 semillas restantes de la serie.

## Limitaciones y advertencias

- Sesgo de fondo (*spurious correlation*): Waterbirds esta construido para evaluar ese tipo de sesgo; la worst-group accuracy (0,7555) esta casi 17 puntos por debajo de la accuracy global, con el peor grupo siendo waterbird/land.
- El modelo solo distingue dos clases del conjunto de datos; no es un clasificador general de aves ni de imagenes.
- Las metricas declaradas tienen `verified: false`; no han sido validadas de forma independiente.
- No se aplico seleccion de modelo: es el estado tras la epoca 10, lo que puede no ser optimo para generalizacion.
- Riesgo de falso positivo por contexto: al estar entrenado con asociaciones espurias presentes en Waterbirds, puede clasificar mal imagenes en las que el fondo no coincide con la clase.
- Reproducibilidad no garantizada fuera de la RTX 5070 Ti y del stack de librerias listado; el cambio de kernel GELU (Hub frente a PyTorch) altera gradientes en torno a 1e-6.
- Licencia Apache 2.0: permite uso comercial sin restriccion de atribucion, pero el modelo original (`facebook/dinov2-small`) tiene su propia licencia (Apache 2.0) que tambien aplica.
- No usable para textos, dialogos, agentes ni tareas generativas.
- No se han verificado limitaciones de idioma, tamano de imagen o dominio fuera del especificado (224 px, probablemente RGB de fotografia natural).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_6-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Repositorio de entrenamiento (ruta `training/` dentro del repo del modelo) y archivos auxiliares `eval_logits.npy` y `eval_embeddings.npy`. No se han encontrado otros enlaces (papers, demos o blogs) en la informacion proporcionada.
