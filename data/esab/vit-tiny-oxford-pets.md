# esab/vit-tiny-oxford-pets

## Resumen

`esab/vit-tiny-oxford-pets` es un modelo de clasificacion de imagenes basado en ViT-Tiny (Vision Transformer) afinado por el usuario `esab` a partir del checkpoint `WinKawaks/vit-tiny-patch16-224`. Clasifica fotografias de mascotas en 37 razas de perro y gato del conjunto Oxford-IIIT Pet. Con 5,53 millones de parametros, es un modelo muy ligero pensado para inferencia rapida y despliegue en entornos con recursos limitados.

El modelo se entrena con un ajuste completo (full fine-tune) durante 10 epocas sobre el split oficial de entrenamiento de `timm/oxford-iiit-pet`, reservando el split de test oficial (3.669 imagenes) para evaluacion. Alcanza un 87,35 % de accuracy y un 87,12 % de macro F1 en test, lo que lo convierte en una referencia practica para tareas de clasificacion de razas caninas y felinas con un coste computacional minimo.

Su relevancia radica en que demuestra un flujo de trabajo completo y reproducible (script de entrenamiento, evaluacion con matriz de confusion y seguimiento con Trackio) sobre un modelo de vision de tamano reducido, adecuado para prototipado, aplicaciones moviles o pipelines de clasificacion de bajo coste. No es un modelo de lenguaje: no genera texto ni soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Tiny, patch 16, resolucion 224) |
| Parametros totales | 5.531.557 (5,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224x224 RGB) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors) |
| Idiomas soportados | no disponibles (modelo de vision, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de imagenes (37 clases) |
| Modelo base | WinKawaks/vit-tiny-patch16-224 |
| Dataset | timm/oxford-iiit-pet |
| Libreria | transformers |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de la variante Tiny con parches de 16x16 y entrada de 224x224 pixeles en RGB. Se parte del checkpoint preentrenado `WinKawaks/vit-tiny-patch16-224` y se realiza un ajuste completo de todos los parametros (full fine-tune) durante 10 epocas (1.040 pasos) con tasa de aprendizaje 3e-5, schedule coseno, 10 % de warmup, weight decay 0,05 y label smoothing 0,1. El entrenamiento se ejecuto en hardware HF Jobs `t4-small` con un tiempo de 169,7 segundos (aproximadamente 195 muestras por segundo).

Los datos provienen de `timm/oxford-iiit-pet` (37 razas). El split oficial de entrenamiento se dividio 90/10 de forma estratificada (3.312 imagenes de entrenamiento y 368 de validacion), y el split de test oficial (3.669 imagenes) se mantuvo reservado. Las tecnicas de aumento de datos incluyen RandomResizedCrop (escala 0,7-1,0), flip horizontal y color jitter. El entrenamiento se monitorizo con Trackio.

## Capacidades

- Clasificacion de imagenes de mascotas en 37 razas de perro y gato.
- Salida de logits por clase, compatible con el pipeline `image-classification` de transformers.
- Inferencia sobre imagenes RGB de 224x224 (con preprocesado mediante `AutoImageProcessor`).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion automatica de fotos de mascotas en aplicaciones de galerias o redes sociales: el modelo etiqueta cada imagen con una de las 37 razas, permitiendo organizar o filtrar contenido por raza con un coste de inferencia minimo.
- Sistemas de recomendacion de productos para mascotas: a partir de la raza detectada, un backend puede sugerir pienso, juguetes o cuidados especificos; el modelo actua como primer clasificador en el pipeline.
- Prototipado rapido de modelos de vision: al tener solo 5,5 M de parametros, sirve como baseline para comparar tecnicas de aumento de datos o estrategias de fine-tuning antes de escalar a modelos mayores.
- Aplicaciones moviles o edge: el tamano reducido y la licencia Apache 2.0 permiten desplegar el modelo en dispositivos con recursos limitados para clasificacion offline de fotos de mascotas.
- Moderacion y etiquetado de contenido en plataformas de adopcion: clasificar automaticamente las fotos subidas por refugios o usuarios para detectar la raza y validar la coherencia con la ficha del animal.
- Investigacion sobre clasificacion de razas: el modelo incluye matriz de confusion 37x37 y metricas por clase, lo que facilita analizar confusiones entre razas similares (por ejemplo, ragdoll frente a birman, o american pit bull terrier frente a american bulldog).
- Educacion y demostraciones de fine-tuning: el repositorio incluye scripts de entrenamiento y evaluacion, util para ensenar el flujo completo de ajuste de un ViT con transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por un tercero):

| Split | Ejemplos | Accuracy | Macro F1 |
|---|---:|---:|---:|
| Validacion (10 % estratificado del train) | 368 | 91,85 % | 91,83 % |
| Test (reservado) | 3.669 | 87,35 % | 87,12 % |

Clases con peor F1 en test: american_pit_bull_terrier (0,60), staffordshire_bull_terrier (0,59), ragdoll (0,71), birman (0,73) y american_bulldog (0,75). Las mayores confusiones fuera de diagonal son ragdoll a birman (21), birman a ragdoll (18), american_pit_bull_terrier a american_bulldog (17), american_pit_bull_terrier a staffordshire_bull_terrier (16) y egyptian_mau a bengal (14).

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB en fp32 (5,5 M de parametros) y aun menor en fp16; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia baja. En GPU, cualquier modelo consumer (RTX 3060, RTX 4090) o profesional (A100, H100) es sobredimensionado para esta tarea.
- Cabe en GPU consumer: si, en practicamente cualquier GPU actual e incluso en CPU.
- Opciones de despliegue: transformers (pipeline `image-classification`), exportacion a ONNX o TorchScript; vLLM, llama.cpp, Ollama y TGI no son aplicables porque no es un modelo de lenguaje.
- Latencia y throughput estimados: el entrenamiento se ejecuto a ~195 muestras por segundo en una `t4-small`; no se han publicado cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| esab/vit-tiny-oxford-pets | 5,53 M | Clasificacion 37 razas | Imagen 224x224 | 87,35 % accuracy en test | Apache 2.0 | Hugging Face |
| WinKawaks/vit-tiny-patch16-224 | ~5,7 M | Clasificacion ImageNet | Imagen 224x224 | no disponible | no disponible | Hugging Face |
| Otros ViT fine-tuned en Oxford-IIIT Pet | no disponible | Clasificacion de razas | Imagen 224x224 | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre las 37 razas del conjunto Oxford-IIIT Pet; otras especies o razas quedan fuera del alcance y se clasificaran erroneamente.
- Entrenado sobre la distribucion de Oxford-IIIT Pet; el rendimiento puede degradarse en fotos de usuario con encuadre, iluminacion o razas diferentes.
- Riesgo de confusion entre razas visualmente similares, como reflejan las clases con F1 mas bajo (american_pit_bull_terrier, staffordshire_bull_terrier, ragdoll, birman).
- No esta destinado a uso medico ni a sistemas criticos de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `WinKawaks/vit-tiny-patch16-224`, no indicada en la informacion disponible.
- Las metricas declaradas no estan verificadas por un tercero.
- Nota de evaluacion: la model card advierte de que la primera ejecucion del Trainer registro metricas de validacion bajo un prefijo `test_` por reutilizacion del dataloader de evaluacion; las metricas de test presentadas se recalcularon con un DataLoader nuevo. El script incluido desactiva los workers persistentes de evaluacion para evitar este problema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esab/vit-tiny-oxford-pets
- Modelo base: https://huggingface.co/WinKawaks/vit-tiny-patch16-224
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Dashboard de Trackio: https://huggingface.co/spaces/esab/vit-tiny-oxford-pets-trackio
- Matriz de confusion: https://huggingface.co/esab/vit-tiny-oxford-pets/blob/main/confusion_matrix.json
- Script de entrenamiento: https://huggingface.co/esab/vit-tiny-oxford-pets/blob/main/train_vit_pets.py
- Script de evaluacion: https://huggingface.co/esab/vit-tiny-oxford-pets/blob/main/eval_confusion.py
- Metricas corregidas: https://huggingface.co/esab/vit-tiny-oxford-pets/blob/main/metrics.json
