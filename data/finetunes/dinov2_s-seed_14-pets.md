# finetunes/dinov2_s-seed_14-pets

## Resumen

`dinov2_s-seed_14-pets` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo de `facebook/dinov2-small` sobre el conjunto Oxford-IIIT Pet (37 razas de perros y gatos) de la libreria `timm`. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste, con el objetivo de estudiar la multiplicidad predictiva: hasta que punto dos modelos igual de validos discrepan en sus predicciones.

El modelo tiene 22.085.029 parametros y se distribuye en formato `safetensors` (0,1 GB), con una cabeza lineal de clasificacion de 37 clases anadida sobre el codificador ViT-Small de DINOv2. Alcanza un 93,35 % de accuracy y un 93,24 % de macro F1 en el split de test, segun los datos declarados por el autor.

Su relevancia no reside en el rendimiento bruto, que es el esperado para un ViT-Small afinado en una tarea acotada, sino en su trazabilidad: el repositorio incluye los logits (`eval_logits.npy`) y las embeddings de la ultima capa (`eval_embeddings.npy`) para cada ejemplo de test en el orden del dataset, el codigo de entrenamiento completo, el `uv.lock` y las versiones exactas del stack, lo que permite reproducir bit a bit el experimento y analizar el desacuerdo entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Small (DINOv2) con cabeza lineal de clasificacion de 37 clases |
| Parametros totales | 22.085.029 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 224x224 px en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo no documenta versiones cuantizadas) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer de tipo ViT-Small preentrenado con el metodo de autodistilacion DINOv2. Sobre el se anade una cabeza lineal nueva y se realiza ajuste fino completo de todos los parametros, sin congelar el codificador. La entrada es de 224 px.

El conjunto de datos es `timm/oxford-iiit-pet` (revision `089695c834a7deb60505b7cc506672db1c31a6aa`), con 37 clases, entrenamiento sobre el split `train` y evaluacion sobre `test`. El preprocesado de entrenamiento combina `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal; en evaluacion se redimensiona a 256 y se aplica recorte central. El entrenamiento dura 10 epocas con batch 32, AdamW con learning rate 2e-05, weight decay 0,05 (excluido en sesgos y normas), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast en bf16. No hay seleccion de modelo: se publica el modelo de la ultima epoca. El tiempo total de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad se documenta de forma exhaustiva: semilla de ajuste 14 (inicializacion de la cabeza, aumentacion, dropout y orden de los datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, versiones de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1. Un detalle tecnico relevante: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuya derivada en float32 difiere hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` el resultado varia ligeramente. La igualdad bit a bit solo se garantiza en la misma GPU y con el mismo stack de software.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos (Oxford-IIIT Pet).
- Extraccion de embeddings de imagen: el repositorio incluye la salida de la ultima capa lineal para cada ejemplo de test en float16, utilizable para analisis de representaciones o para fine-tuning posterior.
- Analisis de multiplicidad predictiva: al compartir arquitectura, datos e hiperparametros con las otras 19 semillas, permite medir el desacuerdo entre modelos equivalentes.
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- No dispone de generacion de texto, tool calling, capacidades de agentes, razonamiento multimodal ni soporte multilingue: es un clasificador de imagenes de proposito especifico.

## Casos de uso

- Clasificacion automatica de razas en aplicaciones de adopcion o refugios: el modelo asigna una de las 37 razas a fotografias de perros y gatos con un 93,35 % de accuracy en test, suficiente para preetiquetar fichas que luego revisa un humano.
- Estudio academico de multiplicidad predictiva: combinado con las otras 19 semillas del mismo autor y con los logits de test incluidos, permite calcular la tasa de desacuerdo, la varianza de predicciones y la incertidumbre epistémica sin reentrenar nada.
- Benchmark de reproducibilidad en pipelines de ML: el repositorio aporta configuracion, `uv.lock`, versiones de paquetes y semillas, por lo que sirve como caso de prueba para validar que un entorno de formacion reproduce resultados bit a bit.
- Prototipado rapido de clasificadores de imagen: al ser un ViT-Small de 22 millones de parametros, se puede reentrenar en menos de dos minutos en una GPU de consumo, lo que lo hace adecuado como plantilla base para nuevas taxonomias.
- Filtrado y organizacion de catalogos fotograficos: integrado en un pipeline por lotes con el pipeline de `transformers`, permite etiquetar grandes volumenes de imagenes de mascotas y derivar estadisticas de distribucion de razas.
- Extraccion de caracteristicas visuales para busqueda por similitud: usando las embeddings de la penultima capa como vector de representacion, se pueden construir indices de recuperacion de imagenes similares dentro del dominio de mascotas.
- Analisis de sensibilidad a la semilla en auditorias de modelos: al publicarse logits por ejemplo, se puede estudiar que clases concentran mayor inestabilidad entre ejecuciones y priorizar revisiones humanas en esas categorias.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), sobre el split `test` de `timm/oxford-iiit-pet`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9335 |
| Macro F1 | 0,9324 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en float32 (22 millones de parametros, unos 88 MB de pesos) mas el coste de activaciones de una imagen de 224 px; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: no requiere GPU de datacenter; el entrenamiento documentado se ejecuto en una NVIDIA GeForce RTX 5070 Ti en 1,2 minutos, por lo que cualquier GPU consumer reciente (RTX 3060 en adelante) es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, `safetensors` con la libreria `transformers` (version de referencia 5.27.1) y endpoints compatibles segun los tags del Hub (`endpoints_compatible`). No se documentan conversiones a ONNX, GGUF ni soporte verificado en vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia indirecta, el entrenamiento completo de 10 epocas en una RTX 5070 Ti requirio 1,2 minutos, lo que indica un coste de paso muy bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_14-pets` | 22.085.029 | Imagen 224x224 | Accuracy 0,9335; macro F1 0,9324 (test) | Apache-2.0 | Hugging Face, `safetensors`, transformers |
| `facebook/dinov2-small` (modelo base) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Otras semillas de la serie `finetunes` (0-19) | 22.085.029 (misma arquitectura) | Imagen 224x224 | no disponible en la informacion | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de resultados de otros clasificadores sobre el mismo split, por lo que no se puede establecer una comparacion cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo clasifica las 37 clases de Oxford-IIIT Pet; aplicado a imagenes fuera de ese dominio producira etiquetas sin sentido, ya que la cabeza lineal no contempla clases de rechazo.
- Sin seleccion de modelo: se publica el estado de la ultima epoca, por lo que no hay garantia de que sea el mejor checkpoint en validacion.
- Riesgo de sobreajuste y de calibracion deficiente: 10 epocas de ajuste completo sobre un dataset pequeno con una unica semilla no permiten estimar la incertidumbre de las predicciones.
- Sesgos del dataset de origen: las imagenes de Oxford-IIIT Pet presentan una distribucion concreta de razas, iluminacion, encuadre y calidad; el rendimiento caera en condiciones fotograficas distintas (iluminacion adversa, oclusiones, razas poco representadas).
- Reproducibilidad condicionada al entorno: la igualdad bit a bit solo esta garantizada en la misma GPU y con el mismo stack de software; ademas, la activacion GELU proviene de un kernel del Hub cuya derivada en float32 difiere de PyTorch hasta aproximadamente 1e-6, y desactivarlo con `USE_HUB_KERNELS=0` altera ligeramente los resultados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; conviene revisar tambien los terminos de las licencias del backbone `facebook/dinov2-small` y del dataset `timm/oxford-iiit-pet`.
- Metadatos ausentes: no se documentan idiomas, tipos de cuantizacion ni metricas de calibracion.
- Uso previsto como material de investigacion sobre multiplicidad predictiva, no como clasificador de produccion sin una evaluacion previa en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_14-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel de activacion del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo, en el commit `a7a435d982a734732e9a7c268fb509f26012785d`
