# finetunes/vit_b16-seed_4-waterbirds

## Resumen

`vit_b16-seed_4-waterbirds` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos Waterbirds (dos clases: ave terrestre y ave acuatica). Lo publica el usuario `finetunes` y parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k`, sobre el que se aplica un ajuste completo con una nueva cabeza de clasificacion.

El modelo forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de ajuste fino. Su proposito declarado es el estudio de la multiplicidad predictiva: analizar como cambian las predicciones individuales entre modelos equivalentes en rendimiento agregado. Incluye los logits de evaluacion de todo el conjunto de test en `eval_logits.npy`.

Es relevante para investigacion en robustez y sesgos de correlacion espuria, ya que Waterbirds esta disenado para medir rendimiento en grupos minoritarios: el modelo reporta una precision global del 92,39 % pero cae al 82,09 % en el peor grupo (ave acuatica sobre fondo terrestre). El repositorio ocupa 0,3 GB y contiene 85.800.194 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch 16, resolucion 224) |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un ViT-B/16 estandar: transformer de vision con parches de 16x16 sobre imagenes de 224 px, preentrenado en ImageNet-21k (`google/vit-base-patch16-224-in21k`, commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`). El ajuste fino es completo, con una cabeza de clasificacion nueva para las dos clases de Waterbirds.

El entrenamiento usa el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y evalua sobre `test`. Preprocesado: entrada de 224 px, `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal en entrenamiento; en evaluacion, redimensionado a 256 y recorte central. Hiperparametros: 10 epocas, batch 32, AdamW con lr 3e-05, weight decay 0.05 (sin aplicar a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente 1.0 y autocast bf16. No se realiza seleccion de modelo: se publica el checkpoint tras la ultima epoca. El tiempo de entrenamiento fue de 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad esta documentada con la semilla de ajuste fino `4`, el commit del repo `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`, versiones exactas de dependencias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, entre otras) y algoritmos deterministas activados. La igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificacion de imagenes binaria (ave terrestre frente a ave acuatica) en imagenes de 224 px.
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Evaluacion por grupos: el modelo permite medir precision en subgrupos (combinaciones de tipo de ave y fondo), relevante para detectar dependencia de atributos espurios.
- Analisis de multiplicidad predictiva: al disponer de cinco semillas con la misma configuracion, permite comparar desacuerdos entre modelos.
- Reproducibilidad de experimentos: semilla, commits, hardware y versiones documentados.
- No soporta generacion de texto, codigo, tool calling, agentes, vision generativa, audio ni capacidades multilingues.

## Casos de uso

- Investigacion sobre multiplicidad predictiva: usar las cinco ejecuciones (semillas 0-4) para medir la tasa de desacuerdo entre modelos con precision agregada equivalente, analizando los logits de `eval_logits.npy`.
- Estudio de sesgos de correlacion espuria: Waterbirds empareja aves con fondos correlacionados; el modelo permite cuantificar la brecha entre precision global (0,9239) y peor grupo (0,8209).
- Linea base en experimentos de robustez: sirve como referencia ViT-B/16 sin tecnicas de mitigacion de sesgo para comparar metodos como Group DRO o reweighting.
- Validacion de pipelines de entrenamiento reproducible: el repositorio documenta versiones, semilla y hardware, util para verificar que un pipeline propio reproduce los resultados.
- Prototipado de clasificadores de fauna: como punto de partida para tareas de clasificacion de aves en imagenes, aunque requiere reentrenamiento con datos propios.
- Docencia y formacion: ejemplo minimo y rapido (2,7 minutos de entrenamiento) para ilustrar ajuste fino completo de un ViT y evaluacion por subgrupos.
- Auditoria de modelos: analizar la diferencia de rendimiento entre grupos mayoritarios y minoritarios antes de desplegar clasificadores de imagen en entornos sensibles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9239 |
| Macro F1 | 0,8948 |
| Worst-group accuracy | 0,8209 |
| Accuracy, landbird/land | 0,9978 |
| Accuracy, landbird/water | 0,8647 |
| Accuracy, waterbird/land | 0,8209 |
| Accuracy, waterbird/water | 0,9751 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4-0,7 GB en fp32/bf16 para los 85,8 M de parametros, mas el coste de activaciones de una imagen de 224 px; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 5070 Ti (2,7 minutos).
- Cabe en GPU consumer: si, incluidas GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: pipeline `image-classification` de transformers, `transformers` con `AutoModelForImageClassification`, y exportacion a ONNX u otros formatos no documentados en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_4-waterbirds | 85,8 M | Clasificacion binaria Waterbirds | no aplica | apache-2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 86,6 M aprox. | Clasificacion ImageNet-21k (modelo base) | no aplica | apache-2.0 | Hugging Face |
| Otras semillas de la serie (0-3) | 85,8 M | Clasificacion binaria Waterbirds | no aplica | apache-2.0 | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; solo se conocen los resultados de esta ejecucion (semilla 4).

## Limitaciones y advertencias

- Sesgo de correlacion espuria: la precision cae del 99,78 % en landbird/land al 82,09 % en waterbird/land, lo que indica dependencia del fondo en grupos minoritarios.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede clasificar erroneamente aves acuaticas sobre fondo terrestre con mayor frecuencia.
- Dominio limitado: entrenado y evaluado solo en Waterbirds (dos clases); no generaliza a otras tareas de clasificacion sin reentrenamiento.
- Sin seleccion de modelo: se publica el checkpoint de la ultima epoca, sin garantia de que sea el mejor en validacion.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y pila de software documentada.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que deben revisarse.
- No dispone de informacion sobre idiomas, cuantizacion ni latencia; no debe asumirse soporte para entradas distintas de imagenes de 224 px sin preprocesado adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_4-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
