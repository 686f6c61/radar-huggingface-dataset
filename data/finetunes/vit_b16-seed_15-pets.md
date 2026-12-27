# finetunes/vit_b16-seed_15-pets

## Resumen

`finetunes/vit_b16-seed_15-pets` es un modelo de clasificacion de imagenes basado en el ViT-B/16 preentrenado de Google sobre ImageNet-21k (`google/vit-base-patch16-224-in21k`), afinado por completo para clasificar 37 razas de mascotas del conjunto Oxford-IIIT Pet. El autor es la cuenta `finetunes`, que publica este checkpoint como parte de una serie de 20 ejecuciones (semillas 0 a 19) con identico backbone, datos e hiperparametros, variando unicamente la semilla de afinado.

El modelo tiene 85,8 millones de parametros y una ventana de entrada fija de 224x224 px, con parches de 16x16. Su relevancia no reside en la precision por si misma (0,9267 de accuracy en test), sino en su proposito metodologico: servir como pieza en un estudio de multiplicidad predictiva, es decir, en analizar como pequenas variaciones aleatorias en el entrenamiento producen modelos con el mismo rendimiento agregado pero decisiones distintas en ejemplos concretos. El repositorio incluye logits y embeddings de la totalidad del split de test para facilitar ese analisis.

Es un modelo pequeno, apto para GPU de consumo, con licencia Apache-2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches 16x16, resolucion de entrada 224x224 |
| Parametros totales | 85.827.109 (~85,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de imagen de 224x224 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer estandar `vit-base-patch16-224-in21k`: divide la imagen de 224x224 en parches de 16x16, los proyecta linealmente y procesa la secuencia resultante mediante bloques de atencion multi-cabeza y MLP con activacion GELU. El autor sustituye la cabeza de clasificacion original por una nueva de 37 salidas y ejecuta un fine-tuning completo de todos los parametros a partir del checkpoint `google/vit-base-patch16-224-in21k` en la revision `b4569560`.

El entrenamiento se realiza sobre el split `train` de `timm/oxford-iiit-pet` (37 clases) con aumentos de datos consistentes en `RandomResizedCrop` con escala [0,5; 1,0] y volteo horizontal; en evaluacion se redimensiona a 256 px y se aplica recorte central. Se emplean 10 epocas, batch de 32, AdamW con learning rate 3e-05, weight decay 0,05 (excluido en sesgos y normas), un 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No se realiza seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo total de entrenamiento fue de 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad se documenta en detalle: la semilla de afinado es 15 y afecta a la inicializacion de la cabeza, los aumentos de datos, el dropout y el orden de los datos; se habilitaron algoritmos deterministas. Se ofrece codigo de entrenamiento, configuracion y `uv.lock` en el directorio `training/` del repositorio. Como advertencia tecnica, `transformers` 5 sustituye la GELU por el kernel del Hub `kernels-community/activation` (revision `ac1456bb...` en esta ejecucion); el paso hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere del de PyTorch en hasta aproximadamente 1e-6, por lo que la reproduccion bit a bit exige ese mismo kernel.

## Capacidades

- Clasificacion de imagenes de 224x224 px en 37 categorias de razas de mascotas (perros y gatos).
- Inferencia directa con `pipeline("image-classification")` de `transformers`.
- Inspeccion de representaciones: el repositorio incluye `eval_embeddings.npy` (float16) con la entrada de la ultima capa lineal para cada ejemplo de test, y `eval_logits.npy` con los logits en orden de dataset.
- Analisis de multiplicidad predictiva mediante comparacion entre las 20 ejecuciones de la serie.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision de proposito acotado.
- No dispone de modo thinking, vision general fuera de la clasificacion ni procesamiento de audio.

## Casos de uso

- Investigacion sobre multiplicidad predictiva: cargando los logits de las 20 semillas se puede medir la tasa de desacuerdo por ejemplo entre modelos con la misma accuracy agregada, lo que permite cuantificar incertidumbre en la prediccion sin recalcular la inferencia.
- Clasificacion de razas de mascotas en aplicaciones de consumo: el modelo etiqueta fotos de perros y gatos entre 37 razas con 0,9267 de accuracy, suficiente para un prototipo de app de identificacion en movil o web.
- Generacion de conjuntos de datos etiquetados: se puede usar como etiquetador automatico de imagenes de mascotas propias y luego auditar manualmente solo los casos con baja confianza usando los logits exportados.
- Seleccion de modelos por riesgo en lugar de rendimiento medio: comparando las 20 semillas se identifica que checkpoint comete menos errores en las clases de interes, y se publica uno de ellos en lugar de un modelo promedio.
- Docencia y validacion de pipelines reproducibles: la documentacion de entorno (`uv.lock`, commit del repo, revisiones del backbone y del kernel GELU) sirve como ejemplo de trazabilidad completa en un curso o en un proceso de auditoria interna.
- Pruebas de integracion de `transformers` con kernels del Hub: el aviso sobre las diferencias de gradiente de `kernels-community/activation` convierte al checkpoint en un caso de prueba util para verificar el comportamiento de `USE_HUB_KERNELS=0`.
- Baseline para tecnicas de interpretabilidad: las embeddings de la ultima capa permiten entrenar sondas lineales o analizar la geometria de las representaciones frente a otros backbones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | timm/oxford-iiit-pet | test | 0,9267 |
| Macro F1 | timm/oxford-iiit-pet | test | 0,9251 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en FP32 para los 85,8 M de parametros, mas la activacion de una imagen de 224x224; en FP16/bf16 ronda los 0,2 GB, por lo que cualquier GPU con 2 GB libres es suficiente.
- GPU recomendadas: no necesita datacenter; la referencia de entrenamiento es una NVIDIA GeForce RTX 5070 Ti (2,0 min para 10 epocas), y en inferencia basta con una GPU integrada o una GTX/RTX de gama baja.
- Cabe en GPU consumer y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline de image-classification), inferencia directa con PyTorch, exportacion a ONNX u otras vias no documentadas en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada; el unico dato de tiempo es el de entrenamiento (2,0 min).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Rendimiento | Licencia |
|---|---|---|---|---|
| finetunes/vit_b16-seed_15-pets | 85,8 M | 224x224 px | Accuracy 0,9267 en Oxford-IIIT Pet test | apache-2.0 |
| google/vit-base-patch16-224-in21k | 86,6 M aprox. | 224x224 px | Clasificacion general ImageNet-21k; no afinado en mascotas | apache-2.0 |
| Otras semillas de la serie `finetunes/vit_b16-seed_*-pets` (0–19) | 85,8 M | 224x224 px | Metricas por semilla no disponibles en esta ficha | apache-2.0 |

No se dispone en la informacion proporcionada de resultados de otros modelos sobre el mismo conjunto que permitan comparar directamente accuracy o macro F1; estos valores figuran como "no disponibles".

## Limitaciones y advertencias

- El modelo solo distingue las 37 clases de `timm/oxford-iiit-pet`; cualquier otra imagen se asigna a una de esas clases, con riesgo de error sistematico fuera de dominio.
- Riesgo de alucinacion en el sentido de falsos positivos de clase: no genera texto ni puede expresar incertidumbre; solo devuelve un vector de logits que el usuario debe interpretar y calibrar.
- Sesgos desconocidos: no se documentan analisis de sesgo; el dataset de origen tiene una distribucion fija de razas y probablemente de condiciones de fotografia (angulos, iluminacion, fondos), por lo que la generalizacion fuera de ese estilo no esta garantizada.
- No hay resultados de benchmarks con anotacion de verificacion (`verified: false` en el `model-index`); las cifras son autoinformadas.
- Sin seleccion de modelo: el checkpoint publicado es el de la ultima epoca, no el mejor validado, lo que puede no ser optimo para todos los casos.
- La reproduccion bit a bit depende del kernel GELU del Hub y de la misma GPU y pila de software; con `USE_HUB_KERNELS=0` los resultados cambian ligeramente.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la ficha; no hay evidencia de uso en produccion.
- Licencia Apache-2.0, sin restricciones documentadas para uso comercial en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_15-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
