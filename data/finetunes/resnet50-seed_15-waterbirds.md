# finetunes/resnet50-seed_15-waterbirds

## Resumen

`resnet50-seed_15-waterbirds` es un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos `grodino/waterbirds`, una tarea de clasificacion binaria de imagenes (aves terrestres frente a aves acuaticas) disenada para evaluar robustez frente a sesgos de correlacion espuria. Lo publica el usuario `finetunes` bajo licencia Apache 2.0 y con pesos en formato safetensors, compatible con la libreria `transformers`.

El modelo pertenece a una serie de 20 ejecuciones (semillas 0 a 19) que comparten columna vertebral, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino. El objetivo declarado es estudiar la multiplicidad predictiva, es decir, la variacion de las predicciones entre modelos entrenados con los mismos datos pero distinta inicializacion. Esta version concreta corresponde a la semilla 15 y se evalua con metricas desagregadas por grupo.

Es relevante ahora porque publica, ademas de los pesos, los logits (`eval_logits.npy`) y las representaciones de la capa previa (`eval_embeddings.npy`, float16) de todo el split de test en el orden del dataset, lo que facilita la reproduccion exacta de las metricas y el analisis de desacuerdo entre ejecuciones sin necesidad de reentrenar. Tiene 23.565.250 parametros y un tamano de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red convolucional residual) |
| Parametros totales | 23.565.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se parte de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) y se realiza un ajuste fino completo con una nueva cabeza de clasificacion para 2 clases. La entrada es de 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal, y en evaluacion redimensionado a 256 y recorte central.

El entrenamiento usa `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), con el split `train` para entrenar y `test` para evaluar. Se ejecutan 10 epocas con tamano de lote 32, AdamW con tasa de aprendizaje 0,0003, decaimiento de pesos 0,05 (no aplicado a sesgos ni normas), 10 % de calentamiento seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 1,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. No se documenta uso de RLHF ni DPO.

La reproducibilidad se garantiza fijando la semilla de ajuste fino en 15 (inicializacion de cabeza, aumento de datos, dropout y orden de datos), activando algoritmos deterministas y versionando el codigo, la configuracion y el `uv.lock` en el directorio `training/`. La igualdad bit a bit solo se garantiza en el mismo modelo de GPU y la misma pila de software. Versiones declaradas: `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1.

## Capacidades

- Clasificacion de imagenes en 2 clases (aves terrestres frente a aves acuaticas) mediante `pipeline("image-classification")`.
- Extraccion de representaciones internas: se publican las activaciones de entrada de la capa lineal final (`eval_embeddings.npy`, float16) para el split de test.
- Salida de logits completos por ejemplo (`eval_logits.npy`) en el orden del dataset, lo que permite analisis post-hoc de calibracion, umbrales y desacuerdo.
- Integracion directa con la libreria `transformers` y con la API de inferencia de Hugging Face (etiqueta `endpoints_compatible`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales o de audio.
- No se declaran capacidades multilingues ni procesamiento de texto.

## Casos de uso

- Analisis de multiplicidad predictiva: entrenar o combinar esta ejecucion (semilla 15) con las restantes semillas 0 a 19 del mismo repositorio y comparar los logits de test para medir la frecuencia con la que dos modelos iguales en datos e hiperparametros discrepan en la etiqueta predicha.
- Deteccion de correlacion espuria: usar la exactitud por grupo (aves acuaticas sobre fondo terrestre = 0,7430 frente a aves terrestres sobre fondo terrestre = 0,9987) para ilustrar el sesgo de fondo del conjunto Waterbirds y como el modelo aprovecha la correlacion entre ave y habitat.
- Linea base de robustez: emplear la exactitud del peor grupo (0,7430) como referencia para evaluar tecnicas de mitigacion de sesgos (reponderacion, group DRO, aumento de datos) sobre la misma arquitectura y particion.
- Investigacion de calibracion de confianza: cargar `eval_logits.npy` y aplicar temperatura, Platt scaling u otros metodos, contrastando las metricas obtenidas con la exactitud reportada (0,9325) y el F1 macro (0,9027).
- Clasificacion de imagenes en prototipos educativos: un servicio de demostracion con `pipeline("image-classification")` que distinga aves acuaticas de aves terrestres, apropiado por el reducido tamano del modelo (0,1 GB) y su licencia permisiva.
- Aprendizaje por transferencia en tareas de vision de bajo coste: reutilizar la columna vertebral ajustada como extractor de caracteristicas para clasificacion de aves u otras categorias con pocas imagenes, dado el coste de entrenamiento de 1,6 minutos en una GPU de consumo.
- Auditoria de reproducibilidad: verificar el entorno de software declarado y regenerar las metricas a partir de los logits publicados, comprobando el determinismo en otra GPU o pila de versiones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados por Hugging Face).

| Metrica | Valor |
|---|---|
| Accuracy | 0,9325 |
| Macro F1 | 0,9027 |
| Worst-group accuracy | 0,7430 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,9104 |
| Accuracy, waterbird/land | 0,7430 |
| Accuracy, waterbird/water | 0,9673 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 23,56 millones de parametros; en float32 ocupa aproximadamente 0,09 GB de pesos y en float16 unos 0,05 GB, por lo que la VRAM necesaria queda dominada por el procesamiento de lotes de imagenes de 224 px (del orden de decenas a cientos de MB con lotes pequenos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entreno con una NVIDIA GeForce RTX 5070 Ti, y el modelo cabe igualmente en A100, H100 y RTX 4090 sin aprovechamiento practico de su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada reciente (GTX 1060 o superior) e incluso en CPU para inferencia por lotes, dado el reducido numero de parametros.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, servidores de inferencia compatibles con Transformers (TGI), exportacion a ONNX si se necesita optimizacion, e integracion con Hugging Face Inference Endpoints al tener la etiqueta `endpoints_compatible`. No se documenta soporte de llama.cpp ni Ollama, que no aplican a una CNN.
- Latencia y throughput estimados: no se han publicado mediciones de latencia o rendimiento en la informacion disponible; el unico dato temporal es la duracion del entrenamiento (1,6 minutos en una RTX 5070 Ti con bf16 y lotes de 32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_15-waterbirds` | 23,56 M | imagen de 224 px | Accuracy 0,9325; macro F1 0,9027; worst-group 0,7430 | apache-2.0 | Hugging Face (repo publico) |
| `microsoft/resnet-50` | 23,56 M | imagen de 224 px | no disponible (ajustado a ImageNet, no a waterbirds) | apache-2.0 | Hugging Face |
| Otras semillas del mismo repositorio | 23,56 M | imagen de 224 px | no disponible (no publicadas por separado) | apache-2.0 | Hugging Face |
| Otros modelos de clasificacion de aves | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa documentada es con la columna vertebral original, que sirve como punto de partida del ajuste fino pero no dispone de metricas reportadas en Waterbirds en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de fondo documentado: la exactitud varia de manera acusada entre grupos (0,9987 en landbird/land frente a 0,7430 en waterbird/land), lo que indica dependencia de correlaciones espurias entre la clase y el entorno.
- La exactitud agregada (0,9325) oculta el sesgo; en aplicaciones sensibles a subgrupos debe evaluarse con la exactitud del peor grupo.
- Solo 2 clases y un dominio especifico (aves con fondo acuatico o terrestre): no es un modelo generalista de vision, y cabe esperar un rendimiento degradado fuera de esa distribucion.
- Riesgo de alucinacion en el sentido clasico bajo, por tratarse de un clasificador; no obstante, no se aportan datos de calibracion ni de confianza, por lo que las probabilidades de salida deben tratarse con cautela.
- No se ha realizado seleccion de modelo: se publica el resultado de la ultima epoca, lo que puede no ser el mejor checkpoint.
- Reproducibilidad limitada: la igualdad bit a bit solo es esperable con la misma GPU (RTX 5070 Ti) y la misma pila de software (torch 2.16.0, CUDA 13.2, cuDNN 92801, Python 3.13.18).
- Metricas no verificadas: los resultados del `model-index` tienen `verified: false`, por lo que son afirmaciones del autor.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; deben revisarse los terminos del conjunto Waterbirds original y de `microsoft/resnet-50` antes de su uso en produccion.
- Modelo con 0 descargas y 0 likes en el Hub: no ha recibido validacion de la comunidad ni auditorias externas.
- No se declaran idiomas ni datos de cuantizacion; el despliegue en produccion de bajo recurso requerira exportacion y validacion propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_15-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
