# Le-Labs/HotDogNotHotDog-Base

## Resumen

HotDogNotHotDog-Base es un clasificador binario de imagenes desarrollado por Le-Labs que responde a una unica pregunta: si una imagen contiene un perrito caliente o no. Se construye sobre el modelo base google/siglip2-base-patch16-224 y se ha afinado especificamente con el dataset Le-Labs/HotDogNotHotDog-Dataset, un conjunto de imagenes etiquetadas manualmente bajo reglas de etiquetado explicitas.

El modelo tiene 92.884.993 parametros (aproximadamente 93M) y se distribuye en formato ONNX y safetensors, con licencia Apache 2.0. Su relevancia radica en que, segun la model card, supera a todos los clasificadores de perritos calientes disponibles en Hugging Face que pudieron ejecutarse, alcanzando un 90,5% de balanced accuracy en un conjunto de test de 734 imagenes etiquetadas por una persona.

Es un modelo de nicho, orientado a un caso de uso muy concreto de clasificacion de imagenes de comida, con variantes Large (428M) y Tiny (4M) publicadas por el mismo autor. No es un modelo generativo ni multimodal: es un clasificador de imagen a etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (SigLIP 2 base, patch 16, resolucion 224) con cabeza de clasificacion binaria |
| Parametros totales | 92.884.993 (~93M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagen, no de texto) |
| Tipos de cuantizacion | fp32 (safetensors y ONNX), fp16 (ONNX) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch fp32), ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-base-patch16-224, un vision transformer de la familia SigLIP 2 con patch de 16x16 y resolucion de entrada 224x224. Sobre esa base se ha realizado un ajuste fino supervisado para una tarea de clasificacion binaria (hot dog / not hot dog) usando el dataset Le-Labs/HotDogNotHotDog-Dataset. La entrada es una imagen RGB redimensionada (con deformacion, "squashed") a 224.

No se dispone de informacion en la model card sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal, dado que no aplican a un clasificador de imagen. La model card si detalla las reglas de etiquetado (que cuenta como perrito caliente y que no) y remite al archivo LABELING.md del dataset.

## Capacidades

- Clasificacion binaria de imagenes: distingue perrito caliente (salchicha dentro de pan) frente a no perrito caliente.
- Reglas de etiquetado explicitas: cuenta como hot dog una salchicha real dentro de un pan, con cualquier topping, entera o mordida; un bratwurst en pan tambien cuenta. No cuenta como hot dog una salchicha sin pan, corn dogs, pigs in a blanket, subs, banh mi, burritos, un platano en un pan, ni dibujos, carteles, juguetes o disfraces de perrito caliente.
- Entrada de imagen RGB redimensionada a 224x224.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Clasificacion automatica de fotos de comida en una aplicacion de gestion de menus: el modelo puede etiquetar imagenes subidas por usuarios como hot dog o no hot dog con un 90,5% de balanced accuracy, lo que permite filtrar o categorizar contenido visual en un catalogo de restaurante.
- Moderacion de contenido en redes sociales o marketplaces: detectar imagenes que contienen perritos calientes para aplicar reglas de etiquetado, filtrado o recomendacion, aprovechando que el modelo es ligero (93M) y puede ejecutarse en CPU o GPU de gama baja.
- Verificacion de pedidos en una cadena de comida rapida: comprobar que la foto de un pedido corresponde a un hot dog antes de aprobar una reclamacion o una devolucion, usando el umbral 0,5 documentado.
- Automatizacion de inventario o control de calidad en cocina: clasificar imagenes capturadas por camaras para confirmar que el producto preparado cumple la definicion de hot dog (salchicha en pan) y no otra preparacion.
- Proyecto educativo o demo de clasificacion de imagenes: por su tamano reducido y su licencia Apache 2.0, es adecuado para ensenar fine-tuning de vision transformers y despliegue en ONNX.
- Integracion en pipelines de vision con ONNX Runtime: el modelo se distribuye en ONNX fp32 y fp16 (186 MB), lo que facilita su despliegue en entornos de produccion con requisitos de latencia y memoria ajustados.
- Filtrado de datasets de imagenes de comida: usar el clasificador para separar automaticamente imagenes de hot dogs de otras comidas antes de entrenar otros modelos o de construir catalogos.

## Benchmarks y rendimiento

La model card publica resultados de balanced accuracy sobre un conjunto de test de 734 imagenes etiquetadas por una persona (193 hot dogs, 541 no hot dogs), con umbral 0,5. Los intervalos de confianza del 95% se obtuvieron con 2.000 remuestreos bootstrap, y los p-valores con un bootstrap pareado estratificado por clase de 4.000 remuestreos.

| Modelo | Balanced accuracy [IC 95%] | Hot dogs detectados | Falsas alarmas | Falsas alarmas en parecidos | ECE | vs SigLIP 2 zero-shot (gap, p) | vs mejor modelo HF de hot dog (gap, p) |
|---|---|---|---|---|---|---|---|
| Le-Labs/HotDogNotHotDog-Large (428M) | 94,5% [93-96] | 96,4% [94-99] | 7,4% [5-10] | 3,8% | 0,069 | +2,6 pts, p=0,035 | +18,9 pts, p<0,001 |
| google/siglip2-so400m-patch14-384, zero-shot | 91,9% [89-94] | 89,6% [85-94] | 5,9% [4-8] | 1,4% | 0,025 | baseline | +16,3 pts, p<0,001 |
| Le-Labs/HotDogNotHotDog-Base (93M) | 90,5% [88-93] | 95,3% [92-98] | 14,4% [12-17] | 9,5% | 0,120 | -1,4 pts, p=0,294 | +14,9 pts, p<0,001 |
| Le-Labs/HotDogNotHotDog-Tiny (4M) | 85,2% [82-88] | 87,0% [82-91] | 16,6% [13-20] | 12,5% | 0,146 | -6,7 pts, p<0,001 | +9,6 pts, p<0,001 |
| GaiusJuliusCeasar/hotdog-not-hotdog | 75,6% [72-79] | 71,0% [64-77] | 19,8% [16-23] | 18,8% | 0,201 | -16,3 pts, p<0,001 | baseline |
| Sharon8y/my_hotdog_model | 73,9% [70-77] | 49,7% [43-57] | 2,0% [1-3] | 1,1% | 0,248 | -18,0 pts, p<0,001 | -1,7 pts, p=0,402 |
| mschreib28/not_hotdog | 70,6% [68-73] | 90,7% [86-94] | 49,5% [45-54] | 48,1% | 0,251 | -21,3 pts, p<0,001 | -5,0 pts, p=0,013 |
| osanseviero/hot_dog_or_sandwich | 64,0% [61-66] | 94,3% [91-97] | 66,4% [63-70] | 60,6% | 0,347 | -27,9 pts, p<0,001 | -11,6 pts, p<0,001 |
| julien-c/hotdog-not-hotdog | 53,7% [53-55] | 100,0% [100-100] | 92,6% [90-95] | 94,0% | 0,551 | -38,2 pts, p<0,001 | -21,9 pts, p<0,001 |
| chennaiai/my-hotdog-not-hotdog | 53,7% [53-55] | 100,0% [100-100] | 92,6% [90-95] | 94,0% | 0,551 | -38,2 pts, p<0,001 | -21,9 pts, p<0,001 |
| mschreib28/not_hotdog_vit_base_patch16_224_in21k | 50,0% [50-50] | 0,0% [0-0] | 0,0% [0-0] | 0,0% | 0,175 | -41,9 pts, p<0,001 | -25,6 pts, p<0,001 |

Ademas, la model card compara el rendimiento por formato sobre el mismo conjunto de test:

| Formato | Archivo | Tamano | Balanced accuracy |
|---|---|---|---|
| PyTorch fp32 (referencia) | model.safetensors | 372 MB | 90,5% |
| ONNX fp32 | onnx/model.onnx | 372 MB | 90,6% |
| ONNX fp16 | onnx/model_fp16.onnx | 186 MB | 90,6% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en fp32 ocupa 372 MB de pesos, y en ONNX fp16 186 MB; con overhead de activaciones y runtime, se puede ejecutar con menos de 1 GB de VRAM en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo no requiere GPU de gama alta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (formatos ONNX fp32 y fp16), PyTorch con safetensors, y conversiones a otros runtimes compatibles con ONNX. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de imagen de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Balanced accuracy (test propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Le-Labs/HotDogNotHotDog-Base | 93M | no aplica (clasificacion de imagen) | 90,5% | Apache 2.0 | Hugging Face (ONNX y safetensors) |
| Le-Labs/HotDogNotHotDog-Large | 428M | no aplica | 94,5% | Apache 2.0 | Hugging Face |
| Le-Labs/HotDogNotHotDog-Tiny | 4M | no aplica | 85,2% | Apache 2.0 | Hugging Face |
| google/siglip2-so400m-patch14-384 (zero-shot) | 428M | no aplica | 91,9% | no disponible en la informacion | Hugging Face |
| GaiusJuliusCeasar/hotdog-not-hotdog | no disponible | no aplica | 75,6% | no disponible en la informacion | Hugging Face |

La comparativa se limita a modelos de la misma tarea (clasificacion hot dog / not hot dog) y al modelo general SigLIP 2 usado como referencia zero-shot. HotDogNotHotDog-Base queda 1,4 puntos por debajo de SigLIP 2 So400m zero-shot (diferencia no significativa, p=0,294) y 14,9 puntos por encima del mejor modelo de hot dog de Hugging Face evaluado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al tratarse de un clasificador binario de nicho, su comportamiento fuera de la distribucion de imagenes de comida puede degradarse.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos; la model card reporta un 14,4% de falsas alarmas y un 9,5% de falsas alarmas en imagenes parecidas a hot dogs.
- Limitaciones de contexto o idioma: no aplica contexto textual ni idioma; el modelo solo procesa imagenes. La resolucion de entrada esta fijada a 224x224 con redimensionado con deformacion.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, modificacion y redistribucion, con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: el umbral de decision usado en la evaluacion es 0,5; la calibracion (ECE 0,120) es peor que la de SigLIP 2 zero-shot (0,025), por lo que en produccion podria requerirse ajuste de umbral o calibracion adicional. El modelo se distribuye en ONNX y safetensors; no se documentan pipelines de despliegue especificos. La evaluacion se realizo sobre un unico conjunto de test de 734 imagenes, por lo que la generalizacion a otros dominios no esta garantizada. Varios repositorios de hot dog en Hugging Face no pudieron evaluarse por falta de pesos, pesos en pickle o arquitecturas sin codigo de carga, segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Le-Labs/HotDogNotHotDog-Base
- Variante Large: https://huggingface.co/Le-Labs/HotDogNotHotDog-Large
- Variante Tiny: https://huggingface.co/Le-Labs/HotDogNotHotDog-Tiny
- Dataset: https://huggingface.co/datasets/Le-Labs/HotDogNotHotDog-Dataset
- Reglas de etiquetado del dataset: https://huggingface.co/datasets/Le-Labs/HotDogNotHotDog-Dataset/blob/main/LABELING.md
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Referencia de la model card a Silicon Valley (HBO): https://www.hbo.com/silicon-valley/season-4/4-teambuilding-exercise
- Modelo comparable GaiusJuliusCeasar/hotdog-not-hotdog: https://huggingface.co/GaiusJuliusCeasar/hotdog-not-hotdog
- Modelo comparable Sharon8y/my_hotdog_model: https://huggingface.co/Sharon8y/my_hotdog_model
- Modelo comparable mschreib28/not_hotdog: https://huggingface.co/mschreib28/not_hotdog
- Modelo comparable osanseviero/hot_dog_or_sandwich: https://huggingface.co/osanseviero/hot_dog_or_sandwich
- Modelo comparable julien-c/hotdog-not-hotdog: https://huggingface.co/julien-c/hotdog-not-hotdog
- Modelo comparable chennaiai/my-hotdog-not-hotdog: https://huggingface.co/chennaiai/my-hotdog-not-hotdog
- Modelo comparable mschreib28/not_hotdog_vit_base_patch16_224_in21k: https://huggingface.co/mschreib28/not_hotdog_vit_base_patch16_224_in21k
