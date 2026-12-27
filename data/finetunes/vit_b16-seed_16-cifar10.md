# finetunes/vit_b16-seed_16-cifar10

## Resumen

`vit_b16-seed_16-cifar10` es un modelo de clasificacion de imagenes basado en Google ViT-B/16, ajustado completamente sobre el conjunto de datos CIFAR-10 (10 clases) por el usuario `finetunes`. Parte del checkpoint `google/vit-base-patch16-224-in21k` y emplea una cabeza de clasificacion nueva entrenada durante 3 epocas sobre las 50.000 imagenes de entrenamiento de CIFAR-10. Cuenta con 85.806.346 parametros y produce un vector de logits de 10 dimensiones por imagen.

Su interes no reside en la arquitectura, sino en el diseno experimental: es una de las 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y se diferencian unicamente en la semilla de ajuste fino. El objetivo declarado es estudiar la multiplicidad predictiva (predictive multiplicity), es decir, hasta que punto el proceso de entrenamiento determina las predicciones individuales de un ejemplo concreto. El repositorio publica ademas `eval_logits.npy` y `eval_embeddings.npy` (float16), con los logits y las representaciones de la capa previa a la proyeccion final para cada ejemplo del split `test`, en el orden del dataset.

La model card reporta una precision de 0,9860 y un F1 macro de 0,9860 en el split de test de CIFAR-10, no verificados de forma independiente. La licencia es Apache-2.0 y el modelo se distribuye en safetensors para la libreria transformers, con compatibilidad con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch 16x16, 224 px de entrada) con cabeza de clasificacion lineal de 10 clases; confirmado por el tag `vit_b16` y por el backbone `google/vit-base-patch16-224-in21k` |
| Parametros totales | 85.806.346 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada de 224x224 px) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan variantes GGUF, AWQ ni similares) |
| Idiomas soportados | no disponible (tarea de vision; no se declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer de tipo base con parches de 16x16 sobre imagenes de 224x224, precargado desde `google/vit-base-patch16-224-in21k` en el commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`. Se realiza ajuste fino completo y se sustituye la cabeza de clasificacion original por una nueva de 10 clases. El preprocesado usa 224 px de entrada: durante el entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluacion se redimensiona a 256 px y se recorta por el centro.

El ajuste se ejecuto durante 3 epocas con tamano de lote 64, AdamW con tasa de aprendizaje 3e-05, weight decay 0,05 (no aplicado a sesgos ni parametros de normalizacion), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente a 1,0 y autocast en bf16. No se aplico seleccion de modelo: el checkpoint publicado es el de la ultima epoca. El entrenamiento completo duro 6,0 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. No se indica numero de tokens ni composicion del dataset (es CIFAR-10, 50.000 imagenes de entrenamiento en el commit `0b2714987fa478483af9968de7c934580d0bb9a2`) ni si hubo RLHF o DPO, algo que no aplica a esta tarea.

En cuanto a reproducibilidad, la semilla de ajuste fino (inicializacion de la cabeza, aumentos de datos, dropout y orden de los datos) es 16, y el commit del repositorio es `a7a435d982a734732e9a7c268fb509f26012785d`. Un detalle tecnico relevante: transformers 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, que se carga por defecto si el paquete `kernels` esta instalado. La revision usada en esta ejecucion es `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`; su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 su gradiente difiere de PyTorch hasta aproximadamente 1e-6. La reproducibilidad exacta exige el mismo kernel: con `USE_HUB_KERNELS=0` el resultado cambia ligeramente, aunque la revision `6064191d675bef0616c20c22cc66a24bf7a800f1` (usada en las primeras semillas) produce resultados identicos bit a bit. Se activaron algoritmos deterministas y la igualdad exacta solo se espera en la misma GPU y pila de software.

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion), como cabria esperar del dataset de ajuste.
- Generacion de logits por clase y de representaciones de la penultima capa (el repositorio publica `eval_logits.npy` y `eval_embeddings.npy` para el split `test`).
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, function calling, agentes, vision generativa, audio ni modo de razonamiento.

## Casos de uso

- Clasificacion rapida de imagenes de baja resolucion: el modelo se integra en un pipeline de clasificacion con entrada de 224 px y devuelve 10 probabilidades, util como linea base en procesos de etiquetado automatico de imagenes de 32x32 ampliadas.
- Estudio de multiplicidad predictiva: al disponer de 20 semillas intercambiables y de los logits por ejemplo, se pueden comparar predicciones discrepantes sobre los mismos ejemplos de test para cuantificar la variabilidad inducida por el entrenamiento.
- Analisis de metodologia de evaluacion: los ficheros `eval_logits.npy` y `eval_embeddings.npy` permiten reproducir metricas, calibrar umbrales o entrenar clasificadores sobre las representaciones sin volver a ejecutar el modelo.
- Docencia y prototipado con transformers: es un ejemplo pequeno y barato de ajuste fino de un backbone ViT preentrenado, con codigo, configuracion y `uv.lock` publicados en `training/`.
- Comparacion de estabilidad de entrenamiento: la misma receta con distinta semilla sirve como caso de control al evaluar tecnicas de regularizacion, aumentos de datos o funciones de perdida, aislando el efecto del ruido de inicializacion.
- Despliegue de referencia para APIs de Hugging Face: el repositorio esta marcado como `endpoints_compatible`, por lo que puede servirse como endpoint gestionado de clasificacion de imagenes o como servicio propio con transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre el split `test` de `uoft-cs/cifar10`, no verificados de forma independiente:

| Metrica | Valor |
|---|---|
| Accuracy (test) | 0,9860 |
| Macro F1 (test) | 0,9860 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: con 85,8 millones de parametros, los pesos en float32 ocupan aproximadamente 0,34 GB y en bf16 o float16 unos 0,17 GB; sumando activaciones y buffers, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: el entrenamiento documentado uso una NVIDIA GeForce RTX 5070 Ti. Para inferencia basta cualquier GPU con al menos 1-2 GB libres (por ejemplo GTX 1650, RTX 3050, T4, L4, A10, A100 o H100) y tambien es viable en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual, y tambien en Apple Silicon mediante MPS o en CPU.
- Opciones de despliegue: transformers `pipeline`, servidores compatibles con `transformers` y endpoints de Hugging Face (`endpoints_compatible`). No se documenta soporte ni conversion a GGUF, de modo que llama.cpp, Ollama y vLLM no estan comprobados en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia indirecta, el ajuste completo de 3 epocas sobre 50.000 imagenes tardo 6,0 minutos en la RTX 5070 Ti.

## Comparativa con modelos similares

No se proporcionan benchmarks de modelos comparables en la informacion disponible. La comparacion se limita a datos estructurales conocidos:

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_16-cifar10` | 85,8 M | Imagen 224x224 px | Accuracy 0,986 y macro F1 0,986 (declarado, test) | apache-2.0 | Hugging Face, safetensors |
| `google/vit-base-patch16-224-in21k` | no disponible | Imagen 224x224 px | no disponible (backbone preentrenado, sin cabeza CIFAR-10) | no disponible en esta ficha | Hugging Face, safetensors |
| Otras semillas del mismo autor (0-19) | 85,8 M | Imagen 224x224 px | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de otras arquitecturas (ResNet, Swin, ConvNeXt u otras) para una comparacion numerica fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo hereda los sesgos del dataset CIFAR-10 y del backbone `google/vit-base-patch16-224-in21k`. CIFAR-10 tiene 10 clases fijas y no incluye categorias fuera de esas clases, por lo que fuera de distribucion la salida es arbitraria.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero las probabilidades pueden ser sobreconfiadas en imagenes fuera del dominio de CIFAR-10; no se publica informacion de calibracion.
- Contexto y dominio: la tarea es exclusivamente clasificacion en las 10 clases de CIFAR-10 con entrada de 224 px, procedente de imagenes de 32x32 reescaladas. No se declaran idiomas ni capacidades multimodales adicionales.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias y la model card no incluye terminos adicionales sobre el uso responsable.
- Metrica no verificada: los valores de accuracy y macro F1 estan marcados como `verified: false`; proceden del autor y no han sido reproducidos por un tercero.
- Checkpoint de ultima epoca: no hubo seleccion de modelo, de modo que el resultado publicado es el de la epoca final de una receta fija, no el mejor modelo de una busqueda.
- Reproduccion bit a bit: depende de la GPU, de las versiones exactas de librerias y de la revision del kernel GELU del Hub; con `USE_HUB_KERNELS=0` las predicciones pueden diferir ligeramente.
- Popularidad y mantenimiento: el repositorio registra 0 descargas y 0 likes y fue creado el 2026-12-27, por lo que no hay evidencia de uso en produccion ni de soporte continuado.
- Inferencia con `eval_logits.npy`: estos ficheros asumen el orden exacto del split `test` del dataset en la revision indicada; un cambio de revision invalida la correspondencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_16-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: carpeta `training/` del repositorio (https://huggingface.co/finetunes/vit_b16-seed_16-cifar10/tree/main/training)
- Articulo original de ViT (no enlazado en la model card; referencia habitual): no disponible en la informacion proporcionada
- Demo o Space: no disponible en la informacion proporcionada
