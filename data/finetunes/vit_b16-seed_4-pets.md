# finetunes/vit_b16-seed_4-pets

## Resumen

`finetunes/vit_b16-seed_4-pets` es un modelo de clasificacion de imagenes basado en el backbone Vision Transformer `google/vit-base-patch16-224-in21k`, afinado por el usuario `finetunes` sobre el conjunto de datos `timm/oxford-iiit-pet` (37 razas de mascotas). El modelo resuelve la tarea de clasificacion de imagenes en 37 clases con una precision del 92,8% en el split de test, y se publica como parte de una serie de cinco ejecuciones (semillas 0 a 4) destinadas a estudiar la multiplicidad predictiva: mismo backbone, mismos datos y mismos hiperparametros, variando unicamente la semilla de afinado.

El modelo tiene 85,8 millones de parametros, una ventana de entrada de 224 px y se distribuye en formato safetensors con licencia Apache 2.0. Su relevancia es doble: por un lado, es un clasificador de razas de mascotas listo para usar con la libreria `transformers`; por otro, su diseno reproducible (con logits de test incluidos en `eval_logits.npy` y codigo de entrenamiento en el repositorio) lo convierte en una referencia util para investigacion sobre variabilidad entre semillas y multiplicidad predictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch 16, entrada 224x224) |
| Parametros totales | 85.827.109 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo ViT-B/16: divide la imagen de entrada (224x224 px) en parches de 16x16, los proyecta como tokens y los procesa con un encoder transformer de 12 capas y 85,8 millones de parametros. Se parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y se realiza un afinado completo con una nueva cabeza de clasificacion de 37 clases sobre `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenando con el split `train` y evaluando en `test`.

El entrenamiento consistio en 10 epocas, batch 32, optimizador AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a sesgos ni normas), warmup del 10% seguido de decaimiento coseno, gradient clipping 1.0 y autocast bf16. Las imagenes se preprocesaron con RandomResizedCrop con escala [0.5, 1.0] y flip horizontal en entrenamiento, y resize 256 con center crop en evaluacion. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El entrenamiento completo duro 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de afinado (inicializacion de la cabeza, aumento de datos, dropout, orden de datos) fue la 4.

Una innovacion tecnica relevante para la reproducibilidad es el registro detallado del stack de software (PyTorch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, entre otros) y de un kernel GELU de Hub (`kernels-community/activation`) cuyo gradiente en float32 difiere del de PyTorch hasta aproximadamente 1e-6, por lo que la reproduccion bit a bit requiere el mismo kernel y la misma GPU.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas (perros y gatos) del conjunto Oxford-IIIT Pet.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Evaluacion reproducible mediante los logits de test incluidos en `eval_logits.npy`.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (es un modelo unimodal de vision).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificacion de razas de mascotas en aplicaciones de consumo: el modelo puede etiquetar fotografias de perros y gatos en 37 razas con una precision del 92,8% en test, integrandose mediante el pipeline de `transformers` en una API de inferencia sencilla.
- Etiquetado automatico de datasets de imagenes de mascotas: con 85,8 millones de parametros y una precision superior al 92%, puede usarse para preanotar grandes volumenes de imagenes antes de una revision humana, reduciendo el coste de anotacion.
- Investigacion sobre multiplicidad predictiva: al existir cinco ejecuciones con semillas 0 a 4 y los logits de test de cada una, el modelo permite estudiar la variabilidad de las predicciones entre semillas con el mismo backbone y datos.
- Validacion de pipelines de entrenamiento reproducibles: el repositorio incluye codigo de entrenamiento, configuracion y `uv.lock`, por lo que el modelo sirve como caso de prueba para verificar que un stack de entrenamiento reproduce resultados bit a bit en la misma GPU y versiones de librerias.
- Prototipado rapido de clasificadores de imagen: con un entrenamiento de 2 minutos en una GPU consumer, el flujo completo (backbone preentrenado + afinado + evaluacion) es replicable para nuevas tareas de clasificacion con pocas clases.
- Filtrado y moderacion de contenido en plataformas de mascotas: el modelo puede clasificar imagenes subidas por usuarios para enrutarlas a categorias o detectar contenido fuera de dominio, aunque con las cautelas propias de un clasificador de dominio estrecho.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (test, `timm/oxford-iiit-pet`) | 0,9280 |
| Macro F1 (test, `timm/oxford-iiit-pet`) | 0,9267 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en fp32 para los 85,8 millones de parametros, mas el overhead de activaciones; el repositorio ocupa 0,3 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de `transformers`, exportacion a ONNX o TorchScript, y servidores de inferencia compatibles con `transformers` (por ejemplo, TGI o endpoints de Hugging Face, ya que el modelo esta marcado como `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo de 10 epocas duro 2,0 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_4-pets` | 85,8 M | Imagen 224x224 px | Accuracy 0,9280; macro F1 0,9267 en Oxford-IIIT Pet | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | 85,8 M | Imagen 224x224 px | Preentrenado en ImageNet-21k; sin metrica publicada en Oxford-IIIT Pet en la informacion disponible | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie `finetunes` (semillas 0-3) | 85,8 M | Imagen 224x224 px | No disponibles en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para una comparativa cuantitativa mas amplia.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con `timm/oxford-iiit-pet`, por lo que su comportamiento fuera de ese dominio (otras especies, razas no incluidas, imagenes de baja calidad) no esta caracterizado y puede degradarse notablemente.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el clasificador puede asignar una de las 37 clases con alta confianza a imagenes que no pertenecen a ninguna de ellas (falsos positivos fuera de dominio).
- Limitaciones de contexto o idioma: modelo unimodal de vision sin capacidades linguisticas; la entrada es una imagen de 224x224 px y no procesa texto.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial con atribucion y sin garantias; debe revisarse tambien la licencia del dataset `timm/oxford-iiit-pet` para usos derivados.
- Caveats para produccion: el modelo no tuvo seleccion de modelo (se publica el checkpoint de la ultima epoca), los resultados de benchmarks estan declarados por el autor y no verificados, y la reproduccion bit a bit depende del kernel GELU de Hub y de la misma GPU y stack de software.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_4-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU de Hub: https://huggingface.co/kernels-community/activation
