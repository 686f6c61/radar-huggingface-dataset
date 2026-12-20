# finetunes/vit_b16-seed_0-waterbirds

## Resumen

`vit_b16-seed_0-waterbirds` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el dataset Waterbirds. Parte del checkpoint `google/vit-base-patch16-224-in21k` y se ha entrenado con un ajuste completo (full fine-tune) y una nueva cabeza de clasificacion de 2 clases (ave terrestre frente a ave acuatica). El modelo tiene 85,8 millones de parametros y procesa imagenes de 224x224 pixeles con parches de 16x16.

Su relevancia no reside en el rendimiento bruto, sino en su proposito experimental: forma parte de una serie de 5 ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros que solo difieren en la semilla de ajuste. El objetivo es estudiar la multiplicidad predictiva, es decir, como modelos identicos en arquitectura y datos pueden discrepar en sus predicciones. Ademas, el repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de test, lo que facilita analisis de desacuerdo entre semillas.

El modelo alcanza un 93,7 % de accuracy global en el split de test, con un macro F1 de 0,9113 y una worst-group accuracy de 0,8255, una metrica clave en Waterbirds para evaluar sesgos de correlacion espuria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada 224x224 |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estandar con 12 capas de transformer, dimension oculta de 768 y 12 cabezas de atencion, preentrenado por Google en ImageNet-21k y afinado por completo sobre el dataset Waterbirds. La cabeza de clasificacion original se sustituye por una nueva de 2 clases. El preprocesamiento usa `RandomResizedCrop` con escala [0,5, 1,0] y flip horizontal durante entrenamiento, y resize a 256 con center crop en evaluacion.

El ajuste se realizo durante 10 epocas con batch de 32, optimizador AdamW con learning rate 3e-5, weight decay 0,05 (sin aplicar a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No hubo seleccion de modelo por validacion: se publica el checkpoint tras la ultima epoca. El entrenamiento completo duro 4,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de ajuste (inicializacion de la cabeza, aumentacion, dropout y orden de datos) es 0. El codigo, la configuracion y el `uv.lock` estan en la carpeta `training/` del repositorio, y se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y stack de software.

## Capacidades

- Clasificacion de imagenes en dos clases: ave terrestre (landbird) y ave acuatica (waterbird).
- Inferencia directa mediante `transformers.pipeline("image-classification")`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Reproducibilidad experimental: semilla fija y logits de test precalculados en `eval_logits.npy`.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes, vision generativa, audio ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de las 5 semillas de una serie disenada para medir cuanto varian las predicciones entre ejecuciones identicas salvo por la semilla. Se usaria comparando los logits de `eval_logits.npy` entre las semillas 0 a 4 para cuantificar el desacuerdo por ejemplo.
- Analisis de sesgos en vision: Waterbirds esta construido para exponer correlaciones espurias entre el fondo (agua o tierra) y la etiqueta. El modelo permite medir la worst-group accuracy (0,8255) y comparar el rendimiento en los cuatro subgrupos (landbird/land, landbird/water, waterbird/land, waterbird/water).
- Benchmark de robustez en pipelines de investigacion: sirve como linea base reproducible para probar tecnicas de mitigacion de sesgo (reweighting, group DRO, augmentation) manteniendo fija la semilla y el resto de hiperparametros.
- Docencia y validacion metodologica: al incluir codigo de entrenamiento, `uv.lock`, versiones exactas de paquetes y hardware, se puede reproducir el experimento completo en 4,7 minutos en una GPU consumer, lo que lo hace adecuado para ensenar flujos de fine-tuning deterministas.
- Pruebas de integracion de `transformers`: el modelo se carga con el pipeline estandar de clasificacion de imagenes y es util para verificar compatibilidad de versiones de `transformers`, `torch` y `safetensors` en entornos de CI.
- Clasificacion binaria de aves en imagenes controladas: en un escenario acotado de fotografia de aves con fondo de agua o tierra, el modelo puede etiquetar la imagen como ave terrestre o acuatica con un 93,7 % de accuracy global, aunque con cautela por el sesgo de fondo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9370 |
| Macro F1 | 0,9113 |
| Worst-group accuracy | 0,8255 |
| Accuracy, landbird/land | 0,9960 |
| Accuracy, landbird/water | 0,8989 |
| Accuracy, waterbird/land | 0,8255 |
| Accuracy, waterbird/water | 0,9751 |

La diferencia entre el mejor subgrupo (landbird/land, 0,9960) y el peor (waterbird/land, 0,8255) refleja la correlacion espuria clasica de Waterbirds: el modelo acierta mas cuando el fondo coincide con la etiqueta.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,35 GB en fp32 (85,8 M de parametros), aproximadamente 0,17 GB en fp16 o bf16. El tamano del repositorio en el Hub es de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para inferencia; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline de image-classification), endpoints de Hugging Face, y exportacion a ONNX o TorchScript si se requiere. No se documentan pesos GGUF ni soporte de llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El tiempo de entrenamiento completo fue de 4,7 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_0-waterbirds | 85,8 M | Imagen 224x224 | Accuracy 0,9370; worst-group 0,8255 | apache-2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | Imagen 224x224 | No disponible (modelo base preentrenado, sin cabeza de 2 clases) | apache-2.0 | Hugging Face |
| Otras semillas de la serie (seed 1 a 4) | 85,8 M | Imagen 224x224 | No disponible en la informacion proporcionada | apache-2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de otros modelos de clasificacion afinados sobre Waterbirds en la informacion proporcionada, por lo que no se puede establecer una comparativa numerica con alternativas externas.

## Limitaciones y advertencias

- Sesgo de correlacion espuria: el modelo depende en parte del fondo (agua o tierra) para clasificar, como muestra la caida a 0,8255 en el subgrupo waterbird/land frente al 0,9960 en landbird/land.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en clases poco representadas o con fondos atipicos.
- Dominio muy restringido: solo clasifica dos clases de aves en imagenes de 224x224; no es un clasificador general de aves ni de imagenes.
- Contexto: no es un modelo de lenguaje, por lo que no tiene ventana de contexto ni capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el modelo base de Google tambien es Apache 2.0.
- Caveat de produccion: no hubo seleccion de modelo por validacion (se publica el checkpoint de la ultima epoca), por lo que no hay garantia de que sea el mejor punto de la curva de entrenamiento.
- Determinismo limitado: la reproducibilidad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y el mismo stack de software documentado.
- Metrica no verificada: los resultados del model-index estan marcados como `verified: false`; no han sido validados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_0-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset Waterbirds: https://huggingface.co/datasets/grodino/waterbirds
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
- Logits de evaluacion: `eval_logits.npy` dentro del repositorio del modelo
