# finetunes/dinov2_s-seed_3-pets

## Resumen

`dinov2_s-seed_3-pets` es un modelo de clasificacion de imagenes obtenido por ajuste fino completo (*full fine-tune*) de la columna vertebral `facebook/dinov2-small` sobre el conjunto de datos `timm/oxford-iiit-pet`, con 37 clases de razas de mascotas. Lo publica el usuario `finetunes` dentro de una serie de cinco ejecuciones (semillas 0 a 4) que comparten backbone, datos e hiperparametros y solo difieren en la semilla de ajuste, con el objetivo de estudiar la *predictive multiplicity* (variabilidad de predicciones entre modelos equivalentes).

El modelo es un ViT pequeno de 22.085.029 parametros (aproximadamente 22 M) con licencia Apache 2.0 y pesos en `safetensors`, compatible con la libreria `transformers` y con el pipeline `image-classification`. Su relevancia es doble: por un lado ofrece un clasificador de razas de mascotas con 0,9308 de accuracy en el split de test; por otro, sirve como pieza reproducible para investigar la incertidumbre y la divergencia entre modelos entrenados con la misma receta pero distinta semilla.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Su ambito es exclusivamente la clasificacion de imagenes de mascotas en las 37 clases del dataset Oxford-IIIT Pet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2, `dinov2-small`) con cabeza de clasificacion lineal nueva de 37 clases |
| Parametros totales | 22.085.029 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen de 224 px) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas; los pesos estan en safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (libreria `transformers`) |

Datos adicionales del repositorio: tamano del repo 0,1 GB, 35 descargas, 0 likes, creado el 2026-12-20 y actualizado el 2026-12-22. Incluye el fichero `eval_logits.npy` con los logits de todos los ejemplos de `test` en el orden del dataset.

## Arquitectura y entrenamiento

La arquitectura es la de `facebook/dinov2-small`: un Vision Transformer (ViT) preentrenado con el metodo DINOv2 de autosupervision. Sobre ese backbone se aplica un ajuste fino completo con una cabeza de clasificacion nueva para las 37 clases de `timm/oxford-iiit-pet`. La entrada es de 224 px; en entrenamiento se usa `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal, y en evaluacion un redimensionado a 256 px seguido de recorte central.

El entrenamiento se realizo durante 10 epocas con batch 32, optimizador AdamW con learning rate 2e-05, weight decay 0.05 (no aplicado a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente a 1.0 y autocast en bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento fue de 1,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de ajuste (inicializacion de la cabeza, aumento de datos, dropout y orden de los datos) es 3.

Un detalle tecnico relevante para la reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, que se carga por defecto si el paquete `kernels` esta instalado. Su pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 su gradiente difiere hasta aproximadamente 1e-6. Para reproducir bit a bit hay que usar la misma revision del kernel; con `USE_HUB_KERNELS=0` los resultados varian ligeramente. La revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` (publicada el 2026-12-21) produce resultados identicos bit a bit a la usada en el entrenamiento. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se espera en la misma GPU y con el mismo stack de software.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas (perros y gatos) del dataset Oxford-IIIT Pet.
- Salida de logits por clase (fichero `eval_logits.npy` incluido para el split de test) y etiquetas de clase via pipeline `image-classification`.
- Extraccion de caracteristicas visuales del backbone DINOv2 subyacente (utilizable para otras tareas de vision si se reutiliza el encoder).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, modo thinking, vision generativa, audio ni capacidades multilingues.
- No hay soporte de deteccion de objetos ni segmentacion; solo clasificacion global de la imagen.

## Casos de uso

- Clasificacion automatica de razas de mascotas en aplicaciones de adopcion o refugios: el modelo asigna una de las 37 clases del dataset a una fotografia, con un accuracy de 0,9308 en test, suficiente para preetiquetar fichas que luego revisa un humano.
- Estudio de *predictive multiplicity*: al existir cinco ejecuciones identicas salvo la semilla, se pueden comparar predicciones entre ellas sobre las mismas imagenes para medir la divergencia entre modelos equivalentes y calibrar umbrales de confianza.
- Analisis de incertidumbre y calibracion: los logits de test incluidos en `eval_logits.npy` permiten entrenar tecnicas de calibracion o cuantificar la entropia de las predicciones sin volver a ejecutar el modelo.
- Filtrado y organizacion de catalogos fotograficos: clasificacion por lotes de imagenes de mascotas en pipelines de gestion de medios, dado el reducido tamano del modelo (22 M de parametros, 0,1 GB de repo).
- Linea base para comparativas de ajuste fino: sirve como referencia reproducible para evaluar tecnicas de aumento de datos, regularizacion o cabezas alternativas sobre el mismo backbone y dataset.
- Componente de clasificacion dentro de un sistema mayor de vision: el encoder DINOv2 puede reutilizarse para obtener representaciones y combinarse con otros clasificadores o reglas de negocio.
- Docencia y experimentacion en vision por computador: el entrenamiento completo tarda 1,2 minutos en una GPU de consumo, lo que lo hace adecuado para practicas reproducibles con semillas controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), sobre el split `test` de `timm/oxford-iiit-pet`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9308 |
| Macro F1 | 0,9299 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de 1 GB o menos en precision de entrenamiento (22 M de parametros en bf16/fp16, unos 44 MB de pesos, mas activaciones de una imagen de 224 px). En cuantizacion no se documentan formatos, pero por tamano cabria en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (incluso integradas con soporte CUDA o CPU).
- Opciones de despliegue: `transformers` con el pipeline `image-classification`; el modelo es `endpoints_compatible` segun los tags del Hub, por lo que puede servirse en Inference Endpoints. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision de este tipo).
- Latencia y throughput estimados: no disponibles; el unico dato temporal es el entrenamiento de 10 epocas en 1,2 minutos sobre RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_3-pets` | 22,1 M | Clasificacion de imagenes (37 clases) | Imagen 224 px | Accuracy 0,9308; macro F1 0,9299 | Apache 2.0 | Hugging Face, `transformers` |
| `facebook/dinov2-small` | 22,1 M | Backbone de vision autosupervisado | Imagen 224 px | No disponible (no es clasificador de pets sin cabeza) | Apache 2.0 | Hugging Face, `transformers` |
| Otras ejecuciones de la serie `dinov2_s-seed_{0,1,2,4}-pets` | 22,1 M | Clasificacion de imagenes (37 clases) | Imagen 224 px | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de otros clasificadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito muy restringido: solo clasifica las 37 clases de `timm/oxford-iiit-pet`; cualquier imagen fuera de ese dominio producira una etiqueta forzada entre esas clases.
- Riesgo de alucinacion de clase: al ser un clasificador cerrado, siempre devuelve una de las 37 etiquetas aunque la imagen no corresponda a ninguna, sin mecanismo nativo de rechazo.
- Sesgos del dataset: las imagenes de Oxford-IIIT Pet tienen una distribucion concreta de razas, poses e iluminacion; el rendimiento puede degradarse en fotos reales con otras condiciones.
- No se documento seleccion de modelo: se publica el estado tras la ultima epoca, sin garantia de que sea el mejor checkpoint.
- Reproducibilidad condicionada: la igualdad bit a bit solo se espera en la misma GPU (RTX 5070 Ti) y stack de software; el kernel GELU del Hub introduce diferencias de gradiente de hasta 1e-6 en float32 y su revision debe fijarse.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar tambien las condiciones del dataset Oxford-IIIT Pet para el uso de las imagenes.
- Modelo de investigacion: 35 descargas y 0 likes; sin validacion externa de los resultados declarados (`verified: false`).
- No apto para tareas fuera de la clasificacion de imagenes: no genera texto, no razona y no admite instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_3-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_3-pets/tree/main/training)
